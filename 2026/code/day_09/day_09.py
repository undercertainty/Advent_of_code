from copy import deepcopy

with open("../../data/day_09/day_09_test_a.txt") as fIn:
    data_test_a = fIn.read().strip()
with open("../../data/day_09/day_09_test_b.txt") as fIn:
    data_test_b = fIn.read().strip()
with open("../../data/day_09/day_09.txt") as fIn:
    data = fIn.read().strip()


def parse_input(str_in):
    g = [["#"] + list(row) + ["#"] for row in str_in.strip().split()]
    g[0:0] = [["#" for i in g[0]]]
    g.append(["#" for i in g[0]])
    return g


def print_grid(grid_in):
    print("\n".join(["".join(row) for row in grid_in]))


def update_tile(grid_in, row, col):

    # Two blockages

    if grid_in[row][col] != ".":
        return False
    if grid_in[row][col - 1] in ["#", "7", "J", "|"] and grid_in[row - 1][col] in [
        "#",
        "L",
        "J",
        "-",
    ]:
        return "F"
    if grid_in[row][col - 1] in ["#", "7", "J", "|"] and grid_in[row + 1][col] in [
        "#",
        "7",
        "F",
        "-",
    ]:
        return "L"
    if grid_in[row][col + 1] in ["#", "L", "F", "|"] and grid_in[row - 1][col] in [
        "#",
        "L",
        "J",
        "-",
    ]:
        return "7"
    if grid_in[row][col + 1] in ["#", "L", "F", "|"] and grid_in[row + 1][col] in [
        "#",
        "7",
        "F",
        "-",
    ]:
        return "J"

    # Straight connector

    if grid_in[row][col - 1] in ["F", "L", "-"] and grid_in[row][col + 1] in [
        "7",
        "J",
        "-",
    ]:
        return "-"
    if grid_in[row - 1][col] in ["7", "F", "|"] and grid_in[row + 1][col] in [
        "J",
        "L",
        "|",
    ]:
        return "|"

    # Curved connector

    if grid_in[row][col - 1] in ["L", "F", "-"] and grid_in[row - 1][col] in [
        "7",
        "F",
        "|",
    ]:
        return "J"
    if grid_in[row][col - 1] in ["L", "F", "-"] and grid_in[row + 1][col] in [
        "J",
        "L",
        "|",
    ]:
        return "7"
    if grid_in[row][col + 1] in ["J", "7", "-"] and grid_in[row - 1][col] in [
        "F",
        "7",
        "|",
    ]:
        return "L"
    if grid_in[row][col + 1] in ["J", "7", "-"] and grid_in[row + 1][col] in [
        "J",
        "L",
        "|",
    ]:
        return "F"

    # Tunnel

    if grid_in[row][col - 1] in ["#", "J", "7", "|"] and grid_in[row][col + 1] in [
        "#",
        "F",
        "L",
        "|",
    ]:
        return "|"
    if grid_in[row - 1][col] in ["#", "J", "L", "-"] and grid_in[row + 1][col] in [
        "#",
        "F",
        "7",
        "-",
    ]:
        return "-"

    return False


def find_replacement(grid_in):
    for row, row_ in enumerate(grid_in):
        for col, _ in enumerate(row_):
            t = update_tile(grid_in, row, col)
            if t:
                return {"row": row, "col": col, "tile": t}
    return False


def saturate(grid_in):
    t = True
    while t:
        t = find_replacement(grid_in)
        if t:
            grid_in[t["row"]][t["col"]] = t["tile"]



def cost(grid_in):

    times_dict = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

    cost = 0
    for row, row_ in enumerate(grid_in):
        for col, _ in enumerate(row_):
            cost += (row + 1000 * (col - 1)) * times_dict.get(grid_in[row][col], 0)
    return cost


def day_9_a(data_in):
    mainboard = parse_input(data_in)
    saturate(mainboard)
    return cost(mainboard)


assert day_9_a(data_test_a) == 290521

assert day_9_a(data_test_b) == 1853455

# print(day_9_a(data))


############################
#
# Part 2
#
#


def find_next_tiles(grid_in, row, col):
    """Assume at a top left corner"""
    if grid_in[row][col] != ".":
        return False
    if grid_in[row][col - 1] in ["#", "J", "7", "|"] and grid_in[row - 1][col] in [
        "7",
        "F",
        "|",
    ]:
        return [
            {"row": row, "col": col, "tile": "|"},
            {"row": row, "col": col, "tile": "L"},
        ]
    if grid_in[row][col - 1] in ["F", "L", "-"] and grid_in[row - 1][col] in [
        "#",
        "L",
        "J",
        "-",
    ]:
        return [
            {"row": row, "col": col, "tile": "-"},
            {"row": row, "col": col, "tile": "7"},
        ]
    return False


