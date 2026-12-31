"""Animated explanation scenes (same file in both channels). Characters stay 2D; the board comes alive.

Board types (in episode.json "board"):
  lifecycle     {"title", "items": [{"icon","label","cue"}...]}             stages: a big 3D hero changes stage by stage
  flow          {"title", "items": [nodes 2-4], "packet": "💬"}             things travel between nodes along curved paths
  transform     {"title", "from": {"icon","label"}, "to": {"icon","label","cue"}}   A shakes, bursts, becomes B
  water_cycle   {"title", "items": 4 x {"label","cue"}}   evaporation, condensation, precipitation, collection
  plant_growth  {"title", "items": 3-5 x {"label","cue"}} seed cracks, roots, shoot, leaves, tree

Every scene draws only inside the board and uses the episode's cue words for timing.
If anything inside a scene fails, the scene is skipped for that frame (the video still renders).
"""
import math, random
import skia
try:
    from .case_study import context_parts as _case_study_context_parts, case_study_footer as _case_study_footer, CONTEXT_FONT_SIZES as _CASE_STUDY_CONTEXT_FONT_SIZES, CONTEXT_ILLUSTRATION_SCALE as _CASE_STUDY_CONTEXT_SCALE, CONTEXT_ARROW_START_X as _CASE_STUDY_ARROW_START_X, CONTEXT_ARROW_END_X as _CASE_STUDY_ARROW_END_X, CONTEXT_ILLUSTRATION_SCALE as _CASE_STUDY_CONTEXT_SCALE, CONTEXT_ARROW_START_X as _CASE_STUDY_ARROW_START_X, CONTEXT_ARROW_END_X as _CASE_STUDY_ARROW_END_X
except ImportError:  # direct execution with pipeline/ on sys.path
    from case_study import context_parts as _case_study_context_parts, case_study_footer as _case_study_footer, CONTEXT_FONT_SIZES as _CASE_STUDY_CONTEXT_FONT_SIZES, CONTEXT_ILLUSTRATION_SCALE as _CASE_STUDY_CONTEXT_SCALE, CONTEXT_ARROW_START_X as _CASE_STUDY_ARROW_START_X, CONTEXT_ARROW_END_X as _CASE_STUDY_ARROW_END_X

NAVY = "#1F2D44"


def road_scene_actor_slots(left, right, count):
    """Evenly spaced actor centres with a 110px outer inset; one actor is centred."""
    count = max(0, int(count))
    if count == 0:
        return []
    if count == 1:
        return [(left + right) / 2]
    inset = min(110.0, (right - left) / (2 * count + 1))
    span = max(0.0, right - left - 2 * inset)
    return [left + inset + span * k / (count - 1) for k in range(count)]


def road_scene_layout(left, right, road_top, road_bottom, actor_count, mode="traffic", center=None):
    """Return non-colliding actor, car and roadwork zones for a road-scene board."""
    center = (left + right) / 2 if center is None else center
    actor_y = road_top - 42
    car_y = road_bottom - 28
    if mode in ("hazards", "roadworks"):
        car_track_left = left + 132
        car_track_right = max(car_track_left + 40, center - 170)
        cone_xs = [center + 80, center + 170, center + 260]
    else:
        car_track_left = left + 132
        car_track_right = max(car_track_left + 40, right - 132)
        cone_xs = [center - 150, center, center + 150]
    cone_y = road_top + (road_bottom - road_top) * 0.70
    return {
        "actor_xs": road_scene_actor_slots(left, right, actor_count),
        "actor_y": actor_y,
        "car_y": car_y,
        "car_track_left": car_track_left,
        "car_track_right": car_track_right,
        "cone_xs": cone_xs,
        "cone_y": cone_y,
    }


def flow_label_max_width(board_width, node_spacing, padding=24):
    """Keep adjacent flow-node labels inside their own horizontal slots."""
    return max(1.0, min(board_width * 0.28, node_spacing - padding))


def _c(h, a=1.0):
    h = h.lstrip("#"); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(255 * max(0.0, min(1.0, a))))


def _p(col, a=1.0, stroke=None, blur=None):
    p = skia.Paint(AntiAlias=True, Color=_c(col, a))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def _cl(u): return max(0.0, min(1.0, u))
def _smooth(u): u = _cl(u); return u * u * (3 - 2 * u)
def _back(u, s=1.7): u = _cl(u) - 1; return u * u * ((s + 1) * u + s) + 1
def _elastic(u):
    if u <= 0: return 0.0
    if u >= 1.2: return 1.0
    return 1 - math.exp(-6 * u) * math.cos(10 * u)


def _icon(E, c, name, x, y, k, a=1.0, rot=0.0):
    fn = E.ico(name)
    if not fn or k <= 0.01 or a <= 0.01: return
    if a < 0.999: c.saveLayerAlpha(None, int(255 * a))
    else: c.save()
    c.translate(x, y); c.rotate(rot); fn(c, 0, 0, k); c.restore()


def _safe(fn):
    def run(c, t, e):
        try:
            fn(c, t, e)
        except Exception as ex:  # a scene problem must never stop the video
            if not getattr(run, "_warned", False):
                print("note: scene frame skipped:", str(ex)[:120]); run._warned = True
    return run


def _times(E, i, t0, items, gap=1.0):
    return [E.cue_t(i, it, t0 + 0.5 + k * gap) for k, it in enumerate(items)]


def _title(E, i, t0, t1, sc):
    """Optional pill title; returns the y where the scene area starts."""
    if not sc.get("title"): return E.BY + 30
    E.el(t0, t1, _safe(lambda c, t, e: E.pill(c, E.BCX, E.BY + 70, sc["title"], sc.get("color", "#FF6F61"), 44)), None, (E.BCX, E.BY + 70))
    return E.BY + 120


def _sparkles(c, x, y, t, t_burst, n=10, r=120, col="#FFD54F"):
    u = (t - t_burst) / 0.7
    if not 0 <= u <= 1: return
    for k in range(n):
        a = k * 2 * math.pi / n + 0.3
        d = r * _smooth(u); s = 16 * (1 - u) + 3
        x_, y_ = x + math.cos(a) * d, y + math.sin(a) * d
        st = skia.Path(); st.moveTo(x_, y_ - s); st.quadTo(x_, y_, x_ + s, y_); st.quadTo(x_, y_, x_, y_ + s); st.quadTo(x_, y_, x_ - s, y_); st.quadTo(x_, y_, x_, y_ - s)
        c.drawPath(st, _p(col, 1 - u))


# ------------------------------------------------------------------ lifecycle: one hero changes stage by stage
def build_lifecycle(E, i, t0, t1, sc):
    items = sc.get("items", [])[:6]; n = len(items)
    if not n: return
    top = _title(E, i, t0, t1, sc)
    times = _times(E, i, t0, items, 1.1)
    hx, hy = E.BCX, top + (E.BY + E.BH - top) * 0.36
    ty = E.BY + E.BH - 72  # timeline row
    xs = [E.BX + E.BW * (0.5 + (k - (n - 1) / 2) * min(0.2, 0.86 / max(1, n - 1)) if n > 1 else 0.5) for k in range(n)]

    def draw(c, t, e):
        cur = max([k for k in range(n) if t >= times[k]] or [-1])
        # glowing floor disc under the hero
        c.drawOval(skia.Rect.MakeXYWH(hx - 170, hy + 115, 340, 50), _p("#000000", 0.10, blur=14))
        halo = 0.5 + 0.5 * math.sin(t * 3)
        c.drawCircle(hx, hy, 150 + 6 * halo, _p("#FFF3B0", 0.55, blur=30))
        # hero: previous stage shrinks away while the new one pops in
        for k in (cur - 1, cur):
            if k < 0: continue
            if k == cur:
                u = (t - times[k]) / 0.55
                sc_ = 3.2 * _elastic(u); a = 1.0
            else:
                u = (t - times[cur]) / 0.35
                sc_ = 3.2 * (1 - _smooth(u)); a = 1 - _smooth(u)
            bob = 6 * math.sin(t * 2.2 + k)
            _icon(E, c, items[k].get("icon", "bulb"), hx, hy + bob, sc_, a, rot=2.5 * math.sin(t * 1.7))
        if cur >= 0:
            _sparkles(c, hx, hy, t, times[cur], n=12, r=190)
            lab = items[cur].get("label", "")
            a = _smooth((t - times[cur]) / 0.3)
            c.saveLayerAlpha(None, int(255 * a)); E.big_text(c, lab, hx, hy + 168, 50, NAVY, E.BW - 200, lines=1, min_size=32); c.restore()
        # timeline: path that fills as the stages arrive, small icons that light up
        x0, x1 = xs[0], xs[-1]
        c.drawLine(x0, ty, x1, ty, _p("#C9D3E3", 1, 12))
        if cur >= 0 and n > 1:
            seg = (x1 - x0) / (n - 1)
            fill = x0 + seg * cur + seg * _smooth((t - times[cur]) / 0.6) * (1 if cur < n - 1 else 0)
            c.drawLine(x0, ty, min(fill, x1), ty, _p("#2ECC71", 1, 12))
        for k in range(n):
            on = t >= times[k]
            r = 40
            c.drawCircle(xs[k], ty, r, _p("#FFFFFF")); c.drawCircle(xs[k], ty, r, _p("#2ECC71" if on else "#C9D3E3", 1, 6))
            _icon(E, c, items[k].get("icon", "bulb"), xs[k], ty, 0.95 if on else 0.8, 1.0 if on else 0.35)
    E.el(t0, t1, _safe(draw), None, (hx, hy))


