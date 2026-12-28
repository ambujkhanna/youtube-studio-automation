"""Line-art room + board frame matching the line-art characters."""
import math
import skia
import kit2d as K
import doodle
import numpy as np
from char_line import ell, hexc, INK
from kit2d import P

W = K.W
BX, BY, BW, BH = K.BX, K.BY, K.BW, K.BH
FLOOR = 1560


def _shade(c, path, k=0.75):
    from char_line import shade_paint
    c.drawPath(path, shade_paint(path, k, fx=False))


def outline_rr(c, x, y, w, h, r, fill, lw=6):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    c.drawRRect(rr, P(fill)); pth = skia.Path(); pth.addRRect(rr); _shade(c, pth); c.drawRRect(rr, P(INK, lw))


def light_pass(c, t, win=None):
    """Room lighting: brighter wall top, soft shadow where wall meets floor, floor depth, sunbeam from the window."""
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 170), skia.Point(0, FLOOR)],
                [skia.Color(255, 255, 255, 70), skia.Color(255, 255, 255, 0), skia.Color(40, 30, 60, 38)], [0.0, 0.55, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(-1900, 170, W + 1900, FLOOR), g)
    ao = skia.Paint(AntiAlias=True)
    ao.setShader(skia.GradientShader.MakeLinear([skia.Point(0, FLOOR - 70), skia.Point(0, FLOOR)], [skia.Color(30, 20, 40, 0), skia.Color(30, 20, 40, 55)]))
    c.drawRect(skia.Rect.MakeLTRB(-1900, FLOOR - 70, W + 1900, FLOOR), ao)
    fl = skia.Paint(AntiAlias=True)
    fl.setShader(skia.GradientShader.MakeLinear([skia.Point(0, FLOOR), skia.Point(0, 1920)], [skia.Color(40, 25, 20, 60), skia.Color(40, 25, 20, 0), skia.Color(255, 255, 255, 35)], [0, 0.45, 1]))
    c.drawRect(skia.Rect.MakeLTRB(-1900, FLOOR, W + 1900, 2600), fl)
    if win:  # soft sunbeam falling from the window onto the floor
        wx, wy, ww, wh, dirx = win
        beam = skia.Path(); beam.moveTo(wx, wy); beam.lineTo(wx + ww, wy); beam.lineTo(wx + ww + dirx * 380, 1920); beam.lineTo(wx + dirx * 380 - 120 * dirx, 1920); beam.close()
        bp = skia.Paint(AntiAlias=True, Color=skia.Color(255, 250, 225, int(34 + 8 * math.sin(t * 0.7))))
        bp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30))
        c.drawPath(beam, bp)


_PAPER = None


def paper():
    """Subtle paper grain, generated once (deterministic)."""
    global _PAPER
    if _PAPER is None:
        rng = np.random.default_rng(4)
        n = rng.normal(0, 1, (480, 270)).astype(np.float32)
        n = (n - n.min()) / (n.max() - n.min())
        a = (n * 26).astype(np.uint8)
        img = np.zeros((480, 270, 4), np.uint8); img[..., 0:3] = 90; img[..., 3] = a
        _PAPER = skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType)
    return _PAPER


def draw_bg_doodle(c, t):
    c.drawRect(skia.Rect.MakeLTRB(-1900, -600, W + 1900, 2600), P("#FBF7EE"))
    c.drawImageRect(paper(), skia.Rect.MakeLTRB(-1900, -600, W + 1900, 2600), skia.SamplingOptions(skia.FilterMode.kLinear))
    # floor: pencil hatching instead of boards
    c.drawLine(-600, FLOOR, W + 1900, FLOOR, P(INK, 6))
    for k in range(-30, 40):
        x0 = k * 46
        c.drawLine(x0, FLOOR + 14, x0 - 60, FLOOR + 74, P("#B9AE98", 3))
    # sketched rug
    c.drawOval(ell(540, 1690, 450, 62), P("#FFE08A", a=0.85)); c.drawOval(ell(540, 1690, 450, 62), P(INK, 5))
    for k in range(-8, 9):
        c.drawLine(540 + k * 50 - 14, 1650, 540 + k * 50 + 14, 1730, P("#F2B600", 4, a=0.7))


def _studio(c, t):
    """Clean studio look (THEME=studio_light / studio_dark): soft wall, dot grid, two quiet shapes, plain floor."""
    import theme as TH
    wall = skia.Paint(AntiAlias=True)
    wall.setShader(skia.GradientShader.MakeLinear([(0, -600), (0, FLOOR)], [K.hexc(TH.WALL[0]), K.hexc(TH.WALL[1])]))
    c.drawRect(skia.Rect.MakeLTRB(-1900, -600, W + 1900, FLOOR), wall)
    # quiet accent shapes (corners), kept very soft so the board stays the focus
    for (x, y, r, col, a) in ((-60, 260, 300, TH.ACCENT, 0.10 if not TH.DARK else 0.22), (W + 40, 1380, 330, TH.ACCENT_2, 0.08 if not TH.DARK else 0.18)):
        g = P(col, a=a); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)); c.drawCircle(x, y, r, g)
    if TH.DARK:  # soft glow behind the board
        g = P(TH.ACCENT, a=0.22); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 90))
        c.drawRoundRect(skia.Rect.MakeXYWH(BX + 40, BY + 60, BW - 80, BH - 80), 60, 60, g)
    dot = P(TH.DOTS, a=0.10 if not TH.DARK else 0.22)
    for (x0, y0) in ((60, 1180), (W - 260, 250)):  # two small dot grids, like the references
        for i in range(5):
            for j in range(5): c.drawCircle(x0 + i * 40, y0 + j * 40, 4, dot)
    fl = skia.Paint(AntiAlias=True)
    fl.setShader(skia.GradientShader.MakeLinear([(0, FLOOR), (0, 2400)], [K.hexc(TH.FLOOR[0]), K.hexc(TH.FLOOR[1])]))
    c.drawRect(skia.Rect.MakeLTRB(-1900, FLOOR, W + 1900, 2600), fl)
    sh = P("#000000", a=0.10 if not TH.DARK else 0.35); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
    c.drawOval(ell(540, 1700, 430, 46), sh)  # soft floor shadow instead of the rug
    K.logo(c, 540, 84, 0.95 * (1.0 + (0.18 * math.sin(min(1.0, max(0.0, (t - K.LOGO_T) / 0.5)) * math.pi) if t > K.LOGO_T else 0.0)), tcol=TH.LOGO_TEXT)


