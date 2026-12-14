"""
THE SANDBOX WORLD (first pass, 2026-12-12)

A made board that stands in for the whiteboard under the camera.
The board is the screen. The things on it are the interactables.

This file holds the world only. It does not read the stream and it
does not know the engine. The sensors (sensors.py) transcribe it. The
loop (loop.py) gives the transcription to the engine.

Every rule in this file is Claude's decision. Turtle gave: a screen,
interactables, a white ground, black ink, bright blocks, a small car
as the body, a pointer, and a lens that can be covered.

  [Claude's]  the board is 200 x 200 cells (the grid of the proposal)
  [Claude's]  a thing is a rectangle of cells with one colour
  [Claude's]  kinds: ink (drawn, never moves), block (moves when it is
              pushed), pointer (a block that the hand places), car
              (moves by the motor word)
  [Claude's]  the motor word is one letter: U, D, L, R, or H (hold).
              H is a real word. "No action is also an action."
  [Claude's]  one word moves the car STEP cells
  [Claude's]  the car pushes one block or pointer. It does not push two.
              It does not leave the board. Ink does not stop it.
  [Claude's]  what lies on top: ink, then blocks and pointers in the
              order they were put, then the car
"""

W, H = 200, 200
STEP = 4

COLOURS = {            # colour number -> (name, red, green, blue), for the screen page
    0: ('white', 255, 255, 255),
    1: ('black ink', 20, 20, 20),
    2: ('orange block', 255, 140, 0),
    3: ('blue car', 30, 110, 255),
    4: ('green pointer', 60, 230, 60),
    5: ('pink block', 255, 70, 160),
}
MOVES = {'U': (-STEP, 0), 'D': (STEP, 0), 'L': (0, -STEP), 'R': (0, STEP), 'H': (0, 0)}
SOLID = ('block', 'pointer')


class Thing:
    def __init__(self, name, kind, row, col, h, w, colour):
        self.name, self.kind = name, kind
        self.row, self.col, self.h, self.w = row, col, h, w
        self.colour = colour

    def cells(self, row=None, col=None):
        row = self.row if row is None else row
        col = self.col if col is None else col
        return (row, col, row + self.h, col + self.w)          # top, left, one past bottom, one past right

    def as_dict(self):
        return {'name': self.name, 'kind': self.kind, 'row': self.row, 'col': self.col,
                'h': self.h, 'w': self.w, 'colour': self.colour}


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def on_board(r):
    return r[0] >= 0 and r[1] >= 0 and r[2] <= H and r[3] <= W


class World:
    def __init__(self):
        self.things = {}            # name -> Thing, in the order put
        self.covered = False        # the lens
        self.motor = 'H'            # the word in the motor register in this tick
        self.tick = 0

    # ---- the hand (the teacher's acts) ----
    def put(self, name, kind, row, col, h, w, colour):
        self.things[name] = Thing(name, kind, row, col, h, w, colour)

    def move(self, name, row, col):
        t = self.things[name]
        t.row, t.col = row, col

    def take(self, name):
        del self.things[name]

    def cover(self, on):
        self.covered = bool(on)

    def set_motor(self, word):
        assert word in MOVES, word
        self.motor = word

    def act(self, a):
        """One act of the hand, as a tuple. Returns the act as plain words."""
        what = a[0]
        if what == 'put':
            self.put(*a[1:])
            return 'the hand puts %s (%s) at row %d, column %d' % (a[1], a[2], a[3], a[4])
        if what == 'move':
            self.move(*a[1:])
            return 'the hand moves %s to row %d, column %d' % (a[1], a[2], a[3])
        if what == 'take':
            self.take(a[1])
            return 'the hand takes %s away' % a[1]
        if what == 'cover':
            self.cover(True)
            return 'the hand covers the lens'
        if what == 'uncover':
            self.cover(False)
            return 'the hand uncovers the lens'
        if what == 'motor':
            self.set_motor(a[1])
            return 'the motor word is now %s' % a[1]
        raise ValueError(a)

    # ---- one step of the world: the motor word moves the car ----
    def step(self):
        self.tick += 1
        dr, dc = MOVES[self.motor]
        cars = [t for t in self.things.values() if t.kind == 'car']
        if (dr, dc) == (0, 0) or not cars:
            return
        car = cars[0]
        new = car.cells(car.row + dr, car.col + dc)
        if not on_board(new):
            return
        hit = [t for t in self.things.values() if t.kind in SOLID and overlap(new, t.cells())]
        if len(hit) > 1:
            return
        if hit:
            b = hit[0]
            b_new = b.cells(b.row + dr, b.col + dc)
            if not on_board(b_new):
                return
            if any(o is not b and o.kind in SOLID and overlap(b_new, o.cells()) for o in self.things.values()):
                return
            b.row, b.col = b.row + dr, b.col + dc
        car.row, car.col = car.row + dr, car.col + dc

    # ---- the picture: the colour number of every cell, row by row ----
    def picture(self):
        pic = bytearray(W * H)
        order = [t for t in self.things.values() if t.kind == 'ink'] + \
                [t for t in self.things.values() if t.kind in SOLID] + \
                [t for t in self.things.values() if t.kind == 'car']
        for t in order:
            top, left, bottom, right = t.cells()
            for r in range(max(0, top), min(H, bottom)):
                pic[r * W + max(0, left): r * W + min(W, right)] = bytes([t.colour]) * (min(W, right) - max(0, left))
        return pic

    def snapshot(self):
        return {'things': [t.as_dict() for t in self.things.values()],
                'covered': self.covered, 'motor': self.motor}