# ------------------------------------------------------------------ flow: packets travel between nodes
def build_flow(E, i, t0, t1, sc):
    items = sc.get("items", [])[:4]; n = len(items)
    if n < 2: return
    top = _title(E, i, t0, t1, sc)
    times = _times(E, i, t0, items, 0.9)
    cy = top + (E.BY + E.BH - top) * 0.47
    xs = [E.BX + E.BW * (0.5 + (k - (n - 1) / 2) * ((0.62 if n > 2 else 0.5) / (n - 1))) for k in range(n)]
    label_width = flow_label_max_width(E.BW, xs[1] - xs[0])
    packet = sc.get("packet", "💬")

    def arc(k, u):  # point on the curved path from node k to k+1
        x0, x1 = xs[k], xs[k + 1]; xm = (x0 + x1) / 2; lift = 120 if k % 2 == 0 else -120
        x = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * xm + u * u * x1
        y = (1 - u) ** 2 * cy + 2 * (1 - u) * u * (cy - lift) + u * u * cy
        return x, y

    def draw(c, t, e):
        for k in range(n - 1):  # paths appear when the next node arrives
            if t < times[k + 1] - 0.3: continue
            grow = _smooth((t - times[k + 1] + 0.3) / 0.5)
            pth = skia.Path(); pth.moveTo(*arc(k, 0))
            for s in range(1, 31):
                u = s / 30 * grow; pth.lineTo(*arc(k, u))
            c.drawPath(pth, _p("#B0BED6", 1, 8))
            # dashes moving along the path = direction
            for d in range(6):
                u = ((t * 0.5 + d / 6) % 1.0) * grow
                x, y = arc(k, u); c.drawCircle(x, y, 6, _p("#7E8FB0"))
        for k in range(n):  # nodes
            if t < times[k]: continue
            a = _back((t - times[k]) / 0.4)
            pulse = 0
            for j in range(k):  # a packet arriving makes the node pulse
                pass
            last_arrival = None
            if k > 0 and t > times[k] + 0.6:
                ph = ((t - times[k] - 0.6) * 0.55) % 1.0
                if ph > 0.92: last_arrival = (ph - 0.92) / 0.08
            pulse = 1 + (0.12 * math.sin(last_arrival * math.pi) if last_arrival is not None else 0)
            r = 78 * a * pulse
            c.drawCircle(xs[k], cy + 8, r, _p("#000000", 0.12, blur=8))
            c.drawCircle(xs[k], cy, r, _p("#FFFFFF")); c.drawCircle(xs[k], cy, r, _p("#2F6BFF" if _studio() else ["#0A84FF", "#E91E63", "#2ECC71", "#FF9F0A"][k % 4], 1, 7))
            _icon(E, c, items[k].get("icon", "bulb"), xs[k], cy, 1.6 * a)
            E.big_text(c, items[k].get("label", ""), xs[k], cy + 128, 36, NAVY, label_width, lines=2, min_size=26)
        if t > times[-1] + 0.6:  # packets keep travelling once everything is shown
            for k in range(n - 1):
                u = ((t - times[-1] - 0.6) * 0.55 - k * 0.5) % 1.0
                x, y = arc(k, _smooth(u))
                _icon(E, c, packet, x, y, 0.9, 1.0, rot=10 * math.sin(t * 4))
    E.el(t0, t1, _safe(draw), None, (E.BCX, cy))


# ------------------------------------------------------------------ transform: A becomes B
def build_transform(E, i, t0, t1, sc):
    A, B = sc.get("from", {}), sc.get("to", {})
    top = _title(E, i, t0, t1, sc)
    E.cue_t(i, A, t0 + 0.3)  # (registers the cue for the camera)
    tA = t0 + 0.3; tB = max(E.cue_t(i, B, t0 + 1.9), tA + 0.9)  # 'before' is on screen at once; the change happens on B's cue
    cx, cy = E.BCX, top + (E.BY + E.BH - top) * 0.45
    rnd = random.Random(7)
    bits = [(rnd.uniform(0, 2 * math.pi), rnd.uniform(80, 240), rnd.choice(["#FFD54F", "#FF6F61", "#4FC3F7", "#2ECC71"])) for _ in range(22)]

    def draw(c, t, e):
        if t < tB:  # A: appears, then shakes more and more just before the change
            a = _back((t - tA) / 0.45)
            shake = max(0.0, 1 - (tB - t) / 0.8) * 9 * math.sin(t * 55)
            _icon(E, c, A.get("icon", "bulb"), cx + shake, cy, 3.4 * a, 1.0, rot=shake)
            E.big_text(c, A.get("label", ""), cx, cy + 180, 46, NAVY, E.BW - 220, lines=1, min_size=30)
        else:
            u = (t - tB) / 0.6
            for ang, d, col in bits:  # burst
                if u < 1:
                    r = d * _smooth(u); c.drawCircle(cx + math.cos(ang) * r, cy + math.sin(ang) * r, 12 * (1 - u) + 2, _p(col, 1 - u))
            _icon(E, c, B.get("icon", "bulb"), cx, cy + 5 * math.sin(t * 2), 3.4 * _elastic((t - tB) / 0.6), 1.0)
            a = _smooth((t - tB - 0.2) / 0.3)
            c.saveLayerAlpha(None, int(255 * a)); E.big_text(c, B.get("label", ""), cx, cy + 180, 50, "#E91E63", E.BW - 220, lines=1, min_size=30); c.restore()
            _sparkles(c, cx, cy, t, tB + 0.1, n=10, r=200)
    E.el(tA, t1, _safe(draw), None, (cx, cy))


