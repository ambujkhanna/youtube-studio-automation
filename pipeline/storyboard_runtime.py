"""Opt-in renderer for AInation persistent storyboard sidecars (contract v0.1)."""
import json, os, re, math
KINDS={"document","process","model","store","actor","data","boundary","output","note"}
ACTION_TYPES={"reveal_object","reveal_connector","hide_object","hide_connector","highlight_object","highlight_connector","send_packet","update_label","show_note","pan_view"}
CONNECTOR_KINDS={"data","control","reference","optional"}

def validate(data):
    errors=[]
    for key in ("schema_version","storyboard_id","episode_id","title","canvas","lanes","objects","connectors","actions"):
        if key not in data: errors.append("missing "+key)
    if errors: return errors
    if data["schema_version"]!="0.1": errors.append("unsupported schema_version")
    virtual_width=float(data.get("canvas",{}).get("virtual_width",1.0))
    viewport_width=float(data.get("canvas",{}).get("viewport_width",1.0))
    if virtual_width < 1 or viewport_width <= 0 or viewport_width > virtual_width: errors.append("invalid virtual canvas/viewport width")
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
        elif p["width"]<=0 or p["height"]<=0 or p["x"]<0 or p["y"]<0 or p["x"]+p["width"]>virtual_width or p["y"]+p["height"]>1: errors.append(f"{oid}: position is outside normalized canvas")
        if not obj.get("label"): errors.append(f"{oid}: label is required")
    for con in data["connectors"]:
        cid=con.get("id","?")
        if con.get("from") not in objects or con.get("to") not in objects: errors.append(f"{cid}: unknown connector endpoint")
        if con.get("from")==con.get("to"): errors.append(f"{cid}: self-link is not allowed")
        if con.get("kind") not in CONNECTOR_KINDS: errors.append(f"{cid}: invalid connector kind")
        if con.get("lane")!="cross_lane" and con.get("lane") not in lanes: errors.append(f"{cid}: unknown lane")
    stages=data.get("visual_stages",[])
    stage_ids=set()
    for stage in stages:
        sid=stage.get("id","?")
        if sid in stage_ids: errors.append("duplicate visual stage id "+sid)
        stage_ids.add(sid)
        if not re.fullmatch(r"L\d{2,}",str(stage.get("line_id",""))): errors.append(f"{sid}: line_id must look like L02")
        if not stage.get("title"): errors.append(f"{sid}: title is required")
        if not 2 <= len(stage.get("cards",[])) <= 4: errors.append(f"{sid}: visual stage must have 2 to 4 cards")
        for card in stage.get("cards",[]):
            if not card.get("title"): errors.append(f"{sid}: every card needs a title")
    seen=set(); last_order_by_line={}
    for a in data["actions"]:
        aid=a.get("id","?")
        if aid in seen: errors.append("duplicate action id "+aid)
        seen.add(aid); typ=a.get("type"); target=a.get("target")
        line_id=a.get("line_id"); order=a.get("order")
        if isinstance(order,int):
            previous=last_order_by_line.get(line_id)
            if previous is not None and order <= previous:
                errors.append(f"{line_id}: action order must be unique and increasing")
            last_order_by_line[line_id]=order
        if typ not in ACTION_TYPES: errors.append(f"{aid}: unsupported action type")
        if typ in ("reveal_object","hide_object","highlight_object","update_label") and target not in objects: errors.append(f"{aid}: unknown object target")
        if typ in ("reveal_connector","hide_connector","highlight_connector","send_packet") and target not in connectors: errors.append(f"{aid}: unknown connector target")
        if typ=="show_note" and not a.get("payload",{}).get("text"): errors.append(f"{aid}: show_note needs payload.text")
        if typ=="pan_view":
            px=a.get("payload",{}).get("x")
            if not isinstance(px,(int,float)) or px<0 or px>max(0,virtual_width-viewport_width): errors.append(f"{aid}: pan_view x is outside the virtual canvas")
        if not re.fullmatch(r"L\d{2,}",str(a.get("line_id",""))): errors.append(f"{aid}: line_id must look like L04")
        if not isinstance(a.get("order"),int): errors.append(f"{aid}: order must be an integer")
    return errors

