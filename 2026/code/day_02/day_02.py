from itertools import cycle, count


with open('../../data/day_02/day_02.txt') as fIn:
    data=fIn.read().strip()

########################################
#
# Part 1
#

def day_02_a(program):

    waypoints=cycle('oygbvr')
    program=list(program)
    distance=0

    while program:
        distance+=1
        if program[0]==next(waypoints):
            program.pop(0)

    return distance

assert day_02_a("obbvb")==16
assert day_02_a("roygbv")==11
assert day_02_a("vbgyor")==30
assert day_02_a("vvvvvv")==35
print()
print(day_02_a(data))

########################################
#
# Part 2
#

# Hacky sorting function
def sort_key(x):
    return dict(zip(reversed('oygbvr'), count()))[x]

def day_02_b(data):
    return day_02_a(''.join(sorted(data, key=sort_key)))

assert day_02_b('rybryb')==32
assert day_02_b('vrvbvg')==33
assert day_02_b('groovyyoyo')==55
assert day_02_b('roygbvroygbvroygbv')==103

print(day_02_b(data))
