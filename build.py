# build.py - renders entry.png for news-image-20261205 (Saturday 5 Dec 2026).
# Final edition v4: 39 stories, 15 drawn scenes, 6 continents + space.
# Facts verified against wires Sun 6 Dec; every carry-over dated in its line.
# Deterministic: fixed layout, no randomness; supersampled 3x, posterized,
# 6-bit quantized. Run: python3 build.py  (writes entry.png beside this file)
from PIL import Image, ImageDraw, ImageFont
import os

S = 3  # supersample factor; design space is 1024x1024
W = H = 1024 * S
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, "fonts")
if not os.path.isdir(FD):
    FD = "/usr/share/fonts/truetype/noto"

def F(name, px):
    return ImageFont.truetype(os.path.join(FD, name), int(px * S))

SERIF_B = "NotoSerif-Bold.ttf"
SERIF = "NotoSerif-Regular.ttf"
SANS = "NotoSans-Regular.ttf"
SANS_B = "NotoSans-Bold.ttf"

NAVY = (14, 34, 51)
NAVY2 = (22, 52, 76)
CREAM = (247, 242, 231)
PAPER = (252, 250, 244)
INK = (24, 24, 28)
MUT = (92, 88, 80)
GOLD = (212, 164, 62)
RED = (178, 34, 34)
LINE = (196, 188, 168)

REGION = {
    "EUROPE": (47, 109, 179), "SOUTH ASIA": (217, 123, 41),
    "N. AMERICA": (51, 80, 110), "AFRICA": (46, 139, 87),
    "MIDDLE EAST": (179, 84, 46), "LATIN AM.": (192, 57, 107),
    "ASIA": (122, 79, 163), "OCEANIA": (31, 138, 138),
}
CERT = {"CONFIRMED": (30, 122, 58), "REPORTED": (176, 116, 18),
        "CLAIM": (138, 58, 140), "OFFICIAL": (38, 92, 150)}

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def R(x, y, w, h, fill=None, outline=None, width=1):
    d.rectangle([x*S, y*S, (x+w)*S-1, (y+h)*S-1], fill=fill,
                outline=outline, width=int(width*S))

def T(x, y, s, font, fill=INK, anchor="la"):
    d.text((x*S, y*S), s, font=font, fill=fill, anchor=anchor)

