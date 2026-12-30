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

## Other mods whose props may be used
**Decided:** the owner allows dependencies on these. All need Vanilla Expanded Framework, and all support 1.7.
- Furniture `VanillaExpanded.VFECore`: `Seat_Bench` (station), `Bed_Simple` (bunk rooms), `Misc_FileCabinet`, `Joy_Piano`,
  `Joy_RouletteTable`, `Table_Royal*`, `VFE_RoyalLamp`, `VFE_DeskLamp`, old radios and computers.
- Medical `VanillaExpanded.VFEMedical`: `Facility_IVDrip`, `Bed_OperatingTable`, `Bed_CryptoBed`, `Facility_VitalsCentre`,
  `Facility_ResearchCounter`, `VFEM_Wall_Sterile`.
- Production `VanillaExpanded.VFEProduction`: `VFE_DrugCabinet` and the other cabinets.
- Security `VanillaExpanded.VFESecurity` (MIT): `VFES_BarbedWire`, `VFES_Trench`, `VFES_Dugout`, `VFES_AmmoCrate` for the Fort.
- Spacer `VanillaExpanded.VFESpacer` and Power `VanillaExpanded.VFEPower` (nuclear plant for Reactor Zero, crematorium).
**Proposed:** require the Framework, Furniture, Medical and Props and Decor; use the other four when installed.
Real furniture gives real things: strip or lock what a player shouldn't get for free (advanced beds, vanometric cells).

## Drawing the rest
Gemini draws them flat (style text in GEMINI_PROMPTS.md), then `Source/Art/cut_sheet.py` cuts the sheet up, turns blue-gray to
gray and outlines to black, to match the game. Done: `Source/Art/vault_props/` (eight hospital and lab props, front view).
