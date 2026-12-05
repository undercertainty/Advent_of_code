import re
from collections import Counter

with open('../../data/day_01/day_01_test.txt') as fIn:
    test_data=fIn.readlines()
with open('../../data/day_01/day_01.txt') as fIn:
    data=fIn.readlines()

########################################
#
# Part 1
#

def day_01_a(data):
    [(x1, y1), (x2, y2), (x3, y3)]=Counter([int(x) for x in data]).most_common(3)
    return x1*x2*x3

print(day_01_a(test_data))
print()
print(day_01_a(data))

########################################
#
# Part 2
#

def day_01_b(data):
    [(x1, y1), (x2, y2), (x3, y3)]=list(reversed(Counter([int(x) for x in data]).most_common()))[:3]
    return x1*x2*x3

print(day_01_b(test_data))
print()
print(day_01_b(data))