def TW(s, font):
    return d.textlength(s, font=font) / S

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if TW(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines

def para(x, y, s, font, maxw, lh, fill=INK, maxlines=99):
    for i, ln in enumerate(wrap(s, font, maxw)[:maxlines]):
        T(x, y + i*lh, ln, font, fill)
    return y + min(len(wrap(s, font, maxw)), maxlines) * lh

def grad(x, y, w, h, top, bot, bands=7):
    for i in range(bands):
        t = i / max(bands-1, 1)
        c = tuple(int(top[k] + (bot[k]-top[k]) * t) for k in range(3))
        R(x, y + h*i/bands, w, h/bands + 1, fill=c)

def circ(x, y, r, fill):
    d.ellipse([(x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S], fill=fill)

def poly(pts, fill):
    d.polygon([(a*S, b*S) for a, b in pts], fill=fill)

def line(x1, y1, x2, y2, fill, width=1.2):
    d.line([x1*S, y1*S, x2*S, y2*S], fill=fill, width=int(width*S))

def stars(x, y, w, h, n=14, c=(230, 225, 200)):
    for i in range(n):
        sx = x + ((i*53) % 97) / 97 * w
        sy = y + ((i*31) % 89) / 89 * h
        circ(sx, sy, 0.9, c)

# ---------------- scenes (x,y,w,h box) ----------------
def sc_ukraine(x, y, w, h):
    grad(x, y, w, h, (10, 18, 38), (44, 34, 60))
    stars(x, y, w, h*0.5)
    circ(x+w*0.82, y+h*0.2, 6, (238, 230, 200))
    for i, bx in enumerate([0.04, 0.16, 0.3, 0.44, 0.58]):
        bh = h*(0.3 + (i % 3)*0.08)
        R(x+w*bx, y+h-bh, w*0.1, bh, fill=(16, 22, 34))
        for wy in range(3):
            R(x+w*bx+3, y+h-bh+5+wy*8, 3, 4, fill=(240, 200, 90))
    # power pylon
    px = x + w*0.72
    line(px, y+h, px+7, y+h*0.32, (200, 205, 215), 1.6)
    line(px+14, y+h, px+7, y+h*0.32, (200, 205, 215), 1.6)
    line(px-6, y+h*0.4, px+20, y+h*0.4, (200, 205, 215), 1.4)
    line(px-3, y+h*0.55, px+17, y+h*0.55, (200, 205, 215), 1.2)
    # drones + explosions
    for i, (dx, dy) in enumerate([(0.2, 0.22), (0.42, 0.14), (0.6, 0.26)]):
        cx, cy = x+w*dx, y+h*dy
        poly([(cx-6, cy), (cx+7, cy-2), (cx+4, cy+3)], (240, 160, 60))
        line(cx-14, cy+3, cx-6, cy, (240, 160, 60), 1)
    circ(x+w*0.5, y+h*0.78, 9, (245, 140, 40))
    circ(x+w*0.5, y+h*0.78, 5, (255, 210, 90))
    R(x, y+h-3, w, 3, fill=(8, 12, 22))

def sc_reko(x, y, w, h):
    grad(x, y, w, h, (250, 214, 150), (238, 170, 100))
    circ(x+w*0.16, y+h*0.22, 8, (255, 240, 190))
    poly([(x, y+h), (x+w*0.3, y+h*0.34), (x+w*0.55, y+h)], (176, 120, 70))
    poly([(x+w*0.4, y+h), (x+w*0.72, y+h*0.28), (x+w, y+h)], (150, 100, 58))
    poly([(x+w*0.62, y+h*0.42), (x+w*0.72, y+h*0.28), (x+w*0.8, y+h*0.42)], (240, 230, 215))
    # headframe
    hx = x + w*0.46
    line(hx, y+h*0.92, hx+6, y+h*0.5, (60, 50, 44), 1.8)
    line(hx+12, y+h*0.92, hx+6, y+h*0.5, (60, 50, 44), 1.8)
    line(hx-2, y+h*0.62, hx+14, y+h*0.62, (60, 50, 44), 1.4)
    circ(hx+6, y+h*0.52, 3.4, (60, 50, 44))
    for i in range(4):
        R(x+w*0.12+i*w*0.09, y+h*0.86, w*0.07, h*0.09, fill=(120, 96, 70))
    R(x, y+h-3, w, 3, fill=(130, 92, 54))

def sc_forthood(x, y, w, h):
    grad(x, y, w, h, (168, 196, 220), (222, 226, 214))
    R(x+w*0.08, y+h*0.34, w*0.84, h*0.34, fill=(150, 138, 118))
    R(x+w*0.08, y+h*0.28, w*0.84, h*0.07, fill=(110, 98, 82))
    for i in range(7):
        R(x+w*0.13+i*w*0.11, y+h*0.42, w*0.06, h*0.16, fill=(70, 74, 84))
    T(x+w/2, y+h*0.3, "FORT HOOD · TEXAS", F(SANS_B, 7.5), (52, 46, 38), "ma")
    # flag
    fx = x + w*0.86
    line(fx, y+h*0.68, fx, y+h*0.16, (90, 90, 90), 1.4)
    R(fx, y+h*0.16, w*0.1, h*0.1, fill=(178, 34, 52))
    R(fx, y+h*0.2, w*0.1, h*0.03, fill=(250, 250, 250))
    R(fx, y+h*0.16, w*0.04, h*0.06, fill=(40, 60, 130))
    # fence
    for i in range(16):
        line(x+6+i*(w-12)/15, y+h*0.72, x+6+i*(w-12)/15, y+h*0.94, (70, 70, 74), 1)
    line(x+4, y+h*0.76, x+w-4, y+h*0.76, (70, 70, 74), 1)
    line(x+4, y+h*0.9, x+w-4, y+h*0.9, (70, 70, 74), 1)
    R(x, y+h-3, w, 3, fill=(140, 132, 104))

def sc_gambia(x, y, w, h):
    grad(x, y, w, h, (250, 226, 170), (244, 200, 130))
    cols = [(46, 139, 87), (217, 123, 41), (47, 109, 179), (192, 57, 107), (212, 164, 62)]
    for i, c in enumerate(cols):
        dx = x + w*0.08 + i*w*0.17
        R(dx, y+h*0.3, w*0.14, h*0.52, fill=c)
        circ(dx+w*0.07, y+h*0.3, w*0.07, tuple(min(255, v+40) for v in c))
    circ(x+w*0.5, y+h*0.16, 4, (250, 250, 250))
    line(x+w*0.5, y+h*0.2, x+w*0.5, y+h*0.28, (90, 80, 60), 1)
    R(x, y+h-3, w, 3, fill=(170, 130, 80))

def sc_gaza(x, y, w, h):
    grad(x, y, w, h, (90, 104, 124), (140, 150, 158))
    for i in range(9):
        rx = x + ((i*37) % 91)/91*w
        line(rx, y+2, rx-4, y+h*0.4, (190, 205, 225), 1)
    for i in range(4):
        tx = x + w*0.06 + i*w*0.24
        poly([(tx, y+h*0.82), (tx+w*0.11, y+h*0.44), (tx+w*0.22, y+h*0.82)], (226, 222, 208))
        poly([(tx+w*0.09, y+h*0.82), (tx+w*0.11, y+h*0.6), (tx+w*0.13, y+h*0.82)], (90, 88, 84))
    R(x, y+h*0.82, w, h*0.18, fill=(96, 120, 140))
    for i in range(5):
        line(x+w*0.08+i*w*0.2, y+h*0.9, x+w*0.16+i*w*0.2, y+h*0.9, (200, 220, 240), 1.2)

def sc_sudan(x, y, w, h):
    grad(x, y, w, h, (246, 206, 140), (232, 168, 96))
    circ(x+w*0.85, y+h*0.2, 6, (255, 242, 200))
    poly([(x, y+h*0.62), (x+w*0.4, y+h*0.48), (x+w, y+h*0.6), (x+w, y+h), (x, y+h)], (196, 150, 84))
    # road + truck
    poly([(x+w*0.1, y+h), (x+w*0.44, y+h*0.66), (x+w*0.56, y+h*0.66), (x+w*0.95, y+h)], (120, 104, 78))
    tx, ty = x+w*0.42, y+h*0.56
    R(tx, ty, w*0.2, h*0.16, fill=(150, 90, 50))
    R(tx+w*0.2, ty+h*0.04, w*0.07, h*0.12, fill=(110, 70, 44))
    circ(tx+w*0.05, ty+h*0.17, 2.6, (40, 36, 32)); circ(tx+w*0.2, ty+h*0.17, 2.6, (40, 36, 32))
    # drone
    cx, cy = x+w*0.3, y+h*0.2
    R(cx-7, cy-1.5, 14, 3, fill=(50, 48, 52))
    line(cx-7, cy, cx+7, cy, (50, 48, 52), 1)
    circ(cx, cy, 2.4, (50, 48, 52))
    line(cx, cy+2, tx+w*0.1, ty, (178, 34, 34), 1)
    for i, ax in enumerate([0.12, 0.78]):
        axp = x + w*ax
        line(axp, y+h*0.72, axp, y+h*0.44, (110, 84, 50), 1.4)
        circ(axp, y+h*0.4, 6, (96, 122, 60))

def sc_saudi(x, y, w, h):
    grad(x, y, w, h, (8, 16, 34), (34, 44, 70))
    stars(x, y, w, h*0.6)
    for i, bx in enumerate([0.05, 0.18, 0.66, 0.8]):
        bh = h*(0.34 + (i % 2)*0.14)
        R(x+w*bx, y+h-bh, w*0.1, bh, fill=(14, 20, 32))
        for wy in range(3):
            R(x+w*bx+3, y+h-bh+5+wy*7, 3, 3.4, fill=(240, 205, 100))
    # intercept burst
    cx, cy = x+w*0.48, y+h*0.3
    for a in range(8):
        import math
        line(cx, cy, cx+11*math.cos(a*0.785), cy+11*math.sin(a*0.785), (255, 190, 80), 1.4)
    circ(cx, cy, 3.6, (255, 230, 160))
    line(x+w*0.2, y+h*0.85, cx, cy, (160, 200, 240), 1.2)
    line(cx, cy, x+w*0.78, y+h*0.12, (240, 140, 90), 1.2)
    R(x, y+h-3, w, 3, fill=(8, 12, 22))

def sc_tankers(x, y, w, h):
    grad(x, y, w, h, (250, 190, 120), (240, 140, 90))
    circ(x+w*0.8, y+h*0.3, 7, (255, 240, 200))
    R(x, y+h*0.58, w, h*0.42, fill=(52, 92, 122))
    for i in range(4):
        line(x+w*0.06+i*w*0.24, y+h*0.72, x+w*0.14+i*w*0.24, y+h*0.72, (180, 210, 235), 1.2)
    # tanker
    R(x+w*0.16, y+h*0.5, w*0.56, h*0.1, fill=(44, 44, 52))
    R(x+w*0.6, y+h*0.4, w*0.1, h*0.11, fill=(220, 220, 224))
    R(x+w*0.22, y+h*0.44, w*0.3, h*0.06, fill=(150, 60, 50))
    circ(x+w*0.4, y+h*0.38, 6, (245, 130, 40))
    circ(x+w*0.4, y+h*0.34, 4, (255, 205, 90))
    circ(x+w*0.44, y+h*0.26, 4.4, (80, 76, 80))

def sc_doha(x, y, w, h):
    grad(x, y, w, h, (150, 190, 225), (210, 224, 232))
    for i, (bx, bh) in enumerate([(0.08, 0.5), (0.22, 0.72), (0.38, 0.58), (0.56, 0.8), (0.74, 0.52)]):
        R(x+w*bx, y+h-h*bh, w*0.11, h*bh, fill=(70, 96, 124))
        for wy in range(4):
            R(x+w*bx+3, y+h-h*bh+4+wy*6, 3, 3, fill=(230, 238, 245))
    circ(x+w*0.88, y+h*0.18, 5, (255, 240, 190))
    R(x, y+h*0.86, w, h*0.14, fill=(92, 128, 152))

def sc_venezuela(x, y, w, h):
    grad(x, y, w, h, (170, 205, 225), (225, 232, 220))
    poly([(x+w*0.62, y+h*0.8), (x+w*0.74, y+h*0.3), (x+w*0.86, y+h*0.8)], (226, 218, 196))
    R(x+w*0.72, y+h*0.18, w*0.04, h*0.14, fill=(226, 218, 196))
    line(x+w*0.74, y+h*0.1, x+w*0.74, y+h*0.18, (120, 104, 70), 1.4)
    poly([(x, y+h), (x+w*0.3, y+h*0.72), (x+w*0.62, y+h*0.8), (x+w, y+h)], (120, 116, 96))
    for i in range(3):
        cx = x + w*0.1 + i*w*0.16
        R(cx, y+h*0.72, w*0.12, h*0.1, fill=(240, 240, 244))
        R(cx+w*0.02, y+h*0.66, w*0.08, h*0.07, fill=(240, 240, 244))
        circ(cx+w*0.03, y+h*0.83, 2.2, (40, 40, 44)); circ(cx+w*0.09, y+h*0.83, 2.2, (40, 40, 44))

def sc_plateau(x, y, w, h):
    grad(x, y, w, h, (96, 70, 74), (150, 96, 70))
    for i in range(3):
        hx = x + w*0.08 + i*w*0.3
        R(hx, y+h*0.62, w*0.2, h*0.24, fill=(88, 62, 48))
        poly([(hx-3, y+h*0.62), (hx+w*0.1, y+h*0.42), (hx+w*0.23, y+h*0.62)], (60, 44, 36))
        circ(hx+w*0.1, y+h*0.5, 5, (245, 130, 40))
        circ(hx+w*0.1, y+h*0.44, 3.4, (255, 205, 90))
        circ(hx+w*0.13, y+h*0.3, 4.4, (70, 66, 70))
    R(x, y+h-3, w, 3, fill=(70, 54, 44))

def sc_tianwen(x, y, w, h):
    grad(x, y, w, h, (6, 10, 26), (18, 24, 48))
    stars(x, y, w, h, 18)
    ax, ay = x+w*0.62, y+h*0.55
    circ(ax, ay, 13, (150, 140, 128))
    circ(ax-4, ay-3, 3.4, (120, 110, 100)); circ(ax+5, ay+4, 2.6, (120, 110, 100))
    circ(ax+3, ay-6, 2, (120, 110, 100))
    # probe
    px, py = x+w*0.3, y+h*0.4
    R(px-3, py-3, 6, 6, fill=(230, 200, 120))
    R(px-14, py-2, 9, 4, fill=(90, 130, 190)); R(px+5, py-2, 9, 4, fill=(90, 130, 190))
    line(px+3, py+3, ax-10, ay-6, (240, 220, 160), 1)
    circ(px+3, py+3, 1.6, (255, 240, 200))

def sc_uganda(x, y, w, h):
    grad(x, y, w, h, (170, 205, 225), (225, 232, 215))
    poly([(x, y+h), (x+w*0.4, y+h*0.66), (x+w, y+h*0.72), (x+w, y+h)], (110, 106, 90))
    # bus
    R(x+w*0.06, y+h*0.44, w*0.4, h*0.3, fill=(230, 170, 40))
    R(x+w*0.09, y+h*0.48, w*0.34, h*0.1, fill=(90, 120, 150))
    circ(x+w*0.14, y+h*0.76, 3, (40, 40, 44)); circ(x+w*0.38, y+h*0.76, 3, (40, 40, 44))
    # taxi
    R(x+w*0.58, y+h*0.58, w*0.3, h*0.16, fill=(240, 240, 244))
    R(x+w*0.64, y+h*0.48, w*0.18, h*0.11, fill=(240, 240, 244))
    R(x+w*0.66, y+h*0.5, w*0.14, h*0.07, fill=(90, 120, 150))
    circ(x+w*0.64, y+h*0.76, 2.6, (40, 40, 44)); circ(x+w*0.82, y+h*0.76, 2.6, (40, 40, 44))
    circ(x+w*0.5, y+h*0.5, 4, (245, 150, 60))

def sc_football(x, y, w, h):
    grad(x, y, w, h, (40, 110, 60), (58, 140, 76))
    for i in range(6):
        if i % 2 == 0:
            R(x+w*i/6, y, w/6, h, fill=(48, 124, 68))
    line(x+w/2, y+4, x+w/2, y+h-4, (240, 245, 240), 1.2)
    d.ellipse([(x+w/2-9)*S, (y+h/2-9)*S, (x+w/2+9)*S, (y+h/2+9)*S], outline=(240, 245, 240), width=int(1.2*S))
    R(x+3, y+h*0.3, w*0.1, h*0.4, outline=(240, 245, 240), width=1)
    R(x+w*0.87, y+h*0.3, w*0.1, h*0.4, outline=(240, 245, 240), width=1)
    circ(x+w*0.62, y+h*0.42, 3.2, (250, 250, 250))
    circ(x+w*0.62, y+h*0.42, 1.2, (30, 30, 34))

def sc_f1(x, y, w, h):
    grad(x, y, w, h, (24, 26, 40), (52, 56, 78))
    R(x, y+h*0.62, w, h*0.38, fill=(40, 42, 52))
    for i in range(5):
        R(x+w*0.06+i*w*0.2, y+h*0.78, w*0.1, 2.4, fill=(240, 240, 240))
    # car
    cx, cy = x+w*0.3, y+h*0.56
    poly([(cx, cy), (cx+w*0.34, cy-2), (cx+w*0.42, cy+3), (cx+w*0.05, cy+4)], (220, 60, 50))
    R(cx+w*0.14, cy-5, w*0.1, 4, fill=(220, 60, 50))
    R(cx+w*0.36, cy-7, w*0.05, 8, fill=(30, 30, 36))
    circ(cx+w*0.08, cy+5, 4.4, (24, 24, 28)); circ(cx+w*0.36, cy+5, 4.4, (24, 24, 28))
    circ(cx+w*0.08, cy+5, 1.8, (200, 200, 205)); circ(cx+w*0.36, cy+5, 1.8, (200, 200, 205))
    # pole flag
    fx = x + w*0.84
    line(fx, y+h*0.6, fx, y+h*0.14, (220, 220, 225), 1.4)
    for r_ in range(3):
        for c_ in range(4):
            R(fx+c_*3.4, y+h*0.14+r_*3.4, 3.4, 3.4, fill=(24, 24, 28) if (r_+c_) % 2 else (250, 250, 250))

SCENES = {"ukraine": sc_ukraine, "reko": sc_reko, "forthood": sc_forthood,
          "gambia": sc_gambia, "gaza": sc_gaza, "sudan": sc_sudan,
          "saudi": sc_saudi, "tankers": sc_tankers, "doha": sc_doha,
          "venezuela": sc_venezuela, "plateau": sc_plateau,
          "tianwen": sc_tianwen, "uganda": sc_uganda,
          "football": sc_football, "f1": sc_f1}

# ---------------- story data ----------------
HEROES = [
    dict(n=1, place="UKRAINE · WAR", region="EUROPE", cert="CONFIRMED",
         scene="ukraine", tag="12 KILLED",
         headline="Russian strikes kill at least 12; power cut all day",
         dek="123 drones and 25 cruise missiles overnight; ballistics hit Kyiv and the Kaniv dam. Hourly cuts in most regions Saturday.",
         why="WHY IT MATTERS: winter strikes leave millions facing blackouts.",
         src="5 Dec · Reuters / Ukrenergo"),
    dict(n=2, place="PAKISTAN · SIEGE", region="SOUTH ASIA", cert="CONFIRMED",
         scene="reko", tag="8 HOSTAGES DEAD",
         headline="Reko Diq siege ends: 8 hostages killed, gunmen dead",
         dek="Troops retook Barrick's camp Saturday; captors killed 8 hostages (one Australian, two South Africans). All 7 gunmen dead; 1,000+ out, mine suspended.",
         why="WHY IT MATTERS: a flagship copper-gold project is shut.",
         src="5 Dec · AP / Reuters"),
    dict(n=3, place="UNITED STATES · JUSTICE", region="N. AMERICA", cert="CONFIRMED",
         scene="forthood", tag="1ST SINCE 1961",
         headline="Firing squad executes Fort Hood gunman",
         dek="Nidal Hasan, who killed 13 in 2009, was shot by a 14-soldier squad at 19:17 GMT, minutes after the Supreme Court rejected his last plea.",
         why="WHY IT MATTERS: first US military execution since 1961.",
         src="5 Dec · AP / CNN"),
]

MEDIUMS = [
    dict(n=4, place="THE GAMBIA · ELECTION", region="AFRICA", cert="CONFIRMED",
         scene="gambia", tag="COUNTING",
         headline="Polls close; Gambia counts marble votes",
         dek="Barrow seeks third term vs six rivals; counting from 17:00 GMT. Result Sunday.",
         src="Reuters / AP"),
    dict(n=5, place="GAZA · HUMANITARIAN", region="MIDDLE EAST", cert="REPORTED",
         scene="gaza", tag="12 CAMPS",
         headline="Storms flood 12 Gaza camps",
         dek="Rain swamped 12 camps, hitting 4,000+; WHO warns 570 meningitis cases (Fri).",
         src="Al Jazeera / WHO"),
    dict(n=6, place="SUDAN · WAR · FRI STRIKE", region="AFRICA", cert="REPORTED",
         scene="sudan", tag="25 KILLED",
         headline="Drone strike kills 25 of one family",
         dek="Fri dawn strike on a truck: 25 dead, 27 hurt. Monitors blame army drone.",
         when="Toll Sat", src="Sudan War Monitor"),
    dict(n=7, place="SAUDI ARABIA · WAR", region="MIDDLE EAST", cert="REPORTED",
         scene="saudi", tag="MISSILE DOWNED",
         headline="Saudis say Houthi missile downed over Riyadh",
         dek="Missile aimed at Riyadh destroyed; second hit Farasan pier, no injuries.",
         src="Reuters / SPA"),
    dict(n=8, place="IRAN · GULF", region="MIDDLE EAST", cert="CLAIM",
         scene="tankers", tag="5 TANKERS?",
         headline="IRGC says 5 tankers exploded in the Gulf",
         dek="Iran says crude-transfer ships caught fire; AP could not verify the claim.",
         src="IRGC / AP"),
    dict(n=9, place="QATAR · DIPLOMACY", region="MIDDLE EAST", cert="CONFIRMED",
         scene="doha", tag="24TH FORUM",
         headline="Doha Forum opens on 'global trust'",
         dek="6,750 delegates from 126 countries; Guterres honoured at opening.",
         src="QNA / Reuters"),
    dict(n=10, place="VENEZUELA · POLITICS", region="LATIN AM.", cert="CONFIRMED",
         scene="venezuela", tag="LEADER UNHURT",
         headline="Stones thrown at Machado's convoy",
         dek="Stones hit her convoy en route to Guanare; no injuries. Gonzalez joined her.",
         src="Reuters / AFP"),
    dict(n=11, place="NIGERIA · THU-FRI RAIDS", region="AFRICA", cert="REPORTED",
         scene="plateau", tag="62 DEAD",
         headline="Plateau raids: toll rises to 62",
         dek="Barkin Ladi raids Thu-Fri; Sat toll 62 incl. 4 security, 1,000+ houses burnt.",
         when="Sat toll", src="Reuters / AFP"),
    dict(n=12, place="CHINA · SPACE", region="ASIA", cert="OFFICIAL",
         scene="tianwen", tag="FIRST SAMPLES",
         headline="Tianwen-2 grabs asteroid samples",
         dek="Touched asteroid Kamo'oalewa 03:59 GMT; China's first sample return.",
         src="CNSA"),
    dict(n=13, place="UGANDA · ROADS", region="AFRICA", cert="CONFIRMED",
         scene="uganda", tag="10 KILLED",
         headline="Bus-taxi crash kills 10 in Kassanda",
         dek="Bus and taxi collided Saturday; 10 dead, six critically injured.",
         src="Police / local media"),
    dict(n=14, place="ENGLAND · FOOTBALL", region="EUROPE", cert="CONFIRMED",
         scene="football", tag="CHE 3-0 LIV",
         headline="Chelsea beat 10-man Liverpool 3-0",
         dek="Caicedo, Emegha, Estevao score after Barcola's red card on the hour.",
         src="Reuters / Sky"),
    dict(n=15, place="UAE · FORMULA 1", region="MIDDLE EAST", cert="CONFIRMED",
         scene="f1", tag="MAIDEN POLE",
         headline="Hadjar takes first F1 pole in Abu Dhabi",
         dek="1:23.956 beats Antonelli and Russell for Sunday's finale grid.",
         src="F1 / Reuters"),
]

BRIEFS = [
    (16, "PREMIER LEAGUE", "Brentford 1-1 Man City, Thiago 88'; Villa 3-3 Palace", "PL"),
    (17, "PREMIER LEAGUE", "Man Utd 3-1 Coventry after protest delay; Leeds 2-1", "PL"),
    (18, "EUROPE FOOTBALL", "Barca 4-1 Celta; Frosinone 4-4 Inter; Lecce stun Napoli", "Reuters"),
    (19, "AUSTRALIA · CRICKET", "Sixers win WBBL final by 1 wicket, a ball to spare", "ESPNcricinfo"),
    (20, "UFC RIYADH", "Kopylov outpoints Adesanya; Garry TKOs Amosov R4", "UFC"),
    (21, "SPACE", "Falcon 9 launches NROL-132 at 21:00; booster lands", "SpaceX"),
    (22, "CRYPTO", "Bitcoin low $40,833 at 13:09 GMT; closes near $43k", "CoinGlass"),
    (23, "GREECE · CYBER", "Tax portal offline ~3h Sat after cyberattack", "BBC"),
    (24, "INDIA · AVIATION", "SpiceJet 6-day halt to scheduled flights begins", "PTI"),
    (25, "INDIA · SECURITY", "Modi joins 700 police chiefs at Tirupati summit", "PIB"),
    (26, "UKRAINE · NUCLEAR", "Zaporizhzhia power restored Sat; 9th IAEA truce", "IAEA"),
    (27, "RUSSIA · CLAIM", "Moscow claims 92 Ukrainian drones downed overnight", "MoD"),
    (28, "HORMUZ", "Tanker hit off Fujairah 04:56 GMT; crew safe", "UKMTO"),
    (29, "IRAN · CLAIM", "Tehran: friendly fire downed F-16 lost Friday", "CNN"),
    (30, "LEBANON", "Hezbollah chief vows protest campaign vs government", "Reuters"),
    (31, "VATICAN", "Pope Leo hosts Concert with the Poor; 8,000 attend", "Vatican"),
    (32, "BRAZIL", "Court 5-0 to uphold law cutting coup sentences", "AP"),
    (33, "BOLIVIA", "Diesel strike enters day six; talks stall in La Paz", "Reuters"),
    (34, "ROME · ITALY", "Meloni opens Atreju; pledges 2.5bn euro energy help", "LaPresse"),
    (35, "AFGHANISTAN", "Kunar landslide kills 3, injures 2, officials say", "Xinhua"),
    (36, "NAURU · HEALTH", "HIV test required for Fiji arrivals (order 1 Dec)", "AFP"),
    (37, "US WEATHER", "Tornado damages homes at Nacogdoches, Texas Sat eve", "Fox Wx"),
    (38, "SYDNEY", "Cool change Sat after Friday's 40C peak; fire bans", "BoM"),
    (39, "BIATHLON", "French pursuit double at Hochfilzen: Simon, Perrot", "IBU"),
]

STATS = [
    ("12", "killed in Russian\nstrikes on Ukraine", 1),
    ("8", "hostages killed at\nReko Diq mine", 2),
    ("25", "of one family killed\nin Sudan strike", 6),
    ("1961", "last US military\nexecution before Sat", 3),
    ("1.15m", "Gambians registered\nto vote by marble", 4),
    ("570", "suspected meningitis\ncases in Gaza: WHO", 5),
    ("62", "Plateau raid toll\ngiven Saturday", 11),
]

TIMELINE = [
    ("00:29", "Riyadh missile\ndowned"), ("03:59", "Tianwen-2\nsamples asteroid"),
    ("08:00", "Gambia\npolls open"), ("12:30", "Chelsea 3-0\nLiverpool"),
    ("14:00", "Hadjar\ntakes pole"), ("16:30", "Pope Leo\nVatican concert"),
    ("17:00", "Gambia\npolls close"), ("19:17", "Hasan\nexecuted"),
    ("21:00", "Falcon 9\nlifts off"),
]

PINS = [(1, 30.5, 50.4), (2, 61.7, 29.2), (3, -97.7, 31.1), (4, -15.5, 13.4),
        (5, 34.4, 31.4), (6, 28.5, 12.5), (7, 46.7, 24.6), (8, 56.5, 26.5),
        (9, 51.5, 25.3), (10, -69.7, 9.0), (11, 8.9, 9.5), (12, 116.4, 39.9),
        (13, 32.0, 0.8), (14, -0.2, 51.5), (15, 54.6, 24.5)]

DATE_CHECK = ("DATE CHECK - a record, not a forecast: compiled Sun 6 Dec from Saturday reports. "
              "LEFT OUT, NOT 5 DEC: Mauritania migrant boat 1-2 Dec (100+ feared dead) - Myanmar anti-ICJ "
              "marches Fri 4 Dec - Fujian tunnel fire Fri 23:50 local (26 dead) - F-16 loss Fri (Iran claim "
              "Sat, brief 29) - Sydney 40C peak Fri - US payrolls -6,000 Fri - chess Game 9 Fri - Buffett "
              "death Tue 1 Dec - Gambia result and F1 race Sun 6 Dec - El Nino warning Thu. Dated in their "
              "lines: Sudan strike Fri dawn, Plateau attacks Thu-Fri, Nauru order 1 Dec, Greek hack found "
              "Thu/Fri (portal down Sat).")

# ---------------- page furniture ----------------
R(0, 0, 1024, 94, fill=NAVY)
T(12, 8, "THE WORLD IN ONE DAY · EVERY STORY HAPPENED OR WAS FIRST REPORTED ON SAT 5 DEC 2026 · TIMES UTC",
  F(SANS_B, 9), GOLD)
T(10, 20, "Saturday 5 December 2026", F(SERIF_B, 43), (250, 246, 235))
T(12, 70, "12 killed in Ukraine - Fort Hood gunman executed - Reko Diq siege ends - Gambia counts its marbles",
  F(SERIF, 12.5), (216, 222, 232))
R(764, 10, 248, 74, outline=GOLD, width=1.4)
T(888, 16, "39 STORIES", F(SANS_B, 19), GOLD, "ma")
T(888, 40, "6 CONTINENTS + SPACE", F(SANS_B, 10), (250, 246, 235), "ma")
T(888, 54, "15 DRAWN · ALL DATED 5 DEC", F(SANS_B, 10), (250, 246, 235), "ma")

# stat rail
T(10, 100, "SATURDAY\nIN NUMBERS", F(SANS_B, 9.5), NAVY)
sx = 92
for num, lab, ref in STATS:
    T(sx, 100, num, F(SERIF_B, 24), RED)
    T(sx + TW(num, F(SERIF_B, 24)) + 2, 100, str(ref), F(SANS_B, 9), NAVY)
    for i, ln in enumerate(lab.split("\n")):
        T(sx, 128 + i*9.5, ln, F(SANS, 8), MUT)
    sx += 132
R(0, 148, 1024, 1.4, fill=LINE)

# timeline
R(0, 152, 1024, 44, fill=NAVY2)
T(10, 158, "THE DAY\nIN UTC", F(SANS_B, 8.5), GOLD)
line(96, 172, 1012, 172, (120, 140, 165), 1.2)
for i, (tm, lab) in enumerate(TIMELINE):
    cx = 120 + i * 108
    circ(cx, 172, 3.2, GOLD)
    T(cx, 157, tm, F(SANS_B, 8.5), (250, 246, 235), "ma")
    for j, ln in enumerate(lab.split("\n")):
        T(cx, 178 + j*8.4, ln, F(SANS, 7), (190, 202, 218), "ma")

def chip(x, y, cert):
    c = CERT[cert]
    w_ = TW(cert, F(SANS_B, 7.5)) + 10
    R(x - w_, y, w_, 11, fill=c)
    T(x - w_/2, y + 1.6, cert, F(SANS_B, 7.5), (252, 252, 252), "ma")

def badge(x, y, n, hero=False):
    circ(x + 9, y + 9, 8.5, RED if hero else NAVY)
    T(x + 9, y + 3.4, str(n), F(SANS_B, 9), (252, 252, 252), "ma")

def tag(x, y, w, s):
    tw = TW(s, F(SANS_B, 8)) + 9
    R(x + w - tw - 4, y + 4, tw, 12, fill=RED)
    T(x + w - tw/2 - 4, y + 5.6, s, F(SANS_B, 8), (252, 252, 252), "ma")

def card(x, y, w, h, st, hero=False):
    R(x, y, w, h, fill=PAPER, outline=LINE, width=1)
    sh = 72 if hero else 44
    SCENES[st["scene"]](x + 3, y + 3, w - 6, sh)
    badge(x + 5, y + 5, st["n"], hero)
    tag(x + 3, y + 3, w - 6, st["tag"])
    cy = y + sh + 7
    T(x + 7, cy, st["place"], F(SANS_B, 8 if hero else 7.2), REGION[st["region"]])
    cy += 12 if hero else 10
    hf = F(SERIF_B, 18.5 if hero else 11.6)
    hl = wrap(st["headline"], hf, w - 14)
    for ln in hl[:3]:
        T(x + 7, cy, ln, hf, INK)
        cy += 20 if hero else 13.4
    df = F(SANS, 9.3 if hero else 7.9)
    cy += 1
    for ln in wrap(st["dek"], df, w - 14)[:3 if hero else 2]:
        T(x + 7, cy, ln, df, (58, 56, 52))
        cy += 11 if hero else 9.4
    if hero:
        wy = y + h - 36
        R(x + 7, wy, 2.6, 20, fill=RED)
        para(x + 14, wy, st["why"], F(SANS, 8.8), w - 24, 10.5, (40, 40, 46), 2)
    src = st.get("when", "5 Dec") + " · " + st["src"]
    sf = F(SANS, 7.4 if hero else 6.6)
    chipw = TW(st["cert"], F(SANS_B, 7.5)) + 12
    while TW(src, sf) > w - 14 - chipw and " " in src:
        src = src.rsplit(" ", 1)[0]
    T(x + 7, y + h - 13, src, sf, MUT)
    chip(x + w - 5, y + h - 14, st["cert"])

# heroes
for i, st in enumerate(HEROES):
    card(10 + i * 337, 200, 330, 204, st, hero=True)
# mediums 6 + 6
for r_ in range(2):
    for c_ in range(6):
        st = MEDIUMS[r_ * 6 + c_]
        card(10 + c_ * 169, 408 + r_ * 138, 164, 134, st)

# map + briefs
my = 683
R(10, my, 318, 190, fill=(238, 242, 238), outline=LINE, width=1)
T(18, my + 6, "WHERE IT HAPPENED", F(SANS_B, 10), NAVY)
T(320, my + 7, "pins 1-15", F(SANS, 8), MUT, "ra")
# coarse continents (lon/lat polygons)
CONT = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 70), (-85, 66), (-80, 62), (-78, 58), (-65, 50), (-60, 46), (-70, 42), (-74, 38), (-76, 34), (-81, 31), (-81, 25), (-84, 30), (-90, 29), (-97, 26), (-97, 20), (-94, 17), (-87, 13), (-83, 9), (-79, 9), (-83, 15), (-90, 14), (-97, 16), (-105, 20), (-110, 24), (-114, 30), (-120, 35), (-124, 42), (-124, 48), (-132, 56), (-150, 60), (-165, 60)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8), (-39, -13), (-40, -20), (-48, -26), (-52, -33), (-58, -39), (-65, -45), (-68, -52), (-71, -54), (-74, -50), (-73, -44), (-72, -38), (-70, -30), (-70, -20), (-75, -15), (-79, -8), (-81, -4), (-80, 1), (-77, 4)],
    [(-10, 36), (-6, 35), (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (35, 24), (38, 20), (40, 15), (43, 12), (48, 11), (51, 10), (51, 2), (48, -5), (40, -12), (40, -20), (35, -26), (32, -29), (26, -34), (20, -35), (17, -32), (14, -24), (12, -18), (13, -10), (9, -2), (9, 4), (4, 6), (-3, 5), (-8, 5), (-13, 8), (-17, 12), (-17, 15), (-16, 20), (-13, 27), (-9, 31)],
    [(-9, 43), (-2, 44), (0, 46), (-5, 48), (0, 49), (2, 51), (5, 53), (8, 55), (8, 57), (12, 56), (18, 56), (21, 55), (24, 58), (28, 59), (30, 60), (28, 66), (32, 70), (45, 68), (55, 69), (68, 69), (75, 72), (90, 75), (105, 77), (120, 73), (135, 72), (150, 70), (165, 69), (178, 66), (178, 64), (162, 60), (156, 51), (142, 50), (141, 45), (135, 35), (129, 33), (122, 31), (120, 26), (110, 20), (108, 15), (104, 9), (100, 6), (98, 10), (94, 17), (92, 21), (89, 22), (86, 20), (80, 15), (77, 8), (72, 20), (66, 25), (61, 25), (57, 27), (52, 26), (50, 29), (48, 30), (44, 29), (43, 12), (40, 15), (35, 28), (36, 36), (30, 36), (27, 37), (23, 36), (19, 40), (15, 38), (12, 44), (7, 44), (3, 43), (-2, 37), (-6, 36), (-9, 37)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32), (135, -35), (138, -36), (140, -38), (145, -38), (150, -37), (153, -30), (153, -27), (151, -24), (149, -20), (146, -19), (142, -11), (142, -14), (141, -17), (136, -15), (135, -12), (132, -11), (126, -14), (122, -17), (118, -20), (114, -22)],
]
mx, myy, mw, mh = 16, my + 26, 306, 142
def mp(lon, lat):
    return (mx + (lon + 180) / 360 * mw, myy + (78 - lat) / 140 * mh)
