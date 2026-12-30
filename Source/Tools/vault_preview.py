"""Checks a vault's rooms and draws it: python3 Source/Tools/vault_preview.py <VaultDef> <out.png> [folders with textures ...]
Reports letters nobody knows, rows of the wrong length, things that overlap or block a door, and rooms nobody can reach."""
import sys, os, glob, re, random, xml.etree.ElementTree as ET
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EXTRA = sys.argv[3:]
defs, base = {}, {}
for f in glob.glob(R + "/Defs/**/*.xml", recursive=True) + [g for e in EXTRA for g in glob.glob(e + "/**/Defs/**/*.xml", recursive=True)]:
    try: root = ET.fromstring(open(f, encoding="utf-8-sig").read())
    except ET.ParseError: continue
    for n in root:
        if not isinstance(n.tag, str): continue
        if n.get("Name"): base[n.get("Name")] = n
        if n.findtext("defName"): defs.setdefault(n.findtext("defName"), n)
def val(name, path):
    n = defs.get(name)
    while n is not None:
        v = n.findtext(path)
        if v is not None: return v.strip()
        n = base.get(n.get("ParentName"))
def pair(t, d=(1, 1)):
    if not t: return d
    v = [float(x) for x in t.strip("()").split(",")]; return (v[0], v[-1])
TEX = [R + "/Textures"] + [p for e in EXTRA for p in glob.glob(e + "/**/Textures", recursive=True) + glob.glob(e + "/Game art source - *", recursive=False)]
def texture(name, rot):
    t = (val(name, "graphicData/texPath") or "").replace("RustedBarbedWireFence_Atlas", "AncientRazorWire"); side = {"N": "_north", "S": "_south", "E": "_east", "W": "_east"}[rot]
    for r in TEX:
        for c in (t + side, t, t + "A", t + "_south", t + "_north"):
            if os.path.isfile(f"{r}/{c}.png"): return Image.open(f"{r}/{c}.png").convert("RGBA")
        for g in sorted(glob.glob(f"{r}/{t}/*.png")): return Image.open(g).convert("RGBA")
