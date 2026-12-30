# The twelve vaults: mood, rooms and dressing

Proposed unless marked decided. Every room gets three layers: what it was for, what happened there, and what time did to it.
Names in `code` are the game's own props. **New** props are listed in docs/PROPS.md.

Rules for all twelve
- Light tells the mood. Most lamps are dead; the few that work are where the story is.
- One "still life" per vault: a small scene nobody explains (a table laid for two, a game half played).
- No two rooms of a kind look alike: each has 3 dressings to pick from, plus random dirt, papers and damage.
- Clues are things in the room, never glowing markers.

## Quarantine: clean, cold, and failing

### 1. The Plague Hospital
**Mood.** A hospital that ran out of everything in order: beds, then medicine, then staff. White floors gone yellow, one long
corridor, a lamp swinging at the far end.
**Story as you walk.** The nearer the front, the more orderly. Triage has numbered chairs and a queue painted on the floor.
Ward A has made beds and curtains. By Ward B the beds touch, then there are mattresses on the floor, then only blankets.
**Rooms.** Triage: tags in three colours, a wall of names (clue). Pharmacy: shelves empty but for one locked safe, which holds
the last medicine and the doctor's note on why he kept it (clue). Ward A: twenty beds, one with a doctor's coat over the end.
Ward B: chained from outside; 6-10 dead inside, and scratches on the door. Operating: every tool laid out, never used.
Morgue: full, then the corridor to it, full (clue). Sleepers: caskets with a coloured tag: green, amber, red.
**Play.** The tags say who is sick, but the last few were swapped: a mother traded hers with her child's. The chart shows it.
**Danger.** Ward B still infects whoever opens it without cleaning first; old security machines keep "patients" in their wards.
**Dressing.** `AncientBed`, `HospitalBed`, `AncientOperatingTable`, `AncientLockers`, `AncientFilingCabinet`, `Pallet_Medicine`,
`Filth_Vomit`, `Filth_ScatteredDocuments`, `Filth_CorpseBile`; defibrillators and dialysis from Medical Solutions; new:
curtains, drip stand, gurney, body bags.

### 2. The Cure Lab
**Mood.** Brilliant, hurried, and a little proud. Whiteboards, coffee cups, sleeping bags under the benches.
**Rooms.** Showers: lock and spray while the power is on. Animals: broken cages, one still shut with something breathing in it.
Main lab: a wall of failed trials, 1 to 211; trial 212 has no result written. Samples: a freezer wall, half thawed. Vaccine lab:
the injector on its stand, lit. Director: a letter to the sleepers' families, and the note that matters (below).
Sleepers: caskets all joined by hoses to one machine, with an empty socket the shape of the injector.
See "The injector" below. **New:** injector and stand, cages, sleepers' machine, whiteboards.

### 3. The Rings
**Mood.** A machine for keeping something in. Round, silent, exact. Each airlock lets you in and shuts behind you.
**Rooms.** Staff ring: neat bunks, and a rota that gets shorter every week. Treatment ring: twelve glass bays facing the middle, all with
hyperbaric chambers and life support, all aimed at one patient. The core: caskets in a circle, facing inward, round one bed.
**What's in the middle (rolled).**
- *Patient Zero, awake.* The first to fall ill, who can't die of it and never slept. Kept alive by the machines for centuries,
  alone, talking to the sleepers. Polite, starved of company, and not quite sane. Talks to the player over the speakers from the
  second ring on. Knows everything, and lies about one thing: that it's still catching. Turn the machines off, leave them, or take
  them home. Their blood is the best source of immunity there is, and the worst source of plague.
- *The dead who got up.* (Anomaly) Yes, zombies: the treatment ring's patients died, and what they were given brought them back.
  Shamblers stand in the bays facing the core, and don't move until an airlock opens.
- *Nobody.* The bed is empty, the straps are cut from inside, and the count of caskets is one short. It's in the staff ring
  bunks, or it left. (If it left, a stranger with an old hospital tag may turn up at the colony one day.)
**New:** Patient Zero's bed (large), glass bay fronts, ring airlock doors (`SecurityDoor` or `AncientBlastDoor` will do at first).

### 4. The Sanatorium
**Mood.** Kind, and all the sadder for it. Murals, a piano, sunlight lamps over a garden that has eaten the middle of the building.
**Rooms.** Reception: flowers dead in vases, a visitors' book whose last pages are in one hand (clue). Garden: huge plants, a
nest, a bench with two skeletons holding hands. Therapy: rehab machines and baths. Scan suite: MRI and radiotherapy,
with one scan still on the screen (clue). Nurses: a drawer of letters home, all unsent (clue). Sleepers: caskets with quilts on them.
**Play.** Nobody here was told they were dying. The sleepers don't know. The player decides whether to say so (mood, and trust).
**New:** murals, quilts over caskets, vases.

## The injector (Cure Lab)
**Decided.** The vaccine can be stolen. It's a healer mech serum with several uses. It can be used on the player's own people,
leaving the sleepers to be put to death, or in the machine the sleepers are joined to, which cures them. The disease and the
immunity use Biotech's genes. Sometimes the cured sleepers join and only they are immune: later everyone in the colony, and
everyone met after that, can catch the plague, and there's no cure left but those people's genes.
**Proposed.**
- It holds 4 uses. One use heals one person's worst condition. The machine takes whatever is left, all of it, and needs at least 2.
- Taking it leaves the sleepers uncured. Leave them asleep, or switch them off: a mood blow for the party (kind people most), none
  for psychopaths.
