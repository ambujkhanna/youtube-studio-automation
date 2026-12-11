"""Opt-in renderer for AInation persistent storyboard sidecars (contract v0.1)."""
import json, os, re, math
KINDS={"document","process","model","store","actor","data","boundary","output","note"}
ACTION_TYPES={"reveal_object","reveal_connector","highlight_object","highlight_connector","send_packet","update_label","show_note"}
CONNECTOR_KINDS={"data","control","reference","optional"}

def validate(data):
    errors=[]
    for key in ("schema_version","storyboard_id","episode_id","title","canvas","lanes","objects","connectors","actions"):
        if key not in data: errors.append("missing "+key)
    if errors: return errors
    if data["schema_version"]!="0.1": errors.append("unsupported schema_version")
    lanes={x.get("id"):x for x in data["lanes"]}
    objects={x.get("id"):x for x in data["objects"]}
    connectors={x.get("id"):x for x in data["connectors"]}
    if len(lanes)!=len(data["lanes"]): errors.append("duplicate lane id")
    if len(objects)!=len(data["objects"]): errors.append("duplicate object id")
    if len(connectors)!=len(data["connectors"]): errors.append("duplicate connector id")
    ids=[x.get("id") for x in data["objects"]+data["connectors"]]
    if len(ids)!=len(set(ids)): errors.append("object and connector IDs must be globally unique")
    for obj in data["objects"]:
        oid=obj.get("id","?")
        if obj.get("kind") not in KINDS: errors.append(f"{oid}: invalid kind")
        if obj.get("lane") not in lanes: errors.append(f"{oid}: unknown lane")
        p=obj.get("position",{}); vals=[p.get(k) for k in ("x","y","width","height")]
        if not all(isinstance(v,(int,float)) for v in vals): errors.append(f"{oid}: position values must be numeric")
        elif p["width"]<=0 or p["height"]<=0 or p["x"]<0 or p["y"]<0 or p["x"]+p["width"]>1 or p["y"]+p["height"]>1: errors.append(f"{oid}: position is outside normalized canvas")
        if not obj.get("label"): errors.append(f"{oid}: label is required")
    for con in data["connectors"]:
        cid=con.get("id","?")
        if con.get("from") not in objects or con.get("to") not in objects: errors.append(f"{cid}: unknown connector endpoint")
        if con.get("from")==con.get("to"): errors.append(f"{cid}: self-link is not allowed")
        if con.get("kind") not in CONNECTOR_KINDS: errors.append(f"{cid}: invalid connector kind")
        if con.get("lane")!="cross_lane" and con.get("lane") not in lanes: errors.append(f"{cid}: unknown lane")
    seen=set()
    for a in data["actions"]:
        aid=a.get("id","?")
        if aid in seen: errors.append("duplicate action id "+aid)
        seen.add(aid); typ=a.get("type"); target=a.get("target")
        if typ not in ACTION_TYPES: errors.append(f"{aid}: unsupported action type")
        if typ in ("reveal_object","highlight_object","update_label") and target not in objects: errors.append(f"{aid}: unknown object target")
        if typ in ("reveal_connector","highlight_connector","send_packet") and target not in connectors: errors.append(f"{aid}: unknown connector target")
        if typ=="show_note" and not a.get("payload",{}).get("text"): errors.append(f"{aid}: show_note needs payload.text")
        if not re.fullmatch(r"L\d{2,}",str(a.get("line_id",""))): errors.append(f"{aid}: line_id must look like L04")
        if not isinstance(a.get("order"),int): errors.append(f"{aid}: order must be an integer")
    return errors

def load_for_episode(episode):
    """Load a storyboard sidecar relative to the repository, not the process cwd.

    The render pipeline launches episode_engine.py with cwd=pipeline/, so a
    relative storyboards/<slug>.json path otherwise resolves to pipeline/storyboards.
    """
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    explicit = os.environ.get("STORYBOARD") or episode.get("storyboard")
    slug = str(episode.get("slug") or episode.get("id") or "").lower()
    slug = re.sub(r"^(ep\d+[-_])", "", slug)
    if slug.startswith("s-"):
        slug = slug[2:]
    candidates = [explicit] if explicit else []
    if slug:
        candidates.append(os.path.join("storyboards", slug + ".json"))
    candidates.append(os.path.join("storyboards", "rag-architecture.json"))
    for candidate in candidates:
        if not candidate:
            continue
        path = candidate if os.path.isabs(candidate) else os.path.join(repo_root, candidate)
        if not os.path.isfile(path):
            continue
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        errors = validate(data)
        if errors:
            raise ValueError("invalid storyboard: " + "; ".join(errors))
        if data.get("episode_id") in (episode.get("id"), episode.get("slug"), slug, "what-is-rag"):
            return data
    return None