def _studio_board(c):
    """White board card with a soft shadow and a hairline border (no rods, no bezel)."""
    import theme as TH
    if TH.OPEN:  # no frame: only the small accent bar and tag
        c.drawRoundRect(skia.Rect.MakeXYWH(BX + 40, BY + 30, 64, 10), 5, 5, P(TH.ACCENT))
        return  # (no "AI EXPLAINED" tag: owner, 2026-11-21)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX + 6, BY + 6, BW - 12, BH - 12), 40, 40)
    sh = P("#0B1530", a=0.14 if not TH.DARK else 0.45); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26))
    c.save(); c.translate(0, 18); c.drawRRect(r, sh); c.restore()
    c.drawRRect(r, P(TH.CARD)); c.drawRRect(r, P(TH.CARD_LINE, 3))
    c.drawRoundRect(skia.Rect.MakeXYWH(BX + 40, BY + 30, 64, 10), 5, 5, P(TH.ACCENT))  # small accent bar, top left


def draw_bg(c, t):
    if not KIDS:
        import theme as TH
        if TH.STUDIO:
            _studio(c, t); return
    if KIDS:
        _kids_room(c, t)
        light_pass(c, t, (870, 930, 190, 250, -1))
        K.logo(c, 540, 84, 0.95 * (1.0 + (0.18 * math.sin(min(1.0, max(0.0, (t - K.LOGO_T) / 0.5)) * math.pi) if t > K.LOGO_T else 0.0)), tcol="#1D1D1F")
        return
    if doodle.ON:
        draw_bg_doodle(c, t)
        _props(c, t)
        return
    # wall + floor
    c.drawRect(skia.Rect.MakeLTRB(-1900, -600, W + 1900, FLOOR), P("#FAF7F0"))
    for i in range(-6, 20):  # faint wallpaper stripes
        c.drawLine(i * 90, -600, i * 90, FLOOR, P("#EFE9DD", 3))
    c.drawRect(skia.Rect.MakeLTRB(-1900, FLOOR, W + 1900, 2600), P("#E9DFCC"))
    for k in range(-6, 22):  # floorboards
        c.drawLine(k * 110, FLOOR, k * 110 - 140, 2400, P("#DCCFB6", 3))
    c.drawLine(-600, FLOOR, W + 1900, FLOOR, P(INK, 6))
    # rug
    c.drawOval(ell(540, 1690, 450, 62), P("#FFE08A")); c.drawOval(ell(540, 1690, 450, 62), P(INK, 5))
    c.drawOval(ell(540, 1690, 400, 46), P("#F2B600", 3))
    _props(c, t)
    light_pass(c, t, (18, 1060, 190, 270, 1) if V2 else None)


import os
V2 = os.environ.get("BG") == "v2"
SPEAKER_X = None  # set by episode_engine: function t -> x of the character speaking
KIDS = os.environ.get("BG") == "kids"   # The CurioKids Club playroom
if KIDS:
    INK = "#2E4457"  # softer blue-grey outlines for the room (characters keep their own ink)


def rrp(x, y, w, h, r):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)); return p


def ink(c, path, fill, lw=6):
    c.drawPath(path, P(fill)); _shade(c, path); c.drawPath(path, P(INK, lw))


def _living_room(c, t):
    # window with sky + drifting clouds (left wall, behind the plant)
    wx, wy, ww, wh = 18, 1060, 190, 270
    win = rrp(wx, wy, ww, wh, 10)
    sky = skia.Paint(AntiAlias=True)
    sky.setShader(skia.GradientShader.MakeLinear([skia.Point(0, wy), skia.Point(0, wy + wh)], [hexc("#9FD8FF"), hexc("#E3F4FF")]))
    c.save(); c.clipPath(win, doAntiAlias=True); c.drawPath(win, sky)
    for k, (y0, sp, sz) in enumerate(((wy + 60, 9, 1.0), (wy + 150, 6, 0.8), (wy + 220, 11, 0.6))):
        x0 = wx - 80 + ((t * sp + k * 90) % (ww + 160))
        for dx, dy, r in ((0, 0, 22), (22, -10, 26), (46, 0, 20)):
            c.drawCircle(x0 + dx * sz, y0 + dy * sz, r * sz, P("#FFFFFF"))
    c.restore()
    c.drawPath(win, P(INK, 7)); c.drawLine(wx + ww / 2, wy, wx + ww / 2, wy + wh, P(INK, 5)); c.drawLine(wx, wy + wh / 2, wx + ww, wy + wh / 2, P(INK, 5))
    ink(c, rrp(wx - 10, wy + wh - 4, ww + 20, 16, 6), "#FFFFFF", 5)
    # framed pictures between the characters' heads
    for (fx, fy, fw, fh, col, kind) in ((448, 905, 90, 110, "#FFE08A", "sun"), (552, 930, 80, 80, "#CDE7FF", "heart")):
        ink(c, rrp(fx, fy, fw, fh, 6), "#FFFFFF", 6)
        c.drawRect(skia.Rect.MakeXYWH(fx + 10, fy + 10, fw - 20, fh - 20), P(col))
        if kind == "sun":
            c.drawCircle(fx + fw / 2, fy + fh / 2 - 6, 14, P("#FF8C5A")); c.drawLine(fx + 14, fy + fh - 22, fx + fw - 14, fy + fh - 22, P("#7BD389", 6))
        else:
            hp = skia.Path(); cx, cy = fx + fw / 2, fy + fh / 2
            hp.moveTo(cx, cy + 14); hp.cubicTo(cx - 26, cy - 4, cx - 10, cy - 22, cx, cy - 8); hp.cubicTo(cx + 10, cy - 22, cx + 26, cy - 4, cx, cy + 14); hp.close()
            c.drawPath(hp, P("#FF6B6B"))
    # sofa behind the characters
    back = rrp(330, 1300, 420, 170, 40); ink(c, back, "#5BC0BE", 6)
    seat = rrp(320, 1420, 440, 90, 30); ink(c, seat, "#4AAFAD", 6)
    for ax in (300, 740):
        ink(c, rrp(ax, 1380, 60, 140, 28), "#5BC0BE", 6)
    for lx in (350, 730):
        c.drawLine(lx, 1510, lx, FLOOR, P(INK, 7))
    ink(c, rrp(372, 1330, 90, 80, 24), "#FF8C5A", 5)  # cushion
    # sleepy cat on the sofa (blinks, flicks its tail)
    cx, cy = 575, 1400
    tail = skia.Path(); sw = math.sin(t * 2.2) * 14
    tail.moveTo(cx + 46, cy + 10); tail.cubicTo(cx + 90, cy + 10, cx + 96 + sw, cy - 30, cx + 74 + sw, cy - 44)
    c.drawPath(tail, P(INK, 16)); c.drawPath(tail, P("#B0B6BE", 9))
    body = skia.Path(); body.addOval(ell(cx, cy, 58, 30)); ink(c, body, "#B0B6BE", 5)
    head = skia.Path(); head.addOval(ell(cx - 50, cy - 14, 28, 24)); ink(c, head, "#B0B6BE", 5)
    for s_ in (-1, 1):
        e = skia.Path(); e.moveTo(cx - 50 + s_ * 8, cy - 32); e.lineTo(cx - 50 + s_ * 24, cy - 52); e.lineTo(cx - 50 + s_ * 26, cy - 26); e.close()
        ink(c, e, "#B0B6BE", 4)
    awake = (t % 6.0) > 5.2
    for s_ in (-1, 1):
        ex = cx - 50 + s_ * 11
        if awake:
            c.drawCircle(ex, cy - 14, 4, P(INK))
        else:
            ep = skia.Path(); ep.moveTo(ex - 6, cy - 14); ep.quadTo(ex, cy - 9, ex + 6, cy - 14); c.drawPath(ep, P(INK, 3))
    if not awake:
        zz = (t * 0.8) % 1.0
        K.text(c, "z", cx - 10 + zz * 20, cy - 60 - zz * 40, 26 + zz * 10, "#5B6B80", K.FONT_XB, a=1 - zz)
    # side table with laptop (right, next to the lamp)
    tx = 860
    ink(c, rrp(tx, 1440, 130, 18, 6), "#C98B5A", 5)
    for lx in (tx + 14, tx + 116):
        c.drawLine(lx, 1458, lx, FLOOR, P(INK, 6))
    scr = rrp(tx + 22, 1366, 86, 62, 6); ink(c, scr, "#1F2D44", 5)
    glow = 0.55 + 0.25 * math.sin(t * 3)
    c.drawRect(skia.Rect.MakeXYWH(tx + 30, 1374, 70, 46), P("#7CF5FF", a=glow))
    ink(c, rrp(tx + 12, 1428, 106, 12, 4), "#C9CDD2", 4)


