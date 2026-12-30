"""The vault's shut doors and the casket tag, drawn into Textures/: python3 Source/Art/draw_doors.py"""
import os
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/Textures/SloppyAdventures/Props/"
K = 4; N = 128 * K; INK = "#1a1a1a"
def new(): im = Image.new("RGBA", (N, N)); return im, ImageDraw.Draw(im)
def box(d, a, fill, w=0): d.rectangle([v * K for v in a], fill=fill, outline=INK if w else None, width=w * K)
def save(im, n, s=128): im.resize((s, s), Image.LANCZOS).save(R + n + ".png")
def plate(d, main, light, dark):
    box(d, (3, 3, 125, 125), main, 4); box(d, (7, 7, 121, 16), light); box(d, (7, 108, 121, 121), dark); box(d, (59, 7, 69, 121), dark)
im, d = new(); plate(d, "#767f79", "#8b948d", "#5d655f")                      # welded: a bar of cooled metal round the edge
for x, y in ((20, 24), (102, 24), (20, 98), (102, 98)): d.ellipse([v * K for v in (x - 5, y - 5, x + 5, y + 5)], fill="#5d655f")
pts = [(57 + (3 if i % 2 else -3), 10 + i * 9) for i in range(13)]
for (x, y) in pts: d.ellipse([v * K for v in (x, y - 7, x + 14, y + 7)], fill="#4b4038")
for (x, y) in pts: d.ellipse([v * K for v in (x + 3, y - 5, x + 9, y + 2)], fill="#8a6a4c")
save(im, "WeldedDoor")
im, d = new(); plate(d, "#8a8c80", "#9c9e91", "#6e7066")                      # chained: a chain and a padlock across both leaves
box(d, (40, 40, 48, 88), "#55584f"); box(d, (80, 40, 88, 88), "#55584f")
for i in range(6):
    x = 27 + i * 13; d.rounded_rectangle([v * K for v in (x, 57 if i % 2 else 60, x + 17, 71 if i % 2 else 68)], 6 * K, outline="#2c2d2b" if i % 2 else "#444641", width=4 * K)
d.arc([v * K for v in (54, 58, 74, 80)], 180, 360, fill="#3a3b38", width=5 * K); box(d, (50, 70, 78, 94), "#a0834a", 3); box(d, (62, 78, 66, 86), "#4e3f22")
save(im, "ChainedDoor")
im, d = new(); plate(d, "#67706f", "#7c8584", "#4f5756")                      # sealed: hazard stripes and a dead panel
for i in range(-1, 9):
    d.polygon([(v * K) for v in (7 + i * 16, 104, 15 + i * 16, 104, 7 + i * 16, 88, i * 16 - 1, 88)], fill="#b0923e")
box(d, (0, 86, 6, 106), (0, 0, 0, 0)); box(d, (3, 3, 6, 125), INK); box(d, (122, 3, 125, 125), INK); d.rectangle([v * K for v in (126, 0, 128, 128)], fill=(0, 0, 0, 0)); d.rectangle([v * K for v in (0, 0, 2, 128)], fill=(0, 0, 0, 0))
box(d, (44, 36, 84, 66), "#3b4140"); box(d, (50, 42, 78, 60), "#20302c")
save(im, "SealedDoor")
im, d = new(); d.polygon([v * K for v in (14, 34, 92, 34, 114, 64, 92, 94, 14, 94)], fill="white", outline=INK, width=9 * K); d.ellipse([v * K for v in (82, 56, 98, 72)], fill="#333333")
save(im, "Tag", 64)

