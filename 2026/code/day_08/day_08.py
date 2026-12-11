from itertools import islice
import math


def password_generator(seed):
    ll = list(seed)
    i = 0
    while True:
        yield ll[i]
        ll.extend(reversed(ll[i : i + i + 1]))
        i += 1


def day_08_a(seed, start, length):
    return "".join(islice(password_generator(seed), start - 1, start + length - 1))


assert day_08_a("abcde", 60, 8) == "dceacbed"

############################
#
# Part 2
#
# A fair amount of paperwork before getting to the keyboard


def triangular_number(n):
    """return the nth triangular number"""
    return (n * (n + 1)) // 2


def triangular_number_inv(n):
    """inverse tringular number, rounded down"""
    return int((math.sqrt(1 + 8 * n) - 1) / 2)


def in_range(n, offset=0):
    n0 = n - offset
    n1 = triangular_number_inv(n0)

    if triangular_number(n1) == n0:
        return (
            n1,
            list(
                range(
                    triangular_number(n1 - 1) + 1 + offset,
                    triangular_number(n1) + 1 + offset,
                )
            ),
        )
    else:
        return (
            n1 + 1,
            list(
                range(
                    triangular_number(n1) + 1 + offset,
                    triangular_number(n1 + 1) + 1 + offset,
                )
            ),
        )


def get_nth_character(n, seed):
    base_cases = {i + 1: c for i, c in enumerate(seed)}
    seed_length = len(seed)
    return base_cases[get_nth_character_(n, seed_length)]


def get_nth_character_(n, seed_length):
    if n <= seed_length:
        return n

    current, next_chars = in_range(n, seed_length)
    d = dict(zip(next_chars, reversed(range(current, 2 * current))))
    return get_nth_character_(d[n], seed_length)


def day_08_b(seed, start, length):
    return "".join([get_nth_character(s, seed) for s in range(start, start + length)])

assert day_08_b('abcde', 100000000000060, 8 =='edebcaac')