- Curing them: they wake grateful and most ask to join. They carry a new inherited gene, **vault plague immunity**.
- Hidden roll, 35%: they're immune but still carry it. The warning is in the director's note: "The treated animals never fell ill again. The ones
  housed with them did." So a careful player knows the risk before choosing.

### If it gets out
1. 8-20 days after they join, the first colonist falls ill. Care slows it and good care buys most of a year; nothing cures it.
2. It spreads by sharing a room or a table. Visitors, traders and raiders who spend time on the map may take it with them.
3. The world changes: sick caravans, settlements asking for help or closing their gates, raiders arriving weak and desperate.
   **Decided:** every settlement that isn't the player's gets a timer. When it runs out, everyone there has died and the
   settlement is gone. Selling them the gene for the cure stops the clock.
   Proposed:
   - The timers start when the plague first leaves the colony (a visitor, trader or raider goes home with it). Each settlement
     draws 30-90 days, less for near ones and those the player trades with. Shown on the world map when a settlement is picked.
   - One genepack (or, without Biotech, three doses of serum) saves one settlement, by caravan, shuttle or drop pod; sold, or
     given for goodwill. Enemies will take it too, and it can make peace.
   - A person can only give the gene every so often, so not everyone can be saved in time. That's the choice.
   - A dead settlement leaves a ruin to explore, still catching, with its stores in it. A faction with none left is gone.
   - Letters: a week before the end, and when it's over.
4. Word gets out about who is immune. Raids come to kidnap them, not to burn the colony.
5. The way out: take the gene from an immune person (gene extractor; for these people it always yields the immunity gene) and implant it.
   That cures and protects for good. Giving it to other factions earns a lot of goodwill, and selling it earns money and hatred.
- Without Biotech: an operation draws serum from an immune person, one dose every 15 days, with the same effect for one person.
- Safety: if every immune person is lost, a quest offers another way (another lab), so a game is never simply over.
- Mod options: never, colony only, world gets sick, or world gets sick with settlement timers (default).

## Betrayal: comfort beside cruelty

### 1. Two Classes
**Mood.** You walk from misery into luxury through one gate. Same air, same roof.
**Rooms.** Bunks: three high, names carved, a tin cup each. Gate: a guard's chair facing the bunks, not the door. Ballroom: confetti on the
floor, a table still laid, dance music when the power is on. Wine: good vintages (loot). Suites: silk, and a bell for servants.
**New:** triple bunk, chandelier, banquet table, bell board.

### 2. The Last Platform
**Mood.** Waiting. Clocks stopped at the same minute, a voice that still announces boarding when the power is on.
**Rooms.** Queue: skeletons in line, luggage at their feet, tickets in hand. Gates: they locked with people halfway through. Platform:
benches, a kiosk, bags left behind. Train: one car, doors shut, somebody's camp inside. Lounge: champagne on ice, long dry.
**New:** ticket gates, train car, departure board, luggage, bench.

### 3. The Fort
**Mood.** Hard, military, ashamed. Everything points outward.
**Rooms.** Killing ground: `AncientRazorWire`, `AncientTankTrap`, skeletons in ordinary clothes, a white flag. Gun rooms: heaps of
casings, and one gun never fired. Command: the order, signed by all of them (clue). Barracks: one bunk with its
badge torn off, for the man who didn't fire, and his letter (clue). Armory: real loot.
**New:** white flag, casing heaps.

### 4. The Lottery
**Mood.** A celebration. Bunting, a stage, "good luck" in tall letters.
**Rooms.** Hall: rows of chairs, tickets like snow. Draw room: the machine, and behind it the second drum with only some of the names
(clue). Records: the winners' list, dated the day before (clue). Furnace: half-burned tickets (clue). Cells: the man who found out.
**New:** draw machine, stage bunting, ticket litter.

## One of them isn't right: ordinary things, slightly wrong

### 1. The Barricades
**Mood.** Panic, then patience. Furniture against every door, tallies on every wall.
**Rooms.** Each bedroom is a last stand: beds on end, tins, a candle. The holes between them were made at night, from the other side.
School: small desks pushed into a ring, facing out.
**New:** furniture barricades, torn wall edges. `SchoolDesk` and `Blackboard` with Biotech, `AncientLockerBank` without.

### 2. The Watchtower
**Mood.** Being watched, and then finding the watchers dead in their chairs, facing the glass.
**Rooms.** Cells: one bed, one lamp, one camera, a name on each. Every cell's lamp works but one. Watchers: consoles, cold coffee, a log
in four people's writing, then three, then two (clue).
**New:** glass cell fronts (whole, cracked, broken outward), camera, watcher's desk.

### 3. The Twins
**Mood.** Quiet, tidy, wrong. The second half is the first half again.
**Play.** 5-8 differences: a clock that runs backward, a picture with one more person in it, eleven chairs for twelve cups. Each is a clue.
Two sets of sleepers with the same faces. One set is the people. Waking both is allowed.
**New:** clock, group portrait in two versions.

### 4. The Dig
**Mood.** Work stopped in the middle of a sentence. Then the floor gets softer.
**Rooms.** Drill store: helmets on pegs, one more than there are names (clue). Workshop: a rock sample on the bench, in a cage. Shaft: filled in,
from below. Under it, a cavern of `Fleshmass`, or old gray walls that nobody built.
**New:** helmet rack, caged sample. `AncientExcavator`, `AncientDrillPlatform`, `AncientMiningCharge` do the rest.