for cont in CONT:
    poly([mp(a, b) for a, b in cont], (178, 200, 172))
T(18, my + 172, "Pins match stories 1-15 · 6 continents + space", F(SANS, 7.6), MUT)
NUDGE = {5: (-7, -4), 7: (-6, 5), 8: (8, -5), 9: (2, 7), 15: (9, 4), 2: (6, 2)}
for n, lon, lat in PINS:
    px, py = mp(lon, lat)
    dx, dy = NUDGE.get(n, (0, 0))
    px, py = px + dx, py + dy
    circ(px, py, 6.8, RED if n <= 3 else NAVY)
    T(px, py - 4.2, str(n), F(SANS_B, 7.2), (252, 252, 252), "ma")

R(334, my, 680, 190, fill=NAVY, outline=LINE, width=1)
T(344, my + 6, "ALSO ON SATURDAY 5 DECEMBER", F(SANS_B, 11), GOLD)
T(1004, my + 7, "24 MORE · ALL SOURCED", F(SANS_B, 8.5), (200, 212, 228), "ra")
for i, (n, place, text, src) in enumerate(BRIEFS):
    col = 0 if i < 12 else 1
    row = i % 12
    bx = 344 + col * 340
    by = my + 28 + row * 13.2
    T(bx, by, str(n), F(SANS_B, 8.6), GOLD)
    pf = F(SANS_B, 7.8)
    T(bx + 20, by, place, pf, (250, 246, 235))
    tx = bx + 20 + TW(place, pf) + 6
    tf = F(SANS, 7.9)
    avail = bx + 276 - tx
    while TW(text, tf) > avail and tf.size > 20:
        tf = F(SANS, tf.size / S - 0.3)
    T(tx, by, text, tf, (206, 216, 230))
    T(bx + 324, by, src, F(SANS, 7.2), (150, 166, 188), "ra")

