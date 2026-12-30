using System.Collections.Generic;
using System.Linq;
using LudeonTK;
using RimWorld;
using Verse;

namespace SloppyAdventures
{
    /// <summary>For testing, in development mode: a vault without the journey, and the aftermath without the wait.</summary>
    public static class DebugTools_Adventures
    {
        const string Group = "SloppyMods Adventures";

        [DebugAction(Group, "Vault hatch here...", actionType = DebugActionType.ToolMap, allowedGameStates = AllowedGameStates.PlayingOnMap)]
        static void HatchHere()
        {
            IntVec3 at = UI.MouseCell();
            Map map = Find.CurrentMap;
            if (!GenAdj.OccupiedRect(at, Rot4.North, AdvDefOf.SlopAdv_VaultHatch.size).InBounds(map))
                return;
            List<FloatMenuOption> list = new List<FloatMenuOption>();
            foreach (VaultDef v in DefDatabase<VaultDef>.AllDefsListForReading)
            {
                VaultDef vault = v;
                list.Add(new FloatMenuOption(vault.textKey, () =>
                {
                    Building_VaultHatch hatch = (Building_VaultHatch)ThingMaker.MakeThing(AdvDefOf.SlopAdv_VaultHatch);
                    hatch.vault = vault;
                    GenSpawn.Spawn(hatch, at, map);
                }));
            }
            Find.WindowStack.Add(new FloatMenu(list));
        }

        [DebugAction(Group, "Find all clues in this vault", allowedGameStates = AllowedGameStates.PlayingOnMap)]
        static void AllClues()
        {
            MapComponent_Vault v = Find.CurrentMap.GetComponent<MapComponent_Vault>();
            if (v == null || v.vault == null)
                return;
            foreach (CompClue c in Find.CurrentMap.listerThings.AllThings.OfType<ThingWithComps>().Select(t => t.GetComp<CompClue>()).Where(c => c != null).ToList())
                v.Found(((CompProperties_Clue)c.props).key);
            if (v.wrongOne != null)
                Log.Message("[SloppyMods Adventures] The wrong one is " + v.wrongOne.Name + " (" + v.threat + ").");
        }

        [DebugAction(Group, "Betrayal / visitor: no more waiting", allowedGameStates = AllowedGameStates.PlayingOnMap)]
        static void NoWaiting()
        {
            GameComponent_Sleepers.Hurry();
        }
    }
}