def _star(cx, cy, r1, r2, rot=0.0):
    p = skia.Path()
    for k in range(10):
        a = rot + k * math.pi / 5 - math.pi / 2; r = r1 if k % 2 == 0 else r2
        (p.moveTo if k == 0 else p.lineTo)(cx + math.cos(a) * r, cy + math.sin(a) * r)
    p.close(); return p


def _kids_room(c, t):
    """The CurioKids Club playroom: pastel wall, rainbow, bunting, window, toy shelf, teddy, rocket, foam play mat."""
    # wall: soft sky-blue with polka dots, mint wainscot
    c.drawRect(skia.Rect.MakeLTRB(-1900, -600, W + 1900, FLOOR), P("#8ED5CE"))
    for k in range(-2, 16):
        for j in range(0, 12):
            x = k * 90 + (45 if j % 2 else 0); y = 60 + j * 110
            if y < 1330: c.drawCircle(x, y, 7, P("#9EDDD6"))
    c.drawRect(skia.Rect.MakeLTRB(-1900, 1330, W + 1900, FLOOR), P("#5DB5AF"))
    c.drawLine(-600, 1330, W + 1900, 1330, P(INK, 5))
    for k in range(-4, 30):
        c.drawLine(k * 48, 1340, k * 48, FLOOR - 6, P("#54A9A3", 4))
    # floor: warm wood + foam play mat (coloured tiles)
    c.drawRect(skia.Rect.MakeLTRB(-1900, FLOOR, W + 1900, 2600), P("#5F80AA"))
    for k in range(-6, 22):
        c.drawLine(k * 110, FLOOR, k * 110 - 140, 2400, P("#56769E", 3))
    c.drawLine(-600, FLOOR, W + 1900, FLOOR, P(INK, 6))
    mat = skia.Path(); mat.moveTo(120, 1630); mat.lineTo(960, 1630); mat.lineTo(1040, 1800); mat.lineTo(40, 1800); mat.close()
    c.save(); c.clipPath(mat, doAntiAlias=True)
    cols = ("#F7A1B0", "#FFD66B", "#8ED9A0", "#8FCBF2", "#C7B3F2")
    for i in range(10):
        for j in range(2):
            x0 = 40 + i * 100; y0 = 1630 + j * 85
            c.drawRect(skia.Rect.MakeXYWH(x0 - 20 + i * 2, y0, 104, 85), P(cols[(i + j * 2) % 5]))
    c.restore(); c.drawPath(mat, P(INK, 5))
    # painted rainbow on the wall (between the characters)
    for k, col in enumerate(("#FF6B6B", "#FF9F45", "#FFD23F", "#7BD389", "#4FC3F7", "#9B7BFF")):
        r = 190 - k * 22
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(540 - r, 1250 - r, 540 + r, 1250 + r), 180, 180)
        c.drawPath(arc, P(col, 20, cap=False))
    for s_ in (-1, 1):  # little clouds at the rainbow ends
        for dx, dy, rr_ in ((-30, 0, 30), (0, -14, 36), (32, 0, 28)):
            c.drawCircle(540 + s_ * 170 + dx, 1255 + dy, rr_, P("#FFFFFF"))
        c.drawLine(540 + s_ * 170 - 60, 1268, 540 + s_ * 170 + 60, 1268, P("#E6F1FA", 6))
    # wall stars that twinkle
    for k, (x, y, r) in enumerate(((150, 870, 20), (930, 840, 18), (330, 960, 13), (740, 930, 15), (60, 1270, 12), (1030, 1250, 14))):
        tw = 0.75 + 0.25 * math.sin(t * 2.4 + k * 1.7)
        sp = _star(x, y, r * tw * 1.3, r * tw * 0.55, 0.2 * k)
        c.drawPath(sp, P("#FFD23F")); c.drawPath(sp, P(INK, 3))
    # bunting garland that sways
    pts = [(-20, 950), (270, 1000), (540, 975), (810, 1000), (1100, 950)]
    g = skia.Path(); g.moveTo(*pts[0])
    for a_, b_ in zip(pts[1::2], pts[2::2]):
        g.quadTo(a_[0], a_[1], b_[0], b_[1])
    c.drawPath(g, P(INK, 4))
    flags = ("#FF6B6B", "#FFD23F", "#4FC3F7", "#7BD389", "#C9A7FF", "#FF9F45")
    for k in range(13):
        x = 20 + k * 82; u = (x + 20) / 1120.0
        y = 950 + (50 if 0 < x < 1080 else 0) * math.sin(math.pi * (x % 540) / 540)
        sw = math.sin(t * 2 + k) * 4
        f = skia.Path(); f.moveTo(x - 26, y); f.lineTo(x + 26, y); f.lineTo(x + sw, y + 58); f.close()
        c.drawPath(f, P(flags[k % 6])); c.drawPath(f, P(INK, 4))
    # window with sun + drifting clouds (right wall)
    wx, wy, ww, wh = 870, 930, 190, 250
    win = rrp(wx, wy, ww, wh, 12)
    sky = skia.Paint(AntiAlias=True)
    sky.setShader(skia.GradientShader.MakeLinear([skia.Point(0, wy), skia.Point(0, wy + wh)], [hexc("#7FD0FF"), hexc("#E3F6FF")]))
    c.save(); c.clipPath(win, doAntiAlias=True); c.drawPath(win, sky)
    c.drawCircle(wx + 140, wy + 60, 34 + math.sin(t * 2) * 2, P("#FFD23F"))
    for k, (y0, sp_, sz) in enumerate(((wy + 120, 8, 0.9), (wy + 200, 12, 0.7))):
        x0 = wx - 80 + ((t * sp_ + k * 120) % (ww + 160))
        for dx, dy, r in ((0, 0, 22), (22, -10, 26), (46, 0, 20)):
            c.drawCircle(x0 + dx * sz, y0 + dy * sz, r * sz, P("#FFFFFF"))
    c.restore()
    c.drawPath(win, P(INK, 7)); c.drawLine(wx + ww / 2, wy, wx + ww / 2, wy + wh, P(INK, 5)); c.drawLine(wx, wy + wh / 2, wx + ww, wy + wh / 2, P(INK, 5))
    for s_ in (-1, 1):  # curtains
        cp = skia.Path(); x0 = wx - 18 if s_ < 0 else wx + ww + 18
        cp.moveTo(x0, wy - 14); cp.quadTo(x0 - s_ * 50, wy + wh * 0.5, x0 - s_ * 10, wy + wh + 20); cp.lineTo(x0 + s_ * 20, wy + wh + 20); cp.lineTo(x0 + s_ * 20, wy - 14); cp.close()
        c.drawPath(cp, P("#FF9FB5")); c.drawPath(cp, P(INK, 5))
    ink(c, rrp(wx - 30, wy - 26, ww + 60, 14, 6), "#C98B5A", 4)
    # toy shelf (cubbies) behind the middle, with ABC blocks on top
    sx, sy, sw_, sh_ = 380, 1385, 320, 175
    ink(c, rrp(sx, sy, sw_, sh_, 10), "#FFFFFF", 6)
    c.drawLine(sx + sw_ / 2, sy, sx + sw_ / 2, sy + sh_, P(INK, 5)); c.drawLine(sx, sy + sh_ / 2, sx + sw_, sy + sh_ / 2, P(INK, 5))
    for k, (bx, by, col) in enumerate(((sx + 12, sy + 12, "#FF8FA3"), (sx + sw_ / 2 + 12, sy + 12, "#7CC6FF"),
                                       (sx + 12, sy + sh_ / 2 + 12, "#7BD389"), (sx + sw_ / 2 + 12, sy + sh_ / 2 + 12, "#FFD23F"))):
        ink(c, rrp(bx, by + 20, sw_ / 2 - 24, sh_ / 2 - 38, 8), col, 4)
    for k, (ch_, col) in enumerate((("A", "#FF6B6B"), ("B", "#4FC3F7"), ("C", "#7BD389"))):
        bx = sx + 40 + k * 86; by = sy - 70
        ink(c, rrp(bx, by, 70, 70, 8), col, 5)
        K.text(c, ch_, bx + 35, by + 37, 44, "#FFFFFF", K.FONT_XB)
    # teddy bear sitting on the floor (left corner), blinks
    tx, ty = 110, 1600
    for dx, dy, r, col in ((0, -40, 62, "#C8935F"), (0, -140, 50, "#C8935F")):
        b_ = skia.Path(); b_.addOval(ell(tx + dx, ty + dy, r, r * 0.95)); ink(c, b_, col, 5)
    for s_ in (-1, 1):
        e = skia.Path(); e.addOval(ell(tx + s_ * 38, ty - 182, 18, 18)); ink(c, e, "#C8935F", 4)
        c.drawCircle(tx + s_ * 38, ty - 182, 8, P("#E9B98A"))
        ft = skia.Path(); ft.addOval(ell(tx + s_ * 46, ty + 12, 24, 18)); ink(c, ft, "#C8935F", 4)
        arm = skia.Path(); arm.addOval(ell(tx + s_ * 60, ty - 56, 18, 32)); ink(c, arm, "#C8935F", 4)
    c.drawOval(ell(tx, ty - 34, 34, 30), P("#E9B98A"))
    c.drawOval(ell(tx, ty - 124, 22, 16), P("#E9B98A")); c.drawCircle(tx, ty - 130, 6, P(INK))
    blink = (t % 4.0) > 3.85
    for s_ in (-1, 1):
        if blink: c.drawLine(tx + s_ * 18 - 5, ty - 150, tx + s_ * 18 + 5, ty - 150, P(INK, 3))
        else: c.drawCircle(tx + s_ * 18, ty - 150, 5, P(INK))
    bow = skia.Path(); bow.moveTo(tx, ty - 92); bow.lineTo(tx - 22, ty - 104); bow.lineTo(tx - 22, ty - 80); bow.close()
    bow.moveTo(tx, ty - 92); bow.lineTo(tx + 22, ty - 104); bow.lineTo(tx + 22, ty - 80); bow.close()
    c.drawPath(bow, P("#FF6B6B")); c.drawPath(bow, P(INK, 3))
    # toy rocket (right floor corner) that gently wobbles
    c.save(); c.translate(1000, FLOOR + 30); c.rotate(math.sin(t * 1.5) * 2)
    body = skia.Path(); body.moveTo(0, -190); body.cubicTo(40, -150, 42, -60, 34, 0); body.lineTo(-34, 0); body.cubicTo(-42, -60, -40, -150, 0, -190); body.close()
    ink(c, body, "#FFFFFF", 5)
    c.drawCircle(0, -110, 16, P("#7CC6FF")); c.drawCircle(0, -110, 16, P(INK, 4))
    for s_ in (-1, 1):
        fin = skia.Path(); fin.moveTo(s_ * 32, -50); fin.lineTo(s_ * 62, 6); fin.lineTo(s_ * 30, 0); fin.close(); ink(c, fin, "#FF6B6B", 4)
    nose = skia.Path(); nose.moveTo(0, -190); nose.cubicTo(18, -175, 26, -160, 28, -150); nose.lineTo(-28, -150); nose.cubicTo(-26, -160, -18, -175, 0, -190); nose.close()
    ink(c, nose, "#FF6B6B", 4)
    c.restore()
    # a ball resting on the mat
    c.drawCircle(860, 1655, 34, P("#FFD23F")); c.drawCircle(860, 1655, 34, P(INK, 5))
    bp = skia.Path(); bp.addArc(ell(860, 1655, 34, 14), 0, 180); c.drawPath(bp, P("#FF6B6B", 6))


