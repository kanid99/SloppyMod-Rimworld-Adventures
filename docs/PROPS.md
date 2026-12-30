# Props

The game already covers beds, lockers, shelves, crates, consoles, kitchens, labs, vehicles, razor wire, blood, papers, rubble, flesh.
Bodies are the game's own dessicated corpses. Medical Solutions covers the big medical machines. Props that belong to a DLC need a
plain stand-in, or their own art, for players without it.

## New, by set (needed for the Sealed Vault)
**Medical:** curtain on a rail, drip stand, gurney, body bag, whiteboard, animal cage (shut, broken), injector on a stand,
sleepers' machine, Patient Zero's bed, glass bay front.
**Betrayal:** ticket gate, departure board, train car, luggage pile, station bench, triple bunk, chandelier, laid banquet table,
lottery machine, bunting, white flag.
**Not right:** furniture barricade, torn wall edge, glass cell front (whole, cracked, broken), camera, stopped clock, group portrait,
helmet rack, caged rock.

Prompts: GEMINI_PROMPTS.md. Each is wanted old and worn, from the front, side and back where it isn't the same all round.

## Vanilla Furniture Expanded - Props and Decor (VanillaExpanded.VFEPropsandDecor)
The owner has it. Used by name when it's installed, never copied; without it, rooms fall back to the game's own things (proposed).
It covers nine of the props wanted above, so these needn't be made:
curtain `VFEPD_WoodenDivider`, whiteboard `VFEPD_ResearchStructure`, vases `VFEPD_FakePlantPot`, sleepers' machine
`VFEPD_ShipPart_LifeSupport`, departure board `VFEPD_DisplayScreen`, white flag `VFEPD_Banner`, banquet table (a table with
`VFEPD_DinnerSet`), furniture barricade (cupboards, planks and boxes), watcher's desk `VFEPD_Desk` + `VFEPD_SingleDisplay`.
Good dressing besides: floor signs (`VFEPD_LargeDecalWordMorgue`, `...WordHospital`, `VFEPD_DecalWarning*`), `VFEPD_ManyDocs`,
`VFEPD_AssortedVials*`, `VFEPD_Beakers`, `VFEPD_FoodTrolley`, `VFEPD_WineRack`, `VFEPD_WoodenMirror`, `VFEPD_Cardboard*`,
`VFEPD_MopBucket`, `VFEPD_FilthBones`, consoles and displays, `VFEPD_VentilationShaft`, `VFEPD_Lockers`.

Placing one of its props charges the player silver (`VFEProps.Building_SubstractsSilver`). Set the public field `swappingMap` to
true on the thing before spawning it, and it doesn't.

## Other mods whose textures may be used
**Decided:** the mod defines its own objects (`SlopAdv_...`) and only borrows the look: `texPath` names a texture that belongs to
one of these mods, which the game finds in any active mod. Nothing is copied, so the mod must be installed (a dependency).
Because the objects are ours, they do nothing unless we say so: no silver charge, no free working furniture, and they can be
dirty, broken, a clue, or taken apart for scraps.
All need Vanilla Expanded Framework, and all support 1.7.
- Furniture `VanillaExpanded.VFECore`: bench, simple bed (bunks), filing cabinet, piano, roulette table, royal furniture, lamps, radios.
- Medical `VanillaExpanded.VFEMedical`: `Things/Facilities/MedicalDripStand`, `Things/Beds/OperatingTable/OperatingTable` (gurney),
  `Things/Beds/CryptosleepSuspender/CryptosleepSuspender`, vitals controls, research counter, sterile wall.
- Production `VanillaExpanded.VFEProduction`: drug cabinet and the other cabinets.
- Security `VanillaExpanded.VFESecurity`: razor wire, trenches, ammo box.
- Spacer `VanillaExpanded.VFESpacer`, Power `VanillaExpanded.VFEPower`: nuclear plant, crematorium.
- Props and Decor, above.
**Proposed:** require Furniture, Medical and Props and Decor; objects using the others are marked MayRequire and left out without them.
Some of these mods hold two sets of textures (`Textures/NewThings` and `Textures/Things`): use the path their own current defs name,
and check it at load, so an update that moves a file gives a warning and a stand-in, not a pink square.

## Drawing the rest
**The owner found Gemini's props about 80% right.** The rest are drawn as vector shapes by `Source/Art/draw_props.py`, following rules
measured from the real textures: neutral grays with a soft sheen, thin mid-gray edges inside, a flat darker strip for the front,
one even black outline round the silhouette only. Output: `Source/Art/vault_props/` (front view so far).
Gemini is still useful for ideas; `cut_sheet.py` cuts its sheets up.
