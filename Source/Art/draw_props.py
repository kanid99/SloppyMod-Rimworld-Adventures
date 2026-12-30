"""Draws the vault's props as vector shapes in the game's own look: python3 draw_props.py <out folder>
Rules, measured from the game's ancient furniture: green-gray paint and warm gray panels, a soft sheen, flat rust patches and
dark chips, thin dark edges inside, the front of a thing
is a flat darker strip under its top, and one even black outline round the whole silhouette (added last, from the alpha)."""
import io, sys, os, re, math, random
import cairosvg, numpy as np
from PIL import Image
from scipy import ndimage as nd
SS, OUT = 4, 6
DEFS = """<defs>
<linearGradient id="m" x1="0" y1="0" x2="1" y2=".55"><stop offset="0" stop-color="#4a544b"/><stop offset=".45" stop-color="#566157"/><stop offset="1" stop-color="#465047"/></linearGradient>
<linearGradient id="l" x1="0" y1="0" x2="1" y2=".6"><stop offset="0" stop-color="#6c6565"/><stop offset=".5" stop-color="#7d7575"/><stop offset="1" stop-color="#676060"/></linearGradient>
<linearGradient id="w" x1="0" y1="0" x2="1" y2=".7"><stop offset="0" stop-color="#8d8881"/><stop offset=".5" stop-color="#a5a097"/><stop offset="1" stop-color="#88827b"/></linearGradient>
<linearGradient id="d" x1="0" y1="0" x2="1" y2=".6"><stop offset="0" stop-color="#3f4341"/><stop offset=".5" stop-color="#4b504d"/><stop offset="1" stop-color="#3b3f3d"/></linearGradient>
<linearGradient id="k" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#262728"/><stop offset="1" stop-color="#38393a"/></linearGradient>
<linearGradient id="g" x1="0" y1="0" x2="1" y2=".8"><stop offset="0" stop-color="#6f807f"/><stop offset=".5" stop-color="#879896"/><stop offset="1" stop-color="#677877"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="1" y2=".7"><stop offset="0" stop-color="#5d4a35"/><stop offset=".5" stop-color="#705a40"/><stop offset="1" stop-color="#574530"/></linearGradient>
<linearGradient id="r" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6b6b6d"/><stop offset=".5" stop-color="#8f8f91"/><stop offset="1" stop-color="#646466"/></linearGradient>
</defs>"""
E = 'stroke="#343836" stroke-width="3" stroke-linejoin="round"'
def rect(x, y, w, h, f, r=0, e=E): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f if f[0] == "#" else "url(#" + f + ")"}" {e}/>'
def path(d, f, e=E): return f'<path d="{d}" fill="{f if f[0] in "#n" else "url(#" + f + ")"}" {e}/>'
def line(d, c, w): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def circ(x, y, r, f, e=E): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f if f[0] == "#" else "url(#" + f + ")"}" {e}/>'
NO = 'stroke="none"'; SH = 'stroke="none" opacity=".22"'
def bars(xs, y0, y1, skip=()): return "".join(line(f"M{x} {y0}V{y1}", "#2b2e2c", 11) + line(f"M{x} {y0}V{y1}", "#6f756f", 6) for x in xs if x not in skip)
STRAW = path("M44 150 L60 128 84 138 104 122 130 134 156 121 178 136 200 126 212 150 V182 H44Z", "#75694c", 'stroke="#574d36" stroke-width="3" stroke-linejoin="round"') + "".join(line(d, "#8f815d", 3) for d in ("M70 150l18 9", "M118 146l-14 12", "M150 150l20 6", "M186 144l-12 16", "M92 168l22-4", "M160 170l18-5"))
def cage(broken):
    s = rect(36, 34, 184, 150, "k") + STRAW
    xs = (62, 88, 114, 142, 168, 194)
    s += bars(xs, 40, 184, (114, 142) if broken else ())
    if broken:
        for d in ("M114 40 Q112 84 94 112 T82 176", "M142 40 Q146 88 162 108 T176 172"): s += line(d, "#2b2e2c", 11) + line(d, "#6f756f", 6)
    s += path("M26 24H230V194H26Z M42 40V182H214V40Z", "m", E + ' fill-rule="evenodd"')
    s += rect(26, 194, 204, 34, "#3c453d") + rect(30, 198, 196, 6, "#4b564c", 0, NO)
    if broken: s += f'<g transform="translate(150 168) rotate(11)">' + rect(0, 0, 78, 62, "k") + bars((18, 39, 60), 6, 56) + path("M-4 -4H82V66H-4Z M8 8V54H70V8Z", "l", E + ' fill-rule="evenodd"') + "</g>"
    else: s += path("M94 112H162V190H94Z M104 122V180H152V122Z", "l", E + ' fill-rule="evenodd"') + rect(150, 142, 22, 20, "d", 3)
    return s