def _props(c, t):
    if V2:
        _living_room(c, t)

    # Stronger contact shadows and restrained floor bounce make the room props
    # read as separate objects rather than flat stickers.
    def soft_shadow(x, y, rx, ry, alpha=0.26):
        p = P("#182235", a=alpha)
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
        c.drawOval(ell(x, y, rx, ry), p)

    # Cool window bounce and warm lamp bounce on the polished floor.
    cool = skia.Paint(AntiAlias=True, Color=skia.Color(164, 211, 255, 34))
    cool.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 24))
    c.drawOval(ell(250, FLOOR - 20, 190, 18), cool)
    warm = skia.Paint(AntiAlias=True, Color=skia.Color(255, 205, 92, 42))
    warm.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26))
    c.drawOval(ell(1010, FLOOR - 18, 120, 20), warm)

    soft_shadow(112, 1015, 122, 16, 0.30)  # shelf contact shadow
    soft_shadow(990, 1015, 58, 14, 0.24)  # clock wall shadow
    soft_shadow(80, FLOOR - 4, 72, 18, 0.32)  # plant pot shadow
    soft_shadow(1010, FLOOR - 4, 64, 16, 0.30)  # lamp base shadow

    # Shelf + books: each spine keeps its own shaded edge and top glint.
    for i, (w_, h_, col) in enumerate(((28, 96, "#FF6B6B"), (24, 80, "#3A86FF"), (32, 104, "#FFD23F"), (22, 72, "#7BD389"))):
        bx = 26 + sum(v for v in (32, 28, 36, 26)[:i])
        outline_rr(c, bx, 1006 - h_, w_, h_, 4, col, 4)
    outline_rr(c, 6, 1006, 210, 16, 5, "#FFFFFF", 5)
    for bx, top, width, col in ((26, 918, 28, "#FFE0E0"), (58, 926, 24, "#DCEBFF"), (86, 910, 32, "#FFF6CC"), (122, 934, 22, "#DDF8E3")):
        c.drawLine(bx + 4, top + 7, bx + width - 4, top + 7, P(col, 4, a=0.95))
        c.drawLine(bx + width - 3, top + 12, bx + width - 3, 1000, P("#17243A", 2, a=0.28))
    c.drawLine(8, 1004, 210, 1004, P("#FFFFFF", 4, a=0.9))

    # Clock face gets a cool glass gradient, rim highlight and clear hands.
    clock_fill = skia.Paint(AntiAlias=True)
    clock_fill.setShader(skia.GradientShader.MakeLinear(
        [skia.Point(950, 915), skia.Point(1030, 1005)],
        [skia.Color(255, 255, 255, 255), skia.Color(221, 232, 245, 255)]
    ))
    c.drawCircle(990, 960, 50, clock_fill)
    c.drawCircle(990, 960, 50, P(INK, 6))
    c.drawArc(skia.Rect.MakeXYWH(953, 923, 74, 74), 205, 125, False, P("#FFFFFF", 6, a=0.95))
    c.drawArc(skia.Rect.MakeXYWH(960, 930, 60, 60), 205, 125, False, P("#B8CDE3", 2, a=0.55))
    for i in range(12):
        a = i * math.pi / 6
        c.drawLine(990 + math.cos(a) * 36, 960 + math.sin(a) * 36, 990 + math.cos(a) * 42, 960 + math.sin(a) * 42, P(INK, 3))
    c.drawLine(990, 960, 990 + math.sin(t * 0.6) * 32, 960 - math.cos(t * 0.6) * 32, P(INK, 4))
    c.drawLine(990, 960, 990 + math.sin(t * 0.05 + 1) * 22, 960 - math.cos(t * 0.05 + 1) * 22, P(INK, 6))

    # Plant leaves have a light-facing edge, darker underside and visible veins.
    c.save(); c.translate(80, FLOOR)
    for k, (ang, ln) in enumerate(((-30, 250), (-8, 300), (14, 270), (36, 210), (-50, 180))):
        c.save(); c.rotate(ang + math.sin(t * 1.3 + k) * 2.5)
        lp = skia.Path(); lp.moveTo(0, -70); lp.quadTo(-40, -70 - ln * 0.5, 0, -70 - ln); lp.quadTo(40, -70 - ln * 0.5, 0, -70); lp.close()
        leaf = skia.Paint(AntiAlias=True)
        leaf.setShader(skia.GradientShader.MakeLinear(
            [skia.Point(-18, -70), skia.Point(18, -70 - ln)],
            [skia.Color(183, 239, 163, 255), skia.Color(40, 126, 68, 255)]
        ))
        c.drawPath(lp, leaf); _shade(c, lp, 0.68); c.drawPath(lp, P(INK, 5))
        c.drawLine(0, -80, 0, -60 - ln * 0.9, P("#E5FFD6", 3, a=0.92))
        c.restore()
    pot = skia.Path(); pot.moveTo(-60, -130); pot.lineTo(60, -130); pot.lineTo(46, 0); pot.lineTo(-46, 0); pot.close()
    pot_fill = skia.Paint(AntiAlias=True)
    pot_fill.setShader(skia.GradientShader.MakeLinear(
        [skia.Point(-60, -130), skia.Point(60, 0)],
        [skia.Color(255, 174, 119, 255), skia.Color(198, 73, 47, 255)]
    ))
    c.drawPath(pot, pot_fill); _shade(c, pot, 0.72); c.drawPath(pot, P(INK, 6))
    c.drawLine(-42, -118, -34, -18, P("#FFD0A8", 5, a=0.85))
    c.restore()

    # Lamp shade uses a warm gradient and a narrow specular edge.
    c.save(); c.translate(1010, FLOOR)
    c.drawLine(0, 0, 0, -520, P(INK, 8)); c.drawLine(-4, -80, -4, -490, P("#FFFFFF", 3, a=0.35))
    c.drawOval(ell(0, 0, 56, 10), P(INK))
    sh = skia.Path(); sh.moveTo(-66, -520); sh.lineTo(66, -520); sh.lineTo(40, -616); sh.lineTo(-40, -616); sh.close()
    shade = skia.Paint(AntiAlias=True)
    shade.setShader(skia.GradientShader.MakeLinear(
        [skia.Point(-66, -616), skia.Point(66, -520)],
        [skia.Color(255, 239, 153, 255), skia.Color(221, 153, 35, 255)]
    ))
    c.drawPath(sh, shade); _shade(c, sh, 0.7); c.drawPath(sh, P(INK, 6))
    c.drawLine(-46, -600, 46, -600, P("#FFF6C9", 4, a=0.9))
    c.restore()

    K.logo(c, 540, 84, 0.95 * (1.0 + (0.18 * math.sin(min(1.0, max(0.0, (t - K.LOGO_T) / 0.5)) * math.pi) if t > K.LOGO_T else 0.0)), tcol="#1D1D1F")

