using System.Collections.Generic;
using RimWorld;
using RimWorld.Planet;
using RimWorld.QuestGen;
using Verse;

namespace SloppyAdventures
{
    /// <summary>Word of a sealed vault: a place on the map, and time to go and look.</summary>
    public class QuestNode_Root_SealedVault : QuestNode
    {
        const int Days = 25;

        protected override void RunInt()
        {
            Quest quest = QuestGen.quest;
            Slate slate = QuestGen.slate;
            PlanetTile tile;
            if (!TileFinder.TryFindNewSiteTile(out tile, 4, 14))
                return;
            float points = Find.Storyteller.difficulty.allowViolentQuests ? slate.Get("points", 500f) : 0f;
            Site site = QuestGen_Sites.GenerateSite(Gen.YieldSingle(new SitePartDefWithParams(AdvDefOf.SlopAdv_SealedVault, new SitePartParams { threatPoints = points })), tile, null);
            slate.Set("site", site);
            slate.Set("days", Days);
            quest.SpawnWorldObject(site);
            string late = QuestGen.GenerateNewSignal("VaultTooLate");
            quest.WorldObjectTimeout(site, Days * GenDate.TicksPerDay, inSignalDisable: "site.MapGenerated", outSignalsCompleted: new List<string> { late });
            quest.End(QuestEndOutcome.Fail, 0, null, late);
            quest.End(QuestEndOutcome.Success, 0, null, QuestGenUtility.HardcodedSignalWithQuestID("site.VaultSolved"), sendStandardLetter: false);
            quest.End(QuestEndOutcome.Unknown, 0, null, QuestGenUtility.HardcodedSignalWithQuestID("site.MapRemoved"));
        }

        protected override bool TestRunInt(Slate slate)
        {
            PlanetTile tile;
            return TileFinder.TryFindNewSiteTile(out tile, 4, 14);
        }
    }
}
