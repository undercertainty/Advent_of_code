from pyrsistent import plist
import math

with open("../../data/day_09/day_09_test_a.txt") as fIn:
    data_test_a = fIn.read().strip()
with open("../../data/day_09/day_09_test_b.txt") as fIn:
    data_test_b = fIn.read().strip()
with open("../../data/day_09/day_09.txt") as fIn:
    data = fIn.read().strip()


def parse_input(str_in):
    g = plist([plist(["#"] + list(row) + ["#"]) for row in str_in.strip().split()])
    g = g.cons(plist(["#" for i in g[0]]))
    g = (g.reverse()).cons(plist(["#" for i in g[0]])).reverse()
    return g


def replace_nth(plist_in, n, term):
    if n == 0:
        return plist_in.rest.cons(term)
    else:
        return replace_nth(plist_in.rest, n - 1, term).cons(plist_in.first)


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
            grid_in = replace_nth(
                grid_in, t["row"], replace_nth(grid_in[t["row"]], t["col"], t["tile"])
            )

    return grid_in


def cost(grid_in):

    times_dict = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

    cost = 0
    for row, row_ in enumerate(grid_in):
        for col, _ in enumerate(row_):
            cost += (row + 1000 * (col - 1)) * times_dict.get(grid_in[row][col], 0)
    return cost


def day_9_a(data_in):
    mainboard = parse_input(data_in)
    return cost(saturate(mainboard))


assert day_9_a(data_test_a)==290521

assert day_9_a(data_test_b)==1853455

print(day_9_a(data))


############################
#
# Part 2
#
# A fair amount of paperwork before getting to the keyboard