def load_for_episode(episode):
    """Load a storyboard sidecar relative to the repository, not the process cwd.

    The render pipeline launches episode_engine.py with cwd=pipeline/, so a
    relative storyboards/<slug>.json path otherwise resolves to pipeline/storyboards.
    """
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    # Case-study boards define their own complete, line-synced visual sequence.
    # An episode-wide storyboard would replace those screens in episode_engine.
    if any(
        isinstance(line, dict)
        and isinstance(line.get("board"), dict)
        and line["board"].get("type") == "case_study"
        for line in episode.get("lines", [])
    ):
        print("storyboard sidecar: skipped; case-study boards are authoritative")
        return None
    explicit = os.environ.get("STORYBOARD") or episode.get("storyboard")
    slug = str(episode.get("slug") or episode.get("id") or "").lower()
    slug = re.sub(r"^(ep\d+[-_])", "", slug)
    if slug.startswith("s-"):
        slug = slug[2:]
    # Explicit selection is an intentional override. Automatic discovery must
    # be identity-scoped: never attach the generic RAG architecture to every
    # script whose title or content happens to mention RAG.
    candidates = [(explicit, True)] if explicit else []
    if slug:
        candidates.append((os.path.join("storyboards", slug + ".json"), False))
    if slug == "what-is-rag":
        candidates.append((os.path.join("storyboards", "rag-architecture.json"), False))
    identities = {episode.get("id"), episode.get("slug"), slug}
    for candidate, is_explicit in candidates:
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
        if is_explicit or data.get("episode_id") in identities:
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


def reveal_progress(elapsed, duration=.6):
    """Normalized left-to-right drawing progress for a newly revealed diagram element."""
    if elapsed <= 0: return 0.0
    if duration <= 0: return 1.0
    return max(0.0, min(1.0, elapsed / duration))


def typewriter_text(text, elapsed, duration=.55):
    """Reveal a label progressively, returning the visible prefix for this frame."""
    text = str(text)
    progress = reveal_progress(elapsed, duration)
    return text[:int(len(text) * progress)]


def packet_position(source, target, elapsed, duration=.85):
    """Return a packet position while in flight; None once its animation has finished."""
    if elapsed < 0 or elapsed > duration: return None
    u=max(0.0,min(1.0,elapsed/duration))
    return (source[0]+(target[0]-source[0])*u,source[1]+(target[1]-source[1])*u)


def stage_connector_anchors(source,target,width,height):
    """Arrow endpoints on the card edges for the staged 2-column storyboard layout."""
    x0,y0=source; x1,y1=target; dx=x1-x0; dy=y1-y0
    if dx==0 and dy==0: return source,target
    scale=min((width/2)/abs(dx) if dx else float("inf"),
              (height/2)/abs(dy) if dy else float("inf"))
    return (x0+dx*scale,y0+dy*scale),(x1-dx*scale,y1-dy*scale)


def active_visual_stage(stage_times, timestamp):
    """Index of the latest visual stage whose cue has started, or None before the first cue."""
    active=[i for i,start in enumerate(stage_times) if timestamp >= start]
    return active[-1] if active else None


def active_note(note_events, timestamp):
    """Latest narration-synced explanatory note, or None before its cue."""
    active=[(at,text) for at,text in note_events if timestamp >= at]
    return active[-1][1] if active else None


