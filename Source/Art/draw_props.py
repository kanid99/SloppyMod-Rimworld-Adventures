"""Draws the vault's props as vector shapes in the game's own look: python3 draw_props.py <out folder>
Rules, measured from the game's style: neutral grays with a soft sheen, thin mid-gray edges inside, the front of a thing
is a flat darker strip under its top, and one even black outline round the whole silhouette (added last, from the alpha)."""
import io, sys, os
import cairosvg, numpy as np
from PIL import Image
from scipy import ndimage as nd
SS, OUT = 4, 6
DEFS = """<defs>
<linearGradient id="m" x1="0" y1="0" x2="1" y2=".55"><stop offset="0" stop-color="#8b8b8b"/><stop offset=".45" stop-color="#a7a7a7"/><stop offset="1" stop-color="#888"/></linearGradient>
<linearGradient id="l" x1="0" y1="0" x2="1" y2=".6"><stop offset="0" stop-color="#b5b5b5"/><stop offset=".5" stop-color="#d3d3d3"/><stop offset="1" stop-color="#b0b0b0"/></linearGradient>
<linearGradient id="w" x1="0" y1="0" x2="1" y2=".7"><stop offset="0" stop-color="#d2d2d2"/><stop offset=".5" stop-color="#ececec"/><stop offset="1" stop-color="#cbcbcb"/></linearGradient>
<linearGradient id="d" x1="0" y1="0" x2="1" y2=".6"><stop offset="0" stop-color="#4a4a4b"/><stop offset=".5" stop-color="#5f5f60"/><stop offset="1" stop-color="#474748"/></linearGradient>
<linearGradient id="k" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#262728"/><stop offset="1" stop-color="#38393a"/></linearGradient>
<linearGradient id="g" x1="0" y1="0" x2="1" y2=".8"><stop offset="0" stop-color="#8fa0a6"/><stop offset=".5" stop-color="#a9b9bd"/><stop offset="1" stop-color="#87989e"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="1" y2=".7"><stop offset="0" stop-color="#8a6f45"/><stop offset=".5" stop-color="#b09260"/><stop offset="1" stop-color="#82683f"/></linearGradient>
<linearGradient id="r" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6b6b6d"/><stop offset=".5" stop-color="#8f8f91"/><stop offset="1" stop-color="#646466"/></linearGradient>
</defs>"""
E = 'stroke="#646464" stroke-width="3" stroke-linejoin="round"'
def rect(x, y, w, h, f, r=0, e=E): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f if f[0] == "#" else "url(#" + f + ")"}" {e}/>'
def path(d, f, e=E): return f'<path d="{d}" fill="{f if f[0] in "#n" else "url(#" + f + ")"}" {e}/>'
def line(d, c, w): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def circ(x, y, r, f, e=E): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f if f[0] == "#" else "url(#" + f + ")"}" {e}/>'
NO = 'stroke="none"'; SH = 'stroke="none" opacity=".22"'
def bars(xs, y0, y1, skip=()): return "".join(line(f"M{x} {y0}V{y1}", "#5c5c5c", 11) + line(f"M{x} {y0}V{y1}", "#a9a9a9", 6) for x in xs if x not in skip)
STRAW = path("M44 150 L60 128 84 138 104 122 130 134 156 121 178 136 200 126 212 150 V182 H44Z", "#a08c62", 'stroke="#7f6e4b" stroke-width="3" stroke-linejoin="round"') + "".join(line(d, "#bca779", 3) for d in ("M70 150l18 9", "M118 146l-14 12", "M150 150l20 6", "M186 144l-12 16", "M92 168l22-4", "M160 170l18-5"))
def cage(broken):
    s = rect(36, 34, 184, 150, "k") + STRAW
    xs = (62, 88, 114, 142, 168, 194)
    s += bars(xs, 40, 184, (114, 142) if broken else ())
    if broken:
        for d in ("M114 40 Q112 84 94 112 T82 176", "M142 40 Q146 88 162 108 T176 172"): s += line(d, "#5c5c5c", 11) + line(d, "#a9a9a9", 6)
    s += path("M26 24H230V194H26Z M42 40V182H214V40Z", "m", E + ' fill-rule="evenodd"')
    s += rect(26, 194, 204, 34, "#737373") + rect(30, 198, 196, 6, "#868686", 0, NO)
    if broken: s += f'<g transform="translate(150 168) rotate(11)">' + rect(0, 0, 78, 62, "k") + bars((18, 39, 60), 6, 56) + path("M-4 -4H82V66H-4Z M8 8V54H70V8Z", "l", E + ' fill-rule="evenodd"') + "</g>"
    else: s += path("M94 112H162V190H94Z M104 122V180H152V122Z", "l", E + ' fill-rule="evenodd"') + rect(150, 142, 22, 20, "d", 3)
    return s
def stand(full):
    s = rect(22, 62, 212, 100, "l", 4) + rect(22, 162, 212, 34, "#808080") + rect(40, 176, 176, 5, "#6d6d6d", 0, NO)
    s += rect(42, 88, 100, 52, "#000", 6, SH) + rect(38, 82, 100, 52, "m", 6)
    for x in (54, 78, 102, 126):
        x -= 2; s += circ(x, 112, 9, "#3c3d3e")
        if full: s += path(f"M{x-8} 76 h16 v32 a8 8 0 0 1 -16 0Z", "#6f9b95", 'stroke="#4f6f6b" stroke-width="3"') + rect(x-8, 68, 16, 9, "#8d8d8d", 2)
    s += rect(164, 80, 50, 66, "#000", 6, SH) + rect(160, 74, 50, 66, "d", 6)
    if full: s += rect(176, 40, 18, 62, "w", 4) + rect(180, 58, 10, 34, "#74b3ab", 2, NO) + rect(168, 30, 34, 12, "m", 3) + rect(182, 18, 6, 14, "#9a9a9a", 2) + path("M179 102h12l-3 14h-6Z", "m") + line("M185 116V128", "#c9c9c9", 4)
    else: s += circ(185, 107, 13, "#262728") + path("M185 94a13 13 0 0 1 13 13", "none", 'stroke="#7d7d7d" stroke-width="3"')
    return s
