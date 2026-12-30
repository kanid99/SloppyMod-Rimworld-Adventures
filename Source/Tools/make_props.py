"""Writes Defs/Things/Props.xml and copies the finished art into Textures/: python3 Source/Tools/make_props.py
Every prop is an object of this mod. Those with a texture path from the game or another mod only borrow the picture."""
import os, glob, shutil
from PIL import Image, ImageEnhance
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART, TEX = R + "/Source/Art/", R + "/Textures/SloppyAdventures/"
OLD = "(178,184,172)"      # clean textures from the furniture mods look centuries older through this
P = []
def prop(name, label, desc, tex, size=(1, 1), draw=None, multi=False, kind="PassThroughOnly", color=None, rnd=False, extra="", scrap=8, rot=None, flat=False, shader=None):
    P.append(dict(name=name, label=label, desc=desc, tex=tex, size=size, draw=draw or size, multi=multi, kind=kind, color=color, rnd=rnd, extra=extra, scrap=scrap, rot=multi if rot is None else rot, flat=flat, shader=shader))
O = "SloppyAdventures/Props/"
# --- ours
prop("BodyBag", "body bag", "Zipped shut, with a paper tag.", O + "BodyBag", (1, 2), (2.1, 2.1), scrap=0)
prop("CageShut", "animal cage", "A steel cage with straw in it, still shut.", O + "CageShut", draw=(1.25, 1.25))
prop("CageBroken", "broken animal cage", "The bars are bent outward.", O + "CageBroken", draw=(1.3, 1.3))
prop("GlassPanel", "glass panel", "Thick, dusty glass in a steel frame.", O + "GlassPanel", draw=(1.15, 1.15), multi=True, kind="Impassable")
prop("GlassCracked", "cracked glass panel", "Something hit it from the inside, more than once.", O + "GlassPanelCracked", draw=(1.15, 1.15), multi=True, kind="Impassable")
prop("GlassBroken", "broken glass panel", "All of the glass is on the outside.", O + "GlassPanelBroken", draw=(1.15, 1.15), multi=True)
prop("Mural", "mural", "A meadow in the sun, peeling off the wall.", O + "Mural", (4, 1), (4, 1.09), scrap=0)
prop("QuiltedPod", "quilted cryptosleep pod", "Somebody laid a patchwork quilt over it.", O + "QuiltedPod", (1, 2), (2, 2))
prop("StoppedClock", "stopped clock", "It stopped long ago, at the same minute as the others.", O + "StoppedClock", draw=(.9, .9), scrap=2)
prop("Luggage", "pile of luggage", "Packed, and never carried any further.", O + "Luggage", draw=(1.4, 1.4), scrap=0)
prop("Camera", "wall camera", "Its lens is cracked.", O + "Camera", draw=(.8, .8), scrap=3)
prop("PortraitGroup", "group portrait", "Five people, smiling.", O + "Portrait", draw=(1.3, 1.3), scrap=0)
prop("PatientZeroBed", "life-support bed", "A round platform of machines, all turned to one bed.", O + "PatientZeroBed", (4, 4), (4.2, 4.2), scrap=60)
# --- borrowed pictures
VM, VP = "Things/Facilities/", "Things/Building/"
prop("DripStand", "drip stand", "The bags dried out long ago.", VM + "MedicalDripStand", draw=(1.9, 2.1), color=OLD)
prop("Gurney", "gurney", "The straps are still done up.", "Things/Beds/OperatingTable/OperatingTable", (1, 2), (2, 2), True, color=OLD, shader="CutoutComplex")
prop("Curtain", "ward curtain", "A folding screen, gray with dust.", VP + "FurnitureProps/Divider/Divider", (2, 1), (2.4, 2.4), True, color="(150,160,146)", scrap=2)
prop("Trolley", "medicine trolley", "Every drawer is open, and every drawer is empty.", VP + "KitchenProps/FoodTrolley", draw=(1.1, 1.1), color=OLD, rnd=True)
prop("Whiteboard", "whiteboard", "Rows of names and numbers, half wiped off.", VP + "WorkshopProps/VFEPD_ResearchStructure/VFEPD_ResearchStructure", (2, 1), (2, 2), True, color=OLD, scrap=3)
prop("DrugCabinet", "medicine cabinet", "Turned out by someone in a hurry.", O + "Cabinet", (2, 1), (2, 1.12))
prop("Papers", "scattered papers", "Forms, charts and lists.", VP + "WorkshopProps/VFEPD_ManyDocs/VFEPD_ManyDocs", draw=(1.6, 1.6), kind="Standable", scrap=0, flat=True)
prop("Vials", "empty vials", "Rinsed, and used again, and rinsed.", VP + "WorkshopProps/VFEPD_AssortedVials/VFEPD_AssortedVials", draw=(1, 1), multi=True, kind="Standable", scrap=0, color=OLD)
prop("SignMorgue", "floor sign", "MORGUE.", VP + "Decals/DecalWordMorgue", draw=(3.4, 3.4), kind="Standable", flat=True, scrap=0, color="(255,255,255,70)", shader="Transparent")
prop("SignHospital", "floor sign", "HOSPITAL.", VP + "Decals/DecalWordHospital", draw=(3.6, 3.6), kind="Standable", flat=True, scrap=0, color="(255,255,255,70)", shader="Transparent")
prop("SignBiohazard", "floor sign", "A biohazard warning, painted in a hurry.", VP + "Decals/DecalWarningBiohazard", draw=(2, 2), kind="Standable", flat=True, scrap=0, color="(200,90,60,110)", shader="Transparent")
prop("QueueArrow", "floor arrow", "Wait here.", VP + "Decals/DecalArrowLong", draw=(1, 1), kind="Standable", flat=True, scrap=0, color="(255,255,255,60)", shader="Transparent", rot=True)
prop("DeadLamp", "dead lamp", "It needs the vault's power.", "Things/Building/Ruins/AncientLamp", draw=(1, 1), scrap=3, extra='''
    <comps>
      <li Class="SloppyAdventures.CompProperties_VaultLight" />
      <li Class="CompProperties_Glower"><glowRadius>9</glowRadius><glowColor>(205,214,190,0)</glowColor></li>
    </comps>''')
