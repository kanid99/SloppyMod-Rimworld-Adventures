"""Cuts a Gemini prop sheet on a magenta background into transparent sprites.
python3 cut_sheet.py sheet.jpeg outdir name1 name2 ...  (left to right, top to bottom)"""
import sys, os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
def cut(path, out, names, size=256):
    im = np.asarray(Image.open(path).convert("RGB")).astype(float)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    pink = np.minimum(r, b) - g                         # how magenta: 255 on the background, about 0 on gray art
    a = np.clip(1 - (pink - 40) / 170, 0, 1)
    # Unmix the magenta that bled into the edges.
    k = np.where(a > .02, a, 1)[..., None]
    rgb = np.clip((im - (1 - k) * np.array([255, 0, 255])) / k, 0, 255)
    excess = np.clip(np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1], 0, None)
    rgb[..., 0] -= excess; rgb[..., 2] -= excess
    # The game's own look: neutral grays and a black outline. Gray-blue goes gray, real colours stay.
    lum = rgb @ np.array([.3, .59, .11]); sat = (rgb.max(2) - rgb.min(2)) / np.maximum(rgb.max(2), 1)
    gray = np.clip(1 - (sat - .22) / .2, 0, 1) * .8
    gray = np.where(lum < 85, .95, gray)[..., None]
    rgb = rgb * (1 - gray) + lum[..., None] * gray
    rgb *= (.12 + .88 * np.clip((lum - 48) / 60, 0, 1))[..., None]
    solid = nd.binary_dilation(a > .5, iterations=12)
    lab, n = nd.label(solid)
    boxes = [(s, (lab[s] == i + 1).sum()) for i, s in enumerate(nd.find_objects(lab))]
    boxes = [s for s, area in boxes if area > im.shape[0] * im.shape[1] / 400]
    h = im.shape[0]
    rows = sorted(boxes, key=lambda s: (round(((s[0].start + s[0].stop) / 2) / h * 2 - .5), s[1].start))
    os.makedirs(out, exist_ok=True)
    print(len(rows), "found,", len(names), "names")
    for s, name in zip(rows, names):
        px = np.dstack([rgb[s], a[s] * 255]).round().astype("uint8")
        t = Image.fromarray(px, "RGBA"); box = t.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox(); t = t.crop(box)
        f = size * .94 / max(t.size); t = t.resize((max(1, round(t.width * f)), max(1, round(t.height * f))), Image.LANCZOS)
        c = Image.new("RGBA", (size, size)); c.paste(t, ((size - t.width) // 2, (size - t.height) // 2)); c.save(f"{out}/{name}.png")
if __name__ == "__main__": cut(sys.argv[1], sys.argv[2], sys.argv[3:])
