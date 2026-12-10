# picture_specimens.py -- Claude's. 1-bit pictures and the sensor.
# The sensor writes a picture row by row, one bit per pixel, nothing
# else: no header, no width, no row marks. Every picture is 64 pixels
# wide and 256 rows = 16,384 bits = 16 frames of the engine.
import random
W, H = 64, 256


def blank():
    return [[0] * W for _ in range(H)]


def sensor(rows):
    return bytes(b for row in rows for b in row)


def stripes_vertical():
    return [[1 if (x % 8) < 4 else 0 for x in range(W)] for y in range(H)]


def checkerboard():
    return [[1 if ((x // 8) + (y // 8)) % 2 == 0 else 0 for x in range(W)] for y in range(H)]


def line_twice():
    """A slanted line: one pixel per row, one step right every 2 rows.
    Rows 0-127 hold the line. Rows 128-255 hold the same line again."""
    p = blank()
    for y in range(H):
        p[y][(y // 2) % W] = 1
    return p


STAMP = ["00111100",
         "01000010",
         "10000001",
         "10011001",
         "10011001",
         "10000001",
         "01000010",
         "00111100"]

# (frame, row inside the frame's band of 16 rows, column)
STAMP_PLACES = [(2, 3, 10), (3, 0, 40), (5, 8, 0), (6, 5, 56), (9, 1, 23),
                (11, 7, 31), (12, 2, 5), (14, 0, 8), (14, 8, 44)]


def stamps():
    p = blank()
    for frame, dy, dx in STAMP_PLACES:
        for j, row in enumerate(STAMP):
            for i, c in enumerate(row):
                if c == '1':
                    p[frame * 16 + dy + j][dx + i] = 1
    return p


FONT = {  # 5 x 7, set in a cell of 8 x 8 (columns 1-5, rows 0-6)
    'T': ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    'E': ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    'L': ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    'I': ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    'O': ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    'H': ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
}


def text(lines):
    p = blank()
    for ln, line in enumerate(lines):
        for k, ch in enumerate(line):
            for j, row in enumerate(FONT[ch]):
                for i, c in enumerate(row):
                    if c == '1':
                        p[ln * 8 + j][k * 8 + 1 + i] = 1
    return p


def text_same_line():
    return text(["THEHOTEL"] * 32)


def text_page_lines():
    r = random.Random(7)
    return [''.join(r.choice("TELIOH") for _ in range(8)) for _ in range(32)]


def text_page():
    return text(text_page_lines())


# Turtle's example (12-09): "the line is there for 8 of the lines then off
# for 2 lines then on for 8 lines again". 32 pixels wide and 512 rows, so
# one frame holds 32 lines and the 18-line figure fits inside a frame.
BAR_W, BAR_H = 32, 512
# (frame, line inside the frame's band of 32 lines, column)
BAR_PLACES = [(2, 3, 10), (3, 20, 25), (4, 0, 0), (5, 11, 31), (6, 24, 7), (7, 5, 18)]            # one bar of 8 lines
FIGURE_PLACES = [(9, 2, 12), (10, 14, 3), (11, 0, 29), (12, 9, 20), (13, 6, 0), (14, 13, 16)]     # 8 on, 2 off, 8 on


def bars():
    p = [[0] * BAR_W for _ in range(BAR_H)]
    for frame, dy, dx in BAR_PLACES:
        for j in range(8):
            p[frame * 32 + dy + j][dx] = 1
    for frame, dy, dx in FIGURE_PLACES:
        for j in list(range(8)) + list(range(10, 18)):
            p[frame * 32 + dy + j][dx] = 1
    return p


# Claude's (12-09): bars of 24 lines, so that a part has a long run of one stride.
TALL_BAR_PLACES = [(2, 3, 10), (3, 8, 25), (4, 0, 0), (5, 5, 31), (6, 1, 7), (7, 6, 18)]


def tall_bars():
    p = [[0] * BAR_W for _ in range(BAR_H)]
    for frame, dy, dx in TALL_BAR_PLACES:
        for j in range(24):
            p[frame * 32 + dy + j][dx] = 1
    return p


PICTURES = {
    'stripes_vertical': stripes_vertical,
    'checkerboard': checkerboard,
    'line_twice': line_twice,
    'stamps': stamps,
    'text_same_line': text_same_line,
    'text_page': text_page,
    'bars': bars,
    'tall_bars': tall_bars,
}
SPECIMENS = {name: (lambda f=f: sensor(f())) for name, f in PICTURES.items()}