# ------------------------------------------------------------------ water cycle (illustrated)
def build_water_cycle(E, i, t0, t1, sc):
    items = (sc.get("items") or [{"label": "Evaporation"}, {"label": "Condensation"}, {"label": "Precipitation"}, {"label": "Collection"}])[:4]
    top = _title(E, i, t0, t1, sc)
    times = _times(E, i, t0, items, 1.4)
    L, R, T, B = E.BX + 20, E.BX + E.BW - 20, top + 10, E.BY + E.BH - 20
    W, H = R - L, B - T
    sea_y = T + H * 0.72
    sx, sy = L + W * 0.16, T + H * 0.18           # sun
    cx_, cy_ = L + W * 0.64, T + H * 0.20         # cloud
    rnd = random.Random(3)
    vap = [(rnd.uniform(L + W * 0.25, L + W * 0.55), rnd.uniform(0, 1)) for _ in range(14)]
    drops = [(rnd.uniform(cx_ - 120, cx_ + 120), rnd.uniform(0, 1)) for _ in range(18)]
    lab_pos = [(L + W * 0.40, T + H * 0.46), (cx_, cy_ - 105), (cx_ + 175, T + H * 0.47), (L + W * 0.80, sea_y + 70)]

    def draw(c, t, e):
        shown = [t >= tt for tt in times]
        c.save(); c.clipRect(skia.Rect.MakeLTRB(L, T, R, B))
        sky = skia.Paint(AntiAlias=True)
        sky.setShader(skia.GradientShader.MakeLinear([(0, T), (0, sea_y)], [_c("#BFE6FF"), _c("#EAF7FF")]))
        c.drawRect(skia.Rect.MakeLTRB(L, T, R, sea_y), sky)
        # mountain + river on the right
        m = skia.Path(); m.moveTo(L + W * 0.55, sea_y); m.lineTo(L + W * 0.78, T + H * 0.40); m.lineTo(R + 40, sea_y); m.close()
        c.drawPath(m, _p("#8BC34A")); s_ = skia.Path(); s_.moveTo(L + W * 0.72, T + H * 0.47); s_.lineTo(L + W * 0.78, T + H * 0.40); s_.lineTo(L + W * 0.84, T + H * 0.47); s_.close(); c.drawPath(s_, _p("#FFFFFF"))
        riv = skia.Path(); riv.moveTo(L + W * 0.80, T + H * 0.50); riv.cubicTo(L + W * 0.70, T + H * 0.58, L + W * 0.78, T + H * 0.64, L + W * 0.58, sea_y + 4)
        c.drawPath(riv, _p("#4FC3F7", 1, 16))
        if shown[3]:  # water flows back down the river
            for d in range(5):
                u = (t * 0.45 + d / 5) % 1
                mx = skia.PathMeasure(riv, False); pos, _ = mx.getPosTan(mx.getLength() * u)
                c.drawCircle(pos.x(), pos.y(), 7, _p("#FFFFFF", 0.9))
        # sea with moving waves
        sea = skia.Path(); sea.moveTo(L, sea_y)
        for k in range(0, int(W) + 20, 20):
            sea.lineTo(L + k, sea_y + 8 * math.sin(k / 40 + t * 2.5))
        sea.lineTo(R, B); sea.lineTo(L, B); sea.close()
        sp = skia.Paint(AntiAlias=True); sp.setShader(skia.GradientShader.MakeLinear([(0, sea_y), (0, B)], [_c("#29B6F6"), _c("#0277BD")]))
        c.drawPath(sea, sp)
        # sun (heat rays pulse while evaporating)
        glow = 0.5 + 0.5 * math.sin(t * 3)
        c.drawCircle(sx, sy, 95 + 10 * glow, _p("#FFE082", 0.6, blur=25))
        _icon(E, c, "☀️", sx, sy, 2.3, 1.0, rot=t * 8)
        if shown[0]:  # vapour rises from the sea
            for x0, ph in vap:
                u = (t * 0.35 + ph) % 1.0
                x = x0 + 18 * math.sin(u * 6 + ph * 6); y = sea_y - u * (sea_y - cy_ - 40)
                c.drawCircle(x, y, 10 + 8 * u, _p("#FFFFFF", 0.75 * (1 - u)))
        # cloud gathers during condensation, darkens before rain
        if shown[1]:
            g = _smooth((t - times[1]) / 1.2)
            dark = _smooth((t - times[2]) / 0.6) if shown[2] else 0
            _icon(E, c, "☁️" if not dark else "🌧️", cx_ + 10 * math.sin(t * 0.8), cy_, 1.2 + 1.8 * g, 0.4 + 0.6 * g)
        if shown[2]:  # rain falls on the mountain
            for x0, ph in drops:
                u = (t * 1.1 + ph) % 1.0
                y = cy_ + 70 + u * (sea_y - cy_ - 60); x = x0 - 25 * u
                c.drawLine(x, y, x - 6, y + 22, _p("#0288D1", 0.85, 5))
        c.restore()
        for k, it in enumerate(items):  # stage labels appear on cue, the newest one bounces
            if not shown[k]: continue
            a = _back((t - times[k]) / 0.4)
            x, y = lab_pos[k]
            c.save(); c.translate(x, y); c.scale(a, a)
            E.pill(c, 0, 0, f"{k + 1}  {it.get('label', '')}", ["#FF7043", "#7E57C2", "#0288D1", "#2E7D32"][k], 30)
            c.restore()
    E.el(t0, t1, _safe(draw), None, (E.BCX, E.BCY))


# ------------------------------------------------------------------ plant growth (soil cross-section)
def build_plant_growth(E, i, t0, t1, sc):
    items = (sc.get("items") or [{"label": "Seed"}, {"label": "Roots"}, {"label": "Shoot"}, {"label": "Leaves"}, {"label": "Tree"}])[:5]
    n = len(items)
    top = _title(E, i, t0, t1, sc)
    times = _times(E, i, t0, items, 1.3)
    L, R, T, B = E.BX + 20, E.BX + E.BW - 20, top + 10, E.BY + E.BH - 20
    W, H = R - L, B - T
    gy = T + H * 0.58  # ground line
    px = L + W * 0.5

    def stage(k): return _smooth((t_now[0] - times[k]) / 1.1) if k < n and t_now[0] >= times[k] else 0.0
    t_now = [0.0]

    def draw(c, t, e):
        t_now[0] = t
        c.save(); c.clipRect(skia.Rect.MakeLTRB(L, T, R, B))
        sky = skia.Paint(AntiAlias=True); sky.setShader(skia.GradientShader.MakeLinear([(0, T), (0, gy)], [_c("#C8ECFF"), _c("#F2FBFF")]))
        c.drawRect(skia.Rect.MakeLTRB(L, T, R, gy), sky)
        soil = skia.Paint(AntiAlias=True); soil.setShader(skia.GradientShader.MakeLinear([(0, gy), (0, B)], [_c("#8D6E63"), _c("#5D4037")]))
        c.drawRect(skia.Rect.MakeLTRB(L, gy, R, B), soil)
        c.drawRect(skia.Rect.MakeLTRB(L, gy - 8, R, gy + 6), _p("#7CB342"))
        rnd = random.Random(5)
        for _ in range(26): c.drawCircle(rnd.uniform(L, R), rnd.uniform(gy + 20, B), rnd.uniform(3, 7), _p("#4E342E", 0.6))
        _icon(E, c, "☀️", R - 110, T + 90, 1.8, 1.0, rot=t * 6)
        s0, s1, s2, s3, s4 = (stage(k) for k in range(5))
        sy = gy + 70
        # 1 seed: wobbles, then cracks
        seed_a = 1.0 - 0.6 * s2
        _icon(E, c, "🌰", px, sy, 2.0 * (0.6 + 0.4 * _back((t - times[0]) / 0.5)) if t >= times[0] else 0, seed_a, rot=6 * math.sin(t * 4) * (1 - s1))
        # 2 roots grow down and sideways
        if s1 > 0:
            for ang, ln in ((-25, 170), (0, 210), (25, 170), (-55, 110), (55, 110)):
                a = math.radians(90 + ang)
                ex, ey = px + math.cos(a) * ln * s1, sy + math.sin(a) * ln * s1
                pth = skia.Path(); pth.moveTo(px, sy + 10); pth.quadTo(px + math.cos(a) * ln * 0.4 * s1 + 12, sy + math.sin(a) * ln * 0.5 * s1, ex, ey)
                c.drawPath(pth, _p("#F5E6C8", 1, 7))
        # 3 shoot grows up, 4 leaves open
        stem_top = sy - (sy - (gy - H * 0.36)) * s2 - (H * 0.10) * s4
        if s2 > 0:
            stem = skia.Path(); stem.moveTo(px, sy - 10); stem.cubicTo(px - 18, sy - 80, px + 18, (sy + stem_top) / 2, px, stem_top)
            c.drawPath(stem, _p("#43A047", 1, 14 + 22 * s4))
        if s3 > 0:
            for side in (-1, 1):
                for j, f in enumerate((0.55, 0.85)):
                    yy = sy - (sy - stem_top) * f
                    c.save(); c.translate(px, yy); c.rotate(side * (55 - 25 * s3) + 5 * math.sin(t * 2 + j)); c.scale(side * s3 * 1.45, s3 * 1.45)
                    leaf = skia.Path(); leaf.moveTo(0, 0); leaf.quadTo(40, -38, 95, -8); leaf.quadTo(45, 18, 0, 0)
                    c.drawPath(leaf, _p("#66BB6A")); c.drawPath(leaf, _p("#2E7D32", 1, 3)); c.restore()
        if s4 > 0:  # 5 tree crown appears
            _icon(E, c, "🌳", px, stem_top - 40, 4.2 * _elastic((t - times[4]) / 0.9) if n > 4 else 0, 1.0, rot=2 * math.sin(t * 1.5))
        c.restore()
        cur = max([k for k in range(n) if t >= times[k]] or [-1])
        if cur >= 0:  # current stage name, big and clear
            a = _back((t - times[cur]) / 0.4)
            c.save(); c.translate(L + 190, T + 70); c.scale(a, a)
            E.pill(c, 0, 0, f"{cur + 1}. {items[cur].get('label', '')}", "#2E7D32", 36); c.restore()
            _sparkles(c, px, stem_top if cur >= 2 else sy, t, times[cur], n=8, r=110, col="#FFF59D")
    E.el(t0, t1, _safe(draw), None, (px, gy))




