"""Opt-in renderer for AInation persistent storyboard sidecars (contract v0.1)."""
import json, os, re, math
KINDS={"document","process","model","store","actor","data","boundary","output","note"}
ACTION_TYPES={"reveal_object","reveal_connector","hide_object","hide_connector","highlight_object","highlight_connector","send_packet","update_label","show_note"}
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
    def draw(c,t,e):
        visible_o=set(); visible_c=set(); active_o=set(); active_c=set(); labels={i:o["label"] for i,o in objects.items()}; packets=[]; first_seen_o={}; first_seen_c={}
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
            # Narration-synchronised entrance: each object fades/scales in at its spoken cue.
            age=max(0.0,t-first_seen_o.get(oid,t)); alpha=min(1.0,age/.24)
            scale=.84+.16*alpha
            icon_y=y-12
            icon_color="#D97706" if optional else ("#1769C2" if oid in active_o else "#238A83")
            c.drawCircle(x,icon_y,31*scale,paint("#EAF3F7",alpha))
            # Purpose-built visual metaphors replace the old grid of bordered text cards.
            if obj["kind"]=="document":
                for off in (-9,0,9):
                    rr=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(x-15*scale+off*scale,icon_y-19*scale,25*scale,34*scale),3,3)
                    c.drawRRect(rr,paint("#FFFFFF",alpha)); c.drawRRect(rr,paint(icon_color,alpha,2))
            elif obj["kind"]=="process":
                c.drawCircle(x,icon_y,17*scale,paint(icon_color,alpha,4))
                c.drawCircle(x,icon_y,6*scale,paint(icon_color,alpha))
                for ang in (0,math.pi/2,math.pi,3*math.pi/2):
                    x1=x+23*scale*math.cos(ang); y1=icon_y+23*scale*math.sin(ang)
                    x2=x+29*scale*math.cos(ang); y2=icon_y+29*scale*math.sin(ang)
                    path=skia_module.Path(); path.moveTo(x1,y1); path.lineTo(x2,y2); c.drawPath(path,paint(icon_color,alpha,4))
            elif obj["kind"]=="model":
                pts=[(-13,-7),(0,-17),(14,-5),(-10,12),(9,13),(0,0)]
                for ax,ay in pts:
                    c.drawCircle(x+ax*scale,icon_y+ay*scale,5*scale,paint(icon_color,alpha))
                for a,b in ((0,1),(1,2),(0,3),(3,5),(5,2),(5,4),(2,4)):
                    path=skia_module.Path(); path.moveTo(x+pts[a][0]*scale,icon_y+pts[a][1]*scale); path.lineTo(x+pts[b][0]*scale,icon_y+pts[b][1]*scale)
                    c.drawPath(path,paint(icon_color,alpha,2))
            elif obj["kind"]=="store":
                oval=skia_module.Rect.MakeXYWH(x-22*scale,icon_y-17*scale,44*scale,13*scale)
                c.drawOval(oval,paint(icon_color,alpha,3))
                path=skia_module.Path(); path.moveTo(x-22*scale,icon_y-10*scale); path.lineTo(x-22*scale,icon_y+17*scale); path.moveTo(x+22*scale,icon_y-10*scale); path.lineTo(x+22*scale,icon_y+17*scale)
                c.drawPath(path,paint(icon_color,alpha,3))
                c.drawOval(skia_module.Rect.MakeXYWH(x-22*scale,icon_y+10*scale,44*scale,13*scale),paint(icon_color,alpha,3))
            elif obj["kind"] in ("actor","data"):
                rr=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(x-24*scale,icon_y-17*scale,48*scale,32*scale),9,9)
                c.drawRRect(rr,paint("#FFFFFF",alpha)); c.drawRRect(rr,paint(icon_color,alpha,3))
                tail=skia_module.Path(); tail.moveTo(x-8*scale,icon_y+15*scale); tail.lineTo(x-15*scale,icon_y+24*scale); tail.lineTo(x+1*scale,icon_y+15*scale); c.drawPath(tail,paint(icon_color,alpha,3))
                for dx in (-10,0,10): c.drawCircle(x+dx*scale,icon_y-1*scale,2.5*scale,paint(icon_color,alpha))
            elif obj["kind"]=="output":
                rr=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(x-24*scale,icon_y-17*scale,48*scale,32*scale),9,9)
                c.drawRRect(rr,paint("#FFF8E8",alpha)); c.drawRRect(rr,paint("#D97706",alpha,3))
                for yy in (-7,1,9):
                    path=skia_module.Path(); path.moveTo(x-13*scale,icon_y+yy*scale); path.lineTo(x+13*scale,icon_y+yy*scale); c.drawPath(path,paint("#D97706",alpha,2))
            elif obj["kind"]=="boundary":
                rr=skia_module.RRect.MakeRectXY(skia_module.Rect.MakeXYWH(x-25*scale,icon_y-18*scale,50*scale,36*scale),7,7)
                c.drawRRect(rr,paint("#FFFFFF",alpha)); c.drawRRect(rr,paint(icon_color,alpha,3))
                c.drawCircle(x,icon_y,7*scale,paint(icon_color,alpha))
            # Labels sit in open space below the illustration; no enclosing card or paragraph.
            label_color="#D97706" if optional else "#1E2D44"
            E.big_text(c,labels[oid].upper(),x,y+30,23,label_color,w-8,lines=2,min_size=17)
            if obj.get("detail"):
                E.big_text(c,obj["detail"],x,y+55,15,"#5A6B80",w-8,lines=1,min_size=12)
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
    add_element(t0,t1,draw,None,(bx+bw/2,by+bh/2))
