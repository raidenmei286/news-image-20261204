#!/usr/bin/env python3
"""Render the 4 December 2026 news-image entry (1024x1024) with PIL.

Flat editorial illustration: a hero panel with data-viz, six story panels
with scenes, stat chips and sourced one-liners, a world map with pins,
and a DATE CHECK box. All facts cross-checked against BBC / Al Jazeera /
AP / ISW / RNZ reporting of Friday 4 December 2026.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype"
def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

SANS   = "liberation/LiberationSans-Regular.ttf"
SANSB  = "liberation/LiberationSans-Bold.ttf"
SANSI  = "liberation/LiberationSans-Italic.ttf"
SERIFB = "dejavu/DejaVuSerif-Bold.ttf"
DJV    = "dejavu/DejaVuSans.ttf"
DJVB   = "dejavu/DejaVuSans-Bold.ttf"

# palette
PAPER   = (247, 243, 234)
INK     = (20, 30, 43)
INK2    = (44, 58, 74)
RED     = (196, 56, 38)
TEAL    = (27, 110, 128)
GOLD    = (216, 158, 28)
SKY     = (168, 200, 220)
WHITE   = (255, 255, 255)
CARD    = (255, 253, 247)
GREY    = (110, 118, 128)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def rr(box, r, **kw):
    d.rounded_rectangle(box, radius=r, **kw)

def text(x, y, s, f, fill=INK, anchor="la", **kw):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor, **kw)

def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def para(x, y, s, f, maxw, fill=INK, leading=1.18):
    for ln in wrap(s, f, maxw):
        text(x, y, ln, f, fill); y += int(f.size * leading)
    return y

def chip(x, y, s, fill, txt=WHITE, f=None, pad=9):
    f = f or font(SANSB, 17)
    w_ = d.textlength(s, font=f) + pad * 2
    rr([x, y, x + w_, y + 27], 13, fill=fill)
    text(x + pad, y + 4, s, f, txt)
    return x + w_ + 8

def panel_frame(box, tag, tagfill):
    x0, y0, x1, y1 = box
    rr(box, 10, fill=CARD, outline=(210, 202, 186), width=2)
    # region tag
    f = font(SANSB, 15)
    tw = d.textlength(tag, font=f) + 18
    rr([x0 + 10, y0 + 10, x0 + 10 + tw, y0 + 36], 6, fill=tagfill)
    text(x0 + 19, y0 + 15, tag, f, WHITE)

def headline(x, y, s, size, maxw, fill=INK):
    f = font(SERIFB, size)
    return para(x, y, s, f, maxw, fill, 1.12)

def oneliner(x, y, s, maxw, size=15, color=None):
    return para(x, y, s, font(SANSI, size), maxw, color or INK2, 1.15)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 96], fill=INK)
text(24, 14, "THE WORLD IN ONE DAY", font(SERIFB, 40), (250, 246, 236))
text(25, 62, "One picture of the day's news, drawn from the wires", font(SANSI, 16), (178, 190, 204))
text(1000, 12, "FRIDAY", font(SANSB, 20), GOLD, anchor="ra")
text(1000, 34, "4 DECEMBER 2026", font(SERIFB, 30), (250, 246, 236), anchor="ra")
text(1000, 72, "Vol. 4 · No. 12 · Worldwide edition", font(SANS, 13), (178, 190, 204), anchor="ra")

# ---------------------------------------------------------------- hero: Ukraine
HX0, HY0, HX1, HY1 = 16, 104, 1008, 384
# scene: winter battlefield
d.rectangle([HX0, HY0, HX1, HY1], fill=(58, 74, 96))                      # dusk sky
for cx, cy, r in [(180,150,26),(300,132,18),(760,140,22),(880,160,16)]:    # smoke clouds
    d.ellipse([cx-r, cy-r*0.55, cx+r, cy+r*0.55], fill=(86, 100, 118))
d.polygon([(HX0, 300), (HX1, 284), (HX1, HY1), (HX0, HY1)], fill=(226, 231, 236))  # snow field
d.polygon([(HX0, 322), (HX1, 306), (HX1, HY1), (HX0, HY1)], fill=(205, 214, 224))
# ruined buildings left
for bx, bh, bw in [(36, 96, 54), (98, 70, 44), (148, 116, 60)]:
    d.rectangle([bx, 300-bh, bx+bw, 300], fill=(38, 46, 58))
    for wy in range(300-bh+10, 292, 16):
        for wx in range(bx+8, bx+bw-10, 15):
            d.rectangle([wx, wy, wx+7, wy+9], fill=(240, 200, 90) if (wx+wy) % 3 else (20, 26, 34))
d.rectangle([36, 204, 90, 300], fill=(30, 38, 48))  # one shelled block, darker
# tank silhouette mid-field
tx, ty = 250, 318
d.polygon([(tx, ty), (tx+16, ty-16), (tx+74, ty-16), (tx+92, ty), (tx+92, ty+12), (tx, ty+12)], fill=(34, 42, 52))
d.rectangle([tx+58, ty-22, tx+118, ty-18], fill=(34, 42, 52))            # barrel
d.ellipse([tx+6, ty+8, tx+24, ty+22], fill=(24, 30, 38)); d.ellipse([tx+66, ty+8, tx+84, ty+22], fill=(24, 30, 38))
# drones in sky
def drone(cx, cy, s, col=(16, 22, 30)):
    d.line([cx-s, cy, cx+s, cy], fill=col, width=3)
    d.line([cx, cy-s*0.5, cx, cy+s*0.5], fill=col, width=3)
    for dx, dy in [(-s,0),(s,0),(0,-s*0.5),(0,s*0.5)]:
        d.ellipse([cx+dx-4, cy+dy-4, cx+dx+4, cy+dy+4], outline=col, width=2)
    d.rectangle([cx-5, cy-3, cx+5, cy+3], fill=col)
for cx, cy, s in [(430,146,15),(505,124,11),(350,176,12),(255,150,10)]:
    drone(cx, cy, s)
# tracer arcs
for i in range(3):
    d.arc([320+i*24, 104+i*8, 540, 270+i*6], start=195, end=265, fill=(240, 120, 70), width=3)
# info card on the right
CX0, CY0, CX1, CY1 = 548, 110, 994, 382
rr([CX0, CY0, CX1, CY1], 12, fill=(18, 27, 39, 238))
text(CX0+18, CY0+12, "HERO · EASTERN EUROPE", font(SANSB, 14), GOLD)
yy = headline(CX0+18, CY0+34, "UKRAINE: RECORD LOSSES, BARELY ANY GROUND", 25, CX1-CX0-36, (250, 246, 236))
# data-viz bars
def bar(y, label, val, frac, col):
    text(CX0+18, y, label, font(SANS, 14), (196, 206, 218))
    text(CX1-18, y-2, val, font(SANSB, 19), (250, 246, 236), anchor="ra")
    rr([CX0+18, y+20, CX1-18, y+33], 6, fill=(52, 66, 82))
    if frac > 0.01:
        rr([CX0+18, y+20, CX0+18 + (CX1-CX0-36)*frac, y+33], 6, fill=col)
    return y + 40
yy = bar(yy, "Russian losses in November (Kyiv's count)", "68,104", 1.0, RED)
yy = bar(yy, "Net ground Moscow gained, sq km (ISW)", "< 20", 0.012, TEAL)
yy += 2
cx = CX0 + 18
cx = chip(cx, yy, "1,960 drones / week", (70, 88, 108), f=font(SANSB, 15))
cx = chip(cx, yy, "EU +EUR 1.79bn defence", (70, 88, 108), f=font(SANSB, 15))
yy += 33
oneliner(CX0+18, yy, "Worst month of Russian losses yet, almost no ground gained. - AJ / ISW", CX1-CX0-36, 14, (196, 206, 218))
# hero caption strip
text(HX0+14, HY1-24, "Winter on the front line: drones, ruins, an army going nowhere fast.", font(SANSI, 14), (52, 64, 78))

# ---------------------------------------------------------------- row 2 panels
def scene_box(box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(233, 236, 238))
    return box

R2Y0, R2Y1 = 392, 644
COLS = [(16, 336), (352, 672), (688, 1008)]

# --- Panel 1: SAROV ---
x0, x1 = COLS[0]
panel_frame([x0, R2Y0, x1, R2Y1], "RUSSIA · SAROV", RED)
sx0, sy0, sx1, sy1 = x0+8, R2Y0+44, x1-8, R2Y0+120
scene_box([sx0, sy0, sx1, sy1])
d.rectangle([sx0, sy0, sx1, sy0+30], fill=(150, 170, 190))                       # sky band
d.polygon([(sx0, sy1), (sx1, sy1), (sx1, sy1-14), (sx0, sy1-8)], fill=(214, 220, 226))  # snow
d.rectangle([sx0+26, sy1-44, sx0+120, sy1-12], fill=(74, 84, 98))                 # plant block
d.rectangle([sx0+104, sy1-64, sx0+116, sy1-12], fill=(60, 70, 84))                # chimney
d.polygon([(sx0+150, sy1-12), (sx0+162, sy1-52), (sx0+196, sy1-52), (sx0+208, sy1-12)], fill=(96, 108, 124))  # cooling tower
for i in range(9):  # explosion star
    a = i * math.pi / 4.5
    cx_, cy_ = sx0+72, sy1-58
    r1, r2 = 7, 22 if i % 2 == 0 else 13
    d.line([cx_, cy_, cx_ + r2*math.cos(a), cy_ + r2*math.sin(a)], fill=(238, 130, 40), width=4)
d.ellipse([sx0+58, sy1-72, sx0+86, sy1-44], fill=(250, 176, 60))
# radiation sign
gx, gy = sx1-52, sy1-46
d.rectangle([gx-3, gy+8, gx+3, sy1-4], fill=(60, 60, 60))
d.polygon([(gx-20, gy-16), (gx+20, gy-16), (gx+14, gy+10), (gx-14, gy+10)], fill=(245, 200, 30), outline=(30, 30, 30))
d.ellipse([gx-3, gy-6, gx+3, gy], fill=(30, 30, 30))
for a0 in (30, 150, 270):
    d.pieslice([gx-11, gy-14, gx+11, gy+8], start=a0, end=a0+60, fill=(30, 30, 30))
yy = headline(x0+14, R2Y0+124, "BLAST AT NUCLEAR CENTRE KILLS FIVE", 19, x1-x0-28)
cx = chip(x0+14, R2Y0+172, "5 dead", RED, f=font(SANSB, 15))
cx = chip(cx, R2Y0+172, "Radiation: NORMAL", TEAL, f=font(SANSB, 15))
oneliner(x0+14, R2Y0+204, "Powder charge self-detonated at a munitions plant in the closed city; radiation normal. - BBC", x1-x0-28, 14)

# --- Panel 2: PAPUA ---
x0, x1 = COLS[1]
panel_frame([x0, R2Y0, x1, R2Y1], "INDONESIA · PAPUA", (146, 96, 22))
sx0, sy0, sx1, sy1 = x0+8, R2Y0+44, x1-8, R2Y0+120
scene_box([sx0, sy0, sx1, sy1])
d.polygon([(sx0, sy1), (sx0, sy0+26), (sx0+90, sy0+8), (sx0+180, sy0+30), (sx1, sy0+16), (sx1, sy1)], fill=(96, 138, 84))
d.polygon([(sx0, sy1), (sx0, sy1-26), (sx0+150, sy1-38), (sx1, sy1-24), (sx1, sy1)], fill=(70, 110, 62))
for hx, hy, s in [(sx0+40, sy1-30, 16), (sx0+120, sy1-22, 13), (sx0+210, sy1-28, 15)]:
    d.rectangle([hx, hy, hx+s, hy+s*0.7], fill=(196, 164, 110))
    d.polygon([(hx-3, hy), (hx+s/2, hy-s*0.55), (hx+s+3, hy)], fill=(120, 74, 40))
for sx_, sw in [(sx0+64, 12), (sx0+226, 10)]:  # smoke columns
    for k in range(4):
        d.ellipse([sx_-k*3, sy1-52-k*11, sx_+sw+k*5, sy1-34-k*11], fill=(120, 122, 126))
for tx_ in (sx0+150, sx0+262):  # relief tents
    d.polygon([(tx_, sy1-4), (tx_+13, sy1-18), (tx_+26, sy1-4)], fill=(240, 240, 238), outline=(170, 170, 170))
    d.polygon([(tx_+13, sy1-18), (tx_+26, sy1-4), (tx_+19, sy1-4), (tx_+13, sy1-11)], fill=(214, 110, 44))
yy = headline(x0+14, R2Y0+124, "PAPUA UNREST: DEATH TOLL RISES TO 62", 19, x1-x0-28)
cx = chip(x0+14, R2Y0+172, "62 dead", RED, f=font(SANSB, 15))
cx = chip(cx, R2Y0+172, "11,111 displaced", (146, 96, 22), f=font(SANSB, 15))
oneliner(x0+14, R2Y0+204, "Days of unrest across the highlands; 39 of the dead in Wamena, 69 injured. - AP / police", x1-x0-28, 14)

# --- Panel 3: GAZA ---
x0, x1 = COLS[2]
panel_frame([x0, R2Y0, x1, R2Y1], "GAZA · RAFAH", TEAL)
sx0, sy0, sx1, sy1 = x0+8, R2Y0+44, x1-8, R2Y0+120
scene_box([sx0, sy0, sx1, sy1])
d.rectangle([sx0, sy0, sx1, sy0+34], fill=(196, 214, 228))
d.ellipse([sx1-52, sy0+6, sx1-24, sy0+34], fill=(246, 196, 70))                   # sun
d.rectangle([sx0, sy1-16, sx1, sy1], fill=(222, 200, 158))                        # sand
# crossing gate
d.rectangle([sx0+18, sy1-52, sx0+30, sy1-14], fill=(120, 118, 112))
d.rectangle([sx0+120, sy1-52, sx0+132, sy1-14], fill=(120, 118, 112))
d.rectangle([sx0+12, sy1-60, sx0+138, sy1-50], fill=(100, 98, 92))
# aid truck
d.rectangle([sx0+160, sy1-38, sx0+224, sy1-16], fill=(238, 238, 236), outline=(150, 150, 150))
d.polygon([(sx0+224, sy1-16), (sx0+224, sy1-32), (sx0+240, sy1-32), (sx0+248, sy1-16)], fill=(90, 130, 160))
d.rectangle([sx0+186, sy1-34, sx0+198, sy1-22], fill=RED)
d.rectangle([sx0+189, sy1-31, sx0+195, sy1-25], fill=WHITE)
for wx in (sx0+172, sx0+206, sx0+238):
    d.ellipse([wx, sy1-18, wx+13, sy1-5], fill=(40, 44, 50))
for tx_ in (sx0+256, sx0+282):  # tents
    d.polygon([(tx_, sy1-4), (tx_+11, sy1-16), (tx_+22, sy1-4)], fill=(226, 230, 234), outline=(160, 164, 168))
for fx, fc in [(sx0+52, (60, 90, 160)), (sx0+76, (200, 40, 50)), (sx0+100, (30, 120, 70))]:  # flags of contributing nations
    d.line([fx, sy1-50, fx, sy1-16], fill=(70, 70, 70), width=2)
    d.rectangle([fx, sy1-50, fx+15, sy1-41], fill=fc)
yy = headline(x0+14, R2Y0+124, "STABILISATION FORCE HEADS FOR GAZA", 19, x1-x0-28)
cx = chip(x0+14, R2Y0+172, "500 troops", TEAL, f=font(SANSB, 15))
cx = chip(cx, R2Y0+172, "Within 60 days", TEAL, f=font(SANSB, 15))
oneliner(x0+14, R2Y0+204, "US-led force starts with a pilot in Rafah that Israel approved Sunday. - Al Jazeera / AP", x1-x0-28, 14)

# ---------------------------------------------------------------- row 3 panels
R3Y0, R3Y1 = 652, 856

# --- Panel 4: US JOBS ---
x0, x1 = COLS[0]
panel_frame([x0, R3Y0, x1, R3Y1], "UNITED STATES", (44, 84, 140))
sx0, sy0, sx1, sy1 = x0+8, R3Y0+44, x1-8, R3Y0+98
scene_box([sx0, sy0, sx1, sy1])
# Fed-style building
bx = sx0 + 16
d.polygon([(bx, sy0+18), (bx+52, sy0+2), (bx+104, sy0+18)], fill=(120, 128, 140))
d.rectangle([bx, sy0+18, bx+104, sy0+24], fill=(104, 112, 124))
for i in range(4):
    d.rectangle([bx+10+i*24, sy0+24, bx+18+i*24, sy1-14], fill=(150, 158, 170))
d.rectangle([bx-4, sy1-14, bx+108, sy1-8], fill=(104, 112, 124))
# falling chart right
ax0, ay0, ax1, ay1 = sx0+150, sy0+20, sx1-12, sy1-10
d.line([ax0, ay0, ax0, ay1], fill=(90, 96, 104), width=2)
d.line([ax0, ay1-16, ax1, ay1-16], fill=(90, 96, 104), width=2)
pts = [(ax0+4, ay1-34), (ax0+34, ay1-36), (ax0+62, ay1-27), (ax0+92, ay1-18), (ax0+118, ay1-11)]
d.line(pts, fill=RED, width=4)
d.polygon([(ax0+118, ay1-11), (ax0+106, ay1-14), (ax0+112, ay1-3)], fill=RED)
text(ax0+2, sy0+1, "+90k expected", font(SANSB, 12), (44, 110, 70))
text(ax1-2, ay1+1, "-6k actual", font(SANSB, 12), RED, anchor="ra")
yy = headline(x0+14, R3Y0+102, "US SHEDS 6,000 JOBS IN NOVEMBER", 17, x1-x0-28)
cx = chip(x0+14, R3Y0+144, "Jobs -6,000", RED, f=font(SANSB, 14))
cx = chip(cx, R3Y0+144, "Jobless rate 4.0%", (44, 84, 140), f=font(SANSB, 14))
oneliner(x0+14, R3Y0+174, "Shock fall; Sept-Oct revised down 78,000, days before the Fed meets. - BBC / BLS", x1-x0-28, 13)

# --- Panel 5: VENEZUELA ---
x0, x1 = COLS[1]
panel_frame([x0, R3Y0, x1, R3Y1], "VENEZUELA", (176, 132, 20))
sx0, sy0, sx1, sy1 = x0+8, R3Y0+44, x1-8, R3Y0+98
scene_box([sx0, sy0, sx1, sy1])
d.rectangle([sx0, sy0, sx1, sy0+30], fill=(172, 204, 228))
d.rectangle([sx0, sy1-16, sx1, sy1], fill=(140, 144, 148))                        # tarmac
d.line([sx0+8, sy1-8, sx1-8, sy1-8], fill=(240, 240, 240), width=2)
# plane silhouette
px, py = sx0+66, sy0+34
d.ellipse([px, py, px+120, py+17], fill=(52, 62, 74))
d.polygon([(px+44, py+8), (px+76, py+8), (px+96, py+26), (px+66, py+26)], fill=(44, 52, 62))
d.polygon([(px+2, py+2), (px+16, py-12), (px+28, py+2)], fill=(44, 52, 62))
d.rectangle([px+96, py+4, px+118, py+9], fill=(240, 200, 90))
for wx in range(px+18, px+110, 12):
    d.ellipse([wx, py+5, wx+5, py+10], fill=(200, 226, 240))
# crowd + flag
for i, hx in enumerate(range(sx0+196, sx1-16, 17)):
    hy = sy1 - 22 - (i % 3) * 5
    d.ellipse([hx, hy, hx+10, hy+10], fill=(84, 62, 48) if i % 2 else (140, 104, 74))
    d.rectangle([hx+1, hy+10, hx+9, hy+17], fill=(70 + (i % 4) * 30, 90, 130))
fx, fy = sx0+206, sy0+8
d.line([fx, fy, fx, fy+34], fill=(70, 70, 70), width=2)
d.rectangle([fx, fy, fx+34, fy+8], fill=(246, 204, 40))
d.rectangle([fx, fy+8, fx+34, fy+16], fill=(40, 70, 150))
d.rectangle([fx, fy+16, fx+34, fy+24], fill=(206, 40, 44))
yy = headline(x0+14, R3Y0+102, "GONZALEZ COMES HOME FROM EXILE", 17, x1-x0-28)
cx = chip(x0+14, R3Y0+144, "Back from Spain", (176, 132, 20), f=font(SANSB, 14))
oneliner(x0+14, R3Y0+174, "The man widely seen as winner of the 2024 election returns from Spain exile. - AP", x1-x0-28, 13)

# --- Panel 6: PARIS REPATRIATION ---
x0, x1 = COLS[2]
panel_frame([x0, R3Y0, x1, R3Y1], "FRANCE · PARIS", (110, 70, 130))
sx0, sy0, sx1, sy1 = x0+8, R3Y0+44, x1-8, R3Y0+98
scene_box([sx0, sy0, sx1, sy1])
d.rectangle([sx0, sy0, sx1, sy0+26], fill=(188, 198, 214))
# museum with dome
mx = sx0 + 22
d.pieslice([mx+18, sy0+8, mx+66, sy0+52], start=180, end=360, fill=(110, 118, 130))
d.rectangle([mx+40, sy0+2, mx+44, sy0+12], fill=(90, 98, 110))
d.rectangle([mx, sy0+30, mx+84, sy0+36], fill=(128, 136, 148))
for i in range(4):
    d.rectangle([mx+8+i*20, sy0+36, mx+14+i*20, sy1-16], fill=(150, 158, 170))
d.rectangle([mx-4, sy1-16, mx+88, sy1-10], fill=(110, 118, 130))
# six coffins on a platform
for i in range(6):
    cx_ = sx0 + 138 + i*27
    d.polygon([(cx_+3, sy1-12), (cx_+3, sy1-26), (cx_+7, sy1-33), (cx_+15, sy1-33), (cx_+19, sy1-26), (cx_+19, sy1-12)], fill=(52, 44, 40), outline=(216, 178, 90))
    d.rectangle([cx_+10, sy1-28, cx_+12, sy1-18], fill=(216, 178, 90))
    d.rectangle([cx_+8, sy1-25, cx_+14, sy1-23], fill=(216, 178, 90))
d.rectangle([sx0+130, sy1-12, sx1-8, sy1-7], fill=(96, 88, 80))
# dotted flight arc to a small plane
for t in range(0, 101, 9):
    a = math.pi * (0.15 + 0.55 * t / 100)
    d.ellipse([sx0+190+120*math.cos(a)*0.9, sy0+44-30*math.sin(a), sx0+194+120*math.cos(a)*0.9, sy0+48-30*math.sin(a)], fill=(110, 70, 130))
text(sx0+136, sy0+3, "to French Guiana", font(SANSI, 12), (110, 70, 130))
yy = headline(x0+14, R3Y0+102, "AFTER 134 YEARS, FRANCE SENDS THEM HOME", 17, x1-x0-28)
cx = chip(x0+14, R3Y0+144, "6 people", (110, 70, 130), f=font(SANSB, 14))
cx = chip(cx, R3Y0+144, "Taken in 1892", (110, 70, 130), f=font(SANSB, 14))
oneliner(x0+14, R3Y0+174, "Six Kali'na and Arawak remains from a Paris 'human zoo' come home. - Al Jazeera", x1-x0-28, 13)

# ---------------------------------------------------------------- bottom band
BY0 = 864
# --- world map ---
MX0, MY0, MW, MH = 28, 886, 596, 88
rr([16, BY0, 640, 1016], 10, fill=(238, 242, 244), outline=(210, 202, 186), width=2)
text(28, BY0+8, "THE DAY ON THE MAP", font(SANSB, 15), INK)
d.rectangle([MX0, MY0, MX0+MW, MY0+MH], fill=(206, 222, 232))
def XY(lon, lat):
    return (MX0 + (lon + 170) / 360 * MW, MY0 + (78 - lat) / 140 * MH)
def land(pts, fill=(214, 203, 168)):
    d.polygon([XY(lon, lat) for lon, lat in pts], fill=fill, outline=(150, 140, 112))
for glon in range(-150, 181, 30):
    x, _ = XY(glon, 0); d.line([x, MY0, x, MY0+MH], fill=(188, 206, 218), width=1)
for glat in range(-60, 76, 30):
    _, y = XY(0, glat); d.line([MX0, y, MX0+MW, y], fill=(188, 206, 218), width=1)

NA = [(-165,68),(-150,70),(-135,69),(-125,71),(-115,68),(-105,68),(-95,69),(-88,67),(-84,63),(-80,62),(-76,60),(-70,58),(-65,59),(-60,54),(-64,49),(-61,45),(-67,44),(-70,42),(-73,40),(-75,37),(-77,34),(-79,32),(-80,30),(-81,27),(-80,25),(-82,23),(-85,21),(-88,21),(-90,20),(-92,19),(-95,17),(-96,16),(-94,16),(-91,14),(-87,13),(-84,11),(-81,9),(-78,8),(-80,10),(-84,14),(-88,15),(-92,15),(-96,16),(-100,17),(-104,19),(-106,22),(-109,24),(-112,28),(-115,31),(-118,33),(-122,36),(-124,41),(-124,46),(-128,51),(-134,56),(-142,60),(-153,59),(-160,61),(-167,65)]
GL = [(-46,60),(-42,62),(-37,66),(-31,68),(-26,70),(-21,72),(-23,76),(-29,79),(-38,81),(-47,79),(-54,76),(-56,71),(-54,67),(-53,63),(-51,60)]
SA = [(-78,7),(-75,10),(-71,12),(-67,11),(-63,10),(-59,8),(-55,6),(-51,4),(-50,1),(-47,-2),(-43,-3),(-40,-5),(-36,-7),(-35,-9),(-37,-12),(-39,-15),(-40,-19),(-41,-22),(-45,-24),(-48,-26),(-51,-29),(-53,-32),(-56,-35),(-58,-38),(-61,-41),(-63,-44),(-65,-47),(-67,-51),(-68,-54),(-70,-54),(-72,-52),(-74,-49),(-73,-44),(-73,-39),(-72,-34),(-71,-29),(-70,-24),(-70,-19),(-72,-16),(-75,-14),(-77,-11),(-79,-7),(-81,-3),(-80,0),(-79,3),(-77,6)]
AF = [(-6,35),(-1,35),(3,37),(8,37),(11,34),(16,32),(21,32),(27,31),(32,31),(33,29),(35,27),(37,22),(38,19),(40,16),(42,13),(44,12),(48,11),(51,12),(49,9),(46,5),(42,0),(40,-5),(40,-10),(39,-14),(38,-18),(36,-22),(35,-25),(33,-28),(30,-31),(26,-34),(21,-35),(18,-33),(17,-29),(16,-25),(15,-21),(14,-17),(13,-12),(12,-7),(11,-2),(9,2),(9,4),(5,5),(1,6),(-3,5),(-7,4),(-11,6),(-14,8),(-16,11),(-17,14),(-16,18),(-16,22),(-15,25),(-14,28),(-12,30),(-10,31),(-8,33)]
MD = [(44,-13),(47,-14),(49,-17),(50,-20),(47,-23),(45,-25),(44,-22),(43,-18),(44,-15)]
EU = [(-9,37),(-6,36),(-2,37),(1,38),(3,40),(6,43),(8,44),(11,44),(13,45),(17,45),(20,44),(22,42),(24,40),(25,38),(27,37),(29,36),(33,36),(36,36),(34,31),(36,33),(39,36),(42,38),(45,38),(48,38),(50,37),(52,35),(54,29),(56,26),(58,24),(60,24),(63,25),(66,25),(69,23),(71,21),(72,19),(73,16),(73,13),(75,11),(77,8),(79,9),(80,12),(82,15),(84,18),(86,20),(88,21),(90,22),(91,22),(92,20),(92,17),(94,16),(96,16),(98,14),(98,11),(99,8),(100,5),(102,2),(103,4),(101,7),(100,10),(100,13),(102,14),(104,11),(106,9),(107,11),(108,14),(106,17),(106,20),(108,21),(110,21),(113,22),(116,23),(119,25),(121,27),(121,30),(120,33),(121,35),(122,37),(122,39),(124,40),(126,40),(127,39),(128,41),(130,42),(132,43),(134,44),(137,44),(139,45),(141,47),(141,50),(140,52),(138,54),(137,56),(139,58),(141,60),(144,60),(147,59),(151,59),(155,59),(158,60),(161,62),(164,64),(168,66),(172,65),(176,64),(178,65),(178,68),(173,69),(168,70),(160,70),(152,71),(145,71),(138,72),(131,71),(124,72),(118,72),(112,73),(106,74),(100,76),(94,76),(88,75),(82,74),(76,73),(70,72),(64,70),(58,69),(52,68),(47,67),(42,66),(38,65),(35,65),(33,66),(32,69),(30,70),(27,71),(23,70),(19,69),(16,68),(13,66),(11,64),(9,62),(6,60),(5,58),(7,57),(9,57),(11,56),(13,54),(16,54),(19,55),(21,56),(21,58),(23,59),(25,60),(24,61),(22,62),(20,63),(18,62),(17,60),(17,58),(15,57),(12,56),(10,58),(7,58),(5,59),(5,61),(3,59),(0,57),(-2,54),(-4,52),(-2,50),(-4,48),(-2,49),(-1,46),(-3,44),(-6,44),(-9,43),(-9,39)]
UK = [(-5,50),(-3,51),(-1,52),(0,53),(-2,55),(-3,57),(-4,58),(-6,57),(-5,55),(-6,52)]
JP = [(130,31),(132,33),(135,34),(138,35),(140,36),(141,38),(141,41),(142,43),(141,45),(139,42),(138,38),(135,35),(132,33),(130,32)]
ID1 = [(95,5),(99,2),(102,-1),(105,-4),(106,-6),(103,-4),(99,0),(96,4)]
ID2 = [(109,1),(112,3),(116,4),(119,3),(118,0),(116,-2),(112,-3),(110,-1)]
ID3 = [(106,-6),(109,-7),(112,-7),(114,-8),(113,-9),(108,-8),(106,-7)]
PG = [(131,-1),(134,-2),(137,-2),(140,-3),(141,-4),(141,-7),(138,-8),(135,-5),(132,-3)]
AU = [(113,-22),(114,-26),(115,-31),(116,-34),(119,-35),(124,-33),(129,-32),(132,-32),(135,-34),(136,-35),(138,-36),(140,-38),(143,-38),(146,-38),(148,-37),(150,-37),(152,-33),(153,-29),(153,-25),(151,-22),(149,-19),(146,-18),(144,-15),(142,-12),(142,-14),(141,-16),(140,-18),(137,-16),(136,-14),(135,-12),(133,-11),(131,-12),(128,-13),(125,-15),(122,-17),(120,-19),(117,-20)]
for pts in (NA, GL, SA, AF, MD, EU, UK, JP, ID1, ID2, ID3, PG, AU):
    land(pts)
PINS = [(1, 32, 49), (2, 46, 55), (3, 138, -4), (4, 31, 28), (5, -77, 39),
        (6, -67, 10), (7, 127, 37), (8, 121, 15), (9, 37, 35), (10, -17, 13)]
for n, lon, lat in PINS:
    px, py = XY(lon, lat)
    d.ellipse([px-9, py-9, px+9, py+9], fill=RED, outline=WHITE, width=2)
    text(px, py-7, str(n), font(DJVB, 12), WHITE, anchor="ma")
text(28, 980, "1 Ukraine 2 Sarov 3 Papua 4 Gaza 5 Washington 6 Caracas 7 Seoul 8 Manila 9 Beirut 10 Banjul", font(SANSB, 12), INK2)
text(28, 998, "Also: Seoul - Yoon 30 to 23 yrs · Manila - Duterte testifies · Beirut - 3 soldiers hurt", font(SANS, 11), INK2)

# --- DATE CHECK box ---
DX0, DY0, DX1, DY1 = 656, 858, 1008, 1016
rr([DX0, DY0, DX1, DY1], 10, fill=INK)
text(DX0+16, DY0+10, "DATE CHECK", font(SANSB, 17), GOLD)
text(DX1-16, DY0+11, "4 DEC 2026", font(SANSB, 14), (178, 190, 204), anchor="ra")
yy = DY0 + 40
for line in ["Every story here happened, or was",
             "first reported, on Friday 4 Dec 2026."]:
    text(DX0+38, yy, line, font(SANS, 14), (238, 240, 242)); yy += 18
d.line([DX0+18, DY0+46, DX0+24, DY0+52], fill=(120, 220, 140), width=3)
d.line([DX0+24, DY0+52, DX0+34, DY0+38], fill=(120, 220, 140), width=3)
yy += 8
text(DX0+16, yy, "AHEAD: Fed meets Dec 8-9 · Gambia votes", font(SANS, 13), (196, 206, 218)); yy += 17
text(DX0+16, yy, "Dec 5 · Israel coalition deadline Dec 6", font(SANS, 13), (196, 206, 218)); yy += 22
d.line([DX0+16, yy, DX1-16, yy], fill=(90, 104, 122), width=1); yy += 9
text(DX0+16, yy, "Sources: BBC · Al Jazeera · AP · ISW · Yonhap", font(SANS, 11), (160, 172, 186)); yy += 15
text(DX0+16, yy, "· RNZ · France 24 · BLS. Kyiv's toll unverified.", font(SANS, 11), (160, 172, 186))

img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
