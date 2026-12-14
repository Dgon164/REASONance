"""
SESSION "check" (2026-12-12)

A different, small board. It is used only to see that the code runs
without an error, and to take a time. It is not the record run and it
is not read for results.
"""

NAME = 'check'
TICKS = 9


def setup(world):
    world.put('ink_d', 'ink', 15, 30, 1, 40, 1)
    world.put('block_X', 'block', 120, 90, 7, 9, 2)
    world.put('car', 'car', 121, 70, 5, 5, 3)


ACTS = {
    3: [('motor', 'R')],
    6: [('motor', 'H'), ('cover',)],
    7: [('uncover',), ('move', 'block_X', 30, 150)],
}