prop("OldChair", "waiting chair", "One of a row, all facing the same way.", "Things/Building/Furniture/DiningChair", draw=(1, 1), multi=True, color="(120,126,116)", scrap=4)
prop("WhiteFlag", "white flag", "A bedsheet on a broom handle. There are eleven holes in it.", O + "WhiteFlag", draw=(1.6, 1.6), scrap=0)
prop("Casings", "spent casings", "Hundreds of them, swept into heaps by somebody tidy.", O + "Casings", draw=(1.1, 1.1), kind="Standable", scrap=0, flat=True)
prop("MessTable", "mess table", "Bolted steel, with the cups still on it.", O + "MessTable", (2, 1), (2, 1.1), scrap=10)
# --- the big machines from Medical Solutions, wrecked
W = [("mri", "wrecked MRI", (2, 4), 40), ("radiotherapy", "wrecked radiotherapy machine", (3, 3), 40), ("hyperbaric", "wrecked hyperbaric chamber", (2, 3), 30), ("rehab", "wrecked walking frame", (2, 3), 20), ("vaccine_lab", "wrecked vaccine bench", (3, 2), 25), ("life_support", "wrecked life support machine", (2, 1), 15), ("dialysis", "wrecked dialysis machine", (1, 1), 12), ("surgical_robot", "wrecked surgical robot", (2, 1), 20), ("sterilizer", "wrecked sterilizer", (2, 1), 12), ("defibrillator", "wrecked defibrillator", (1, 1), 10), ("incubator", "wrecked incubator", (1, 1), 10)]
def nogreen(im):
    import numpy as np
    a = np.asarray(im).astype(float); over = a[..., 1] - np.maximum(a[..., 0], a[..., 2]); al = np.clip(1 - (over - 30) / 190, 0, 1)
    k = np.where(al > .02, al, 1)[..., None]; rgb = np.clip((a[..., :3] - (1 - k) * np.array([0, 255, 0])) / k, 0, 255); rgb[..., 1] = np.minimum(rgb[..., 1], np.maximum(rgb[..., 0], rgb[..., 2]) + 6)
    return Image.fromarray(np.dstack([rgb, al * 255]).astype("uint8"), "RGBA")