# ------------------------------------------------------------------ road_scene: topic-specific road visuals, not generic yes/no marks
def build_road_scene(E, i, t0, t1, sc):
    """Road scene with separated detection, car and roadwork zones."""
    items = sc.get("items", [])[:4]
    if not items: return
    top = _title(E, i, t0, t1, sc) + 4
    times = _times(E, i, t0, items, 0.9)
    L, R = E.BX + 42, E.BX + E.BW - 42
    road_top = top + (E.BY + E.BH - top) * 0.36
    road_bottom = E.BY + E.BH - 62
    road_height = road_bottom - road_top
    road_mid = (road_top + road_bottom) / 2
    mode = sc.get("mode", "traffic")
    layout = road_scene_layout(L + 12, R - 12, road_top, road_bottom, max(0, len(items) - 1), mode, E.BCX)

    def draw(c, t, e):
        # Environment: expanded sky band accommodates the upper detection strip.
        sky = skia.Paint(AntiAlias=True)
        sky.setShader(skia.GradientShader.MakeLinear(
            [(0, road_top - 150), (0, road_top + 125)],
            [_c("#D8EEFF"), _c("#F7FBFF")]
        ))
        c.drawRect(skia.Rect.MakeLTRB(L, road_top - 150, R, road_top + 125), sky)
        verge = skia.Paint(AntiAlias=True)
        verge.setShader(skia.GradientShader.MakeLinear(
            [(0, road_top + 76), (0, road_bottom)],
            [_c("#C7DEBD"), _c("#E7F0D9")]
        ))
        c.drawRect(skia.Rect.MakeLTRB(L, road_top + 76, R, road_bottom), verge)
        road = skia.Paint(AntiAlias=True)
        road.setShader(skia.GradientShader.MakeLinear(
            [(0, road_top + 120), (0, road_bottom + 36)],
            [_c("#697586"), _c("#303B4A"), _c("#202B39")]
        ))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(L, road_top + 120, R, road_bottom + 36), 24, 24), road)
        # A restrained satin highlight gives the asphalt a lit surface without
        # turning it into a wet mirror in every weather condition.
        c.drawLine(L + 30, road_top + 137, R - 30, road_top + 137, _p("#DCE7F4", 0.18, 3, blur=5))
        c.drawLine(L + 10, road_top + 128, R - 10, road_top + 128, _p("#FFFFFF", 0.85, 7))
        c.drawLine(L + 10, road_bottom + 24, R - 10, road_bottom + 24, _p("#FFFFFF", 0.85, 7))
        dash_y = road_mid + 72
        offset = (t * 105) % 150
        x = L - 150 + offset
        while x < R:
            c.drawRRect(_rr(x, dash_y, 72, 12, 6), _p("#FDE68A"))
            x += 150

        # The car stays in a defined track. In roadworks/hazard scenes it uses
        # the left lane, leaving the obstacle lane visually clear on the right.
        track_span = max(40.0, layout["car_track_right"] - layout["car_track_left"])
        car_x = layout["car_track_left"] + ((t - t0) * 52) % track_span
        car_y = layout["car_y"] - 62
        # Soft contact shadow anchors the vehicle to the road.
        c.drawOval(skia.Rect.MakeXYWH(car_x - 120, car_y + 38, 240, 28), _p("#101827", 0.38, blur=16))
        # Subtle, vertically compressed body/window reflection beneath the car.
        # It is intentionally faint so it reads as road sheen, not a second car.
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(L + 4, road_top + 120, R - 4, road_bottom + 34))
        c.drawRRect(_rr(car_x - 86, car_y + 76, 172, 22, 10), _p("#A9C9E8", 0.15, blur=9))
        c.drawRRect(_rr(car_x - 43, car_y + 72, 86, 12, 7), _p("#D9E9F7", 0.10, blur=7))
        c.drawLine(car_x - 72, car_y + 104, car_x + 66, car_y + 104, _p("#DCEBFA", 0.10, 3, blur=5))
        c.restore()
        body = skia.Paint(AntiAlias=True)
        body.setShader(skia.GradientShader.MakeLinear(
            [(car_x, car_y - 44), (car_x, car_y + 42)],
            [_c("#64B5F6"), _c("#1257A5")]
        ))
        c.drawRRect(_rr(car_x - 105, car_y - 42, 210, 82, 24), body)
        # Clear-coat highlight and shaded lower sill add dimensionality.
        c.drawRRect(_rr(car_x - 82, car_y - 34, 164, 7, 4), _p("#EAF6FF", 0.48, blur=4))
        c.drawRRect(_rr(car_x - 92, car_y + 22, 184, 15, 7), _p("#0C3768", 0.32))
        c.drawRRect(_rr(car_x - 55, car_y - 88, 116, 58, 22), _p("#5C9CCB"))
        c.drawRRect(_rr(car_x - 50, car_y - 83, 106, 48, 17), _p("#A9D7F4"))
        c.drawRRect(_rr(car_x - 42, car_y - 78, 40, 38, 10), _p("#DFF3FF"))
        c.drawRRect(_rr(car_x + 8, car_y - 78, 40, 38, 10), _p("#DFF3FF"))
        for wx in (car_x - 66, car_x + 66):
            c.drawCircle(wx, car_y + 39, 22, _p("#202938"))
            c.drawCircle(wx, car_y + 39, 10, _p("#CBD5E1"))

        cur = max([k for k in range(len(items)) if t >= times[k]] or [-1])
        if mode == "traffic":
            # The tracking box hugs the vehicle; its top edge stays below the
            # actor labels, avoiding the previous bike/car detector collision.
            if t >= times[0]:
                c.drawRRect(_rr(car_x - 118, car_y - 95, 236, 160, 18), _p("#22C55E", 0.95, 5))
                E.pill(c, car_x, car_y - 120, items[0].get("label", "Cars"), "#167D55", 28)

            # People, bikes and signs are smaller and live entirely in the
            # upper strip, well above the moving vehicle's tracking rectangle.
            upper_items = items[1:]
            for k, (item, ax) in enumerate(zip(upper_items, layout["actor_xs"]), start=1):
                if t < times[k]: continue
                u = _back((t - times[k]) / 0.4)
                _icon(E, c, item.get("icon", ("🚶", "🚲", "🚦")[min(k - 1, 2)]), ax, layout["actor_y"], 0.95 * u)
                c.drawRRect(_rr(ax - 48, layout["actor_y"] - 45, 96, 90, 14), _p("#22C55E", 0.92, 4))
                E.pill(c, ax, layout["actor_y"] + 70, item.get("label", ""), "#167D55", 26)
        else:
            # Hazard cues share a compact status card. Cones sit in the right
            # lane while the vehicle remains in the left lane.
            if mode in ("rain", "hazards") and (mode == "rain" or cur == 0):
                for k in range(34):
                    rx = L + ((k * 97 + t * (95 + (k % 4) * 12)) % (R - L))
                    ry = road_top - 18 + ((k * 43 + t * 170) % (road_height + 35))
                    c.drawLine(rx, ry, rx - 13, ry + 28, _p("#3B82F6", 0.65, 4))
                c.drawRRect(_rr(L + 18, road_top + 18, 210, 60, 18), _p("#2563EB", 0.92))
                E.big_text(c, "HEAVY RAIN", L + 123, road_top + 48, 30, "#FFFFFF", 190, lines=1, min_size=22)

            if mode in ("roadworks", "hazards") and (mode == "roadworks" or cur == 1):
                for cx in layout["cone_xs"]:
                    cy = layout["cone_y"]
                    tri = skia.Path()
                    tri.moveTo(cx, cy - 42)
                    tri.lineTo(cx - 32, cy + 34)
                    tri.lineTo(cx + 32, cy + 34)
                    tri.close()
                    c.drawPath(tri, _p("#F97316"))
                    c.drawLine(cx - 22, cy + 8, cx + 22, cy + 8, _p("#FFFFFF", 1, 7))
                c.drawRRect(_rr(E.BCX - 120, road_top + 16, 240, 62, 14), _p("#F97316"))
                E.big_text(c, "ROAD WORKS", E.BCX, road_top + 47, 30, "#FFFFFF", 220, lines=1, min_size=22)

            if mode == "hazards" and cur >= 2:
                _icon(E, c, "⚠️", R - 135, road_top + 48, 1.65, 1.0, rot=4 * math.sin(t * 4))
                E.pill(c, R - 135, road_top + 112, items[2].get("label", "Unexpected hazards"), "#D35400", 28)

            if mode in ("rain", "hazards") and (mode == "rain" or cur == 0):
                c.drawOval(skia.Rect.MakeXYWH(L + 70, road_bottom - 52, 190, 22), _p("#93C5FD", 0.55, blur=8))
                c.drawOval(skia.Rect.MakeXYWH(R - 280, road_bottom - 42, 210, 18), _p("#93C5FD", 0.50, blur=8))

    E.el(t0, t1, _safe(draw), None, (E.BCX, road_mid))