def bag():
    s = path("M92 14 H164 Q184 16 186 44 L194 92 Q200 150 184 214 Q180 240 158 242 H98 Q76 240 72 214 Q56 150 62 92 L70 44 Q72 16 92 14Z", "d")
    s += path("M84 48 Q76 120 86 206 Q92 220 104 224 Q90 130 98 34 Q88 36 84 48Z", "#767678", NO + ' opacity=".55"') + path("M174 60 Q186 130 170 212 Q164 224 156 226 Q172 140 160 40 Q170 44 174 60Z", "#38383a", NO + ' opacity=".55"')
    s += line("M128 26V232", "#38383a", 9) + line("M128 26V232", "#8e8e8e", 3) + rect(121, 44, 14, 20, "l", 3) + rect(98, 128, 60, 34, "#c9c6b8", 2, 'stroke="#8b8878" stroke-width="3"') + line("M106 139H142", "#8b8878", 4) + line("M106 151H132", "#8b8878", 4)
    return s
def glass(kind):
    s = rect(14, 60, 228, 116, "k" if kind == "broken" else "g", 0)
    if kind == "broken":
        for d in ("M14 60H74L52 88 60 112 14 122Z", "M242 60H176L190 84 178 98 206 112 242 104Z", "M14 176V138L48 146 66 176Z", "M242 176V132L216 150 204 176Z"): s += path(d, "g", 'stroke="#c4d0d3" stroke-width="3" stroke-linejoin="round"')
    else: s += path("M44 176L112 60H142L74 176Z", "#c6d3d6", NO + ' opacity=".55"') + path("M92 176L160 60H170L102 176Z", "#c6d3d6", NO + ' opacity=".45"')
    if kind == "cracked":
        for d in ("M168 108L140 92 124 98 96 78", "M168 108L186 82 180 66", "M168 108L206 112 236 98", "M168 108L176 140 166 172", "M168 108L132 128 116 158", "M140 92L132 66", "M206 112L222 142"): s += line(d, "#e3ebec", 4)
    s += path("M6 46H250V190H6Z M22 62V174H234V62Z", "l", E + ' fill-rule="evenodd"') + rect(6, 190, 244, 22, "#7b7b7b")
    for x in (14, 242): s += circ(x, 54, 3, "#6b6b6b", NO)
    if kind == "broken":
        for d in ("M58 224l18-10 10 16Z", "M104 216l14 4-6 14Z", "M146 230l20-14 6 14Z", "M194 218l12 0-2 14Z"): s += path(d, "g", 'stroke="#c4d0d3" stroke-width="2"')
    return s
def gates():
    s = ""
    for i, x in enumerate((10, 91, 172)): s += rect(x, 54, 48, 122, "l", 5) + rect(x, 176, 48, 26, "#7d7d7d") + rect(x + 10, 68, 28, 22, "k", 2) + rect(x + 14, 73, 20, 5, ("#5f9a63", "#a5483f", "#a5483f")[i], 0, NO) + rect(x + 18, 104, 12, 46, "d", 3)
    s += rect(58, 112, 33, 14, "#9c4a42", 3) + rect(139, 112, 14, 14, "#9c4a42", 3) + f'<g transform="rotate(38 166 120)">' + rect(150, 112, 24, 14, "#9c4a42", 3) + "</g>" + rect(220, 40, 26, 162, "m", 4) + rect(220, 202, 26, 0.1, "#777")
    return s
def lottery():
    s = rect(46, 178, 164, 36, "b", 4) + rect(46, 208, 164, 22, "#6f5836") + rect(30, 92, 20, 98, "b", 4) + rect(206, 92, 20, 98, "b", 4)
    s += circ(128, 106, 82, "g") + f'<circle cx="128" cy="106" r="82" fill="#20282b" opacity=".28"/>'
    for x, y in ((92, 158), (112, 166), (134, 168), (156, 162), (174, 150), (78, 142), (102, 142), (124, 148), (146, 144), (166, 134), (90, 122), (114, 126), (138, 124), (118, 70), (152, 92)): s += circ(x, y, 11, "w", 'stroke="#8a8a8a" stroke-width="3"') + circ(x, y, 4, "#8f8f8f", NO)
    s += path("M72 70 Q96 38 134 38 Q104 54 86 96Z", "#d5e0e2", NO + ' opacity=".5"') + f'<circle cx="128" cy="106" r="80" fill="none" stroke="url(#b)" stroke-width="9"/><circle cx="128" cy="106" r="85" fill="none" stroke="#5f4b2c" stroke-width="3"/>'
    s += rect(204, 98, 34, 14, "m", 3) + rect(228, 98, 14, 42, "m", 3) + circ(235, 142, 11, "#7a2f2a") + rect(100, 184, 56, 18, "#2a2b2c", 3)
    return s
ART = {"CageShut": cage(False), "CageBroken": cage(True), "BodyBag": bag(), "InjectorStand": stand(True), "InjectorStandEmpty": stand(False), "GlassPanel": glass("whole"), "GlassPanelCracked": glass("cracked"), "GlassPanelBroken": glass("broken"), "TicketGates": gates(), "LotteryMachine": lottery()}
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
