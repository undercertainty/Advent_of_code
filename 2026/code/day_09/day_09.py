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

print(day_9_a(data))


############################
#
# Part 2
#
#

def grid_to_dict(grid_in):
    d={}
    for row, row_ in enumerate(grid_in):
        for col, c in enumerate(row_):
            if c not in ['#', '.']:
                d[(row, col)]=c
    return d

def dict_contains_loop(dict_in):

    while dict_in:

        ((row, col), c)=dict_in.popitem()

        if c=='-' and (row, col-1) in dict_in and (row, col+1) in dict_in:
            chain=follow_chain((row, col+1), dict_in)
            if chain[-1][0]==(row, col-1):
                chain[0:0]=[((row, col), c)]
                return chain
            else:
                continue
        elif c=='|' and (row-1, col) in dict_in and (row+1, col) in dict_in:
            chain=follow_chain((row+1, col), dict_in)
            if chain[-1][0]==(row-1, col):
                chain[0:0]=[((row, col), c)]
                return chain
            else:
                continue
        elif c=='F' and (row+1, col) in dict_in and (row, col+1) in dict_in:
            chain=follow_chain((row, col+1), dict_in)
            if chain[-1][0]==(row+1, col):
                chain[0:0]=[((row, col), c)]
                return chain
            else:
                continue
        elif c=='7' and (row-1, col) in dict_in and (row, col+1) in dict_in:
            chain=follow_chain((row, col+1), dict_in)
            if chain[-1][0]==(row-1, col):
                chain[0:0]=[((row, col), c)]
                return chain
            else:
                continue
        elif c=='J' and (row-1, col) in dict_in and (row, col-1) in dict_in:
            chain=follow_chain((row, col-1), dict_in)
            if chain[-1][0]==(row-1, col):
                chain[0:0]=[((row, col), c)]
                return chain
            else:
                continue
        elif c=='L' and (row-1, col) in dict_in and (row, col+1) in dict_in:
            chain=follow_chain((row, col+1), dict_in)
            if chain[-1][0]==(row-1, col):
                chain[0:0]=[((row, col), c)]
                return chain
            else:
                continue
    return False


def follow_chain(coords, dict_in):
    (row, col)=coords
    chain=[]

    while True:

        tile=dict_in.pop((row, col))
        chain.append(((row, col), tile))

        if tile=='-' and (row, col+1) in dict_in:
            col=col+1
            continue
        elif tile=='-' and (row, col-1) in dict_in:
            col=col-1
            continue
        elif tile=='|' and (row-1, col) in dict_in:
            row=row-1
            continue
        elif tile=='|' and (row+1, col) in dict_in:
            row=row+1
            continue
        elif tile=='F' and (row+1, col) in dict_in:
            row=row+1
            continue
        elif tile=='F' and (row, col+1) in dict_in:
            col=col+1
            continue
        elif tile=='7' and (row+1, col) in dict_in:
            row=row+1
            continue
        elif tile=='7' and (row, col-1) in dict_in:
            col=col-1
            continue
        elif tile=='J' and (row-1, col) in dict_in:
            row=row-1
            continue
        elif tile=='J' and (row, col-1) in dict_in:
            col=col-1
            continue
        elif tile=='L' and (row-1, col) in dict_in:
            row=row-1
            continue
        elif tile=='L' and (row, col+1) in dict_in:
            col=col+1
            continue
        else:
            return chain


    return True

def grid_contains_loop(grid_in):
    d=grid_to_dict(grid_in)
    return dict_contains_loop(d)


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
    return []



def complete_motherboard(grid_in):
    agenda=[grid_in]
    while agenda:
        next_state=agenda.pop(0)
        saturate(next_state)
        if solution(next_state):
            return next_state
        if grid_contains_loop(next_state):
            continue
        next_states=get_next_agenda_items(next_state)
        # here, DFS
        agenda[0:0]=next_states
    raise Exception('No solutions found')


def start_point(grid_in):
    '''Assume the grid is a complete motherboard'''
    for row, row_ in enumerate(grid_in):
        for col, _ in enumerate(row_):
            if grid_in[row][col]!='#':
                return (row, col)


def solution(grid_in):
    """Determine whether a grid is a solution"""
    # Not a solution if it's not filled in
    for row in grid_in:
        for tile in row:
            if tile=='.':
                return False
    # Then true if all spaces in the loop
    loop=grid_contains_loop(grid_in)
    if not loop:
        return False
    covered=[i[0] for i in grid_contains_loop(grid_in)]
    for (row, row_) in enumerate(grid_in):
        for (col, tile) in enumerate(row_):
            if tile!='#' and (row, col) not in covered:
                return False
    return True



def day_9_b(data_in):
    mainboard = parse_input(data_in)
    cm=complete_motherboard(mainboard)
    return cost(cm)

assert day_9_b(data_test_a)==662985

assert day_9_b(data_test_b)==2663193

print(day_9_b(data))