# date check + footer
R(10, 877, 1004, 56, fill=PAPER, outline=RED, width=1.6)
para(18, 883, DATE_CHECK, F(SANS, 8.6), 988, 10.6, (70, 30, 30), 5)
T(10, 939, "CONFIRMED 2+ outlets · OFFICIAL gov't / agency · REPORTED single source · CLAIM unverified · "
           "Every card dated 5 Dec unless its line says otherwise · Drawings are illustrations",
  F(SANS_B, 8.2), NAVY)
T(10, 956, "THE WORLD IN ONE DAY — Saturday 5 December 2026 — 39 stories — final edition",
  F(SANS_B, 9), MUT)
T(1014, 956, "Drawings are illustrations, not photos", F(SANS, 8.4), MUT, "ra")
T(512, 978, "Saturday 5 December 2026", F(SERIF_B, 13), NAVY, "ma")

# downscale + byte diet
out = img.resize((1024, 1024), Image.LANCZOS)
px = out.load()
for yy in range(1024):
    for xx in range(1024):
        r, g, b = px[xx, yy]
        px[xx, yy] = (r & 0xFC, g & 0xFC, b & 0xFC)
out.save(os.path.join(HERE, "entry.png"), optimize=True)
print("wrote entry.png", out.size, os.path.getsize(os.path.join(HERE, "entry.png")))
