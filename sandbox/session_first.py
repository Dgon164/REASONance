"""
SESSION "first" (2026-12-12)

What the board holds and what the hand does, tick by tick. The hand
is a script in this pass. The motor word also comes from the script,
because the engine has no output yet.

Every choice here is Claude's.

The board at the start
  ink_h    a black line, 1 cell thick, along row 40, columns 20 to 179
  ink_v    a black line, 1 cell thick, down column 100, rows 60 to 139
  block_A  an orange block, 12 x 12 cells, top left at row 98, column 60
  block_B  a pink block, 12 x 12 cells, top left at row 150, column 150
  car      a blue car, 8 x 8 cells, top left at row 100, column 20

The session, 47 ticks
  ticks  0 to  9   nothing moves. The motor word is H (hold).
  ticks 10 to 21   the motor word is R. The car goes right, 4 cells for
                   each word. It meets block_A and pushes it.
  tick  22         the motor word is H again. The hand puts the pointer
                   (green, 6 x 6) at row 170, column 60.
  ticks 22 to 30   nothing moves.
  ticks 31 to 36   the hand covers the lens.
  tick  33         with the lens covered, the hand moves block_B
                   30 columns to the left (to row 150, column 120).
  tick  37         the hand uncovers the lens.
  ticks 37 to 46   nothing moves.
"""

NAME = 'first'
TICKS = 47


def setup(world):
    world.put('ink_h', 'ink', 40, 20, 1, 160, 1)
    world.put('ink_v', 'ink', 60, 100, 80, 1, 1)
    world.put('block_A', 'block', 98, 60, 12, 12, 2)
    world.put('block_B', 'block', 150, 150, 12, 12, 5)
    world.put('car', 'car', 100, 20, 8, 8, 3)


ACTS = {
    10: [('motor', 'R')],
    22: [('motor', 'H'), ('put', 'pointer', 'pointer', 170, 60, 6, 6, 4)],
    31: [('cover',)],
    33: [('move', 'block_B', 150, 120)],
    37: [('uncover',)],
}