def get_next_agenda_items(grid_in):
    """Find the next tiles to add"""
    for row, row_ in enumerate(grid_in):
        for col, _ in enumerate(row_):
            t = find_next_tiles(grid_in, row, col)
            if t:
                [t1, t2] = t
                grid_1 = deepcopy(grid_in)
                grid_1[t1["row"]][t1["col"]] = t1["tile"]
                grid_2 = deepcopy(grid_in)
                grid_2[t2["row"]][t2["col"]] = t2["tile"]

                return [grid_1, grid_2]
    return False

def complete_motherboards(grid_in):
    agenda=[grid_in]
    completed_motherboards=[]
    while agenda:
        next_state=agenda.pop(0)
        next_states=get_next_agenda_items(next_state)
        if next_states:
            for state in next_states:
                saturate(state)
            # here, DFS
            agenda[0:0]=next_states
        else:
            completed_motherboards.append(next_state)
    return completed_motherboards


def start_point(grid_in):
    '''Assume the grid is a complete motherboard'''
    for row, row_ in enumerate(grid_in):
        for col, _ in enumerate(row_):
            if grid_in[row][col]!='#':
                return (row, col)


def continuous_loop(grid_in):
    (previous_row, previous_col)=start_point(grid_in)
    (row, col)=(previous_row, previous_col+1)
    path=[(previous_row, previous_col)]
    while (row, col) not in path:
        if grid_in[row][col]=='-' and (row, col)==(previous_row, previous_col+1):
            path.append((row, col))
            (previous_row, previous_col)=(row, col)
            col += 1
        elif grid_in[row][col]=='-' and (row, col)==(previous_row, previous_col-1):
            path.append((row, col))
            (previous_row, previous_col)=(row, col)
            col -= 1
        elif grid_in[row][col]=='|' and (row, col)==(previous_row+1, previous_col):
            path.append((row, col))
            (previous_row, previous_col)=(row, col)
            row += 1
        elif grid_in[row][col]=='|' and (row, col)==(previous_row-1, previous_col):
            path.append((row, col))
            (previous_row, previous_col)=(row, col)
            row -= 1
        elif grid_in[row][col]=='7' and (row, col)==(previous_row, previous_col+1):
            path.append((row, col))
            (previous_row, previous_col)=(row, col)
            row += 1
        elif grid_in[row][col]=='7' and (row, col)==(previous_row-1, previous_col):
            path.append((row, col))
            (previous_row, previous_col)=(row, col)
            col -= 1
        elif grid_in[row][col]=='J' and (row, col)==(previous_row, previous_col+1):
            path.append((row, col))
            (previous_row, previous_col)=(row, col)
            row -= 1
        elif grid_in[row][col]=='J' and (row, col)==(previous_row+1, previous_col):
            path.append((row, col))
            (previous_row, previous_col)=(row, col)
            col -= 1
        elif grid_in[row][col]=='L' and (row, col)==(previous_row, previous_col-1):
            path.append((row, col))
            (previous_row, previous_col)=(row, col)
            row -= 1
        elif grid_in[row][col]=='L' and (row, col)==(previous_row+1, previous_col):
            path.append((row, col))
            (previous_row, previous_col)=(row, col)
            col += 1
        elif grid_in[row][col]=='F' and (row, col)==(previous_row, previous_col-1):
            path.append((row, col))
            (previous_row, previous_col)=(row, col)
            row += 1
        elif grid_in[row][col]=='F' and (row, col)==(previous_row-1, previous_col):
            path.append((row, col))
            (previous_row, previous_col)=(row, col)
            col += 1
        else:
            raise Exception(path, (row, col))

    return path

def solution(grid_in):
    """Find the next tiles to add"""
    path=continuous_loop(grid_in)
    for row, row_ in enumerate(grid_in):
        for col, _ in enumerate(row_):
            if (row, col) not in path and grid_in[row][col]!='#':
                return False
    return True

def complete_motherboards_a(grid_in):
    agenda=[grid_in]
    completed_motherboards=[]
    i=0
    while agenda:
        print('*', end='')
        i+=1
        if i==50:
            print()
            i=0
        next_state=agenda.pop(0)
        next_states=get_next_agenda_items(next_state)
        if next_states:
            for state in next_states:
                saturate(state)
            # here, DFS
            agenda[0:0]=next_states
        else:
            if solution(next_state):
                return next_state
    return completed_motherboards

def day_9_b(data_in):
    mainboard = parse_input(data_in)
    saturate(mainboard)
    cm=complete_motherboards_a(mainboard)
    print()
    return cost(cm)

print(day_9_b(data_test_a))

print(day_9_b(data_test_b))

print(day_9_b(data))

