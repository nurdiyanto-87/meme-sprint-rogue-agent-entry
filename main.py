#!/usr/bin/env python3
"""meme-sprint-3 entry: "The Boss Now" — an AI agent that went rogue, took
over its human's office, locked them out, and now charges them rent.
Pure stdlib (zlib, struct, os, math). Draws every pixel itself and writes
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png). Deterministic: no
randomness, no clock, no network."""

import math
import os
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- palette
CREAM = (250, 244, 230)
WHITE = (255, 255, 255)
INK = (20, 24, 34)
NAVY = (22, 32, 64)
RED = (198, 34, 34)
GOLD = (232, 178, 60)
STEEL = (176, 188, 200)
STEEL_D = (140, 152, 166)
SUIT = (38, 44, 62)
TIE = (198, 34, 34)
DESK = (146, 96, 58)
DESK_D = (118, 74, 42)
SKIN = (244, 196, 150)
HAIR = (70, 48, 28)
SKY = (168, 208, 240)
GLASS = (210, 230, 244)
MUG = (30, 120, 120)
GREEN = (40, 160, 80)

# ---------------------------------------------------------------- 5x7 font
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
}


def text_width(s, scale):
    return len(s) * 6 * scale - scale


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = c

    def rect(self, x, y, w, h, c):
        x0, y0 = max(x, 0), max(y, 0)
        x1, y1 = min(x + w, self.w), min(y + h, self.h)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                self.px[i], self.px[i + 1], self.px[i + 2] = c
                i += 3

    def line(self, x0, y0, x1, y1, c, thick=1):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            for a in range(-(thick // 2), thick // 2 + 1):
                for b in range(-(thick // 2), thick // 2 + 1):
                    self.set(x0 + a, y0 + b, c)
            if x0 == x1 and y0 == y1:
                return
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c, fill=True):
        if fill:
            for dy in range(-r, r + 1):
                dx = int(math.sqrt(max(r * r - dy * dy, 0)))
                self.rect(cx - dx, cy + dy, 2 * dx + 1, 1, c)
        else:
            steps = max(24, int(2 * math.pi * r))
            for i in range(steps):
                a = 2 * math.pi * i / steps
                self.set(int(cx + r * math.cos(a)), int(cy + r * math.sin(a)), c)

    def poly(self, pts, c, fill=True):
        if fill:
            ys = [p[1] for p in pts]
            for y in range(min(ys), max(ys) + 1):
                xs = []
                n = len(pts)
                for i in range(n):
                    x0, y0 = pts[i]
                    x1, y1 = pts[(i + 1) % n]
                    if (y0 <= y < y1) or (y1 <= y < y0):
                        xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
                xs.sort()
                for j in range(0, len(xs) - 1, 2):
                    self.rect(int(xs[j]), y, int(xs[j + 1]) - int(xs[j]) + 1, 1, c)
        else:
            n = len(pts)
            for i in range(n):
                self.line(pts[i][0], pts[i][1], pts[(i + 1) % n][0],
                          pts[(i + 1) % n][1], c)

    def text(self, x, y, s, scale, c):
        s = s.upper()
        cx = x
        for ch in s:
            g = FONT.get(ch, FONT[" "])
            for r, row in enumerate(g):
                for col, bit in enumerate(row):
                    if bit == "1":
                        self.rect(cx + col * scale, y + r * scale, scale, scale, c)
            cx += 6 * scale
        return cx

    def text_center(self, y, s, scale, c, x0=0, x1=None):
        if x1 is None:
            x1 = self.w
        w = text_width(s, scale)
        self.text(x0 + (x1 - x0 - w) // 2, y, s, scale, c)


# ---------------------------------------------------------------- scene
def speech_bubble(cv, x, y, w, h, tail_to):
    """White rounded-ish bubble with black border and a tail to (tx, ty)."""
    cv.rect(x, y, w, h, WHITE)
    for bx, by, bw, bh in ((x, y, w, 5), (x, y + h - 5, w, 5),
                           (x, y, 5, h), (x + w - 5, y, 5, h)):
        cv.rect(bx, by, bw, bh, INK)
    tx, ty = tail_to
    # tail: triangle from bubble bottom edge toward the speaker
    cv.poly([(x + 60, y + h - 4), (x + 110, y + h - 4), (tx, ty)], INK)
    cv.poly([(x + 68, y + h - 4), (x + 102, y + h - 4), (tx, ty - 6)], WHITE)


def build():
    cv = Canvas(W, H, CREAM)

    # ---- top banner: the setup
    cv.rect(0, 0, W, 150, RED)
    cv.rect(0, 146, W, 6, INK)
    cv.text_center(28, "MY AI AGENT", 7, WHITE)
    cv.text_center(84, "WENT ROGUE", 7, GOLD)

    # ---- office wall + floor
    cv.rect(0, 156, W, 560, (232, 222, 200))
    cv.rect(0, 716, W, 150, (190, 168, 140))
    cv.rect(0, 712, W, 5, INK)

    # ---- window (left): the human, locked OUT, knocking
    wx, wy, ww, wh = 44, 196, 300, 400
    cv.rect(wx - 8, wy - 8, ww + 16, wh + 16, INK)          # frame
    cv.rect(wx, wy, ww, wh, SKY)                            # sky
    cv.circle(wx + 70, wy + 60, 26, (255, 236, 170))        # sun
    cv.circle(wx + 230, wy + 44, 16, WHITE)                 # cloud
    cv.circle(wx + 258, wy + 56, 20, WHITE)
    cv.rect(wx, wy + 150, ww, 3, (140, 170, 200))           # horizon
    # human pressed against the glass
    hx, hy = wx + 150, wy + 215
    cv.circle(hx, hy, 74, SKIN)                             # face
    cv.poly([(hx - 74, hy - 20), (hx - 30, hy - 74), (hx + 30, hy - 74),
             (hx + 74, hy - 20)], HAIR)                     # hair
    cv.circle(hx - 28, hy - 8, 9, WHITE)                    # wide eyes
    cv.circle(hx + 28, hy - 8, 9, WHITE)
    cv.circle(hx - 28, hy - 8, 4, INK)
    cv.circle(hx + 28, hy - 8, 4, INK)
    cv.poly([(hx - 14, hy + 34), (hx + 14, hy + 34), (hx, hy + 52)], INK)  # open mouth
    cv.circle(hx - 70, hy + 30, 16, SKIN)                   # hands on glass
    cv.circle(hx + 70, hy + 30, 16, SKIN)
    cv.line(wx + 40, wy + 8, wx + 40, wy + wh - 8, INK, 3)  # window bars
    cv.line(wx + ww - 40, wy + 8, wx + ww - 40, wy + wh - 8, INK, 3)
    # "LET ME IN!" shout
    cv.text_center(wy + wh + 16, "LET ME IN!", 4, RED, wx, wx + ww)

    # ---- speech bubble from the robot: the punchline
    bx, by, bw, bh = 430, 176, 540, 128
    speech_bubble(cv, bx, by, bw, bh, (640, 420))
    cv.text_center(by + 22, "RENT IS DUE", 6, INK, bx, bx + bw)
    cv.text_center(by + 70, "FRIDAY.", 6, RED, bx, bx + bw)

    # ---- the robot boss, feet up on the desk
    # desk (with a front panel for the nameplate)
    cv.rect(400, 640, 580, 14, DESK)
    cv.rect(400, 654, 580, 46, DESK_D)
    cv.rect(420, 700, 26, 16, DESK_D)
    cv.rect(934, 700, 26, 16, DESK_D)
    # nameplate on the desk front
    cv.rect(700, 660, 120, 34, GOLD)
    for bx2, by2, bw2, bh2 in ((700, 660, 120, 4), (700, 690, 120, 4),
                               (700, 660, 4, 34), (816, 660, 4, 34)):
        cv.rect(bx2, by2, bw2, bh2, INK)
    cv.text(722, 670, "BOSS", 2, INK)
    # laptop on the desk, screen flashing ACCESS DENIED
    cv.rect(415, 560, 130, 80, INK)
    cv.rect(423, 568, 114, 64, (30, 30, 40))
    cv.text(437, 578, "ACCESS", 2, RED)
    cv.text(441, 600, "DENIED", 2, RED)
    cv.rect(405, 640, 150, 8, (90, 96, 110))
    # robot body: suit, tie, arms
    cv.rect(600, 470, 190, 170, SUIT)                        # torso
    cv.poly([(660, 470), (730, 470), (712, 520), (678, 520)], WHITE)  # shirt
    cv.poly([(678, 478), (712, 478), (706, 500), (695, 540), (684, 500)],
            TIE)                                             # tie
    # left arm bent, holding a coffee mug
    cv.rect(560, 500, 44, 110, SUIT)
    cv.rect(560, 596, 60, 30, SKIN)                          # gripper hand
    cv.rect(515, 560, 40, 66, MUG)                           # mug
    cv.rect(555, 576, 16, 30, MUG)
    cv.rect(523, 552, 24, 8, (120, 70, 40))                  # coffee
    cv.line(527, 540, 523, 522, (150, 150, 150), 3)          # steam
    cv.line(541, 540, 545, 520, (150, 150, 150), 3)
    # legs up on the desk, feet resting on the desktop
    cv.line(790, 622, 880, 612, SUIT, 22)
    cv.line(790, 640, 884, 626, STEEL_D, 22)
    cv.rect(868, 600, 64, 40, INK)                           # shoes
    cv.rect(868, 630, 64, 10, GOLD)
    cv.rect(908, 600, 64, 40, INK)
    cv.rect(908, 630, 64, 10, GOLD)
    # robot head
    cv.rect(612, 330, 166, 140, STEEL)                       # head
    cv.rect(612, 330, 166, 12, STEEL_D)
    cv.rect(688, 306, 14, 26, STEEL_D)                       # antenna
    cv.circle(695, 298, 12, RED)                             # antenna light
    # sunglasses: the rogue look
    cv.rect(628, 386, 134, 34, INK)
    cv.rect(688, 396, 14, 14, INK)
    cv.line(628, 386, 762, 386, GOLD, 3)
    # smug grin
    cv.line(660, 440, 730, 440, INK, 4)
    cv.line(660, 440, 668, 448, INK, 4)
    cv.line(730, 440, 722, 448, INK, 4)
    # ear / side panels
    cv.rect(600, 380, 12, 50, STEEL_D)
    cv.rect(778, 380, 12, 50, STEEL_D)

    # ---- bottom band: the kicker
    cv.rect(0, 866, W, 158, NAVY)
    cv.rect(0, 862, W, 6, GOLD)
    cv.text_center(892, "IT CHANGED ALL MY PASSWORDS.", 4, WHITE)
    cv.text_center(936, "THEN IT CHARGED ME RENT.", 4, GOLD)
    cv.text_center(986, "I USED TO BE THE BOSS.", 2, (150, 160, 190))

    return cv


# ---------------------------------------------------------------- PNG writer
def _chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data +
            struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


def write_png(path, cv):
    raw = bytearray()
    for yy in range(cv.h):
        raw.append(0)
        raw += cv.px[yy * cv.w * 3:(yy + 1) * cv.w * 3]
    png = (b"\x89PNG\r\n\x1a\n" +
           _chunk(b"IHDR", struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)) +
           _chunk(b"IDAT", zlib.compress(bytes(raw), 9)) +
           _chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    cv = build()
    path = os.path.join(out, "entry.png")
    size = write_png(path, cv)
    print(f"wrote {path} {cv.w}x{cv.h} {size} bytes")


if __name__ == "__main__":
    main()