BUILDERS = {"lifecycle": build_lifecycle, "flow": build_flow, "transform": build_transform,
            "water_cycle": build_water_cycle, "plant_growth": build_plant_growth, "road_scene": build_road_scene}


# ------------------------------------------------------------------ list designs (lighter alternatives to the full-width rows)
TINTS = ["#FFF4CC", "#DFF3FF", "#FFE3EE", "#E3F7E8", "#EFE6FF"]
ACC = ["#F5A623", "#0A84FF", "#E91E63", "#2ECC71", "#7E57C2"]


def _rr(x, y, w, h, r): return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def _studio():
    import os
    return os.environ.get("THEME", "classic").strip().lower() in ("studio_light", "studio_dark", "studio_open")


def _card(c, x, y, w, h, fill, a=1.0, r=36):
    c.drawRRect(_rr(x, y + 10, w, h, r), _p("#1F2D44", 0.08 * a, blur=16))
    if _studio():  # clean look: white card, hairline border, no pastel fill
        c.drawRRect(_rr(x, y, w, h, r), _p("#FFFFFF", a)); c.drawRRect(_rr(x, y, w, h, r), _p("#E3E8F0", a, 3)); return
    c.drawRRect(_rr(x, y, w, h, r), _p(fill, a))


def _label(E, c, s, x, y, size, maxw, col=NAVY, a=1.0, lines=2):
    if a < 0.999: c.saveLayerAlpha(None, int(255 * a))
    else: c.save()
    E.big_text(c, s, x, y, size, col, maxw, tf=getattr(E.K, "FONT_SB", None) or E.K.FONT_XB, lines=lines, min_size=24)
    c.restore()


def build_tiles(E, i, t0, t1, sc, marks=False):
    """Airy tiles in a row (1-4): big 3D icon + short label; each pops in on its cue.
    Checklists: an item without its own icon shows a 3D tick/cross; with an icon it gets a tick/cross badge."""
    key = "rows" if sc.get("rows") else "items"
    items = sc.get(key, [])[:4]; n = len(items)
    if not n: return
    top = _title(E, i, t0, t1, sc) + 10
    times = _times(E, i, t0, items, 0.8)
    gap = 30; w = min(320, (E.BW - 90 - gap * (n - 1)) / n); h = min(440, E.BY + E.BH - top - 45)
    x0 = E.BCX - (n * w + (n - 1) * gap) / 2; y0 = top + (E.BY + E.BH - top - h) / 2
    for k, it in enumerate(items):
        x = x0 + k * (w + gap)
        ok = it.get("ok", True)
        icon = it.get("icon") or (("✅" if ok else "❌") if marks else "💡")
        def f(c, t, e, k=k, it=it, x=x, ok=ok, icon=icon):
            u = _back((t - times[k]) / 0.45); a = _smooth((t - times[k]) / 0.25)
            c.save(); c.translate(x + w / 2, y0 + h / 2 + 40 * (1 - u)); c.scale(0.9 + 0.1 * u, 0.9 + 0.1 * u); c.translate(-(x + w / 2), -(y0 + h / 2))
            _card(c, x, y0, w, h, TINTS[k % 5], a)
            _icon(E, c, icon, x + w / 2, y0 + h * 0.37 + 5 * math.sin(t * 2 + k), min(2.7, w / 95), a)
            if marks and it.get("icon"):  # tick / cross badge on the tile
                b = _back((t - times[k] - 0.25) / 0.35)
                _icon(E, c, "✅" if ok else "❌", x + w - 38, y0 + 38, 0.8 * b, a)
            _label(E, c, it.get("label") or it.get("text", ""), x + w / 2, y0 + h * 0.78, 42, w - 36, a=a)
            c.restore()
        E.el(times[k], t1, _safe(f), None, (x + w / 2, y0 + h / 2))


def build_timeline(E, i, t0, t1, sc):
    """C: slim numbered timeline; the item being spoken is highlighted, the others fade back."""
    items = sc.get("items", [])[:5]; n = len(items)
    if not n: return
    top = _title(E, i, t0, t1, sc) + 10
    times = _times(E, i, t0, items, 0.9)
    gy = (E.BY + E.BH - top - 40) / n; lx = E.BX + 150
    def draw(c, t, e):
        cur = max([k for k in range(n) if t >= times[k]] or [-1])
        y_first, y_last = top + gy * 0.5, top + gy * (n - 0.5)
        c.drawLine(lx, y_first, lx, y_last, _p("#DCE3EE", 1, 6))
        if cur >= 0: c.drawLine(lx, y_first, lx, top + gy * (cur + 0.5) * 1.0, _p(ACC[1], 1, 6))
        for k, it in enumerate(items):
            if t < times[k] - 0.05: continue
            y = top + gy * (k + 0.5); act = k == cur
            a = 1.0 if act else 0.45
            u = _back((t - times[k]) / 0.4)
            if act:
                c.drawRRect(_rr(lx + 60, y - gy * 0.40, E.BX + E.BW - 70 - lx - 60, gy * 0.80, 30), _p("#F3F7FF"))
            c.drawCircle(lx, y, 26 * u, _p(ACC[1] if t >= times[k] else "#DCE3EE"))
            E.big_text(c, str(k + 1), lx, y, 30, "#FFFFFF", 40, lines=1, min_size=20)
            _icon(E, c, it.get("icon", "bulb"), lx + 120, y, (1.35 if act else 1.1) * u, a)
            c.save(); c.translate(lx + 190, 0)
            if a < 1: c.saveLayerAlpha(None, int(255 * a))
            E.big_text(c, it.get("label") or it.get("text", ""), 0, y, 42 if act else 38, NAVY, E.BX + E.BW - lx - 290, align="l", lines=1, min_size=26) if "align" in E.big_text.__code__.co_varnames else E.K.text(c, it.get("label") or it.get("text", ""), 0, y, 42 if act else 38, NAVY, E.K.FONT_XB, "l")
            if a < 1: c.restore()
            c.restore()
    E.el(t0, t1, _safe(draw), None, (E.BCX, E.BCY))