bad = []
def main(vault, out, T=40):
    random.seed(7); v = defs[vault]; W, H = (int(x) for x in pair(v.findtext("size"))); pal = defs[v.findtext("palette")]
    keys = {}
    for li in pal.find("keys"):
        p = li.text.split(); keys[p[0]] = (p[1], p[2], float(p[3]) if len(p) > 3 else 1)
        if p[1] not in ("machine", "skeleton") and p[1] not in defs: bad.append("palette: no such thing as " + p[1])
    grid = [["_"] * W for _ in range(H)]; solid = set(); things = []; used = set()
    rooms = []
    for li in v.find("rooms"):
        x, y, w, h = (int(a) for a in li.findtext("rect").strip("()").split(",")); rooms.append((li.findtext("name"), x, y, w, h))
        for j in range(h):
            for i in range(w):
                if grid[y + j][x + i] != "_": bad.append(f"{li.findtext('name')} overlaps another room")
                grid[y + j][x + i] = "."
        for ver in li.find("versions"):
            rows = [r.text for r in defs[ver.text].find("rows")]
            if len(rows) != h: bad.append(f"{ver.text}: {len(rows)} rows, wants {h}")
            for k, r in enumerate(rows):
                if len(r) != w: bad.append(f"{ver.text} row {k}: {len(r)} wide, wants {w}")
            cover = {}
            for j, r in enumerate(rows):
                for i, c in enumerate(r):
                    if c in ".,": continue
                    if c not in keys: bad.append(f"{ver.text}: unknown letter {c}"); continue
                    used.add(c); n, rot, ch = keys[c]
                    if n in ("machine", "skeleton"): continue
                    sx, sy = (int(a) for a in pair(val(n, "size"))); sx, sy = (sy, sx) if rot in "EW" else (sx, sy)
                    for b in range(sy):
                        for a in range(sx):
                            q = (i + a, j + b)
                            if q in cover: bad.append(f"{ver.text}: {n} at {i},{j} overlaps {cover[q]}")
                            cover[q] = n
                            if q[0] >= w or q[1] >= h: bad.append(f"{ver.text}: {n} at {i},{j} sticks out"); continue
                            if (a or b) and rows[q[1]][q[0]] != ",": bad.append(f"{ver.text}: {n} at {i},{j} covers '{rows[q[1]][q[0]]}' at {q}")
            for j, r in enumerate(rows):
                for i, c in enumerate(r):
                    if c == "," and (i, j) not in cover: bad.append(f"{ver.text}: loose ',' at {i},{j}")
        pick = random.choice([d.text for d in li.find("versions")]); d = defs[pick]
        for j, r in enumerate(x_.text for x_ in d.find("rows")):
            for i, c in enumerate(r):
                if c in keys and (random.random() < keys[c][2]): things.append((x + i, y + j, *keys[c][:2]) if keys[c][0] != "skeleton" else (x + i, y + j, "~dead", "S"))
        for m in (d.find("mess") if d.find("mess") is not None else []):
            n, k = m.text.split()
            for _ in range(int(k)): things.append((x + random.randrange(w), y + random.randrange(h), "~" + n, "S"))
        if d.findtext("dead"):
            for _ in range(int(d.findtext("dead").split("~")[1])): things.append((x + random.randrange(w), y + random.randrange(h), "~dead", "S"))
    doors = []
    for li in v.find("doors"):
        x, y, n = li.text.split(); x, y = int(x), int(y); doors.append((x, y, n)); shut = "Glass" in n and "Broken" not in n
        if grid[y][x] != "_": bad.append(f"door {li.text} isn't in a wall")
        grid[y][x] = "#" if shut else "+"
    for x, y, n, rot in things:
        if n[0] == "~" or n == "machine" or val(n, "passability") == "Standable": continue
        sx, sy = (int(a) for a in pair(val(n, "size"))); sx, sy = (sy, sx) if rot in "EW" else (sx, sy)
        solid |= {(x + a, y + b) for a in range(sx) for b in range(sy)}
    for x, y, n in doors:
        if "Glass" in n: continue
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if grid[y + b][x + a] == "." and (x + a, y + b) in solid: bad.append(f"door at {x},{y} is blocked at {x + a},{y + b}")
    e = rooms[0]; todo = [(e[1] + e[3] - 1, e[2] + e[4] - 1)]; seen = set(todo)
    while todo:
        x, y = todo.pop()
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + a, y + b)
            if q not in seen and 0 <= q[0] < W and 0 <= q[1] < H and grid[q[1]][q[0]] in ".+" and q not in solid: seen.add(q); todo.append(q)
    for n, x, y, w, h in rooms:
        if not any((x + i, y + j) in seen for i in range(w) for j in range(h)): bad.append(n + " can't be reached")
    for c in set(keys) - used: print("letter not used yet:", c, keys[c][0])
    # A roof needs a wall or pillar within 6.9 tiles.
    posts = [(x, y) for y in range(-1, H + 1) for x in range(-1, W + 1) if not (0 <= x < W and 0 <= y < H and grid[y][x] == ".")] + [(t[0], t[1]) for t in things if "Wall" in t[2]]
    for n, x, y, w, h in rooms:
        far = [(x + i, y + j) for i in range(w) for j in range(h) if not any((x + i - a) ** 2 + (y + j - b) ** 2 <= 6.9 ** 2 for a, b in posts)]
        if far: bad.append(f"{n}: the roof has no support over {len(far)} tiles")
    im = Image.new("RGB", (W * T, H * T), "#2e2a28"); d = ImageDraw.Draw(im)
    for y in range(H):
        for x in range(W):
            c = grid[y][x]; near = any(grid[y + b][x + a] == "." for a in (-1, 0, 1) for b in (-1, 0, 1) if 0 <= x + a < W and 0 <= y + b < H)
            if c in ".+#": s = 58 + random.randrange(5); d.rectangle((x * T, y * T, x * T + T, y * T + T), fill=(s, s + 2, s + 1), outline=(52, 54, 53))
            elif near: d.rectangle((x * T, y * T, x * T + T, y * T + T), fill="#66706a"); d.rectangle((x * T, y * T + T * .72, x * T + T, y * T + T), fill="#4b544e")
    for x, y, n in doors:
        t = texture(n, "N") if n != "Door" else None
        if t: im.paste(t.resize((T, T), Image.LANCZOS), (x * T, y * T)); continue
        col = {"Door": "#8a7a5a"}.get(n, "#8f4a34" if "Chain" in n else "#a88a3c"); d.rectangle((x * T + 3, y * T + 3, x * T + T - 3, y * T + T - 3), fill=col, outline="black", width=3)
    missing = set(); FC = {"Dirt": "#4a4034", "Vomit": "#6d6b3a", "CorpseBile": "#4d5236", "Blood": "#5a2a26", "Doc": "#a8a69a", "Ash": "#222", "Fuel": "#3c3424", "Oil": "#1f1f1f", "Trash": "#6a6458", "Rubble": "#706a64", "Hair": "#3a3028", "Machine": "#555"}
    order = lambda t: (0 if t[2][0] == "~" and t[2] != "~dead" else 1 if val(t[2], "altitudeLayer") == "FloorEmplacement" or "Sign" in t[2] or "Papers" in t[2] or "Arrow" in t[2] else 2, t[1])
    for x, y, n, rot in sorted(things, key=order):
        if n[0] == "~":
            if (x, y) in solid and n == "~dead": continue
            cx, cy = x * T + T / 2 + random.randrange(-9, 9), y * T + T / 2 + random.randrange(-9, 9)
            if n == "~dead": d.ellipse((cx - 5, cy - 18, cx + 5, cy - 8), fill="#c9c2a8", outline="black"); d.line((cx, cy - 8, cx, cy + 8), fill="#c9c2a8", width=5); d.line((cx - 9, cy - 3, cx + 9, cy + 1), fill="#c9c2a8", width=3); continue
            col = next((c for k, c in FC.items() if k in n), "#555"); r = random.randrange(5, 12); d.ellipse((cx - r, cy - r * .7, cx + r, cy + r * .7), fill=col); continue
        if n == "AncientFortifiedWall": d.rectangle((x * T, y * T, x * T + T, y * T + T), fill="#66706a"); d.rectangle((x * T, y * T + T * .72, x * T + T, y * T + T), fill="#4b544e"); continue
        if n == "machine": d.ellipse((x * T + 4, y * T + 4, x * T + T - 4, y * T + T - 4), fill="#5b6a78", outline="#c43", width=3); continue
        sx, sy = pair(val(n, "size")); dx, dy = pair(val(n, "graphicData/drawSize"), (sx, sy)); sx, sy, dx, dy = (sy, sx, dy, dx) if rot in "EW" else (sx, sy, dx, dy)
        t = texture(n, rot); cx, cy = (x + sx / 2) * T, (y + sy / 2) * T
        if t is None and "Chair" in n: d.rounded_rectangle((x * T + 8, y * T + 9, x * T + T - 8, y * T + T - 5), 6, fill="#6a6e66", outline="black", width=3); d.rounded_rectangle((x * T + 7, y * T + 24, x * T + T - 7, y * T + T - 4), 5, fill="#7d8279", outline="black", width=3); continue
        if t is None: missing.add(n); d.rectangle((x * T + 4, y * T + 4, (x + sx) * T - 4, (y + sy) * T - 4), fill="#77716a", outline="black", width=2); continue
        c = val(n, "graphicData/color")
        if c:
            c = [int(float(q)) for q in c.strip("()").split(",")]; ch = t.split(); t = Image.merge("RGBA", [p.point(lambda q, m=m: q * m // 255) for p, m in zip(ch, c[:3] + [c[3] if len(c) > 3 and c[3] else 255])])
        t = t.resize((max(1, int(dx * T)), max(1, int(dy * T))), Image.LANCZOS)
        if rot == "N" and "Arrow" in n: t = t.rotate(0)
        im.paste(t, (int(cx - t.width / 2), int(cy - t.height / 2)), t)
        if "SleeperCasket" in n: tag = Image.open(R + "/Textures/SloppyAdventures/Props/Tag.png").resize((17, 17)); im.paste(Image.new("RGB", (17, 17), random.choice(["#5c9e52", "#d99e33", "#b8382e"])), (int(cx + 1), int(cy + 8)), tag)
    im.save(out)
    if missing: print("no picture here for:", ", ".join(sorted(missing)))
    print("\n".join(dict.fromkeys(bad)) or "no problems"); return not bad
sys.exit(0 if main(sys.argv[1], sys.argv[2]) else 1)
