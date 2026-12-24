"""Topic-specific animated visual scenes for Anthropic Rattle.

These scenes deliberately replace generic emoji metaphors with code contracts,
proof obligations, the compiler trust boundary, concrete demos and the
specification caveat. Coordinates are constrained to the board's inner area.
"""
import math
import skia


def _paint(E, color, alpha=1.0, stroke=0):
    p = skia.Paint(AntiAlias=True, Color=E.K.hexc(color, alpha))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


def _card(E, c, x, y, w, h, fill="#F3F7FC", border="#CBD5E1"):
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-w/2, y-h/2, x+w/2, y+h/2), 22, 22)
    shadow = skia.Paint(AntiAlias=True, Color=E.K.hexc("#10243A", 0.10))
    shadow.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8))
    c.drawRRect(r, shadow)
    c.drawRRect(r, _paint(E, fill))
    c.drawRRect(r, _paint(E, border, 0.95, 3))
    return r


def _arrow(E, c, x1, y1, x2, y2, color="#3978B8", width=9):
    p = skia.Path()
    p.moveTo(x1, y1)
    p.cubicTo((x1+x2)/2, y1, (x1+x2)/2, y2, x2, y2)
    c.drawPath(p, _paint(E, color, 0.85, width))
    a = math.atan2(y2-y1, x2-x1)
    tip = skia.Path()
    tip.moveTo(x2, y2)
    tip.lineTo(x2-22*math.cos(a-0.55), y2-22*math.sin(a-0.55))
    tip.lineTo(x2-22*math.cos(a+0.55), y2-22*math.sin(a+0.55))
    tip.close()
    c.drawPath(tip, _paint(E, color))


def _reveal(t, start, duration=0.45):
    return max(0.0, min(1.0, (t-start)/duration))


def _stage_contract(E, c, t, start):
    x, y, w, h = E.BCX, E.BCY+32, E.BW-110, 420
    _card(E, c, x, y, w, h, "#F7FAFF", "#9DB7D4")
    rows = [
        ("fn divide(a, b) {", "#173B63"),
        ("requires b != 0", "#0A7B68"),
        ("let result = a / b", "#173B63"),
        ("ensures result * b == a", "#8A4C13"),
        ("return result", "#173B63"),
    ]
    f = skia.Font(skia.Typeface.MakeFromName("DejaVu Sans Mono", skia.FontStyle.Bold()), 37)
    top = y - 145
    for k, (line, color) in enumerate(rows):
        a = _reveal(t, start + k*0.42)
        if a <= 0: continue
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-w/2+28, top+k*68-30, x+w/2-28, top+k*68+26), 10, 10), _paint(E, "#DDF3EB" if k in (1,3) else "#EAF0F8", a))
        c.drawString(line, x-w/2+54, top+k*68, f, _paint(E, color, a))
    if t >= start + 2.0:
        E.pill(c, x, y+160, "PRECONDITION  →  POSTCONDITION", "#087F6E", 34, E.BW-170)


def _stage_proof(E, c, t, start):
    cx, cy = E.BCX, E.BCY+25
    E.pill(c, cx, E.BY+68, "ARRAY BOUNDS PROOF", "#1769AA", 40, E.BW-100)
    vals = ["12", "7", "24", "9"]
    xs = [cx-270, cx-90, cx+90, cx+270]
    for k, (x, val) in enumerate(zip(xs, vals)):
        a = _reveal(t, start+k*0.35)
        if not a: continue
        _card(E,c,x,cy-75,142,110,"#EAF2FF","#4D79B8")
        E.big_text(c,val,x,cy-70,62,"#163B65",110,lines=1,min_size=36)
    if t >= start+1.4:
        ix = cx+90+68*math.sin(min(1,(t-start-1.4)/0.5)*math.pi/2)
        c.drawPath((lambda p:(p.moveTo(ix,cy+5),p.lineTo(ix-18,cy+32),p.lineTo(ix+18,cy+32),p.close(),p)[-1])(skia.Path()),_paint(E,"#F39C35"))
        _card(E,c,cx,cy+155,E.BW-150,110,"#E4F6EC","#279568")
        E.big_text(c,"PROVE:  0 ≤ index < length",cx,cy+145,42,"#145B42",E.BW-210,lines=1,min_size=30)
        E.pill(c,cx,cy+235,"AnTT CHECKS THE PROOF", "#17865D",34,E.BW-180)


