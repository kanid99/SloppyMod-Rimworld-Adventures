using System.Collections.Generic;
using System.Linq;
using RimWorld;
using UnityEngine;
using Verse;
using Verse.AI.Group;

namespace SloppyAdventures
{
    /// <summary>
    /// Sleepers from a vault of traitors who were let join. They work well for a while. Then, when enough of them are awake
    /// at home together, they turn on the colony all at once. The ashamed ones don't, and may come and tell.
    /// </summary>
    public class Conspiracy : IExposable
    {
        const int Day = GenDate.TicksPerDay;
        List<Pawn> plotters = new List<Pawn>(), ashamed = new List<Pawn>();
        int strike = -1;
        bool whispered, told;

        public void Joined(Pawn p, bool inOnIt, int now)
        {
            (inOnIt ? plotters : ashamed).AddDistinct(p);
            if (inOnIt && strike < 0)
                strike = now + Rand.RangeInclusive(10 * Day, 25 * Day);
        }

        public void Hurry()
        {
            if (strike >= 0)
                strike = Find.TickManager.TicksGame;
        }

        /// <summary>Still free to do it. Anyone dead, sold, imprisoned or enslaved is out of the plot.</summary>
        static bool Free(Pawn p)
        {
            return p != null && !p.Dead && !p.Destroyed && p.Faction == Faction.OfPlayer && !p.IsPrisoner && !p.IsSlave;
        }

        static bool Up(Pawn p)
        {
            return p.Spawned && !p.Downed && !p.InMentalState && p.Awake();
        }

        public void Tick(int now)
        {
            if (strike < 0)
                return;
            plotters.RemoveAll(p => !Free(p));
            ashamed.RemoveAll(p => !Free(p));
            if (plotters.Count == 0)
            {
                strike = -1;
                whispered = told = false;
                return;
            }
            if (!whispered && now > strike - 5 * Day / 2)
            {
                Pawn p = plotters.Where(Up).RandomElementWithFallback();
                if (p != null)
                {
                    whispered = true;
                    Find.LetterStack.ReceiveLetter("SlopAdv_WhisperLabel".Translate(), "SlopAdv_WhisperText".Translate(p.Named("PAWN")), LetterDefOf.NeutralEvent, p);
                }
            }
            if (!told && now > strike - Day / 2)
            {
                told = true;
                Pawn p = ashamed.Where(Up).RandomElementWithFallback();
                if (p != null && Rand.Chance(0.6f))
                    Find.LetterStack.ReceiveLetter("SlopAdv_ToldLabel".Translate(p.Named("PAWN")), "SlopAdv_ToldText".Translate(p.Named("PAWN"),
                        plotters.Select(x => x.Name.ToStringFull).ToLineList("  - ")), LetterDefOf.ThreatBig, p);
            }
            if (now < strike)
                return;
            Map home = Find.Maps.Where(m => m.IsPlayerHome).OrderByDescending(m => plotters.Count(p => p.MapHeld == m)).FirstOrDefault();
            if (home == null)
                return;
            List<Pawn> ready = plotters.Where(p => p.MapHeld == home && Up(p)).ToList();
            // Together if they can; but they won't wait for ever.
            if (ready.Count == 0 || ready.Count < Mathf.CeilToInt(plotters.Count * 0.6f) && now < strike + 3 * Day)
                return;
            Strike(ready, home);
            plotters.RemoveAll(p => ready.Contains(p));
            strike = now + Day;    // whoever was away or asleep still means it
            whispered = told = true;
        }

        void Strike(List<Pawn> ready, Map home)
        {
            Faction enemy = GameComponent_Sleepers.People(AdvDefOf.SlopAdv_Traitors);
            ThingDef hidden = DefDatabase<ThingDef>.GetNamedSilentFail("Gun_Autopistol");
            foreach (Pawn p in ready)
            {
                p.SetFaction(enemy);
                if (hidden != null && p.equipment != null && p.equipment.Primary == null && !p.WorkTagIsDisabled(WorkTags.Violent))
                    p.equipment.AddEquipment((ThingWithComps)ThingMaker.MakeThing(hidden));
            }
            LordMaker.MakeNewLord(enemy, new LordJob_AssaultColony(enemy, canKidnap: true, canTimeoutOrFlee: true, canSteal: true, canPickUpOpportunisticWeapons: true), home, ready);
            Find.LetterStack.ReceiveLetter("SlopAdv_StrikeLabel".Translate(), "SlopAdv_StrikeText".Translate(ready.Select(x => x.Name.ToStringFull).ToLineList("  - ")),
                LetterDefOf.ThreatBig, new LookTargets(ready));
        }

        public void ExposeData()
        {
            Scribe_Collections.Look(ref plotters, "plotters", LookMode.Reference);
            Scribe_Collections.Look(ref ashamed, "ashamed", LookMode.Reference);
            Scribe_Values.Look(ref strike, "strike", -1);
            Scribe_Values.Look(ref whispered, "whispered");
            Scribe_Values.Look(ref told, "told");
            if (Scribe.mode != LoadSaveMode.PostLoadInit)
                return;
            plotters = plotters ?? new List<Pawn>();
            ashamed = ashamed ?? new List<Pawn>();
        }
    }
}
