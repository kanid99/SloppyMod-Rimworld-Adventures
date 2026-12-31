# Design

**Decided** means the owner asked for it or agreed to it. **Proposed** means suggested and not yet confirmed.
Decisions made alone are in DECISIONS.md until the owner has looked at them.

## Built so far

| Vault | Story | Picture |
|---|---|---|
| The Plague Hospital | Quarantine | images/plague_hospital.png |
| The Fort | Betrayal | images/the_fort.png |
| The Watchtower | One of them isn't right | images/the_watchtower.png |

Not run in the game yet. The other nine vaults are designed only, and so are the injector, the plague outbreak, three levels, the lift and the Sentinel.

## Decided

- A mod of its own that generates random adventures: designed dungeons, ruins, landmarks, caves and caverns.
- Themes mostly fit RimWorld, with fantasy, hard sci-fi and horror among them.
- Themes are designed one at a time.
- Medical Solutions' artwork may be used as props in ruins.
- Every place is decorated to fit its theme and mood (docs/PROPS.md lists what's needed).
- Solving an adventure's puzzle gives a random amount of progress on whatever the colony is researching.
  Proposed: 10-30% of that project; kept for the next one if nothing is being researched. "Solved" means the player names the right
  story when asked, before acting on it. One try, so guessing isn't free.

## Proposed: how an adventure is made

- Five rolls that must fit together: hook, place, story (the truth), goal, twist.
- Hand-designed rooms joined by rules: entrance, early rooms, a locked way on with its key elsewhere, side rooms, boss,
  treasure, and a short way out.
- Built on the game's own systems: LayoutRoomDef and PrefabDef for rooms, pocket maps and MapPortal for levels,
  CompHackable for consoles, SignalAction and RectTrigger for events, LandmarkDef for the world map.

## Themes

What each one is about, and how far it has got: ../claude/IDEAS.md.

1. Sealed Vault (themes/01-sealed-vault.md, 01-vault-moods.md)  2. Mech Foundry (themes/02-mech-foundry.md, designed)  3. Hive Cathedral (themes/03-hive-cathedral.md, being designed)  4. The Last Broadcast
5. Pirate King's Hoard  6. The Fallen Noble  7. Toxic Works  8. Crypt of the First King  9. The Dragon's Mountain
10. The Sunken Temple  11. The Witch's Wood  12. Dwarfhold  13. The Living Labyrinth  14. The Archotech Oracle
15. Derelict Station  16. Generation Ship  17. The Clone Lab  18. Reactor Zero  19. The Quiet AI  20. Frozen Expedition
21. The Asylum  22. Flesh Below  23. The Perfect Village  24. Lights Out  25. The Other Expedition
