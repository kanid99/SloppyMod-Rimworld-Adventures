# Building and checking

All of it at once: `claude/tools/check.sh`.

    dotnet build Source/SloppyAdventures -c Release -p:GameRefs=<folder with Assembly-CSharp.dll and UnityStubs.dll>
    python3 Source/Tools/make_props.py            # Defs/Things/Props.xml and its textures
    python3 Source/Art/draw_doors.py              # doors, casket tag, cabinet
    python3 Source/Tools/vault_preview.py SlopAdv_Vault_PlagueHospital out.png <game Data> <Workshop folder> <game art>

`vault_preview.py` checks a vault as well as drawing it: rows of the wrong length, things that overlap or block a door, rooms that can't be
reached, roofs with nothing to hold them up. Run it after any change to `Defs/Vaults`. How rooms are written down is explained at the top of
`Defs/Vaults/PlagueHospital.xml`.
## Seeing it in the game
Development mode, debug actions, group "SloppyMods Adventures":
- **Vault hatch here...** puts the way into any vault on the current map; no quest or journey needed.
- **Find all clues in this vault** (also writes to the log which sleeper is the wrong one).
- **Betrayal / visitor: no more waiting**: traitors who have joined strike at the next chance; whatever was woken comes the next night.

The whole thing from the start: "Generate quest", `SlopAdv_Quest_SealedVault`.