def _stage_compiler(E,c,t,start):
    cx, cy=E.BCX,E.BCY+30
    labels=[("RATTLE\nSOURCE","#DCEBFF"),("MIR","#E8E0FF"),("VERIFIED\nBACKEND","#DDF4E7"),("x86-64\nMACHINE CODE","#FFF0D8")]
    xs=[cx-330,cx-110,cx+110,cx+330]
    for k,((lab,col),x) in enumerate(zip(labels,xs)):
        a=_reveal(t,start+k*0.55)
        if not a: continue
        _card(E,c,x,cy,190,190,col)
        E.big_text(c,lab,x,cy,35,"#183653",160,lines=2,min_size=28)
        if k<3 and t>=start+(k+1)*0.55:
            _arrow(E,c,x+96,cy,xs[k+1]-98,cy,"#2D8B68",8)
    if t>=start+1.3:
        _card(E,c,cx-220,cy+155,420,84,"#FDE8E7","#C84A45")
        E.big_text(c,"TRUSTED: SOURCE → MIR",cx-220,cy+150,34,"#9B302C",380,lines=1,min_size=28)
        E.pill(c,cx+260,cy+155,"BACKEND PROOF", "#17865D",30,220)


def _stage_demos(E,c,t,start):
    cx,cy=E.BCX,E.BCY+25
    _card(E,c,cx-220,cy,E.BW*0.43,350,"#EAF3FF","#5A83B8")
    _card(E,c,cx+220,cy,E.BW*0.43,350,"#F1EAFE","#8A70B7")
    E.pill(c,cx-220,cy-125,"VERIFIED DECOMPRESSOR","#2469A8",30,E.BW*0.43-30)
    E.pill(c,cx+220,cy-125,"VERIFIED RAY TRACER","#6E55A2",30,E.BW*0.43-30)
    # Data blocks expand into a decoded stream.
    for k in range(7):
        a=_reveal(t,start+k*0.16)
        if a:
            xx=cx-355+k*43
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(xx,cy-45,xx+31,cy+8),7,7),_paint(E,"#3986C9",a))
    if t>=start+1.1:
        for k in range(9):
            xx=cx-360+k*35
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(xx,cy+65,xx+25,cy+100),6,6),_paint(E,"#27A36B",_reveal(t,start+1.1+k*0.08)))
    # Rays converge on a rendered scene.
    for k in range(5):
        a=_reveal(t,start+0.4+k*0.18)
        if a:
            x1=cx+65+k*34
            p=skia.Path();p.moveTo(x1,cy+110);p.lineTo(cx+250,cy-30)
            c.drawPath(p,_paint(E,"#E0A33A",a,5))
    if t>=start+1.7:
        c.drawCircle(cx+220,cy-20,58,_paint(E,"#F6C95B"))
        c.drawCircle(cx+220,cy-20,42,_paint(E,"#9D83D0"))
        E.big_text(c,"REAL PROJECT DEMOS",cx,cy+230,34,"#253B59",E.BW-120,lines=1,min_size=28)


def _stage_spec(E,c,t,start):
    cx,cy=E.BCX,E.BCY+20
    _card(E,c,cx-205,cy-50,E.BW*0.43,250,"#E6F5EC","#3B9870")
    _card(E,c,cx+205,cy-50,E.BW*0.43,250,"#FCE9E7","#C95B50")
    E.big_text(c,"CODE",cx-205,cy-70,62,"#176C4B",E.BW*0.35,lines=1)
    E.big_text(c,"SPECIFICATION",cx+205,cy-70,42,"#A13E36",E.BW*0.35,lines=1)
    E.big_text(c,"✓",cx-205,cy+10,100,"#1C9B67",130,lines=1)
    E.big_text(c,"WRONG GOAL?",cx+205,cy+10,40,"#A13E36",E.BW*0.35,lines=1)
    if t>=start+0.7:
        _arrow(E,c,cx-65,cy-50,cx+65,cy-50,"#C95B50",9)
    if t>=start+1.1:
        E.pill(c,cx,cy+175,"A PROOF CAN PASS A BAD SPEC", "#B64A43",38,E.BW-120)


def build(E,i,t0,t1,sc):
    stage=sc.get("stage","contract")
    start=E.cue_t(i,sc,t0+0.35)
    spec_start=E.cue_t(i,{"cue":sc.get("spec_cue")},start+2.5) if stage=="demos_spec" else None
    title=sc.get("title","RATTLE: VERIFIED PROGRAMMING")
    def draw(c,t,e):
        E.pill(c,E.BCX,E.BY+62,title,"#1769AA",40,E.BW-100)
        if stage=="contract": _stage_contract(E,c,t,start)
        elif stage=="proof": _stage_proof(E,c,t,start)
        elif stage=="compiler": _stage_compiler(E,c,t,start)
        elif stage=="demos": _stage_demos(E,c,t,start)
        elif stage=="spec": _stage_spec(E,c,t,start)
        elif stage=="demos_spec":
            if t < spec_start: _stage_demos(E,c,t,start)
            else: _stage_spec(E,c,t,spec_start)
    E.el(t0,t1,draw,None,(E.BCX,E.BCY))
