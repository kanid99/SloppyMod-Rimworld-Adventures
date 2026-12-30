"""Floor plan sketch of the Mech Foundry: python3 Source/Art/foundry_plan.py <out.png>"""
import sys
from PIL import Image, ImageDraw, ImageFont
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"; S, X0, Y0 = 32, 20, 150
COL = dict(way="#4a5563", room="#6b7a8c", clue="#3f7f86", danger="#a5483f", boss="#7d3b57", goal="#c9963a")
ROOMS = [(5,0,20,10,"The last hall","goal",(15,5)),(0,10,13,10,"Canteen|(shift clock)","clue",(6.5,15)),(13,10,8,7,"Foreman's|booth","clue",(17,13.5)),(21,10,9,7,"Parts store","room",(25.5,13.5)),
 (0,20,13,11,"Presses","danger",(8.5,28)),(13,17,17,17,"Assembly hall|(the Overseer)","boss",(24,25.5)),(0,31,13,10,"Smelter|(carvings)","clue",(8.5,36)),(0,41,13,9,"Scrap yard","way",(8.2,46)),
 (13,34,9,8,"Paint|shop","room",(20,38)),(22,34,8,8,"Reject|bin","clue",(26,38)),(13,42,17,8,"Loading bay|(order board)","clue",(24,45))]
DOORS = [(0,43),(10,41),(10,31),(13,29),(10,20),(17,17),(26,17),(17,10),(21,34),(27,34),(20.5,42),(13,44)]
LINE = [(4,48),(4,23.5),(16,23.5),(16,48),(28.5,48)]
big, mid, small = (ImageFont.truetype(F % b, n) for b, n in (("-Bold", 42), ("-Bold", 30), ("", 27)))
im = Image.new("RGB", (30 * S + 40, 50 * S + Y0 + 24), "#1d2126"); d = ImageDraw.Draw(im); P = lambda x, y: (X0 + x * S, Y0 + y * S)
d.text((20, 34), "The Mech Foundry", fill="#f1e3bf", font=big, anchor="lm"); x = 20
for k, t in (("way", "way in"), ("room", "room"), ("clue", "clue"), ("danger", "danger"), ("boss", "boss"), ("goal", "ending")):
    d.rectangle((x, 88, x + 28, 116), fill=COL[k]); d.text((x + 38, 102), t, fill="#d5dae0", font=small, anchor="lm"); x += 64 + d.textlength(t, small)
d.line((x, 102, x + 40, 102), fill="#d9d4c4", width=12); d.text((x + 50, 102), "line", fill="#d5dae0", font=small, anchor="lm")
for x, y, w, h, t, c, at in ROOMS: d.rectangle(P(x, y) + P(x + w, y + h), fill=COL[c], outline="#0e1114", width=7)
for y in (18.5, 32.5): d.line(P(14, y) + P(29, y), fill="#d8a9bd", width=5)          # the crane's rails, and the crane
d.line(P(20, 18.5) + P(20, 32.5), fill="#d8a9bd", width=12); d.ellipse(P(19, 28) + P(21, 30), fill="#d8a9bd", outline="#0e1114", width=4)
pts = [P(*p) for p in LINE]; d.line(pts, fill="#0e1114", width=40, joint="curve"); d.line(pts, fill="#d9d4c4", width=28, joint="curve")
for a, b in zip(LINE, LINE[1:]):
    dx, dy = (b[0] > a[0]) - (b[0] < a[0]), (b[1] > a[1]) - (b[1] < a[1]); n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) // 4)
    for i in range(1, n + 1):
        q = P(a[0] + dx * (i * 4 - 2), a[1] + dy * (i * 4 - 2)); d.polygon([(q[0] + dx * 11, q[1] + dy * 11), (q[0] - dx * 8 + dy * 10, q[1] - dy * 8 + dx * 10), (q[0] - dx * 8 - dy * 10, q[1] - dy * 8 - dx * 10)], fill="#5b574b")
for y in (22, 25, 28): d.rectangle(P(2.6, y + .6) + P(5.4, y + 1.5), fill="#5d1f19", outline="#0e1114", width=4)
for x, y in DOORS: a, b = P(x, y); d.rectangle((a - 14, b - 14, a + 14, b + 14), fill="#e9edf1", outline="#0e1114", width=4)
for *_, t, c, at in ROOMS:
    L = t.split("|"); a, b = P(*at)
    for i, l in enumerate(L): d.text((a, b + (i - (len(L) - 1) / 2) * 38), l, fill="white", font=mid if l[0] != "(" else small, anchor="mm", stroke_width=3, stroke_fill="#1d2126")
im.save(sys.argv[1])
