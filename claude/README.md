# Claude's notes: start here

Everything needed to carry on if the chat or the workspace is lost. The game ignores this folder.

| File | What's in it |
|---|---|
| [STATUS.md](STATUS.md) | where the project is now, what's next, what the owner still has to answer |
| [IDEAS.md](IDEAS.md) | every idea and its status, from first thought to tested |
| [LOG.md](LOG.md) | what happened, newest first |
| [tools/](tools) | build, check and publish scripts |
| [pictures/](pictures) | comparison pictures that settled the art style |

The designs themselves are in `docs/`: [DESIGN](../docs/DESIGN.md), [the vaults](../docs/themes/01-sealed-vault.md),
[their moods](../docs/themes/01-vault-moods.md), [the foundry](../docs/themes/02-mech-foundry.md),
[decisions Claude made alone](../docs/DECISIONS.md), [props](../docs/PROPS.md), [building](../docs/BUILDING.md).

## Keeping it true
- When the owner says something about an idea, write it down in the same turn: the detail in `docs/`, its status in IDEAS.md.
- Finish every session by updating STATUS.md and LOG.md, and push.
- "Decided" is only what the owner said or agreed to. Everything else is "proposed".
- This repository is public: no personal details, no paths from the owner's computer, none of the game's or other mods' files.

## Setting up a new workspace
1. Clone this repo with its full history (the build number counts commits).
2. Ask the owner's computer, if it's linked, for: the game's DLLs (game folder), its `Data` folders' `Defs`, and the Workshop folders of
   Vanilla Expanded Framework, VFE Core, VFE Medical and VFE Props and Decor. The game is RimWorld 1.7 on the Waylith engine (no Unity: UnityEngine types come from
   UnityStubs.dll).
3. .NET 10 SDK, Python 3 with Pillow. `ilspycmd` reads the game's code (needs `DOTNET_ROLL_FORWARD=LatestMajor`).
4. `ENGINE=<game DLLs> claude/tools/check.sh <refs> <data> [workshop] [art]`, then `claude/tools/ship.sh`.
