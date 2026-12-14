"""
THE SANDBOX SENSORS (first pass, 2026-12-12)

A sensor transcribes the world into bits. It is fixed. It does not
look for anything and it does not leave anything out. The engine file
is the only code that works on these bits.

Turtle's tick rule (11-26): a tick is a span of time, and each channel
fills its slot for that span.

  [Claude's]  one tick = the camera slot, then the motor slot
  [Claude's]  camera: one bit for each cell, row by row. The bit is 1
              when the cell is not white. A covered lens gives 1 for
              every cell (a dark picture).
              (Colour does not reach the engine in this first pass.)
  [Claude's]  motor: the motor word as the 8-bit code of its letter
              (H = 01001000, U = 01010101, D = 01000100, L = 01001100,
              R = 01010010), at the start of the slot
  [Claude's]  each slot is a whole number of frames. 200 x 200 cells
              are 40,000 bits. That is 39 frames and 64 bits. The
              camera slot is 40 frames, and the last 960 bits are 0.
              The motor slot is 1 frame.
              So one tick is 41 frames, and a tick starts at a frame
              start.
  [Claude's]  a session can ask for a longer camera slot
              (CAMERA_SLOT_FRAMES). The added frames are 0. With 49,
              one tick is 50 frames = 51,200 bits = 256 rows of 200,
              so a tick is also a whole number of rows.
"""

from world import W, H

CAMERA_FRAMES = 40
MOTOR_FRAMES = 1
TICK_FRAMES = CAMERA_FRAMES + MOTOR_FRAMES
CELLS = W * H


def set_camera_slot(frames):
    global CAMERA_FRAMES, TICK_FRAMES
    CAMERA_FRAMES = frames
    TICK_FRAMES = CAMERA_FRAMES + MOTOR_FRAMES


def camera(world, frame):
    bits = bytearray(CAMERA_FRAMES * frame)
    if world.covered:
        bits[:CELLS] = b'\x01' * CELLS
    else:
        pic = world.picture()
        bits[:CELLS] = bytes(1 if c else 0 for c in pic)
    return bits


def motor(world, frame):
    bits = bytearray(MOTOR_FRAMES * frame)
    code = ord(world.motor)
    for k in range(8):
        bits[k] = (code >> (7 - k)) & 1
    return bits


def tick_bits(world, frame):
    return bytes(camera(world, frame) + motor(world, frame))
