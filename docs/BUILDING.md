# Building and checking

    dotnet build Source/SloppyAdventures -c Release -p:GameRefs=<folder with Assembly-CSharp.dll and UnityStubs.dll>
    python3 Source/Tools/make_props.py            # Defs/Things/Props.xml and its textures
    python3 Source/Art/draw_doors.py              # doors, casket tag, cabinet
    python3 Source/Tools/vault_preview.py SlopAdv_Vault_PlagueHospital out.png <game Data> <Workshop folder> <game art>

`vault_preview.py` checks a vault as well as drawing it: rows of the wrong length, things that overlap or block a door, rooms that can't be
reached, roofs with nothing to hold them up. Run it after any change to `Defs/Vaults`. How rooms are written down is explained at the top of
`Defs/Vaults/PlagueHospital.xml`.
To see one in the game: development mode, debug actions, "Generate quest", `SlopAdv_Quest_SealedVault`.