def stand(full):
    s = rect(22, 62, 212, 100, "l", 4) + rect(22, 162, 212, 34, "#544e4e") + rect(40, 176, 176, 5, "#464141", 0, NO)
    s += rect(42, 88, 100, 52, "#000", 6, SH) + rect(38, 82, 100, 52, "m", 6)
    for x in (54, 78, 102, 126):
        x -= 2; s += circ(x, 112, 9, "#3c3d3e")
        if full: s += path(f"M{x-8} 76 h16 v32 a8 8 0 0 1 -16 0Z", "#5a8681", 'stroke="#33504d" stroke-width="3"') + rect(x-8, 68, 16, 9, "#6d6a66", 2)
    s += rect(164, 80, 50, 66, "#000", 6, SH) + rect(160, 74, 50, 66, "d", 6)
    if full: s += rect(176, 40, 18, 62, "w", 4) + rect(180, 58, 10, 34, "#6fb0a8", 2, NO) + rect(168, 30, 34, 12, "m", 3) + rect(182, 18, 6, 14, "#9a9a9a", 2) + path("M179 102h12l-3 14h-6Z", "m") + line("M185 116V128", "#c9c9c9", 4)
    else: s += circ(185, 107, 13, "#262728") + path("M185 94a13 13 0 0 1 13 13", "none", 'stroke="#4c4747" stroke-width="3"')
    return s
def bag():
    s = path("M92 14 H164 Q184 16 186 44 L194 92 Q200 150 184 214 Q180 240 158 242 H98 Q76 240 72 214 Q56 150 62 92 L70 44 Q72 16 92 14Z", "d")
    s += path("M84 48 Q76 120 86 206 Q92 220 104 224 Q90 130 98 34 Q88 36 84 48Z", "#5c615e", NO + ' opacity=".55"') + path("M174 60 Q186 130 170 212 Q164 224 156 226 Q172 140 160 40 Q170 44 174 60Z", "#38383a", NO + ' opacity=".55"')
    s += line("M128 26V232", "#38383a", 9) + line("M128 26V232", "#8e8e8e", 3) + rect(121, 44, 14, 20, "l", 3) + rect(98, 128, 60, 34, "#a39d88", 2, 'stroke="#6a6554" stroke-width="3"') + line("M106 139H142", "#6a6554", 4) + line("M106 151H132", "#6a6554", 4)
    return s
def glass(kind):
    s = rect(14, 60, 228, 116, "k" if kind == "broken" else "g", 0)
    if kind == "broken":
        for d in ("M14 60H74L52 88 60 112 14 122Z", "M242 60H176L190 84 178 98 206 112 242 104Z", "M14 176V138L48 146 66 176Z", "M242 176V132L216 150 204 176Z"): s += path(d, "g", 'stroke="#c4d0d3" stroke-width="3" stroke-linejoin="round"')
    else: s += path("M44 176L112 60H142L74 176Z", "#c6d3d6", NO + ' opacity=".55"') + path("M92 176L160 60H170L102 176Z", "#c6d3d6", NO + ' opacity=".45"')
    if kind == "cracked":
        for d in ("M168 108L140 92 124 98 96 78", "M168 108L186 82 180 66", "M168 108L206 112 236 98", "M168 108L176 140 166 172", "M168 108L132 128 116 158", "M140 92L132 66", "M206 112L222 142"): s += line(d, "#e3ebec", 4)
    s += path("M6 46H250V190H6Z M22 62V174H234V62Z", "l", E + ' fill-rule="evenodd"') + rect(6, 190, 244, 22, "#4f4949")
    for x in (14, 242): s += circ(x, 54, 3, "#6b6b6b", NO)
    if kind == "broken":
        for d in ("M58 224l18-10 10 16Z", "M104 216l14 4-6 14Z", "M146 230l20-14 6 14Z", "M194 218l12 0-2 14Z"): s += path(d, "g", 'stroke="#c4d0d3" stroke-width="2"')
    return s
def gates():
    s = ""
    for i, x in enumerate((10, 91, 172)): s += rect(x, 54, 48, 122, "l", 5) + rect(x, 176, 48, 26, "#4c4747") + rect(x + 10, 68, 28, 22, "k", 2) + rect(x + 14, 73, 20, 5, ("#5f9a63", "#a5483f", "#a5483f")[i], 0, NO) + rect(x + 18, 104, 12, 46, "d", 3)
    s += rect(58, 112, 33, 14, "#7d3c33", 3) + rect(139, 112, 14, 14, "#7d3c33", 3) + f'<g transform="rotate(38 166 120)">' + rect(150, 112, 24, 14, "#7d3c33", 3) + "</g>" + rect(220, 40, 26, 162, "m", 4) + rect(220, 202, 26, 0.1, "#777")
    return s
