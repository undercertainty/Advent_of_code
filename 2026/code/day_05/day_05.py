import re
from itertools import product

with open("../../data/day_05/day_05_test.txt") as fIn:
    data_test = fIn.read().strip()
with open("../../data/day_05/day_05.txt") as fIn:
    data = fIn.read().strip()

# Lots of type checking here 'cos I've not
# decided on the best representation


def append(button, display):
    if int(display) == 0:
        return str(button)
    else:
        return str(display) + str(button)


def multiply(button, display):
    return str(int(button) * int(display))


def divide(button, display):
    return str(int(display) // int(button))


def replace(A, B, display):
    return "".join([c if c != A else B for c in str(display)])


def octal(display):
    return str(oct(int(display)))[2:]


def backspace(display):
    if len(str(display)) == 1:
        return "0"
    return str(display)[:-1]


def apply(button, display):
    m = re.match(r"\[(\d)\]", button)
    if m:
        return append(m.group(1), display)
    m = re.match(r"\[\*(\d)\]", button)
    if m:
        return multiply(m.group(1), display)
    m = re.match(r"\[/(\d)\]", button)
    if m:
        return divide(m.group(1), display)
    m = re.match(r"\[(\d)\-\>(\d)\]", button)
    if m:
        return replace(m.group(1), m.group(2), display)
    if button == "[oct]":
        return octal(display)
    if button == "[bksp]":
        return backspace(display)
    raise Exception(button)


def apply_sequence(buttons, display):
    for button in buttons:
        display = apply(button, display)
    return display


def day_5_a(data_in):
    buttons = data_in.split()
    reachables = [([], "0")]
    for i in range(1, 4):
        sequences = list(product(buttons, repeat=i))
        reachables.extend(
            [(sequence, apply_sequence(sequence, 0)) for sequence in sequences]
        )
    return sum({int(n) for (_, n) in reachables})


assert day_5_a(data_test) == 4268

print(day_5_a(data))

#####################################################
#
# Part 2
#
# Ah, good old DFS.


def next_states(buttons, display):
    next = [apply(button, display) for button in buttons]
    # filter by length
    next = [n for n in next if len(str(n)) < 5]
    return next


def dfs(buttons, start_display):
    visited = set()
    agenda = [start_display]
    while agenda:
        next_display = agenda.pop(0)
        if next_display in visited:
            continue
        visited.add(next_display)
        next_displays = next_states(buttons, next_display)
        agenda.extend(next_displays)
    return visited


def day_5_b(data_in):
    buttons = data_in.split()
    reachables = dfs(buttons, "0")

    return sum([int(r) for r in reachables])


assert day_5_b(data_test) == 35332647

print(day_5_b(data))
