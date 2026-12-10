from collections import defaultdict
from math import sqrt
import re

import z3

with open("../../data/day_07/day_07_test.txt") as fIn:
    data_test = fIn.read().strip()
with open("../../data/day_07/day_07.txt") as fIn:
    data = fIn.read().strip()


def parse_input(data_in):

    d = {}
    for nl in data_in.splitlines():
        l = nl.split()
        d[l[0]] = nl

    return d


def find_location(location, instructions_dict):
    instruction = instructions_dict[location]

    m = re.match(r"(\w)+\s+is at\s+(\d+),(\d+)", instruction)
    if m:
        return (int(m.group(2)), int(m.group(3)))

    m = re.match(r"(\w+)\s+is\s+([+-]?\d+),([+-]?\d+)\s+from\s+(\w+)", instruction)
    if m:
        x, y = find_location(m.group(4), instructions_dict)
        return (x + int(m.group(2)), y + int(m.group(3)))

    m = re.match(r"(\w+)\s+is between\s+(\w+)\s+and\s+(\w+)", instruction)
    if m:
        x1, y1 = find_location(m.group(2), instructions_dict)
        x2, y2 = find_location(m.group(3), instructions_dict)
        return ((x1 + x2) // 2, (y1 + y2) // 2)

    raise Exception("No matching pattern")


def day_7_a(data_in):

    return find_location("SHOVEL", parse_input(data_in))


assert day_7_a(data_test) == (10185, 13797)

print(day_7_a(data))

#####################################################
#
# Part 2
#
# Can do a quick filter just to remove any cases
# which refer to a non-existent location

# First, let's extract the location labels. I think
# everything's just in upper case, so let's pull out
# all the upper case symbols.

def build_map(data_in):
    map={}
    for token in re.findall(r'[A-Z]+', data_in):
        map[token]=(z3.Real(token+'_x'), z3.Real(token+'_y'))

    return map

def constrain(data_in):
    map=build_map(data_in)
    
    s=z3.Solver()

    for instruction in data_in.splitlines():
        m = re.match(r"(\w+)\s+is at\s+(\d+),(\d+)", instruction)
        if m:
            s.add(map[m.group(1)][0]==int(m.group(2)))
            s.add(map[m.group(1)][1]==int(m.group(3)))
            continue
        
        m = re.match(r"(\w+)\s+is\s+([+-]?\d+),([+-]?\d+)\s+from\s+(\w+)", instruction)
        if m:
            s.add(map[m.group(1)][0]==map[m.group(4)][0]+int(m.group(2)))
            s.add(map[m.group(1)][1]==map[m.group(4)][1]+int(m.group(3)))
            continue
        

        m = re.match(r"(\w+)\s+is between\s+(\w+)\s+and\s+(\w+)", instruction)
        if m:
            s.add((2*map[m.group(1)][0])==(map[m.group(2)][0]+map[m.group(3)][0]))
            s.add((2*map[m.group(1)][1])==(map[m.group(2)][1]+map[m.group(3)][1]))
            continue

        raise Exception(instruction)
        
    return (map, s)

def day_7_b(data_in):
    m, s=constrain(data_in)
    s.check()
    mm=s.model()
    print((mm[m['X'][0]], mm[m['X'][1]]))

day_7_b(data)