def connector_anchors(source, target):
    """Return rectangle-edge endpoints for a directed connector (centres plus full sizes)."""
    x0,y0,w0,h0=source; x1,y1,w1,h1=target
    dx,dy=x1-x0,y1-y0
    if dx==0 and dy==0: return (x0,y0),(x1,y1)
    scale0=min((w0/2)/abs(dx) if dx else float("inf"),(h0/2)/abs(dy) if dy else float("inf"))
    scale1=min((w1/2)/abs(dx) if dx else float("inf"),(h1/2)/abs(dy) if dy else float("inf"))
    return (x0+dx*scale0,y0+dy*scale0),(x1-dx*scale1,y1-dy*scale1)


def packet_position(source, target, elapsed, duration=.85):
    """Return a packet position while in flight; None once its animation has finished."""
    if elapsed < 0 or elapsed > duration: return None
    u=max(0.0,min(1.0,elapsed/duration))
    return (source[0]+(target[0]-source[0])*u,source[1]+(target[1]-source[1])*u)


def build(E,data,lines,t0,t1,word_time,add_element,bx,by,bw,bh,skia_module):
    objects={o["id"]:dict(o) for o in data["objects"]}; connectors={c["id"]:c for c in data["connectors"]}; actions=[]
    for a in data["actions"]:
        index=int(a["line_id"][1:])-1
        if index<0 or index>=len(lines): raise ValueError(f"{a['id']}: line_id outside episode timing")
        if a.get("cue") and a["cue"].lower() not in lines[index]["text"].lower(): raise ValueError(f"{a['id']}: cue '{a['cue']}' is not in {a['line_id']}")
        actions.append((word_time(index,a.get("cue","").split()[0] if a.get("cue") else ""),a))
    actions.sort(key=lambda x:(x[0],x[1]["line_id"],x[1]["order"]))
    # Start after the authored opening title, not at the first late architecture cue.
    if len(lines)>1: t0=max(t0,lines[1]["start"])
    def paint(color,alpha=1,stroke=0):
        h=color.lstrip("#"); p=skia_module.Paint(AntiAlias=True,Color=skia_module.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(255*alpha)))
        if stroke: p.setStyle(skia_module.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia_module.Paint.kRound_Cap)
        return p
    def draw(c,t,e):
        visible_o=set(); visible_c=set(); active_o=set(); active_c=set(); labels={i:o["label"] for i,o in objects.items()}; packets=[]
        for at,a in actions:
            if t<at: continue
            typ,target=a["type"],a.get("target")
            if typ=="reveal_object": visible_o.add(target)
            elif typ=="reveal_connector": visible_c.add(target)
            elif typ=="highlight_object": active_o.add(target)
            elif typ=="highlight_connector": active_c.add(target)
            elif typ=="update_label": labels[target]=a.get("payload",{}).get("label",labels[target])
            elif typ=="send_packet": packets.append((at,target,a.get("payload",{}).get("label","DATA")))
        geom={}
        for oid in visible_o:
            p=objects[oid]["position"]; geom[oid]=(bx+(p["x"]+p["width"]/2)*bw,by+(p["y"]+p["height"]/2)*bh,max(108,p["width"]*bw),max(72,p["height"]*bh))
        for lane in data["lanes"]:
            p=lane["position"]; x,y,w,h=bx+p["x"]*bw,by+p["y"]*bh,p["width"]*bw,p["height"]*bh
            r=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(x,y,w,h),16,16)
            c.drawRRect(r,paint("#EEF4FB",.42)); c.drawRRect(r,paint("#B8C9DD",.55,2))
            E.big_text(c,lane["label"].upper(),x+w/2,y+34,27,"#38516F",w-32,lines=1,min_size=20)
        intro=data.get("intro",{})
        if intro and not visible_o:
            cy=by+bh*0.49
            card_w=bw*0.34; card_h=bh*0.22
            for cx,label,detail,fill in (
                (bx+bw*0.29,intro.get("left_title","RETRIEVE"),intro.get("left_detail","relevant knowledge"),"#EAF3FF"),
                (bx+bw*0.71,intro.get("right_title","GENERATE"),intro.get("right_detail","grounded answer"),"#FFF2E8")):
                rr=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(cx-card_w/2,cy-card_h/2,card_w,card_h),18,18)
                c.drawRRect(rr,paint("#26364B",.12))
                c.drawRRect(rr,paint(fill,.98))
                c.drawRRect(rr,paint("#8EA8C8",1,3))
                E.big_text(c,label,cx,cy-5,34,"#1E2D44",card_w-18,lines=1,min_size=24)
                E.big_text(c,detail,cx,cy+34,20,"#53657D",card_w-18,lines=1,min_size=15)
            E.big_text(c,"→",bx+bw/2,cy+4,44,"#1769C2",70,lines=1,min_size=36)
        for cid in visible_c:
            con=connectors[cid]
            if con["from"] not in geom or con["to"] not in geom: continue
            (x0,y0),(x1,y1)=connector_anchors(geom[con["from"]],geom[con["to"]])
            col="#D97706" if con.get("kind")=="optional" else ("#1769C2" if cid in active_c else "#70849D")
            path=skia_module.Path(); path.moveTo(x0,y0)
            if con.get("route")=="elbow":
                mid=(y0+y1)/2; path.lineTo(x0,mid); path.lineTo(x1,mid)
            path.lineTo(x1,y1); c.drawPath(path,paint(col,.95,5))
            ang=math.atan2(y1-y0,x1-x0); ah=14
            tri=skia_module.Path(); tri.moveTo(x1,y1); tri.lineTo(x1-ah*math.cos(ang-.55),y1-ah*math.sin(ang-.55)); tri.lineTo(x1-ah*math.cos(ang+.55),y1-ah*math.sin(ang+.55)); tri.close(); c.drawPath(tri,paint(col))
            if con.get("label"):
                # Compact opaque chips keep connector captions out of adjacent nodes.
                lx=(x0+x1)/2 + con.get("label_dx",0)
                ly=(y0+y1)/2 - 24 + con.get("label_dy",0)
                label=con["label"]
                chip_w=min(46,max(28,len(label)*6+8))
                chip=skia_module.RRect.MakeRectXY(
                    skia_module.Rect.MakeXYWH(lx-chip_w/2,ly-10,chip_w,18),8,8)
                c.drawRRect(chip,paint("#FFFFFF",.96))
                E.big_text(c,label,lx,ly,13,"#53657D",chip_w-6,lines=1,min_size=10)
        for oid in visible_o:
            obj=objects[oid]; x,y,w,h=geom[oid]; optional=obj.get("style")=="optional"
            fill="#FFF5E6" if optional else ("#EAF2FF" if oid in active_o else "#FFFFFF")
            edge="#D97706" if optional else ("#1769C2" if oid in active_o else "#9CB1CA")
            r=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(x-w/2,y-h/2,w,h),12,12)
            c.drawRRect(r,paint("#26364B",.12)); c.drawRRect(r,paint(fill)); c.drawRRect(r,paint(edge,1,3))
            E.big_text(c,labels[oid],x,y-(12 if obj.get("detail") else 0),27,"#1E2D44",w-12,lines=2,min_size=19)
            if obj.get("detail"): E.big_text(c,obj["detail"],x,y+29,18,"#5A6B80",w-12,lines=1,min_size=14)
        for at,cid,label in packets:
            con=connectors[cid]
            if cid not in visible_c or con["from"] not in geom or con["to"] not in geom: continue
            a,b=connector_anchors(geom[con["from"]],geom[con["to"]])
            pos=packet_position(a,b,t-at)
            if pos is None: continue
            x,y=pos
            c.drawCircle(x,y,12,paint("#F59E0B")); E.big_text(c,label,x,y-22,16,"#8A4B08",110,lines=1,min_size=12)
    add_element(t0,t1,draw,None,(bx+bw/2,by+bh/2))