PANEL = os.environ.get("PANEL", "stage")  # kids look: stage (default) | cloud | book


def draw_board_frame(c, t=0.0):
    if KIDS:
        if PANEL == "stage":
            import theatre; return theatre.back(c, t)
        return {"cloud": _kids_cloud, "book": _kids_book}.get(PANEL, _kids_cloud)(c, t)
    import theme as TH
    if TH.STUDIO:
        return _studio_board(c)
    {"whiteboard": _whiteboard, "display": _display_3d}.get(BOARD_STYLE, _hanging_board)(c)


BOARD_STYLES = ("hanging", "display", "whiteboard")
# AInation board look. Default 'hanging' (owner 2026-11-10). Priority: Run-workflow option (BOARD_STYLE_RUN)
# > the episode's "board_style" field (set by episode_engine via pick_board_style) > repo variable BOARD_STYLE > hanging.
BOARD_STYLE = os.environ.get("BOARD_STYLE", "").strip().lower()
if BOARD_STYLE not in BOARD_STYLES: BOARD_STYLE = "hanging"


def pick_board_style(episode_value=None):
    """Set and return the board look for this render."""
    global BOARD_STYLE
    for v in (os.environ.get("BOARD_STYLE_RUN", ""), episode_value or ""):
        v = str(v).strip().lower()
        if v in BOARD_STYLES: BOARD_STYLE = v; break
    return BOARD_STYLE