def build(E,data,lines,t0,t1,word_time,add_element,bx,by,bw,bh,skia_module):
    objects={o["id"]:dict(o) for o in data["objects"]}; connectors={c["id"]:c for c in data["connectors"]}; actions=[]
    for a in data["actions"]:
        index=int(a["line_id"][1:])-1
        if index<0 or index>=len(lines): raise ValueError(f"{a['id']}: line_id outside episode timing")
        if a.get("cue") and a["cue"].lower() not in lines[index]["text"].lower(): raise ValueError(f"{a['id']}: cue '{a['cue']}' is not in {a['line_id']}")
        actions.append((word_time(index,a.get("cue","").split()[0] if a.get("cue") else ""),a))
    actions.sort(key=lambda x:(x[0],x[1]["line_id"],x[1]["order"]))
    note_events=[(at,a["payload"]["text"]) for at,a in actions if a.get("type")=="show_note" and a.get("payload",{}).get("text")]
    # Start after the authored opening title, not at the first late architecture cue.
    if len(lines)>1: t0=max(t0,lines[1]["start"])
    def paint(color,alpha=1,stroke=0):
        h=color.lstrip("#"); p=skia_module.Paint(AntiAlias=True,Color=skia_module.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(255*alpha)))
        if stroke: p.setStyle(skia_module.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia_module.Paint.kRound_Cap)
        return p
    def draw(c,t,e):
        c.save()
        c.clipRect(skia_module.Rect.MakeXYWH(bx,by,bw,bh))
        viewport_width=float(data.get("canvas",{}).get("viewport_width",1.0))
        pan_events=[(at,a.get("payload",{}).get("x",0.0)) for at,a in actions if a.get("type")=="pan_view" and t>=at]
        camera_x=0.0
        if pan_events:
            current_index=len(pan_events)-1
            current_at,target_x=pan_events[current_index]
            previous_x=pan_events[current_index-1][1] if current_index else 0.0
            progress=max(0.0,min(1.0,(t-current_at)/0.9))
            eased=progress*progress*(3-2*progress)
            camera_x=previous_x+(target_x-previous_x)*eased
        visible_o=set(); visible_c=set(); active_o=set(); active_c=set(); labels={i:o["label"] for i,o in objects.items()}; packets=[]; first_seen_o={}; first_seen_c={}
        note=active_note(note_events,t)
        for at,a in actions:
            if t<at: continue
            typ,target=a["type"],a.get("target")
            if typ=="reveal_object":
                visible_o.add(target); first_seen_o.setdefault(target,at)
            elif typ=="hide_object":
                visible_o.discard(target); active_o.discard(target)
            elif typ=="reveal_connector":
                visible_c.add(target); first_seen_c.setdefault(target,at)
                packets.append((at,target,connectors[target].get("label","DATA")))
            elif typ=="hide_connector":
                visible_c.discard(target); active_c.discard(target)
            elif typ=="highlight_object":
                active_o.clear(); active_o.add(target)
            elif typ=="highlight_connector":
                active_c.clear(); active_c.add(target)
            elif typ=="update_label": labels[target]=a.get("payload",{}).get("label",labels[target])
            elif typ=="send_packet": packets.append((at,target,a.get("payload",{}).get("label","DATA")))
        geom={}
        for oid in visible_o:
            p=objects[oid]["position"]; geom[oid]=(bx+((p["x"]+p["width"]/2-camera_x)/viewport_width)*bw,by+(p["y"]+p["height"]/2)*bh,max(112 if objects[oid].get("style")=="optional" else 156,p["width"]*bw/viewport_width),max(72 if objects[oid].get("style")=="optional" else 104,p["height"]*bh))
        for lane in data["lanes"]:
            p=lane["position"]; x,y,w,h=bx+((p["x"]-camera_x)/viewport_width)*bw,by+p["y"]*bh,p["width"]*bw/viewport_width,p["height"]*bh
            lane_starts=[first_seen_o[oid] for oid,obj in objects.items() if obj.get("lane")==lane["id"] and oid in first_seen_o]
            if not lane_starts: continue
            lane_age=max(0.0,t-min(lane_starts)); lane_progress=reveal_progress(lane_age,.62)
            if lane_progress <= 0: continue
            c.save()
            c.clipRect(skia_module.Rect.MakeXYWH(x,y,max(1,w*lane_progress),h))
            r=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(x,y,w,h),16,16)
            c.drawRRect(r,paint("#EEF4FB",.42)); c.drawRRect(r,paint("#B8C9DD",.55,2))
            lane_label=typewriter_text(lane["label"].upper(),lane_age-.12,.5)
            if lane_label: E.big_text(c,lane_label,x+w/2,y+26,36,"#38516F",w-32,lines=1,min_size=27)
            c.restore()
        if not visible_o:
            E.big_text(c,data.get("opening_label","ONE CONNECTED PIPELINE"),bx+bw/2,by+bh*0.49,36,"#1769C2",bw*.86,lines=1,min_size=28)
        for cid in visible_c:
            con=connectors[cid]
            if con["from"] not in geom or con["to"] not in geom: continue
            (x0,y0),(x1,y1)=connector_anchors(geom[con["from"]],geom[con["to"]])
            col="#D97706" if con.get("kind")=="optional" else ("#1769C2" if cid in active_c else "#70849D")
            path=skia_module.Path(); path.moveTo(x0,y0)
            route_y=None
            if con.get("route")=="elbow":
                mid=(y0+y1)/2; path.lineTo(x0,mid); path.lineTo(x1,mid)
            elif con.get("route")=="overhead":
                route_y=min(y0,y1)-bh*con.get("route_offset",.14); path.lineTo(x0,route_y); path.lineTo(x1,route_y)
            path.lineTo(x1,y1)
            connector_age=max(0.0,t-first_seen_c.get(cid,t))
            connector_progress=reveal_progress(connector_age,.58)
            measure=skia_module.PathMeasure(path,False); segment=skia_module.Path()
            measure.getSegment(0,measure.getLength()*connector_progress,segment,True)
            c.drawPath(segment,paint(col,.95,5))
            if connector_progress >= 1.0:
                ang=math.atan2(y1-y0,x1-x0); ah=14
                tri=skia_module.Path(); tri.moveTo(x1,y1); tri.lineTo(x1-ah*math.cos(ang-.55),y1-ah*math.sin(ang-.55)); tri.lineTo(x1-ah*math.cos(ang+.55),y1-ah*math.sin(ang+.55)); tri.close(); c.drawPath(tri,paint(col))
            if con.get("label") and connector_age > .12:
                # Compact label chips are typed on only after most of the connector has drawn.
                lx=(x0+x1)/2 + con.get("label_dx",0)
                ly=(route_y-24 if route_y is not None else (y0+y1)/2 - 24) + con.get("label_dy",0)
                label=typewriter_text(con["label"],connector_age-.12,.42)
                if label:
                    chip_w=min(104,max(58,len(con["label"])*12+18))
                    chip=skia_module.RRect.MakeRectXY(
                        skia_module.Rect.MakeXYWH(lx-chip_w/2,ly-17,chip_w,32),10,10)
                    c.drawRRect(chip,paint("#FFFFFF",.96))
                    E.big_text(c,label,lx,ly,25,"#53657D",chip_w-10,lines=1,min_size=19)
        for oid in visible_o:
            obj=objects[oid]; x,y,w,h=geom[oid]; optional=obj.get("style")=="optional"
            age=max(0.0,t-first_seen_o.get(oid,t)); alpha=min(1.0,age/.24); scale=(.66 if optional else .84)+(.34 if optional else .16)*alpha
            draw_progress=reveal_progress(age,.68)
            icon_y=y-(12 if optional else 22); icon_color="#D97706" if optional else ("#1769C2" if oid in active_o else "#238A83")
            # Reveal the icon/card from left to right, like its outline is being drawn.
            c.save()
            c.clipRect(skia_module.Rect.MakeXYWH(x-w/2-4,icon_y-(34 if optional else 54),max(1,w*draw_progress),108 if optional else 158))
            # Bounded cards reserve clear space for each label and detail.
            card_h=104 if optional else 150
            card=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(x-w/2,icon_y-(34 if optional else 52),w,card_h),16,16)
            c.drawRRect(card,paint("#FFFFFF",.97*alpha))
            c.drawRRect(card,paint("#D7E2EF",alpha,2))
            c.drawCircle(x,icon_y,(29 if optional else 43)*scale,paint("#EAF3F7",alpha))
            if obj["kind"]=="document":
                for off in (-9,0,9):
                    rr=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(x-15*scale+off*scale,icon_y-19*scale,25*scale,34*scale),3,3)
                    c.drawRRect(rr,paint("#FFFFFF",alpha)); c.drawRRect(rr,paint(icon_color,alpha,2))
            elif obj["kind"]=="process":
                c.drawCircle(x,icon_y,17*scale,paint(icon_color,alpha,4)); c.drawCircle(x,icon_y,6*scale,paint(icon_color,alpha))
                for ang in (0,math.pi/2,math.pi,3*math.pi/2):
                    path=skia_module.Path(); path.moveTo(x+23*scale*math.cos(ang),icon_y+23*scale*math.sin(ang)); path.lineTo(x+29*scale*math.cos(ang),icon_y+29*scale*math.sin(ang)); c.drawPath(path,paint(icon_color,alpha,4))
            elif obj["kind"]=="model":
                pts=[(-13,-7),(0,-17),(14,-5),(-10,12),(9,13),(0,0)]
                for ax,ay in pts: c.drawCircle(x+ax*scale,icon_y+ay*scale,5*scale,paint(icon_color,alpha))
                for aa,bb in ((0,1),(1,2),(0,3),(3,5),(5,2),(5,4),(2,4)):
                    path=skia_module.Path(); path.moveTo(x+pts[aa][0]*scale,icon_y+pts[aa][1]*scale); path.lineTo(x+pts[bb][0]*scale,icon_y+pts[bb][1]*scale); c.drawPath(path,paint(icon_color,alpha,2))
            elif obj["kind"]=="store":
                c.drawOval(skia_module.Rect.MakeXYWH(x-22*scale,icon_y-17*scale,44*scale,13*scale),paint(icon_color,alpha,3))
                path=skia_module.Path(); path.moveTo(x-22*scale,icon_y-10*scale); path.lineTo(x-22*scale,icon_y+17*scale); path.moveTo(x+22*scale,icon_y-10*scale); path.lineTo(x+22*scale,icon_y+17*scale); c.drawPath(path,paint(icon_color,alpha,3))
                c.drawOval(skia_module.Rect.MakeXYWH(x-22*scale,icon_y+10*scale,44*scale,13*scale),paint(icon_color,alpha,3))
            elif obj["kind"] in ("actor","data"):
                rr=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(x-24*scale,icon_y-17*scale,48*scale,32*scale),9,9)
                c.drawRRect(rr,paint("#FFFFFF",alpha)); c.drawRRect(rr,paint(icon_color,alpha,3))
                for dx in (-10,0,10): c.drawCircle(x+dx*scale,icon_y-1*scale,2.5*scale,paint(icon_color,alpha))
            elif obj["kind"]=="output":
                rr=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(x-24*scale,icon_y-17*scale,48*scale,32*scale),9,9)
                c.drawRRect(rr,paint("#FFF8E8",alpha)); c.drawRRect(rr,paint("#D97706",alpha,3))
                for yy in (-7,1,9):
                    path=skia_module.Path(); path.moveTo(x-13*scale,icon_y+yy*scale); path.lineTo(x+13*scale,icon_y+yy*scale); c.drawPath(path,paint("#D97706",alpha,2))
            elif obj["kind"]=="boundary":
                rr=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(x-25*scale,icon_y-18*scale,50*scale,36*scale),7,7)
                c.drawRRect(rr,paint("#FFFFFF",alpha)); c.drawRRect(rr,paint(icon_color,alpha,3)); c.drawCircle(x,icon_y,7*scale,paint(icon_color,alpha))
            label_text=typewriter_text(labels[oid].upper(),age-.10,.58)
            if label_text: E.big_text(c,label_text,x,y+(24 if optional else 42),30 if optional else 40,"#D97706" if optional else "#1E2D44",w-14,lines=2,min_size=23 if optional else 29)
            if obj.get("detail"):
                detail_text=typewriter_text(obj["detail"],age-.48,.52)
                if detail_text: E.big_text(c,detail_text,x,y+(54 if optional else 82),20 if optional else 27,"#5A6B80",w-14,lines=2,min_size=16 if optional else 21)
            c.restore()
        if note:
            # Dedicated explanation strip uses the board's lower safe area; architecture stays visible above.
            nx=bx+bw*.05; nw=bw*.90; nh=bh*.12; ny=by+bh*.025
            panel=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(nx,ny,nw,nh),18,18)
            c.drawRRect(panel,paint("#EAF3FB",.98)); c.drawRRect(panel,paint("#7BA5CE",.95,2))
            E.big_text(c,note,bx+bw*.5,ny+nh*.55,38,"#173B63",nw-40,lines=2,min_size=28)
        for at,cid,label in packets:
            if t-at > .9: continue
            con=connectors[cid]
            if cid not in visible_c or con["from"] not in geom or con["to"] not in geom: continue
            a,b=connector_anchors(geom[con["from"]],geom[con["to"]])
            pos=packet_position(a,b,t-at)
            if pos is None: continue
            x,y=pos
            pulse=1.0+0.35*max(0.0,1.0-(t-at)/.9)
            c.drawCircle(x,y,15*pulse,paint("#F59E0B",.22)); c.drawCircle(x,y,7*pulse,paint("#F59E0B"))
        c.restore()
    add_element(t0,t1,draw,None,(bx+bw/2,by+bh/2))
