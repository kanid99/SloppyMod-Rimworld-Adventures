# Log, newest first

## 2026-12-31
- The owner asked to start designing the Hive Cathedral. First draft written: three fates for the crew, scent, the queen, the rooms. Nothing in it is decided yet.
- The owner pointed out they have Insectoids 2. Read its 1.7 files: it covers most of the scenery, the scent rule (pherocores) and the serving story (royal jelly addiction).
- The owner agreed to the three stories, the distress call and requiring Insectoids 2, and said the queen can be either animal or mind. Unsure about scent and storylines, so those are Claude's to propose. Full design and floor plan written.
- The owner agreed to the dark deal, the egg and a tough queen. The Hive Cathedral is designed.
- **15:41.** The owner is away and asked for as much designing as possible. Drafted themes 4 to 8 and the rules common to all adventures.

## 2026-12-30
- **Evening.** Set up this folder. Recovered the 25 themes' descriptions, which had only been in the chat.
- **Evening.** The owner's first start with the mod: about 30 red errors from the clues and the generator. Fixed in 0.9.26.
- **18:00.** Mech Foundry designed with the owner in one conversation: the trail, the mechanitor's way, three stories, the robot, the aftermath. Floor plan drawn.
- **16:14-18:14.** Unattended session. Built the code, the props, The Plague Hospital, The Fort and The Watchtower. 29 decisions logged in docs/DECISIONS.md.
- **15:00-16:15.** Props. Gemini's pictures were off the game's style; the owner mostly liked the drawn ones, so they were kept and refined. Other mods' and the
  game's textures are only pointed to by path, never copied. The owner asked for dependencies rather than stand-ins.
- **14:00-15:00.** Project started. 25 themes, the Sealed Vault's three stories, twelve vaults, the injector and the plague.

## Lessons
- Def errors that only show in the game: `alwaysDeconstructible` with `deconstructible=false`; something flammable without hit points.
- A stranger the game downs may be killed on the spot by a hidden roll: set `pawn.health.overrideDeathOnDownedChance`.
- A sick stranger still on their feet can't be put to bed by colonists; they have to be downed.
- A map being generated can't have roofs collapse, so digging out a vault then is safe.
- `defcheck` hides unresolved parent errors that don't mention SlopAdv, and its "stat base more than once" lines are noise.