def lottery():
    s = rect(46, 178, 164, 36, "b", 4) + rect(46, 208, 164, 22, "#43351f") + rect(30, 92, 20, 98, "b", 4) + rect(206, 92, 20, 98, "b", 4)
    s += circ(128, 106, 82, "g") + f'<circle cx="128" cy="106" r="82" fill="#20282b" opacity=".28"/>'
    for x, y in ((92, 158), (112, 166), (134, 168), (156, 162), (174, 150), (78, 142), (102, 142), (124, 148), (146, 144), (166, 134), (90, 122), (114, 126), (138, 124), (118, 70), (152, 92)): s += circ(x, y, 11, "w", 'stroke="#5c5a55" stroke-width="3"') + circ(x, y, 4, "#6d6a64", NO)
    s += path("M72 70 Q96 38 134 38 Q104 54 86 96Z", "#d5e0e2", NO + ' opacity=".5"') + f'<circle cx="128" cy="106" r="80" fill="none" stroke="url(#b)" stroke-width="9"/><circle cx="128" cy="106" r="85" fill="none" stroke="#33271a" stroke-width="3"/>'
    s += rect(204, 98, 34, 14, "m", 3) + rect(228, 98, 14, 42, "m", 3) + circ(235, 142, 11, "#7a2f2a") + rect(100, 184, 56, 18, "#2a2b2c", 3)
    return s