def _whiteboard(c):
    """Classic office whiteboard: brushed aluminium frame, dark corner caps, glossy surface, magnets,
    handwritten label and a marker tray with markers + eraser (original drawing, inspired by common whiteboards)."""
    fw = 20; outer = skia.Rect.MakeXYWH(BX, BY, BW, BH)
    for off, blur, a_ in ((22, 26, 0.14), (8, 8, 0.16)):  # shadow on the wall
        sh = P("#0B1530", a=a_); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        c.save(); c.translate(off * 0.35, off); c.drawRRect(skia.RRect.MakeRectXY(outer, 12, 12), sh); c.restore()
    c.drawRRect(skia.RRect.MakeRectXY(outer, 12, 12), _lg(0, BY, 0, BY + fw, ["#F4F6F9", "#BFC6D0", "#E6EAF0"]))
    for x0, y0, x1, y1 in ((BX, BY, BX + BW, BY + fw), (BX, BY + BH - fw, BX + BW, BY + BH)):  # top/bottom rails
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), _lg(0, y0, 0, y1, ["#FAFBFC", "#C3CAD4", "#9AA3AF"], [0, 0.5, 1]))
    for x0 in (BX, BX + BW - fw):  # side rails
        c.drawRect(skia.Rect.MakeLTRB(x0, BY, x0 + fw, BY + BH), _lg(x0, 0, x0 + fw, 0, ["#FAFBFC", "#C3CAD4", "#9AA3AF"], [0, 0.5, 1]))
    surf = skia.Rect.MakeXYWH(BX + fw, BY + fw, BW - 2 * fw, BH - 2 * fw)
    c.drawRect(surf, _lg(0, surf.top(), 0, surf.bottom(), ["#FFFFFF", "#FBFCFE", "#F1F4F8"]))
    c.drawRect(surf, P("#7C8794", 2, a=0.6))
    gl = skia.Path(); gl.moveTo(surf.left() + surf.width() * 0.62, surf.top()); gl.lineTo(surf.left() + surf.width() * 0.70, surf.top())
    gl.lineTo(surf.left() + surf.width() * 0.48, surf.bottom()); gl.lineTo(surf.left() + surf.width() * 0.40, surf.bottom()); gl.close()
    c.drawPath(gl, P("#E8EEF6", a=0.55))
    for cx_, cy_ in ((BX, BY), (BX + BW, BY), (BX, BY + BH), (BX + BW, BY + BH)):  # corner caps
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx_ - 26, cy_ - 26, 52, 52), 12, 12)
        c.drawRRect(r, _lg(cx_ - 26, cy_ - 26, cx_ + 26, cy_ + 26, ["#4A4F5A", "#23262D", "#14161A"]))
        c.drawRRect(r, P("#FFFFFF", 2, a=0.18))
    for i, col in enumerate(("#FF5A5F", "#3BB273", "#8E5CC9", "#FFB400")):  # glossy magnets
        mx, my = surf.left() + 34 + i * 34, surf.top() + 28
        c.drawCircle(mx + 2, my + 4, 13, P("#000000", a=0.18)); c.drawCircle(mx, my, 13, _lg(mx, my - 13, mx, my + 13, [_mix(col, "#FFFFFF", 0.35), col, _mix(col, "#000000", 0.25)]))
        c.drawCircle(mx - 4, my - 5, 4, P("#FFFFFF", a=0.8))
    hand = skia.Typeface.MakeFromFile(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts", "Caveat-Bold.ttf"))
    f = skia.Font(hand, 40); lab = "AI explained"; w = f.measureText(lab)
    c.drawString(lab, surf.right() - w - 26, surf.top() + 42, f, P("#2563EB"))
    c.drawLine(surf.right() - w - 26, surf.top() + 50, surf.right() - 26, surf.top() + 47, P("#2563EB", 3))
    ty = BY + BH  # marker tray with markers + eraser
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(BX + 70, ty - 2, BX + BW - 70, ty + 16), 6, 6), _lg(0, ty, 0, ty + 16, ["#DCE1E8", "#9EA7B3"]))
    def marker(x, col, ang=0):
        c.save(); c.translate(x, ty - 6); c.rotate(ang)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0, -9, 110, 18), 9, 9), _lg(0, -9, 0, 9, ["#FFFFFF", "#E3E7EC"])); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0, -9, 110, 18), 9, 9), P("#8C96A3", 2))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(78, -11, 40, 22), 9, 9), P(col)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(14, -9, 40, 18), 4, 4), P(col, a=0.8))
        c.restore()
    c.save(); c.translate(BX + 120, ty - 14)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0, -14, 120, 28), 8, 8), _lg(0, -14, 0, 14, ["#FFD966", "#F2B705"]))
    c.drawRect(skia.Rect.MakeXYWH(0, 6, 120, 8), P("#3A3F47")); c.restore()
    marker(BX + 290, "#2DBE60"); marker(BX + 440, "#2563EB", -6); marker(BX + BW - 260, "#E5484D")


