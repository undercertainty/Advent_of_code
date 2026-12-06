from collections import defaultdict
from math import sqrt

with open("../../data/day_06/day_06_test.txt") as fIn:
    data_test = fIn.read().strip()
with open("../../data/day_06/day_06.txt") as fIn:
    data = fIn.read().strip()


def parse_input(data_in):
    connections = defaultdict(set)
    for c in data_in.splitlines():
        [start, ss] = c.split("-")
        for end in ss.split(","):
            connections[int(start)].add(int(end))
            connections[int(end)].add(int(start))

    grid = [
        [0] * int(sqrt(len(connections))) for _ in range(int(sqrt(len(connections))))
    ]

    return (connections, grid)


def get_perimeter(connections):
    edges = [n for (n, v) in connections.items() if len(v) < 4]

    # Get the corners
    corners = [c for (c, v) in connections.items() if len(v) == 2]

    # Get a corner and a first edge
    first_corner = corners[0]
    first_edge = list(connections[first_corner])[0]

    edges.remove(first_corner)
    edges.remove(first_edge)
    perimeter = [first_corner, first_edge]

    next_edge = first_edge
    while edges:
        for edge in edges:
            if next_edge in connections[edge]:
                perimeter.append(edge)
                edges.remove(edge)
                next_edge = edge

    return perimeter


def add_perimeter(perimeter, connections, grid):
    p = perimeter.copy()
    grid_size = len(grid)
    # do the top
    grid[0] = p[:grid_size]
    p = p[grid_size:]
    # do the RHS
    for row in grid[1:-1]:
        row[-1] = p.pop(0)
    # Do the bottom
    grid[-1] = list(reversed(p[:grid_size]))
    p = p[grid_size:]
    # and the LHS
    p.reverse()
    for row in grid[1:-1]:
        row[0] = p.pop(0)


def fill_grid(perimeter, connections, grid):

    nodes = [node for node in connections if node not in perimeter]
    # We should now be able to iteratively
    # add based on two adjoining nodes
    for i, row in enumerate(grid):
        for j, node in enumerate(row):
            if not node:
                n1 = grid[i - 1][j]
                n2 = grid[i][j - 1]
                for n in nodes:
                    if (n1 in connections[n]) and (n2 in connections[n]):
                        grid[i][j] = n
                        nodes.remove(n)


def get_grid(data_in):
    connections, grid = parse_input(data_in)
    perimeter = get_perimeter(connections)
    add_perimeter(perimeter, connections, grid)
    fill_grid(perimeter, connections, grid)
    return grid


def day_6_a(data_in):

    grid = get_grid(data_in)
    return grid[len(grid) // 2][len(grid) // 2]


assert day_6_a(data_test) == 6

print(day_6_a(data))

#####################################################
#
# Part 2
#

def day_6_b(data_in):
    g=get_grid(data_in)

    for (i, row) in enumerate(g):
        for (j, node) in enumerate(row):
            if node==1:
                n1=(i, j)
            elif node==2:
                n2=(i, j)
            if node==3:
                n3=(i, j)
            if node==2026:
                n2026=(i, j)

    print(f'1: {n1}, 2: {n2}, 3: {n3}, 2026: {n2026}')
    return g

print(day_6_b(data))

# From the coordinates, easiest just to do by hand.