def wreck(n, size):
    ims = {d: Image.open(f"{ART}medical_props/{n}_{d}.png").convert("RGBA") for d in ("north", "south", "east")}
    for d, im in ims.items():
        if im.getpixel((0, 0))[:3] == (0, 255, 0): ims[d] = nogreen(im)
    b = ims["south"].getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox(); per = (b[2] - b[0]) / (size[0] * .97); px = 384 if max(size) < 3 else 640
    for d, im in ims.items():
        r, g, bl, a = im.split(); c = ImageEnhance.Color(Image.merge("RGB", (r, g, bl))).enhance(.45); r, g, bl = c.split()
        Image.merge("RGBA", (r.point(lambda v: int(v * .70)), g.point(lambda v: int(v * .73)), bl.point(lambda v: int(v * .66)), a)).resize((px, px), Image.LANCZOS).save(f"{TEX}Wrecks/{n}_{d}.png")
    return round(ims["south"].width / per, 2)
for n, label, size, scrap in W:
    k = wreck(n, size); prop("Wreck_" + n, label, "It hasn't worked for centuries. It can still be taken apart.", "SloppyAdventures/Wrecks/" + n, size, (k, k), True, scrap=scrap, extra="\n    <costList Inherit=\"False\"><Steel>%d</Steel><ComponentIndustrial>%d</ComponentIndustrial></costList>" % (scrap * 2, 1 + scrap // 12))
def xml(p):
    q = lambda t: "(%s,%s)" % (t[0], t[1])
    cls = "Graphic_Multi" if p["multi"] else "Graphic_Random" if p["rnd"] else "Graphic_Single"
    s = f'''  <ThingDef ParentName="SlopAdv_{'FlatProp' if p['flat'] else 'Prop'}">
    <defName>SlopAdv_{p['name']}</defName>
    <label>{p['label']}</label>
    <description>{p['desc']}</description>
    <graphicData>
      <texPath>{p['tex']}</texPath>
      <graphicClass>{cls}</graphicClass>
      <drawSize>{q(p['draw'])}</drawSize>'''
    if p["shader"]: s += f"\n      <shaderType>{p['shader']}</shaderType>"
    if p["color"]: s += f"\n      <color>{p['color']}</color>"
    s += f"\n    </graphicData>\n    <size>{q(p['size'])}</size>\n    <rotatable>{str(bool(p['rot'])).lower()}</rotatable>"
    if not p["flat"]: s += f"\n    <passability>{p['kind']}</passability>"
    if p["kind"] == "Impassable": s += "\n    <fillPercent>1</fillPercent>\n    <blockLight>false</blockLight>"
    if "<costList" not in p["extra"] and p["scrap"] and not p["flat"]: s += f"\n    <costList><Steel>{p['scrap'] * 2}</Steel></costList>"
    return s + p["extra"] + "\n  </ThingDef>\n"
if __name__ == "__main__":
    for f in glob.glob(ART + "vault_props/*.png"):
        shutil.copy(f, TEX + "Props/")
    for n in ("GlassPanel", "GlassPanelCracked", "GlassPanelBroken"):
        os.replace(f"{TEX}Props/{n}.png", f"{TEX}Props/{n}_south.png"); shutil.copy(f"{TEX}Props/{n}_south.png", f"{TEX}Props/{n}_north.png")
    open(R + "/Defs/Things/Props.xml", "w").write('<?xml version="1.0" encoding="utf-8"?>\n<!-- Written by Source/Tools/make_props.py. Change it there. -->\n<Defs>\n' + '''
  <ThingDef Name="SlopAdv_Prop" ParentName="AncientBuildingBase" Abstract="True">
    <noRightClickDraftAttack>true</noRightClickDraftAttack>
    <fillPercent>0.3</fillPercent>
    <pathCost>40</pathCost>
    <statBases>
      <MaxHitPoints>100</MaxHitPoints>
      <WorkToBuild>500</WorkToBuild>
      <Flammability>0.4</Flammability>
      <Beauty>-2</Beauty>
    </statBases>
    <leaveResourcesWhenKilled>false</leaveResourcesWhenKilled>
  </ThingDef>

  <!-- Lies on the floor: walked over, and in nobody's way. -->
  <ThingDef Name="SlopAdv_FlatProp" ParentName="SlopAdv_Prop" Abstract="True">
    <altitudeLayer>FloorEmplacement</altitudeLayer>
    <passability>Standable</passability>
    <fillPercent>0</fillPercent>
    <pathCost>0</pathCost>
    <castEdgeShadows>false</castEdgeShadows>
    <building>
      <isEdifice>false</isEdifice>
    </building>
  </ThingDef>

''' + "\n".join(xml(p) for p in P) + "\n</Defs>\n")
    print(len(P), "props")