def rust(*spots):
    """Flat rust patches and dark chips, as on the game's ancient furniture: (x, y, size, kind). Clipped to the thing in render."""
    r = ""
    for x, y, z, k in spots:
        g = random.Random(x * 31 + y * 7 + z); n = 9 if k in "rR" else 5; q = z * (-1 if k in "RC" else 1)
        pts = [(x + q * (.45 + (.62 if t % 2 else .4) * g.uniform(.7, 1.25) * math.cos(t * math.tau / n + .3) * 1.25), y + z * (.45 + (.62 if t % 2 else .4) * g.uniform(.6, 1.2) * math.sin(t * math.tau / n + .3))) for t in range(n)]
        r += path("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + "Z", "#75442f" if k in "rR" else "#2c2f2d", NO)
    return f'<g class="rust">{r}</g>'
ART = {"CageShut": cage(False) + rust((28,26,22,"r"),(228,150,20,"R"),(60,196,16,"r"),(196,30,12,"c")), "CageBroken": cage(True) + rust((28,60,20,"r"),(228,28,24,"R"),(40,204,18,"r"),(120,28,14,"c"),(178,188,12,"r")), "BodyBag": bag(), "InjectorStand": stand(True) + rust((24,140,18,"r"),(232,64,16,"R"),(148,150,14,"c"),(70,164,16,"r")), "InjectorStandEmpty": stand(False) + rust((24,64,20,"r"),(232,138,20,"R"),(148,70,14,"c"),(150,164,18,"r"),(44,146,12,"c")), "GlassPanel": glass("whole") + rust((8,150,14,"r"),(248,48,14,"R"),(60,192,16,"r")), "GlassPanelCracked": glass("cracked") + rust((8,48,14,"r"),(248,150,14,"R"),(150,192,18,"r"),(100,48,10,"c")), "GlassPanelBroken": glass("broken") + rust((8,100,14,"r"),(248,120,14,"R"),(40,192,18,"r"),(170,48,12,"c")), "TicketGates": gates() + rust((12,150,16,"r"),(138,56,14,"R"),(174,156,16,"r"),(244,60,16,"R"),(94,120,10,"c")), "LotteryMachine": lottery() + rust((50,182,14,"c"),(208,196,12,"C"))}
def poly(pts, f, e=E): return path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z", f, e)
def turn(x, y, a, s): return f'<g transform="translate({x} {y}) rotate({a})">{s}</g>'
THIN = 'stroke="#343836" stroke-width="2" stroke-linejoin="round"'

def zero_bed(on):
    """Patient Zero's bed, 4x4 tiles: a round platform of machines, all turned to one bed."""
    c, lit = 256, "#6fb0a8" if on else "#2b3231"
    s = circ(c, c + 14, 234, "#3c453d") + circ(c, c - 6, 234, "m") + circ(c, c - 6, 206, "d") + circ(c, c - 6, 150, "l")
    for k in range(24):
        a = k * math.tau / 24; s += line(f"M{c + 210 * math.cos(a):.0f} {c - 6 + 210 * math.sin(a):.0f}L{c + 230 * math.cos(a):.0f} {c - 6 + 230 * math.sin(a):.0f}", "#343836", 3)
    for a in (20, 65, 115, 160, 200, 245, 295, 340):
        r = math.radians(a); x, y = c + 178 * math.cos(r), c - 6 + 178 * math.sin(r)
        s += line(f"M{x:.0f} {y:.0f}Q{c + 110 * math.cos(r + .25):.0f} {c - 6 + 110 * math.sin(r + .25):.0f} {c + (44 if x > c else -44)} {c + (y - c) * .45:.0f}", "#23282a", 9) + line(f"M{x:.0f} {y:.0f}Q{c + 110 * math.cos(r + .25):.0f} {c - 6 + 110 * math.sin(r + .25):.0f} {c + (44 if x > c else -44)} {c + (y - c) * .45:.0f}", "#59625c", 4)
        s += rect(x - 32, y - 26, 64, 38, "l", 4) + rect(x - 32, y + 12, 64, 14, "#4c4747", 2) + rect(x - 23, y - 19, 46, 24, "k", 2)
        s += line(f"M{x - 17:.0f} {y - 7:.0f}h8l5 -8 6 13 4 -5h10", lit, 3) if a % 2 == 0 else rect(x - 16, y - 12, 12, 10, lit, 0, NO) + rect(x + 1, y - 12, 14, 4, lit, 0, NO)
    s += rect(200, 132, 112, 236, "#000", 14, SH) + rect(196, 122, 120, 224, "m", 12) + rect(196, 340, 120, 26, "#3c453d", 6) + rect(208, 134, 96, 200, "w", 8)
    s += rect(220, 144, 72, 42, "#b3ada1", 10, 'stroke="#7d776d" stroke-width="3"') + path("M232 214 Q256 204 280 214 L284 322 Q256 330 228 322Z", "#7d776d", NO + ' opacity=".35"')
    if on:
        for y in (206, 252, 298): s += rect(196, y, 120, 13, "#4a3a2c", 2) + rect(248, y - 2, 16, 17, "l", 2)
    else:
        for y, a in ((206, 24), (252, -18), (298, 30)): s += rect(196, y, 34, 13, "#4a3a2c", 2) + turn(288, y + 4, a, rect(0, 0, 38, 13, "#4a3a2c", 2))
        s += poly(((240, 226), (300, 236), (330, 300), (300, 350), (262, 318), (250, 280)), "#8b857a", 'stroke="#5d584f" stroke-width="3" stroke-linejoin="round"') + line("M262 246Q290 280 296 330", "#5d584f", 3)
    return s + rust((60, 160, 22, "r"), (440, 330, 24, "R"), (300, 470, 20, "r"), (150, 60, 18, "c"), (350, 52, 16, "r"))

def quilt_pod():
    s = path("M86 16H170L196 44V210L170 240H86L60 210V44Z", "m") + path("M92 28H164L180 48V92H76V48Z", "g") + path("M100 34H128L112 88H84V52Z", "#a9b8b5", NO + ' opacity=".5"') + rect(100, 218, 56, 18, "d", 3)
    cs = ["#7a4a40", "#8b8268", "#4f6660", "#96794c", "#5c5468", "#8e867a"]; rnd = random.Random(4); g = ""
    for r in range(4):
        for k in range(4): g += rect(52 + k * 38, 88 + r * 32, 38, 32, rnd.choice(cs), 0, 'stroke="#4a443a" stroke-width="2"') + (circ(71 + k * 38, 104 + r * 32, 6, "#a59c84", NO) if (r + k) % 2 else line(f"M{60 + k * 38} {96 + r * 32}l22 16", "#a59c84", 3))
    return s + f'<clipPath id="q"><path d="M50 92 Q90 84 128 92 T206 90 L208 212 Q170 222 130 212 T50 214Z"/></clipPath><g clip-path="url(#q)">{g}</g>' + path("M50 92 Q90 84 128 92 T206 90 L208 212 Q170 222 130 212 T50 214Z", "none", 'stroke="#343836" stroke-width="4"')

def mural():
    s = rect(6, 6, 500, 128, "#79857f") + path("M6 74Q90 46 180 70T360 62T506 72V134H6Z", "#5f7052", NO) + path("M6 98Q120 80 250 98T506 94V134H6Z", "#6f7d56", NO) + circ(420, 38, 17, "#b09a5c", NO)
    for x, y in ((70, 34), (190, 26), (300, 40)): s += f'<ellipse cx="{x}" cy="{y}" rx="30" ry="9" fill="#9aa39c"/><ellipse cx="{x + 14}" cy="{y - 6}" rx="16" ry="8" fill="#9aa39c"/>'
    s += rect(96, 60, 6, 30, "#4d3d2c", 0, NO) + circ(99, 52, 19, "#4c5f42", NO) + rect(330, 58, 5, 24, "#4d3d2c", 0, NO) + circ(332, 50, 15, "#4c5f42", NO)
    for i in range(26): s += circ(14 + i * 19.4, 108 + (i * 37) % 20, 3.4, ("#9c6a5c", "#b3a06a", "#a7a49a")[i % 3], NO)
    for pts in (((6, 6), (58, 6), (40, 22), (46, 40), (18, 52), (6, 48)), ((214, 134), (228, 104), (252, 96), (276, 116), (290, 134)), ((452, 6), (506, 6), (506, 60), (484, 48), (470, 26)), ((148, 50), (172, 42), (178, 62), (156, 70)), ((372, 84), (404, 78), (398, 104), (380, 108))): s += poly(pts, "#57585a", 'stroke="#8f9289" stroke-width="3" stroke-linejoin="round"')
    return s + path("M6 6H506V134H6Z", "none", E), 512, 140

def luggage():
    def case(w, h, f, dark, strap): return rect(0, 0, w, h * .72, f, 7) + rect(0, h * .72 - 5, w, h * .28 + 5, dark, 5) + "".join(rect(x, 0, 9, h, strap, 0, NO) for x in (w * .2, w * .72)) + path(f"M{w * .4} {h * .72 + 8}q{w * .1} 12 {w * .2} 0", "none", 'stroke="#23201c" stroke-width="5"') + rect(0, 0, w, h, "#000", 7, 'fill-opacity="0" stroke="#343836" stroke-width="3"')
    s = turn(34, 62, -4, case(108, 82, "b", "#43351f", "#3b2c1b")) + turn(128, 36, 6, case(92, 92, "m", "#3c453d", "#59482f")) + turn(66, 138, 3, case(118, 74, "#6b4038", "#4a2b26", "#2f2622")) + turn(182, 140, -9, case(56, 60, "l", "#4c4747", "#4a3a2c"))
    return s + rect(86, 90, 18, 12, "#a39d88", 0, THIN) + rust((150, 60, 12, "c"), (92, 176, 12, "C"))

def scatter(n, seed, one, spread=112):
    rnd = random.Random(seed); s = ""
    for _ in range(n):
        a, r = rnd.random() * math.tau, spread * math.sqrt(rnd.random()); s += turn(round(128 + r * math.cos(a)), round(128 + r * math.sin(a) * .85), rnd.randrange(360), one(rnd))
    return s
def casing(r): return rect(-10, -4, 20, 8, r.choice(["#8a7440", "#7a6636", "#9a8450"]), 2, 'stroke="#3b301a" stroke-width="2"') + rect(-10, -4, 4, 8, "#5c4c28", 1, NO)
def ticket(r):
    w = r.choice([26, 30, 18]); return poly(((-13, -8), (w - 13, -8), (w - 17, -2), (w - 13, 8), (-13, 8), (-10, 0)), r.choice(["#a59c84", "#8f8672", "#8c5f52"]), 'stroke="#55503f" stroke-width="2" stroke-linejoin="round"') + line(f"M-6 -1H{w - 21}", "#6a6554", 2)

def chandelier():
    """It came down long ago: arms bent, crystals everywhere."""
    s = ""; c = (128, 134); gem = 'stroke="#c0cbc8" stroke-width="2"'
    def crystal(x, y, z=1.0): return poly(((x, y - 11 * z), (x + 6 * z, y), (x, y + 13 * z), (x - 6 * z, y)), "g", gem)
    arms = [(k * math.tau / 7 + .35, r) for k, r in enumerate((92, 98, 70, 96, 90, 62, 97))]
    for a, r in arms:
        x, y = c[0] + r * math.cos(a), c[1] + r * .9 * math.sin(a); mx, my = c[0] + r * .62 * math.cos(a + .55), c[1] + r * .6 * math.sin(a + .55)
        s += "".join(line(f"M{c[0]} {c[1]}Q{mx:.0f} {my:.0f} {x:.0f} {y:.0f}", col, w) for col, w in (("#33271a", 13), ("#806b4a", 7)))
    for k in range(7):
        a0, r0 = arms[k]; a1, r1 = arms[(k + 1) % 7]
        for t in (.2, .5, .8):
            a = a0 + (a1 - a0 + (math.tau if k == 6 else 0)) * t; r = (58 + 10 * (t != .5)); s += crystal(c[0] + r * math.cos(a), c[1] + r * .9 * math.sin(a), .8)
    for n, (a, r) in enumerate(arms):
        x, y = c[0] + r * math.cos(a), c[1] + r * .9 * math.sin(a); s += circ(x, y, 15, "b") + (circ(x, y, 9, "#b3ab93", THIN) + circ(x, y, 2.5, "#2c2f2d", NO) if n not in (2, 5) else circ(x, y, 8, "#2c2f2d", NO))
    s += circ(*c, 36, "b") + "".join(crystal(c[0] + 24 * math.cos(k * 1.047), c[1] + 24 * math.sin(k * 1.047), .7) for k in range(6)) + circ(*c, 13, "d")
    for x, y in ((26, 48), (232, 226), (238, 80), (40, 232), (128, 18)): s += crystal(x, y)
    return s + line("M128 134Q152 84 188 62T228 24", "#23282a", 9) + line("M128 134Q152 84 188 62T228 24", "#6d6a66", 4)

def bunting():
    s = line("M8 40Q130 96 256 60T504 34", "#4a443a", 5)
    for k in range(13):
        if k in (4, 9): continue
        t = (k + .5) / 13; x = 8 + 496 * t; y = 40 + 34 * math.sin(math.pi * min(t * 1.9, 1)) - 6 * t; s += turn(round(x), round(y), (k * 23) % 17 - 8, poly(((-15, 0), (15, 0), (2, 38)), ("#7d3c33", "#8b8268", "#4f6660", "#96794c")[k % 4], THIN))
    return s, 512, 128

def camera():
    return rect(96, 30, 64, 34, "m", 4) + rect(118, 60, 20, 40, "d", 3) + path("M66 98H190L180 158H76Z", "l") + rect(74, 158, 108, 22, "#4c4747", 3) + circ(128, 168, 26, "d") + circ(128, 168, 17, "k") + poly(((120, 156), (131, 166), (126, 180), (140, 170), (136, 158), (128, 164)), "g", 'stroke="#c0cbc8" stroke-width="2"') + circ(172, 112, 6, "#7d3c33", THIN) + rust((70, 100, 14, "r"), (186, 140, 12, "R"))

def portrait(extra):
    s = rect(14, 40, 228, 164, "b", 3) + rect(14, 204, 228, 14, "#43351f") + rect(32, 58, 192, 128, "#7d7a6a", 0, 'stroke="#33271a" stroke-width="4"') + rect(34, 146, 188, 38, "#5f5a4c", 0, NO)
    def man(x, y, h, shirt, hair, skin="#a08a72"): return path(f"M{x - 12} {y + h}V{y + 18}Q{x - 12} {y + 9} {x} {y + 9}T{x + 12} {y + 18}V{y + h}Z", shirt, THIN) + circ(x, y, 10, skin, THIN) + path(f"M{x - 10} {y - 1}Q{x - 9} {y - 12} {x} {y - 11}T{x + 10} {y - 1}Q{x} {y - 7} {x - 10} {y - 1}Z", hair, NO)
    back = ((74, 100, "#5c5468"), (108, 94, "#4f6660"), (142, 98, "#7a4a40"))
    if extra: s += man(202, 88, 84, "#33383a", "#1f2223", "#b5b2a8") + circ(198, 88, 1.8, "#1f2223", NO) + circ(206, 88, 1.8, "#1f2223", NO)
    for i, (x, y, c) in enumerate(back): s += man(x, y, 76, c, ("#3a2d22", "#8b7a55", "#23201c")[i])
    for i, (x, y, c) in enumerate(((56, 128, "#8b8268"), (90, 132, "#66533c"), (124, 126, "#59625c"), (158, 132, "#7d3c33"))): s += man(x, y, 54, c, ("#66533c", "#23201c", "#8c8a82", "#5b3626")[i])
    return s + path("M32 58H86L46 186H32Z", "#c6cfca", NO + ' opacity=".16"') + rust((16, 180, 14, "c"), (238, 44, 12, "C"))

def clock():
    s = circ(128, 128, 104, "m") + circ(128, 128, 84, "w")
    for k in range(12):
        a = k * math.tau / 12; q = 58 if k % 3 == 0 else 66; s += line(f"M{128 + q * math.cos(a):.0f} {128 + q * math.sin(a):.0f}L{128 + 75 * math.cos(a):.0f} {128 + 75 * math.sin(a):.0f}", "#343836", 7 if k % 3 == 0 else 4)
    s += line("M128 128L92 98", "#2b2e2c", 10) + line("M128 128L150 72", "#2b2e2c", 6) + circ(128, 128, 9, "d")
    for d in ("M186 84L150 104 132 92", "M150 104L162 142 148 176", "M162 142L204 152"): s += line(d, "#d5ddda", 4)
    return s + rust((34, 100, 20, "r"), (214, 150, 20, "R"), (120, 26, 14, "r"))

def helmets():
    """Hard hats on pegs, seen from above and in front. Six hats, five names."""
    s = rect(6, 14, 500, 52, "b", 3) + rect(6, 66, 500, 12, "#43351f")
    for k in range(6):
        x = 48 + k * 83; f = ("#8f7a3c", "#8f7a3c", "#7d3c33", "#8f7a3c", "#8d8881", "#8f7a3c")[k]
        if k != 5: s += rect(x - 20, 21, 40, 14, "#a39d88", 0, THIN) + line(f"M{x - 13} 28h{(24, 18, 26, 20, 23)[k]}", "#6a6554", 3)
        s += f'<ellipse cx="{x}" cy="90" rx="38" ry="19" fill="{f}" {E}/><ellipse cx="{x}" cy="90" rx="38" ry="19" fill="#000" opacity=".22"/>'
        s += path(f"M{x - 29} 86Q{x - 31} 42 {x} 42T{x + 29} 86Q{x} 100 {x - 29} 86Z", f) + "".join(path(f"M{x + q - 3} {46 + abs(q) * .35:.0f}Q{x + q * 1.25:.0f} 66 {x + q * 1.35 - 3:.0f} 88h6Q{x + q * 1.25 + 6:.0f} 66 {x + q + 3} {46 + abs(q) * .35:.0f}Z", "#000", NO + ' opacity=".25"') for q in (-11, 0, 11))
        s += rect(x - 9, 72, 18, 15, "d", 3) + circ(x, 79, 5, "#b9b49a" if k != 3 else "#2c2f2d", NO)
    return s + rust((120, 66, 12, "c"), (380, 16, 14, "r")), 512, 128

def rock():
    s = rect(54, 52, 148, 128, "k") + f'<ellipse cx="128" cy="140" rx="62" ry="40" fill="#7d2f26" opacity=".45"/>'
    s += poly(((84, 172), (74, 138), (96, 98), (130, 82), (160, 100), (184, 134), (174, 172)), "#2f2c30", 'stroke="#19181a" stroke-width="4" stroke-linejoin="round"') + poly(((96, 98), (130, 82), (122, 122), (88, 138)), "#454148", NO) + poly(((130, 82), (160, 100), (150, 132), (122, 122)), "#39363b", NO)
    for d in ("M122 122L112 172", "M122 122L150 132 162 168", "M150 132L178 136"): s += line(d, "#c24a34", 5) + line(d, "#e8906a", 2)
    s += bars((80, 112, 144, 176), 52, 180) + path("M40 38H216V192H40Z M56 54V178H200V54Z", "m", E + ' fill-rule="evenodd"') + rect(40, 192, 176, 30, "#3c453d") + rect(182, 104, 28, 32, "l", 3) + circ(196, 118, 5, "#23282a", NO)
    return s + rust((42, 40, 18, "r"), (214, 160, 16, "R"), (90, 196, 14, "r"))

def torn():
    hole = ((58, 82), (96, 44), (128, 60), (170, 38), (200, 88), (190, 132), (214, 170), (172, 206), (132, 192), (92, 214), (66, 172), (76, 128))
    s = ""
    for i, (x, y) in enumerate(hole):
        x2, y2 = hole[(i + 1) % 12]; mx, my = (x + x2) / 2, (y + y2) / 2; k = 1.32 if i % 2 else 1.2
        s += poly(((x, y), (128 + (mx - 128) * k + 6, 128 + (my - 128) * k + 6), (x2, y2)), "ml"[i % 2])
    return s + poly(hole, "#17191a", 'stroke="#2b2e2c" stroke-width="4" stroke-linejoin="round"') + "".join(line(d, "#59625c", 5) for d in ("M96 44L104 92 92 120", "M190 132L158 128 150 150", "M132 192L128 160")) + rust((190, 60, 16, "r"), (60, 190, 16, "r"))

def train(side):
    if side == "east":
        s = rect(16, 10, 224, 700, "l", 26) + rect(16, 676, 224, 80, "#7c7460", 14) + rect(40, 692, 74, 34, "k", 4) + rect(142, 692, 74, 34, "k", 4) + rect(16, 730, 224, 22, "#6b362d", 4) + circ(44, 742, 6, "#a59c84", THIN) + circ(212, 742, 6, "#2c2f2d", THIN)
        for y in range(70, 660, 74): s += line(f"M24 {y}H232", "#4c4747", 3)
        for y in (110, 330, 550): s += rect(86, y, 84, 62, "m", 6) + "".join(line(f"M98 {y + q}H158", "#343836", 4) for q in (16, 31, 46))
        return s + rust((20, 200, 34, "r"), (236, 420, 34, "R"), (60, 480, 24, "c"), (150, 250, 22, "r")), 256, 768
    s = rect(8, 16, 752, 104, "l", 20)
    for x in range(70, 740, 62): s += line(f"M{x} 24V112", "#4c4747", 3)
    for x in (120, 340, 560): s += rect(x, 38, 88, 52, "m", 6) + "".join(line(f"M{x + q} 48V80", "#343836", 4) for q in (20, 44, 68))
    s += rect(8, 112, 752, 78, "#7c7460", 4) + rect(8, 186, 752, 40, "#6b362d", 4) + rect(20, 226, 728, 16, "#2c2f2d", 4) + rect(8, 180, 752, 7, "#a59c84", 0, NO)
    for i, x in enumerate((34, 104, 250, 320, 390, 536, 606, 676)):
        s += rect(x, 124, 58, 46, "k", 5) + (path(f"M{x + 6} 166L{x + 26} 128H{x + 40}L{x + 20} 166Z", "#667776", NO + ' opacity=".5"') if i != 3 else poly(((x + 2, 126), (x + 22, 126), (x + 12, 142), (x + 2, 150)), "g", NO) + poly(((x + 56, 168), (x + 30, 168), (x + 42, 152), (x + 56, 144)), "g", NO))
    for x in (172, 458): s += rect(x, 118, 34, 106, "m", 3) + rect(x + 34, 118, 34, 106, "m", 3) + rect(x + 8, 128, 18, 40, "k", 3) + rect(x + 42, 128, 18, 40, "k", 3)
    return s + rust((14, 190, 26, "r"), (752, 130, 26, "R"), (330, 194, 24, "r"), (600, 20, 28, "r"), (260, 30, 22, "c"), (690, 200, 20, "c")), 768, 256

def glass_side(kind):
    """The panel from its side: a frame edge on, one tile deep."""
    s = rect(104, 8, 48, 212, "l", 4) + rect(118, 26, 20, 176, "k" if kind == "broken" else "g") + rect(104, 220, 48, 24, "#4c4747", 3)
    if kind == "cracked": s += line("M120 60L134 84 122 110 136 140", "#d5ddda", 4)
    if kind == "broken": s += poly(((118, 26), (138, 26), (126, 52)), "g", NO) + poly(((118, 202), (138, 202), (130, 170)), "g", NO) + "".join(poly(((x, y), (x + 18, y - 6), (x + 10, y + 12)), "g", 'stroke="#c0cbc8" stroke-width="2"') for x, y in ((168, 90), (178, 140), (164, 184)))
    return s + rust((106, 60, 16, "r"), (150, 170, 14, "R"))
def gates_side(): return rect(78, 44, 100, 150, "l", 6) + rect(78, 194, 100, 28, "#4c4747", 4) + rect(100, 62, 56, 26, "k", 3) + rect(106, 69, 20, 7, "#5f9a63", 0, NO) + rect(118, 106, 20, 60, "d", 4) + rust((80, 150, 18, "r"), (176, 60, 16, "R"))
def gates_back():
    s = "".join(rect(x, 54, 48, 122, "l", 5) + rect(x, 176, 48, 26, "#4c4747") + rect(x + 9, 78, 30, 70, "m", 3) + "".join(line(f"M{x + 15} {y}h18", "#343836", 4) for y in (94, 108, 122)) for x in (36, 117, 198)) + rect(84, 112, 33, 14, "#7d3c33", 3) + rect(165, 112, 14, 14, "#7d3c33", 3) + rect(10, 40, 26, 162, "m", 4)
    return s + rust((40, 60, 14, "r"), (240, 150, 16, "R"))
def stand_back(): return rect(22, 62, 212, 100, "l", 4) + rect(22, 162, 212, 34, "#544e4e") + rect(150, 74, 60, 62, "d", 6) + rect(42, 82, 92, 52, "m", 6) + "".join(line(f"M56 {y}h64", "#343836", 4) for y in (96, 108, 120)) + line("M180 136V162", "#23282a", 7) + rust((24, 140, 18, "r"), (232, 64, 16, "R"))

ART.update({"PatientZeroBed": (zero_bed(True), 512, 512), "PatientZeroBedEmpty": (zero_bed(False), 512, 512), "QuiltedPod": quilt_pod(), "Mural": mural(), "Luggage": luggage(), "TrainCar_south": train("south"), "TrainCar_east": train("east"),
    "FallenChandelier": chandelier(), "Bunting": bunting(), "Camera": camera(), "Portrait": portrait(False), "PortraitExtra": portrait(True), "StoppedClock": clock(), "HelmetRack": helmets(), "CagedRock": rock(), "TornWall": torn(),
    "Casings": (scatter(46, 3, casing), 256, 256, 2), "Tickets": (scatter(30, 8, ticket), 256, 256, 2),
    "GlassPanel_east": glass_side("whole"), "GlassPanelCracked_east": glass_side("cracked"), "GlassPanelBroken_east": glass_side("broken"), "TicketGates_east": gates_side(), "TicketGates_north": gates_back(), "InjectorStand_north": stand_back()})

def render(art):
    svg, w, h, out = (tuple(art) + (OUT,))[:4] if isinstance(art, tuple) else (art, 256, 256, OUT)
    W, H = (w + 24) * SS, (h + 24) * SS
    def raster(v): return np.asarray(Image.open(io.BytesIO(cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-12 -12 {w + 24} {h + 24}">{DEFS}{v}</svg>'.encode(), output_width=W, output_height=H))).convert("RGBA")).astype(float)
    a = raster(svg); al = raster(re.sub(r'<g class="rust">.*?</g>', "", svg))[..., 3:] / 255   # rust never spills past the edge
    # One even black line round the silhouette.
    dist = nd.distance_transform_edt(al[..., 0] < .5); ring = np.clip(out * SS + .5 - dist, 0, 1)[..., None]
    full = np.maximum(al, ring); img = np.clip(a[..., :3] * al / np.maximum(full, 1e-3), 0, 255)
    return Image.fromarray(np.dstack([img, full * 255]).round().astype("uint8"), "RGBA").resize((w, h), Image.LANCZOS)
if __name__ == "__main__":
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in ART.items(): render(v).save(f"{sys.argv[1]}/{k}.png")
