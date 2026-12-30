"""Floor plan sketches of the Sealed Vault designs: python3 Source/Art/vault_plans.py <out folder>
Rooms are (x, y, w, h, label, kind) on a 40x30 grid; doors are (x, y)."""
import math, sys
from PIL import Image, ImageDraw, ImageFont
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"
S, W, H, TOP = 24, 40 * 24 + 40, 30 * 24, 74
COL = dict(way="#4a5563", room="#6b7a8c", clue="#3f7f86", danger="#a5483f", sleep="#c9963a", cave="#5b4636")
KEY = [("way", "way in"), ("room", "room"), ("clue", "clue"), ("danger", "danger"), ("sleep", "sleepers")]
P = {
 "quarantine": [
  ("The Plague Hospital", [(0,13,5,5,"Airlock","way"),(5,14,27,3,"","way"),(5,6,8,8,"Triage","clue"),(13,4,10,10,"Ward A","room"),(23,6,9,8,"Operating","room"),(5,17,8,8,"Pharmacy","clue"),(13,17,10,10,"Ward B","danger"),(23,17,9,8,"Morgue","clue"),(32,9,8,13,"Sleepers","sleep")],
   [(5,15),(9,14),(18,14),(27,14),(9,17),(18,17),(27,17),(32,15)]),
  ("The Cure Lab", [(16,0,8,4,"Airlock","way"),(16,4,8,4,"Showers","danger"),(12,8,16,10,"Main lab","clue"),(0,8,12,10,"Test animals","danger"),(28,8,12,10,"Samples","clue"),(4,18,12,9,"Vaccine lab","room"),(16,18,12,11,"Sleepers","sleep"),(28,18,11,8,"Director","clue")],
   [(20,4),(20,8),(12,13),(28,13),(14,18),(22,18),(33,18)]),
  ("The Rings", [("ring",20,15,14.5,"Staff ring","room"),("ring",20,15,9.8,"Treatment ring","danger"),("ring",20,15,5.2,"Sleepers","sleep"),(0,13,6,4,"Airlock","way")],
   [(5.6,15),(29.8,15),(20,20.2)]),
  ("The Sanatorium", [(12,2,16,7,"Reception","clue"),(3,2,9,7,"Kitchen","room"),(28,2,9,7,"Nurses","clue"),(12,9,16,12,"Overgrown garden","danger"),(0,9,12,12,"Therapy","room"),(28,9,12,12,"Scan suite","clue"),(12,21,16,8,"Sleepers","sleep")],
   [(20,2),(12,5),(28,5),(20,9),(12,15),(28,15),(20,21)])],
 "betrayal": [
  ("Two Classes", [(0,4,12,9,"Bunks for 60","room"),(0,13,12,9,"Bunks for 60","clue"),(12,9,5,8,"Gate","danger"),(17,1,14,10,"Ballroom","clue"),(31,1,9,8,"Wine cellar","room"),(17,11,14,9,"Suites","clue"),(31,9,9,9,"Treasury","danger"),(17,20,14,9,"Sleepers","sleep")],
   [(0,8),(6,13),(12,11),(12,15),(17,10),(17,14),(31,5),(31,13),(24,11),(24,20)]),
  ("The Last Platform", [(0,12,14,5,"The queue","bones"),(14,10,6,9,"Gates","clue"),(20,8,12,13,"Platform","room"),(20,21,20,5,"Dead train","danger"),(20,1,12,7,"Lounge","clue"),(32,8,8,13,"Sleepers","sleep")],
   [(14,14),(20,14),(26,8),(26,21),(32,14)]),
  ("The Fort", [(0,8,11,14,"Killing ground","bones"),(11,3,8,8,"Gun room","danger"),(11,11,8,8,"Gate","way"),(11,19,8,8,"Gun room","danger"),(19,3,10,8,"Armory","room"),(19,11,10,8,"Command","clue"),(19,19,10,8,"Barracks","clue"),(29,8,11,14,"Sleepers","sleep")],
   [(11,15),(15,11),(15,19),(19,15),(24,11),(24,19),(29,15)]),
  ("The Lottery", [(10,8,18,12,"Assembly hall","clue"),(10,1,9,7,"Draw room","clue"),(19,1,9,7,"Records","clue"),(0,8,10,6,"Furnace","room"),(0,14,10,6,"Cells","danger"),(10,20,18,8,"Officers","room"),(28,8,12,12,"Sleepers","sleep")],
   [(14,8),(23,8),(10,11),(10,17),(19,20),(28,14)])],
 "not_right": [
  ("The Barricades", [(0,12,4,5,"","way"),(4,13,28,3,"","way")]+[(4+i*7,5,7,8,t,k) for i,(t,k) in enumerate([("Room 1","room"),("Room 2","clue"),("Room 3","danger"),("Room 4","room")])]+[(4+i*7,16,7,8,t,k) for i,(t,k) in enumerate([("Room 5","clue"),("Room 6","room"),("Room 7","clue"),("School","danger")])]+[(32,8,8,13,"Sleepers","sleep")],
   [(4,14),(11,9),(18,9),(11,20),(25,20),(32,14)]),
  ("The Watchtower", [("cells",20,15,14.5,"Cells","danger"),("ring",20,15,9,"","way"),("ring",20,15,5,"Watchers","clue"),(0,13,6,4,"Way in","way"),(32,12,8,6,"Sleepers","sleep")],
   [(5.6,15),(15,15),(32,15)]),
  ("The Twins", [(17,11,6,7,"Way in","way"),(9,11,8,7,"Mess","room"),(23,11,8,7,"Mess","room"),(9,3,8,8,"Clinic","clue"),(23,3,8,8,"Clinic","danger"),(0,8,9,13,"Sleepers","sleep"),(31,8,9,13,"Sleepers?","sleep"),(9,18,8,8,"Rooms","clue"),(23,18,8,8,"Rooms","clue")],
   [(17,14),(23,14),(13,11),(27,11),(9,14),(31,14),(13,18),(27,18)]),
  ("The Dig", [("cave",0,17,40,13,"What they dug into","danger"),(15,0,9,5,"Way in","way"),(4,5,10,8,"Drill store","clue"),(14,5,11,8,"Workshop","room"),(25,5,11,8,"Sleepers","sleep"),(17,13,6,6,"Shaft","way")],
   [(19,5),(14,9),(25,9),(20,13),(20,19)])]}
