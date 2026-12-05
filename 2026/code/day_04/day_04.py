from itertools import cycle, batched, product
from pyrsistent import plist, pset

with open("../../data/day_04/day_04_test.txt") as fIn:
    data_test_a = fIn.read().strip().splitlines()
with open("../../data/day_04/day_04_test_b.txt") as fIn:
    data_test_b = fIn.read().strip().splitlines()
with open("../../data/day_04/day_04.txt") as fIn:
    data = fIn.read().strip().splitlines()

########################################
#
# Part 1
#

def matches(sequence, target):
    for (s, t) in zip(cycle(sequence), target):
        if s!=t and t!='?':
            return False
    return True

def shortest_match(target):
    l=0
    while True:
        l+=1
        for sequence in product('roygbv', repeat=l):
            if matches(sequence, target):
                return sequence
    return False


def day_04_a(data_in):
    return sum([len(shortest_match(t)) for t in data_in])

assert day_04_a(data_test_a)==16

print(day_04_a(data))


########################################
#
# Part 2
#

# Should be able to split the input into sequences of size
# n, then see whether there are any mismatches


def solution_length_n(sequence, n):
    sequences=[list(s) for s in (batched(sequence, n))]

    # Hacky extension of last subsequence
    sequences[-1].extend(['?']*(n-len(sequences[-1])))

    s=[]

    for i in range(len(sequences[0])):
        s.append(len({x[i] for x in sequences if x[i]!='?'}))

    return [x<2 for x in s]

def find_shortest_sequence(sequence):
    i=0
    while True:
        i+=1
        if all(solution_length_n(sequence, i)):
            return i
    return False
        
assert find_shortest_sequence('rgbrgbrgbr') == 3
assert find_shortest_sequence('?rv') == 2
assert find_shortest_sequence('o??v???y') == 5
assert find_shortest_sequence('??bg?v??') == 4
assert find_shortest_sequence('??b?????') == 1
assert find_shortest_sequence('???????') == 1

def day_04_b(data_in):

    return find_shortest_sequence(''.join(data_in))

assert day_04_b(data_test_b)==16

print(day_04_b(data))