# --- the medicine cabinet: doors open, shelves nearly bare
im = Image.new("RGBA", (256 * K, 144 * K)); d = ImageDraw.Draw(im)
box(d, (3, 6, 253, 138), "#8b9489", 5); box(d, (9, 12, 247, 24), "#9fa89c"); box(d, (16, 30, 240, 78), "#4a524c"); box(d, (16, 86, 240, 128), "#454c47")
box(d, (124, 30, 132, 128), "#7c857a")
for x, y, w, h, c in ((26, 52, 11, 26, "#7f8f7c"), (40, 58, 10, 20, "#6d8a8a"), (96, 64, 22, 14, "#a29b86"), (150, 50, 10, 28, "#7f8f7c"), (30, 112, 24, 16, "#a29b86"), (176, 104, 11, 24, "#6d8a8a"), (192, 120, 26, 8, "#7f8f7c")): box(d, (x, y, x + w, y + h), c)
box(d, (60, 72, 74, 78), "#c9c5b4"); box(d, (206, 72, 226, 78), "#c9c5b4"); box(d, (120, 6, 136, 24), "#a5564a"); box(d, (126, 9, 130, 21), "#d8d4c6"); box(d, (122, 13, 134, 17), "#d8d4c6")
im.resize((256, 144), Image.LANCZOS).save(R + "Cabinet.png")

# --- the fort: white flag, casings, mess table, weapon locker, armory door
import random; random.seed(4)
im, d = new(); d.line([v * K for v in (40, 122, 52, 8)], fill=INK, width=9 * K); d.line([v * K for v in (40, 121, 52, 9)], fill="#7d6a4c", width=5 * K)
d.polygon([v * K for v in (52, 12, 112, 20, 104, 40, 114, 66, 46, 60)], fill="#c4c2b6", outline=INK, width=4 * K); d.polygon([v * K for v in (52, 40, 104, 42, 111, 62, 50, 57)], fill="#aeaca0")
for x, y in ((64, 28), (72, 33), (80, 27), (88, 35), (70, 48), (82, 50), (95, 30), (60, 40), (92, 52), (77, 41), (100, 47)): d.ellipse([v * K for v in (x - 2, y - 2, x + 2, y + 2)], fill="#3d3a34")
save(im, "WhiteFlag")
im, d = new()
for i in range(64):
    x, y = 64 + random.gauss(0, 24), 70 + random.gauss(0, 14); w, h = (12, 5) if i % 3 else (5, 11); d.rounded_rectangle([v * K for v in (x - w / 2, y - h / 2, x + w / 2, y + h / 2)], 2 * K, fill=("#a08548", "#8a7140", "#b3975a")[i % 3], outline="#2c2618", width=K)
save(im, "Casings")
im = Image.new("RGBA", (256 * K, 140 * K)); d = ImageDraw.Draw(im); box(d, (4, 14, 252, 112), "#79807a", 5); box(d, (10, 20, 246, 32), "#8c938c"); box(d, (9, 112, 247, 130), "#565c57", 4)
for x, y in ((40, 56), (92, 78), (150, 52), (206, 80)): d.ellipse([v * K for v in (x - 13, y - 13, x + 13, y + 13)], fill="#a3a79c", outline=INK, width=3 * K); d.ellipse([v * K for v in (x - 7, y - 7, x + 7, y + 7)], fill="#4a4338")
box(d, (112, 62, 128, 70), "#b9b4a2"); box(d, (60, 44, 74, 50), "#b9b4a2"); im.resize((256, 140), Image.LANCZOS).save(R + "MessTable.png")
im, d = new(); box(d, (16, 6, 112, 122), "#5e6b5a", 5); box(d, (22, 12, 106, 22), "#71806c"); box(d, (61, 24, 67, 116), "#46503f")
for x in (30, 76): box(d, (x, 32, x + 22, 36), "#46503f"); box(d, (x, 42, x + 22, 46), "#46503f")
box(d, (70, 66, 80, 80), "#b0923e", 2); save(im, "WeaponLocker")
im, d = new(); plate(d, "#66705f", "#7a8571", "#4e5748"); box(d, (30, 44, 98, 84), "#b0923e", 4)
for i in range(3): box(d, (40 + i * 18, 52, 50 + i * 18, 76), "#3f3a26")
save(im, "ArmoryDoor")