def build_tokens(E, i, t0, t1, sc):
    """Animate text becoming subword tokens; preserve the existing AInation board style."""
    mode = sc.get("mode", "chunks")
    top = _title(E, i, t0, t1, sc) + 34
    start = E.cue_t(i, sc, t0 + 0.35)
    cy = top + (E.BY + E.BH - top) * 0.43

    def card(c, x, y, w, h, label, active=False, detail=None):
        fill = "#DCEBFF" if active else "#F1F4F8"
        edge = "#2878E8" if active else "#CBD5E1"
        c.drawRRect(_rr(x, y - h / 2, w, h, 24), _p("#1F2D44", 0.08, blur=9))
        c.drawRRect(_rr(x, y - h / 2, w, h, 24), _p(fill, 1))
        c.drawRRect(_rr(x, y - h / 2, w, h, 24), _p(edge, 1, 5 if active else 2))
        E.big_text(c, label, x + w / 2, y - (12 if detail else 0), 48, NAVY, w - 24, lines=1, min_size=28)
        if detail:
            E.big_text(c, detail, x + w / 2, y + 43, 25, "#53657D", w - 20, lines=1, min_size=20)

    if mode == "split":
        source = sc.get("source", "playing")
        parts = sc.get("parts", ["play", "ing"])[:2]
        split_at = E.cue_t(i, {"cue": "split"}, start + 0.72)
        part_at = E.cue_t(i, {"cue": "play"}, split_at + 0.48)
        def draw(c, t, e):
            whole_w = min(500, E.BW - 140)
            if t < split_at:
                u = _back((t - start) / 0.28)
                card(c, E.BCX - whole_w / 2, cy, whole_w, 150, source, True)
                E.big_text(c, "ONE WORD", E.BCX, cy + 118, 30, "#53657D", E.BW - 100, lines=1)
            else:
                u = _smooth((t - split_at) / 0.42)
                gap, w, h = 30, min(300, (E.BW - 150) / 2), 150
                total = 2 * w + gap
                x0 = E.BCX - total / 2
                # The single word gives way to two clearly separated subword pieces.
                card(c, x0, cy, w, h, parts[0], True)
                card(c, x0 + w + gap, cy, w, h, parts[1], True)
                c.drawLine(x0 + w + 4, cy, x0 + w + gap - 4, cy, _p("#2878E8", 1, 6))
                E.big_text(c, "ONE WORD  →  TWO PIECES", E.BCX, cy + 125, 30, "#53657D", E.BW - 80, lines=1, min_size=24)
        E.el(t0, t1, _safe(draw), None, (E.BCX, cy))
        return

    if mode == "ids":
        parts = sc.get("parts", ["play", "ing"])[:2]
        ids = sc.get("ids", ["ID 01*", "ID 02*"])[:2]
        gap, w, h = 30, min(300, (E.BW - 150) / 2), 170
        x0 = E.BCX - (2 * w + gap) / 2
        def draw(c, t, e):
            for k in range(2):
                card(c, x0 + k * (w + gap), cy - 18, w, h, parts[k], True, ids[k])
            E.big_text(c, "* ILLUSTRATIVE IDS", E.BCX, cy + 150, 27, "#53657D", E.BW - 80, lines=1, min_size=22)
        E.el(t0, t1, _safe(draw), None, (E.BCX, cy))
        return

    if mode == "sequence":
        parts = sc.get("parts", ["play", "ing"])[:6]
        n = len(parts)
        gap = 22
        w = min(245, (E.BW - 100 - gap * (n - 1)) / max(1, n))
        x0 = E.BCX - (n * w + (n - 1) * gap) / 2
        times = [start + k * 0.38 for k in range(n)]
        def draw(c, t, e):
            current = max([k for k in range(n) if t >= times[k]] or [-1])
            for k, part in enumerate(parts):
                if k > current: continue
                x = x0 + k * (w + gap)
                card(c, x, cy, w, 142, part, k == current)
                if k < current:
                    E.big_text(c, "→", x + w + gap / 2, cy, 38, "#2878E8", gap, lines=1)
            if current == n - 1:
                E.big_text(c, "TOKEN SEQUENCE", E.BCX, cy + 125, 30, "#53657D", E.BW - 80, lines=1)
        E.el(t0, t1, _safe(draw), None, (E.BCX, cy))
        return

    raw = sc.get("items") or [{"label": part} for part in sc.get("text", "I love AI").split()]
    items = raw[:6]
    n = len(items)
    if not n: return
    gap = 18
    w = min(220, (E.BW - 100 - gap * (n - 1)) / n)
    h = 172
    x0 = E.BCX - (n * w + (n - 1) * gap) / 2
    times = [E.cue_t(i, it, start + k * 0.48) if it.get("cue") else start + k * 0.48 for k, it in enumerate(items)]
    def draw(c, t, e):
        current = max([k for k in range(n) if t >= times[k]] or [-1])
        for k, it in enumerate(items):
            if t < times[k] - 0.04: continue
            x = x0 + k * (w + gap)
            card(c, x, cy, w, h, it.get("label", ""), k == current)
        if current >= 0:
            x = x0 + current * (w + gap) + w / 2
            c.drawLine(x0 + w / 2, cy + h / 2 + 36, x, cy + h / 2 + 36, _p("#2F80ED", 1, 9))
        if t >= times[-1] + 0.35:
            E.big_text(c, "TOKENS → AI", E.BCX, cy + h / 2 + 132, 42, "#2878E8", E.BW - 80, lines=1, min_size=28)
    E.el(t0, t1, _safe(draw), None, (E.BCX, cy))


BUILDERS.update({"tiles": build_tiles, "timeline": build_timeline, "tokens": build_tokens})


def use_for_lists(BUILD, E):
    """Make list boards lighter (owner, 2026-11-21): steps / checklist / summary are drawn as tiles
    (a 5-item step list as a timeline). Repo variable LIST_STYLE=classic keeps the old full-width rows."""
    import os
    if os.environ.get("LIST_STYLE", "tiles").strip().lower() == "classic": return
    old = {k: BUILD.get(k) for k in ("steps", "checklist", "summary")}
    def steps(i, t0, t1, sc):
        n = len(sc.get("items", []))
        if n > 4: return build_timeline(E, i, t0, t1, sc)
        return build_tiles(E, i, t0, t1, sc)
    def checklist(i, t0, t1, sc):
        if len(sc.get("items", [])) > 4 and old["checklist"]: return old["checklist"](i, t0, t1, sc)
        return build_tiles(E, i, t0, t1, sc, marks=True)
    def summary(i, t0, t1, sc):
        if len(sc.get("rows", [])) > 4 and old["summary"]: return old["summary"](i, t0, t1, sc)
        return build_tiles(E, i, t0, t1, sc)
    BUILD.update({"steps": steps, "checklist": checklist, "summary": summary})