def label(d, x, y, t, f):
    lines = t.split("|")
    for i, l in enumerate(lines): d.text((x, y + (i - (len(lines) - 1) / 2) * 30), l, fill="white", font=f, anchor="mm", stroke_width=2, stroke_fill="#1d2126")
def draw(out):
    big, mid, small = (ImageFont.truetype(F % b, n) for b, n in (("-Bold", 36), ("-Bold", 25), ("", 24)))
    for name, plans in P.items():
        im = Image.new("RGB", (W, (H + TOP + 20) * len(plans) + 60), "#1d2126"); d = ImageDraw.Draw(im); x = 20
        for k, t in KEY + ([("bones", "skeletons")] if name == "betrayal" else []):
            d.rectangle((x, 16, x + 24, 40), fill="#8d8772" if k == "bones" else COL[k]); d.text((x + 32, 28), t, fill="#d5dae0", font=small, anchor="lm"); x += 54 + d.textlength(t, small) + 14
        for n, (title, rooms, doors) in enumerate(plans):
            oy = 60 + n * (H + TOP + 20); d.text((20, oy + 36), "%d. %s" % (n + 1, title), fill="#f1e3bf", font=big, anchor="lm"); oy += TOP
            texts = []
            for r in rooms:
                if isinstance(r[0], str) and r[0] != "cave":
                    k, cx, cy, rad, t, c = r; cx = 20 + cx * S; cy = oy + cy * S; R = rad * S
                    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=COL[c], outline="#0e1114", width=8)
                    if k == "cells":
                        for i in range(14):
                            a = (i + .5) * math.tau / 14; d.line((cx, cy, cx + R * math.cos(a), cy + R * math.sin(a)), fill="#0e1114", width=8)
                    texts.append((cx, cy if rad < 6 else cy - R + 46, t)); continue
                cave = r[0] == "cave"; X, Y, w, h, t, c = r[1:] if cave else r
                b = (20 + X * S, oy + Y * S, 20 + (X + w) * S, oy + (Y + h) * S)
                if cave:
                    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
                    pts = [(cx + (b[2] - b[0]) / 2 * math.cos(a) * (1 - .13 * abs(math.sin(a * 5))), cy + (b[3] - b[1]) / 2 * math.sin(a) * (1 - .16 * abs(math.cos(a * 4)))) for a in (i * math.tau / 72 for i in range(72))]
                    d.polygon(pts, fill=COL["cave"], outline="#0e1114"); texts.append((cx, cy + 40, t)); continue
                d.rectangle(b, fill="#5c5849" if c == "bones" else COL[c], outline="#0e1114", width=6)
                if c == "bones":
                    for i in range(int(w * h / 5)):
                        px = b[0] + 20 + (i * 97) % (b[2] - b[0] - 40); py = b[1] + 16 + (i * 53) % (b[3] - b[1] - 32)
                        d.line((px - 7, py - 4, px + 7, py + 4), fill="#d8d0b4", width=4); d.ellipse((px + 5, py - 8, px + 15, py + 2), fill="#d8d0b4")
                if t: texts.append(((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, t))
            for x0, y0 in doors: d.rectangle((20 + x0 * S - 11, oy + y0 * S - 11, 20 + x0 * S + 11, oy + y0 * S + 11), fill="#e9edf1", outline="#0e1114", width=3)
            for a, b_, t in texts: label(d, a, b_, t, mid)
        im.save("%s/vault_plans_%s.png" % (out, name))
draw(sys.argv[1])