def _hanging_board(c):
    """Board hanging from two ceiling rods, thick dark rounded border, flat clean surface (original drawing)."""
    for x in (BX + 170, BX + BW - 170):  # rods to the ceiling
        c.drawRect(skia.Rect.MakeLTRB(x - 7, 0, x + 7, BY + 10), _lg(x - 7, 0, x + 7, 0, ["#3B4660", "#1F2A44", "#151D33"]))
    outer = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX, BY, BW, BH), 44, 44)
    sh = P("#0B1530", a=0.16); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
    c.save(); c.translate(10, 20); c.drawRRect(outer, sh); c.restore()
    c.drawRRect(outer, _lg(BX, BY, BX, BY + BH, ["#2E3A5C", "#1F2A44"]))
    m = 22; inner = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX + m, BY + m, BW - 2 * m, BH - 2 * m), 26, 26)
    c.drawRRect(inner, _lg(0, BY + m, 0, BY + BH - m, ["#FFFFFF", "#F4F7FB"]))
    ish = P("#0B1530", 10, a=0.08); ish.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6)); c.drawRRect(inner, ish)


def _lg(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], [K.hexc(h) if isinstance(h, str) else h for h in cols], pos))
    return p


def _display_3d(c):
    """AInation board as a 3D smart display on the wall: thick bevelled bezel with visible depth, deep soft shadow,
    recessed gradient screen with an inner shadow and a faint glass reflection (owner: 'add shading, make it 3D')."""
    D = 18  # thickness of the display (visible at the bottom/right)
    outer = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX, BY, BW, BH), 38, 38)
    # 1) soft contact + long shadow on the wall
    for off, blur, a_ in ((28, 34, 0.16), (10, 10, 0.18)):
        sh = P("#0B1530", a=a_); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        c.save(); c.translate(off * 0.45, off); c.drawRRect(outer, sh); c.restore()
    # 2) side/depth: the same shape pushed down-right, darker (reads as thickness)
    for k in range(D, 0, -2):
        c.save(); c.translate(k * 0.55, k); c.drawRRect(outer, P(_mix("#1A1A1E", "#050506", k / D))); c.restore()
    # 3) bezel with a top-left light / bottom-right dark gradient + bevel highlight
    c.drawRRect(outer, _lg(BX, BY, BX + BW * 0.3, BY + BH, ["#3A3A40", "#1B1B1F", "#0B0B0D"], [0, 0.45, 1]))
    hl = P("#FFFFFF", 3, a=0.28); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX + 3, BY + 3, BW - 6, BH - 6), 35, 35), hl)
    # 4) recessed screen
    m = 26; scr = skia.Rect.MakeXYWH(BX + m, BY + m, BW - 2 * m, BH - 2 * m)  # thick black bezel (owner)
    inner = skia.RRect.MakeRectXY(scr, 24, 24)
    c.drawRRect(inner, _lg(0, scr.top(), 0, scr.bottom(), ["#FFFFFF", "#F6F9FF", "#E9F0FB"], [0, 0.55, 1]))
    c.save(); c.clipRRect(inner, doAntiAlias=True)
    hb = 62  # header bar
    c.drawRect(skia.Rect.MakeXYWH(scr.left(), scr.top(), scr.width(), hb), _lg(0, scr.top(), 0, scr.top() + hb, ["#FFE89C", "#FFD54F", "#F7C531"]))
    c.drawRect(skia.Rect.MakeXYWH(scr.left(), scr.top() + hb - 3, scr.width(), 3), P("#C99A12", a=0.55))
    ish = P("#0B1530", a=0.22); ish.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9))  # inner shadow under the bar
    c.drawRect(skia.Rect.MakeXYWH(scr.left(), scr.top() + hb - 6, scr.width(), 10), ish)
    for i, col in enumerate(("#FF6B6B", "#FFD23F", "#7BD389")):  # glossy traffic-light dots
        cx_, cy_ = scr.left() + 34 + i * 30, scr.top() + hb / 2
        c.drawCircle(cx_, cy_ + 1.5, 10, P("#000000", a=0.18)); c.drawCircle(cx_, cy_, 10, P(col))
        c.drawCircle(cx_ - 3, cy_ - 3.5, 3.5, P("#FFFFFF", a=0.75))
    # faint diagonal glass reflection across the screen
    gl = skia.Path(); gl.moveTo(scr.left() + scr.width() * 0.55, scr.top()); gl.lineTo(scr.left() + scr.width() * 0.78, scr.top())
    gl.lineTo(scr.left() + scr.width() * 0.40, scr.bottom()); gl.lineTo(scr.left() + scr.width() * 0.17, scr.bottom()); gl.close()
    c.drawPath(gl, _lg(0, scr.top(), 0, scr.bottom(), [skia.Color(255, 255, 255, 46), skia.Color(255, 255, 255, 0)]))
    # top edge inner shadow of the recess
    c.drawRRect(inner, P("#0B1530", 5, a=0.10))