# ------------------------------------------------------------------ technical architecture (AInation)
def build_architecture(E, i, t0, t1, sc):
    """Phone-readable technical pipeline: labelled components connected by animated data packets."""
    items = sc.get("items", [])[:5]
    n = len(items)
    if n < 2: return
    top = _title(E, i, t0, t1, sc) + 34
    start = E.cue_t(i, sc, t0 + 0.35)
    times = [E.cue_t(i, it, start + k * 0.55) if it.get("cue") else start + k * 0.55 for k, it in enumerate(items)]
    gap = 22
    w = min(205, (E.BW - 100 - gap * (n - 1)) / n)
    h = min(340, E.BY + E.BH - top - 120)
    x0 = E.BCX - (n * w + (n - 1) * gap) / 2
    cy = top + (E.BY + E.BH - top) * 0.43
    def draw(c, t, e):
        current = max([k for k in range(n) if t >= times[k]] or [-1])
        # Connectors are drawn first so cards sit cleanly above them.
        midy = cy
        for k in range(n - 1):
            x1 = x0 + k * (w + gap) + w + 5
            x2 = x0 + (k + 1) * (w + gap) - 8
            c.drawLine(x1, midy, x2, midy, _p("#9AAAC0", 1, 7))
            if current > k:
                u = _smooth((t - times[k + 1] + 0.18) / 0.5)
                c.drawLine(x1, midy, x1 + (x2 - x1) * u, midy, _p("#2878E8", 1, 8))
            # Moving packet travels only after the destination component is introduced.
            if t >= times[k] and t < times[k + 1] + 0.65:
                u = _cl((t - times[k]) / max(0.25, times[k + 1] - times[k]))
                px = x1 + (x2 - x1) * u
                c.drawCircle(px, midy, 8, _p("#2878E8", 0.95, blur=5))
        for k, it in enumerate(items):
            if t < times[k] - 0.03: continue
            x = x0 + k * (w + gap)
            active = k == current
            u = _back((t - times[k]) / 0.38)
            a = 1.0 if active else 0.82
            fill = "#EAF3FF" if active else "#F6F8FB"
            if _studio(): fill = "#FFFFFF"
            c.save()
            c.translate(x + w / 2, cy); c.scale(0.92 + 0.08 * u, 0.92 + 0.08 * u)
            c.translate(-(x + w / 2), -cy)
            c.drawRRect(_rr(x, cy - h / 2, w, h, 25), _p("#1F2D44", 0.10, blur=12))
            c.drawRRect(_rr(x, cy - h / 2, w, h, 25), _p(fill, a))
            c.drawRRect(_rr(x, cy - h / 2, w, h, 25), _p("#2878E8" if active else "#D5DEE9", 1, 5 if active else 2))
            _icon(E, c, it.get("icon", "⚙️"), x + w / 2, cy - 55, min(1.65, w / 125), a)
            _label(E, c, it.get("label", ""), x + w / 2, cy + 50, 36, w - 20, a=a, lines=2)
            if it.get("detail"):
                _label(E, c, it["detail"], x + w / 2, cy + 112, 24, w - 24, col="#53657D", a=a, lines=2)
            c.restore()
        if current >= 0:
            E.big_text(c, sc.get("caption", "DATA FLOW"), E.BCX, min(E.BY + E.BH - 42, cy + h / 2 + 95),
                       34, "#2878E8", E.BW - 80, lines=1, min_size=25)
    E.el(t0, t1, _safe(draw), None, (E.BCX, cy))


BUILDERS.update({"architecture": build_architecture})


