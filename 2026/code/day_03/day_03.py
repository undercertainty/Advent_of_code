from itertools import cycle, count
from pyrsistent import plist, pset

with open("../../data/day_03/day_03.txt") as fIn:
    data = fIn.read()

########################################
#
# Part 1
#


def day_03_a(data_in):

    forest = data_in.strip().splitlines()

    trees = plist()
    for i, row in enumerate(forest):
        for j, space in enumerate(row):
            if space == "#":
                trees = trees.cons((i, j))

    # Now find the squares. trees is already sorted by i coord
    squares = plist()
    for i1, j1 in trees:
        for i2, j2 in trees:
            if i1 == i2 and j2 > j1:
                side_length = j2 - j1
                if ((i1 + side_length, j1) in trees) and (
                    (i1 + side_length, j2) in trees
                ):
                    squares = squares.cons(
                        (
                            (i1, j1),
                            (i1, j2),
                            (i1 + side_length, j1),
                            (i1 + side_length, j2),
                        )
                    )
    return squares

assert len(day_03_a("""#..#
.##.
.##.
#..#""")) == 2

assert len(day_03_a(""".##..
.##.#
.....
#.##.
..##.""")) == 2

assert len(day_03_a("""#.#.#
.....
#.#.#
.....
#.#.#""")) == 5

assert len(day_03_a("""#####
#####
#####
#####
#####""")) == 30

print(len(day_03_a(data)))

########################################
#
# Part 2
#

# Hopefully the input data is small enough that I
# can brute force this one.

def day_03_b(data_in):

    forest = data_in.strip().splitlines()

    trees = plist()
    for i, row in enumerate(forest):
        for j, space in enumerate(row):
            if space == "#":
                trees = trees.cons((i, j))
    forest = trees
    trees = trees.reverse()

    # Now find the squares. trees is already sorted by i coord
    # I'll do a pairwise search. Can do this by the topmost
    # corner.

    squares = plist()
    while trees:
        x1, y1 = trees.first
        trees = trees.rest
        for x2, y2 in trees:
            a, b = (x2 - x1, y2 - y1)
            squares = squares.cons(
                (
                    sorted([(x1, y1), (x2, y2), (x1 - b, y1 + a), (x2 - b, y2 + a)]),
                    (a, b),
                )
            )
    # Filter those squares which are actually in the forest
    return pset(
        [
            (t1, t2, t3, t4)
            for ([t1, t2, t3, t4], v) in squares
            if (t1 in forest and t2 in forest and t3 in forest and t4 in forest)
        ]
    )

    return squares

assert len(day_03_b("""#...#
.....
.....
.....
#...#""")) == 1

assert len(day_03_b("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""")) == 6

assert len(day_03_b("""#######
#######
#######
#######
#######
#######
#######""")) == 196

print(len(day_03_b(data)))
