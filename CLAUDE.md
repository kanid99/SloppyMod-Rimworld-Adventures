# Working on this repo

Same rules as the other SloppyMods repositories:

- **The default branch is the release.** RimSort clones `main` into the Mods folder. Each commit must load and play as-is.
- **Snapshot every build on its own branch.** Build numbers are `0.9.<commit count>`. Push each commit to both:

      git push origin HEAD:main HEAD:refs/heads/build/0.9.N

  Never move or delete a build branch.
- **Change notes with every update** in `Changelog/0.9.N.bbcode` (Steam BBCode, written for players), in the same commit.
- **Stamp the build number before every commit:** `<modVersion>` in `About/About.xml` and the `Build x.y` line in its description.
- Once there is C#, commit the compiled `Assemblies/Adventures.dll` in the same commit as any code change.
- Keep `packageId` (`sloppymod.adventures`) unchanged. Def names are prefixed `SlopAdv_`; the namespace is `SloppyAdventures`.

## Notes and progress (the owner's standing instruction)

- `claude/` holds the ideas with their status, where the project is, what's next, a log and the tools. Read `claude/README.md` first in a new session.
- Keep it up to date without being asked: write down the owner's ideas and answers in the same turn, and update STATUS.md and LOG.md before finishing. Push,
  because the workspace can disappear. The repository is public: nothing personal goes in.

## This mod

- `docs/DESIGN.md` is the plan and the list of themes; each theme has its own file in `docs/themes/`. Keep "decided"
  (the owner said so) apart from "proposed". Themes are designed one at a time, with the owner.
- `Source/Art/medical_props/` are copies of Medical Solutions sprites, to be used as wrecked props. The owner allowed this.
- Nothing here has automated tests. Say plainly when a change compiles but has not been run in game.

## Standing preferences

- Licence is CC0 for every SloppyMods mod.
- Replies to the owner: concise summaries, no zips. For art changes, show before/after comparisons.
