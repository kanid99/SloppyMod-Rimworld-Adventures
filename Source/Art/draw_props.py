"""Draws the vault's props as vector shapes in the game's own look: python3 draw_props.py <out folder>
Rules, measured from the game's ancient furniture: green-gray paint and warm gray panels, a soft sheen, flat rust patches and
dark chips, thin dark edges inside, the front of a thing
is a flat darker strip under its top, and one even black outline round the whole silhouette (added last, from the alpha)."""
import io, sys, os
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
    """Flat rust patches and dark chips, as on the game's ancient furniture: (x, y, size, kind)."""
    r = ""
    for x, y, z, k in spots:
        shape = ((0, 0), (1, .1), (.8, .5), (.95, .8), (.45, 1), (.3, .6), (-.05, .7)) if k in "rR" else ((0, 0), (.5, .35), (1, .3), (.6, .75), (.25, 1), (.3, .5))
        q = z * (-1 if k in "RC" else 1)
        r += path("M" + " L".join(f"{x + a * q:.1f} {y + b * z:.1f}" for a, b in shape) + "Z", "#75442f" if k in "rR" else "#2c2f2d", NO)
    return r
ART = {"CageShut": cage(False) + rust((28,26,22,"r"),(228,150,20,"R"),(60,196,16,"r"),(196,30,12,"c")), "CageBroken": cage(True) + rust((28,60,20,"r"),(228,28,24,"R"),(40,204,18,"r"),(120,28,14,"c"),(178,188,12,"r")), "BodyBag": bag(), "InjectorStand": stand(True) + rust((24,140,18,"r"),(232,64,16,"R"),(148,150,14,"c"),(70,164,16,"r")), "InjectorStandEmpty": stand(False) + rust((24,64,20,"r"),(232,138,20,"R"),(148,70,14,"c"),(150,164,18,"r"),(44,146,12,"c")), "GlassPanel": glass("whole") + rust((8,150,14,"r"),(248,48,14,"R"),(60,192,16,"r")), "GlassPanelCracked": glass("cracked") + rust((8,48,14,"r"),(248,150,14,"R"),(150,192,18,"r"),(100,48,10,"c")), "GlassPanelBroken": glass("broken") + rust((8,100,14,"r"),(248,120,14,"R"),(40,192,18,"r"),(170,48,12,"c")), "TicketGates": gates() + rust((12,150,16,"r"),(138,56,14,"R"),(174,156,16,"r"),(244,60,16,"R"),(94,120,10,"c")), "LotteryMachine": lottery() + rust((50,182,14,"c"),(208,196,12,"C"))}
def render(svg):
    n = 280 * SS
    png = cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-12 -12 280 280">{DEFS}{svg}</svg>'.encode(), output_width=n, output_height=n)
    a = np.asarray(Image.open(io.BytesIO(png)).convert("RGBA")).astype(float); al = a[..., 3:] / 255
    # One even black line round the silhouette, with holes smaller than the line filled.
    dist = nd.distance_transform_edt(al[..., 0] < .5); ring = np.clip(OUT * SS + .5 - dist, 0, 1)[..., None]
    out = np.dstack([a[..., :3] * al, 255 * np.maximum(al, ring)])
    img = out[..., :3] / np.maximum(np.maximum(al, ring), 1e-3)
    return Image.fromarray(np.dstack([np.clip(img, 0, 255), out[..., 3]]).round().astype("uint8"), "RGBA").resize((256, 256), Image.LANCZOS)
if __name__ == "__main__":
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in ART.items(): render(v).save(f"{sys.argv[1]}/{k}.png")