# ------------------------------------------------------------------ evidence-led case study (AInation)
def build_case_study(E, i, t0, t1, sc):
    """Illustrated, cue-driven RAG case study. Text supports the diagram; it is not the diagram."""
    stages = {
        "document": ("SOURCE DOCUMENT", "#3273C7"),
        "question": ("VIEWER QUESTION", "#6757C5"),
        "search": ("SEARCH THE INDEX", "#3273C7"),
        "evidence": ("RETRIEVED EVIDENCE", "#21836B"),
        "context": ("CONTEXT TO THE MODEL", "#6757C5"),
        "answer": ("GROUNDED ANSWER", "#21836B"),
        "caveat": ("RETRIEVAL CAN MISS", "#C26A2B"),
    }
    stage = sc.get("stage", "document")
    label, accent = stages.get(stage, stages["document"])
    cue = E.cue_t(i, sc, t0 + 0.35)
    held = bool(sc.get("hold"))
    x = E.BX + 30
    w = E.BW - 60
    h = min(540, E.BH - 100)
    y = E.BY + 70
    cx = E.BCX
    top = y + 112
    bottom = y + h - 68
    mid = (top + bottom) / 2

    def arrow(c, x1, y1, x2, y2, color=accent, width=8):
        c.drawLine(x1, y1, x2, y2, _p(color, 0.95, width))
        ang = math.atan2(y2-y1, x2-x1)
        size = 20
        p = skia.Path()
        p.moveTo(x2, y2)
        p.lineTo(x2-size*math.cos(ang-0.55), y2-size*math.sin(ang-0.55))
        p.lineTo(x2-size*math.cos(ang+0.55), y2-size*math.sin(ang+0.55))
        p.close()
        c.drawPath(p, _p(color))

    def paper(c, px, py, pw, ph, highlight=False):
        c.drawRRect(_rr(px, py, pw, ph, 16), _p("#FFFFFF", 1))
        c.drawRRect(_rr(px, py, pw, ph, 16), _p("#AAB8C8", 1, 3))
        # folded page corner
        fold = skia.Path()
        fold.moveTo(px+pw-42, py+2); fold.lineTo(px+pw-2, py+42); fold.lineTo(px+pw-42, py+42); fold.close()
        c.drawPath(fold, _p("#DCE7F2"))
        c.drawLine(px+22, py+62, px+pw-28, py+62, _p("#8EA1B8", 5))
        for row in range(3):
            yy = py+92+row*32
            if highlight and row == 1:
                c.drawRRect(_rr(px+14, yy-18, pw-28, 27, 8), _p("#FFE58A", 1))
            c.drawLine(px+25, yy, px+pw-30-(row%2)*28, yy, _p("#64748B", 5))

    def draw(c, t, e):
        u = 1.0 if held else _smooth((t-t0)/0.32)
        motion = _smooth((t-cue)/0.85)
        if u <= 0: return
        c.save()
        c.translate(cx, y+h/2)
        c.scale(0.96+0.04*u, 0.96+0.04*u)
        c.translate(-cx, -(y+h/2))
        c.drawRRect(_rr(x, y, w, h, 28), _p("#1F2D44", 0.12, blur=14))
        c.drawRRect(_rr(x, y, w, h, 28), _p("#FFFFFF", 1))
        c.drawRRect(_rr(x, y, w, 12, 8), _p(accent, 1))
        E.big_text(c, label, cx, y+54, 34, accent, w-54, lines=1, min_size=27)

        # The visual vocabulary is deliberately concrete: paper, speech, index,
        # selected passage, model input, cited answer, and a retrieval miss.
        # Enlarge the explanatory graphic so it uses the board instead of a tiny centre tile.
        c.save()
        c.translate(cx, mid); c.scale(_CASE_STUDY_CONTEXT_SCALE, _CASE_STUDY_CONTEXT_SCALE); c.translate(0, -24); c.translate(-cx, -mid)
        if stage == "document":
            pw, ph = 170, 230
            paper(c, cx-250, mid-110, pw, ph)
            c.drawRRect(_rr(cx+5, mid-88, 230, 176, 20), _p("#EEF4FA"))
            E.big_text(c, "TRAVEL POLICY", cx+120, mid-42, 30, "#1F2D44", 200, lines=2, min_size=24)
            E.big_text(c, "SECTION 4", cx+120, mid+35, 27, "#3273C7", 190, lines=1, min_size=23)
            arrow(c, cx-55, mid, cx-2, mid)
        elif stage == "question":
            # Person + speech bubble makes the question an input from a real user.
            c.drawCircle(cx-205, mid-52, 42, _p("#F4C7A1"))
            c.drawRRect(_rr(cx-252, mid-4, 94, 112, 28), _p("#4F83CC"))
            c.drawRRect(_rr(cx-65, mid-105, 300, 190, 28), _p("#F1EDFF"))
            c.drawRRect(_rr(cx-65, mid-105, 300, 190, 28), _p("#8B79D6", 1, 4))
            bubble = skia.Path(); bubble.moveTo(cx-65,mid+34); bubble.lineTo(cx-104,mid+72); bubble.lineTo(cx-55,mid+64); bubble.close()
            c.drawPath(bubble,_p("#F1EDFF"))
            E.big_text(c, "?", cx+82, mid-8, 112, "#6757C5", 160, lines=1, min_size=90)
            E.big_text(c, "USER QUESTION", cx+82, mid+58, 25, "#6757C5", 220, lines=1, min_size=22)
        elif stage == "search":
            # Query travels into an indexed collection; the magnifier makes retrieval explicit.
            c.drawRRect(_rr(cx-300,mid-56,190,112,24),_p("#EAF3FF"))
            E.big_text(c,"QUERY",cx-205,mid,34,"#245FA8",160,lines=1,min_size=28)
            arrow(c,cx-95,mid,cx-25,mid)
            # A moving query packet makes the search action visible, rather than
            # leaving a static arrow between two labels.
            packet_x = (cx-95) + 70 * motion
            c.drawCircle(packet_x, mid, 17 + 4*math.sin(t*7), _p("#2F6BFF", 0.22, blur=10))
            c.drawCircle(packet_x, mid, 10, _p("#2F6BFF"))
            for k in range(3):
                yy=mid-90+k*64
                c.drawOval(skia.Rect.MakeXYWH(cx+20,yy,205,48),_p("#BBD5F2" if k==0 else "#DCE7F2"))
                c.drawRect(skia.Rect.MakeXYWH(cx+20,yy+24,205,35),_p("#DCE7F2"))
                c.drawArc(skia.Rect.MakeXYWH(cx+20,yy+2,205,48),0,180,False,_p("#8BA7C8",1,4))
            # Pulse one indexed layer as the query reaches the collection.
            active_layer = int(min(2, motion * 3))
            c.drawRRect(_rr(cx+14, mid-96+active_layer*64, 217, 54, 18), _p("#77B7FF", 0.28 + 0.22*math.sin(t*6)))
            c.drawCircle(cx+220,mid-25,42,_p("#FFFFFF",1,8))
            c.drawLine(cx+250,mid+8,cx+292,mid+50,_p("#3273C7",1,14))
            E.big_text(c,"INDEX",cx+120,mid+130,28,"#3273C7",200,lines=1,min_size=24)
        elif stage == "evidence":
            # One passage is selected out of several; the highlight is the key action.
            paper(c,cx-175,mid-128,350,260,False)
            # Sweep the selection across the source passage as retrieval resolves.
            sweep_w = max(8, 320 * motion)
            c.drawRRect(_rr(cx-160,mid-18,sweep_w,30,8),_p("#FFE58A",0.62))
            c.drawRRect(_rr(cx+75,mid-10,190,88,18),_p("#E5F7EF"))
            c.drawRRect(_rr(cx+75,mid-10,190,88,18),_p("#21836B",1,4))
            E.big_text(c,"MATCH",cx+170,mid+34,31,"#176B56",165,lines=1,min_size=25)
            arrow(c,cx+8,mid,cx+68,mid)
        elif stage == "context":
            # Show the actual question and retrieved passage, not just their labels.
            question, passage = _case_study_context_parts(sc.get("text", ""))
            c.drawRRect(_rr(cx-330,mid-132,260,112,18),_p("#F1EDFF"))
            ql_size, ql_min = _CASE_STUDY_CONTEXT_FONT_SIZES["question_label"]
            q_size, q_min = _CASE_STUDY_CONTEXT_FONT_SIZES["question"]
            pl_size, pl_min = _CASE_STUDY_CONTEXT_FONT_SIZES["passage_label"]
            p_size, p_min = _CASE_STUDY_CONTEXT_FONT_SIZES["passage"]
            E.big_text(c,"QUESTION",cx-200,mid-112,ql_size,"#6757C5",230,lines=1,min_size=ql_min)
            E.big_text(c,question or "User question",cx-200,mid-62,q_size,"#26364D",230,lines=3,min_size=q_min)
            c.drawRRect(_rr(cx-330,mid+12,260,132,18),_p("#E5F7EF"))
            E.big_text(c,"RETRIEVED PASSAGE",cx-200,mid+36,pl_size,"#21836B",230,lines=1,min_size=pl_min)
            E.big_text(c,passage or "Selected source evidence",cx-200,mid+92,p_size,"#26364D",230,lines=3,min_size=p_min)
            arrow(c,cx+_CASE_STUDY_ARROW_START_X,mid-75,cx+_CASE_STUDY_ARROW_END_X,mid-18,"#6757C5",7)
            arrow(c,cx+_CASE_STUDY_ARROW_START_X,mid+78,cx+_CASE_STUDY_ARROW_END_X,mid+18,"#21836B",7)
            # Separate moving packets converge while retaining their source colours.
            c.drawCircle(cx+_CASE_STUDY_ARROW_START_X+(_CASE_STUDY_ARROW_END_X-_CASE_STUDY_ARROW_START_X)*motion,mid-75+57*motion,10,_p("#6757C5"))
            c.drawCircle(cx+_CASE_STUDY_ARROW_START_X+(_CASE_STUDY_ARROW_END_X-_CASE_STUDY_ARROW_START_X)*motion,mid+78-60*motion,10,_p("#21836B"))
            c.drawRRect(_rr(cx+20,mid-105,250,210,26),_p("#EAF3FF"))
            c.drawRRect(_rr(cx+20,mid-105,250,210,26),_p("#3273C7",1,5))
            model_pulse = 1.0 + 0.10 * math.sin(t*6)
            for ox,oy in [(cx+88,mid-48),(cx+202,mid-48),(cx+145,mid+30)]:
                c.drawCircle(ox,oy,20*model_pulse,_p("#3273C7"))
            c.drawLine(cx+108,mid-48,cx+182,mid-48,_p("#7FA9D8",1,5))
            c.drawLine(cx+100,mid-30,cx+133,mid+12,_p("#7FA9D8",1,5))
            c.drawLine(cx+190,mid-30,cx+157,mid+12,_p("#7FA9D8",1,5))
            E.big_text(c,"LLM",cx+145,mid+75,29,"#245FA8",190,lines=1,min_size=24)
        elif stage == "answer":
            c.drawRRect(_rr(cx-285,mid-100,570,160,30),_p("#E5F7EF"))
            c.drawRRect(_rr(cx-285,mid-100,570,160,30),_p("#21836B",1,4))
            E.big_text(c,"30 DAYS",cx,mid-25,72,"#176B56",500,lines=1,min_size=58)
            citation_alpha = int(255 * _smooth((t-cue-0.25)/0.45))
            c.saveLayerAlpha(None, citation_alpha)
            c.drawRRect(_rr(cx-170,mid+82,340,62,16),_p("#F1F5F9"))
            _icon(E,c,"📄",cx-125,mid+112,0.55,1)
            E.big_text(c,"TRAVEL POLICY · §4",cx+28,mid+112,25,"#475569",265,lines=1,min_size=21)
            c.restore()
        elif stage == "caveat":
            paper(c,cx-245,mid-112,180,224,False)
            # Broken connector communicates a retrieval miss; warning is not a claim of certainty.
            c.drawLine(cx-48,mid,cx+36,mid,_p("#C26A2B",1,8))
            c.drawLine(cx-8,mid-22,cx+8,mid+22,_p("#C26A2B",1,9))
            tri=skia.Path(); tri.moveTo(cx+130,mid-112); tri.lineTo(cx+35,mid+70); tri.lineTo(cx+225,mid+70); tri.close()
            c.drawPath(tri,_p("#FFF0D9"))
            c.drawPath(tri,_p("#C26A2B",1,7))
            E.big_text(c,"!",cx+130,mid+12,94,"#C26A2B",100,lines=1,min_size=76)
            E.big_text(c,"NO MATCH",cx+130,mid+116,25,"#9A4F1F",180,lines=1,min_size=22)
            # A restrained warning pulse marks the missing retrieval path.
            c.drawCircle(cx+130, mid-12, 108 + 8*math.sin(t*5), _p("#C26A2B",0.16,stroke=5))
        c.restore()  # end enlarged illustration area; footer stays within its safe layout

        # Keep the exact authored claim visible as a concise footer under the illustration.
        detail = _case_study_footer(stage, sc.get("text", ""))
        if detail:
            E.big_text(c, detail, cx, bottom+22, 30, "#334155", w-80, lines=2, min_size=25)
        if sc.get("source"):
            E.big_text(c, sc["source"], cx, y+h-28, 20, "#64748B", w-80, lines=1, min_size=18)
        c.restore()

    E.el(t0, t1, _safe(draw), None, (cx, y+h/2))


BUILDERS.update({"case_study": build_case_study})