def _mix(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{int(int(a[i:i+2], 16) * (1 - t) + int(b[i:i+2], 16) * t):02X}" for i in (0, 2, 4))


def _kids_panel(c):
    """Big sticker-style panel with a rainbow border (no browser bar), so the content can be large."""
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX, BY, BW, BH), 46, 46)
    sh = P("#000000", a=0.12); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16))
    c.save(); c.translate(0, 14); c.drawRRect(r, sh); c.restore()
    c.drawRRect(r, P("#FFFFFF"))
    rb = skia.Paint(AntiAlias=True); rb.setStyle(skia.Paint.kStroke_Style); rb.setStrokeWidth(14)
    rb.setShader(skia.GradientShader.MakeSweep(BX + BW / 2, BY + BH / 2, [hexc(x) for x in ("#FF4D6D", "#FF9F45", "#FFD23F", "#7BD389", "#4FC3F7", "#9B7BFF", "#FF4D6D")]))
    c.drawRRect(r, rb)
    inner = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX + 7, BY + 7, BW - 14, BH - 14), 40, 40)
    c.save(); c.clipRRect(inner, doAntiAlias=True)


def _clip_inner(c, inset=10, r=40):
    inner = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX + inset, BY + inset, BW - 2 * inset, BH - 2 * inset), r, r)
    c.save(); c.clipRRect(inner, doAntiAlias=True)


def _kids_cloud(c, t):
    """Fluffy thought-cloud with little bubbles trailing down to whoever is speaking."""
    body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX, BY, BW, BH), 110, 110))
    bumps = []
    for k in range(9):  # top + bottom edges
        x = BX + 60 + k * (BW - 120) / 8
        bumps += [(x, BY + 32, 46 + 8 * (k % 2)), (x + 30, BY + BH - 22, 44 + 8 * ((k + 1) % 2))]
    for k in range(6):  # sides
        y = BY + 80 + k * (BH - 160) / 5
        bumps += [(BX + 34, y, 40 + 6 * (k % 2)), (BX + BW - 34, y + 25, 40 + 6 * ((k + 1) % 2))]
    for x, y, r in bumps:
        cp = skia.Path(); cp.addCircle(x, y, r); body = skia.Op(body, cp, skia.PathOp.kUnion_PathOp)
    sh = P("#5B8DEF", a=0.18); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
    c.save(); c.translate(0, 18); c.drawPath(body, sh); c.restore()
    fill = skia.Paint(AntiAlias=True)
    fill.setShader(skia.GradientShader.MakeLinear([skia.Point(0, BY), skia.Point(0, BY + BH)], [hexc("#FFFFFF"), hexc("#F3EEFF")]))
    c.drawPath(body, fill); c.drawPath(body, P("#6C7BD6", 7))
    # thought bubbles towards the current speaker
    sx = SPEAKER_X(t) if SPEAKER_X else 540
    for k, (dy, r) in enumerate(((BH + 70, 34), (BH + 140, 24), (BH + 195, 15))):
        x = 540 + (sx - 540) * (0.45 + 0.25 * k); y = BY + dy + math.sin(t * 2.5 + k) * 4
        c.drawCircle(x, y, r, P("#FFFFFF")); c.drawCircle(x, y, r, P("#6C7BD6", 6))
    _clip_inner(c, 4, 100)


def _kids_book(c, t):
    """Open picture book: two pages with a spine, page edges and a bookmark ribbon."""
    cov = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX - 14, BY - 10, BW + 28, BH + 34), 30, 30)
    sh = P("#000000", a=0.16); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16))
    c.save(); c.translate(0, 14); c.drawRRect(cov, sh); c.restore()
    c.drawRRect(cov, P("#E2574C")); c.drawRRect(cov, P(INK, 6))
    for k in range(3):  # page edges
        e = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX - 4 + k * 2, BY + 4 + k * 5, BW + 8 - k * 4, BH + 4), 18, 18)
        c.drawRRect(e, P("#FFF8E8")); c.drawRRect(e, P("#D9CBAA", 2))
    for side in (-1, 1):
        pg = skia.Path(); x0 = BX + BW / 2
        if side < 0:
            pg.moveTo(x0, BY + 20); pg.quadTo(BX + BW * 0.25, BY - 6, BX, BY + 6); pg.lineTo(BX, BY + BH - 6); pg.quadTo(BX + BW * 0.25, BY + BH - 20, x0, BY + BH)
        else:
            pg.moveTo(x0, BY + 20); pg.quadTo(BX + BW * 0.75, BY - 6, BX + BW, BY + 6); pg.lineTo(BX + BW, BY + BH - 6); pg.quadTo(BX + BW * 0.75, BY + BH - 20, x0, BY + BH)
        pg.close()
        f = skia.Paint(AntiAlias=True)
        f.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x0 + side * BW / 2, 0)], [hexc("#EADFC6"), hexc("#FFFDF6"), hexc("#FFFDF6")], [0, 0.12, 1]))
        c.drawPath(pg, f); c.drawPath(pg, P(INK, 5))
    c.drawLine(BX + BW / 2, BY + 22, BX + BW / 2, BY + BH - 2, P("#C9B88F", 4))
    rib = skia.Path(); rx = BX + BW - 120
    rib.moveTo(rx, BY - 10); rib.lineTo(rx + 34, BY - 10); rib.lineTo(rx + 34, BY + 70); rib.lineTo(rx + 17, BY + 54); rib.lineTo(rx, BY + 70); rib.close()
    c.drawPath(rib, P("#4FC3F7")); c.drawPath(rib, P(INK, 4))
    _clip_inner(c, 12, 18)


def draw_board_front(c, t):
    """Layer drawn after the board content (puppet-theatre curtains, valance, footlights)."""
    if KIDS and PANEL == "stage":
        import theatre; theatre.front(c, t)
