using System.Collections.Generic;
using System.Linq;
using RimWorld;
using UnityEngine;
using Verse;
using Verse.AI;
using Verse.AI.Group;

namespace SloppyAdventures
{
    /// <summary>
    /// The people woken in a vault. They're strangers with lives of their own: they see to themselves and keep close for a
    /// while, then make up their minds, families together. Some ask to join (more if they were cared for), the rest leave.
    /// </summary>
    public class GameComponent_Sleepers : GameComponent
    {
        public class Sleeper : IExposable
        {
            public Pawn pawn;
            public int up = -1, wait, asked = -1;
            /// <summary>1: in on what was done in their vault. 2: ashamed of it.</summary>
            public int plot;
            public bool helped, leaving;

            public void ExposeData()
            {
                Scribe_References.Look(ref pawn, "pawn");
                Scribe_Values.Look(ref up, "up", -1);
                Scribe_Values.Look(ref wait, "wait");
                Scribe_Values.Look(ref asked, "asked", -1);
                Scribe_Values.Look(ref helped, "helped");
                Scribe_Values.Look(ref leaving, "leaving");
                Scribe_Values.Look(ref plot, "plot");
            }
        }

        const int Answer = 2 * GenDate.TicksPerDay, Patience = 6 * GenDate.TicksPerDay;
        List<Sleeper> people = new List<Sleeper>();
        /// <summary>Research earned while nothing was being researched.</summary>
        float saved;
        Conspiracy conspiracy = new Conspiracy();
        List<Visitor> visitors = new List<Visitor>();

        public static void Follow(Pawn host, string threat)
        {
            Me.visitors.Add(new Visitor(host, threat));
        }

        public GameComponent_Sleepers(Game game)
        {
        }

        /// <summary>For testing: whatever is going to happen, happens at the next chance.</summary>
        public static void Hurry()
        {
            Me.conspiracy.Hurry();
            foreach (Visitor v in Me.visitors)
                v.Hurry();
        }

        static GameComponent_Sleepers Me
        {
            get { return Current.Game.GetComponent<GameComponent_Sleepers>(); }
        }

        /// <summary>Nobody's people. Neutral to the colony, and enemies of whoever is its enemy.</summary>
        public static Faction Folk()
        {
            return People(AdvDefOf.SlopAdv_Sleepers);
        }

        public static Faction People(FactionDef def)
        {
            Faction folk = Find.FactionManager.FirstFactionOfDef(def);
            if (folk != null)
                return folk;
            folk = FactionGenerator.NewGeneratedFactionWithRelations(def, new List<FactionRelation>(), true);
            Find.FactionManager.Add(folk);
            foreach (Faction f in Find.FactionManager.AllFactionsListForReading)
            {
                if (f == folk)
                    continue;
                FactionRelationKind kind = def.permanentEnemy ? FactionRelationKind.Hostile : !f.IsPlayer && (f.HostileTo(Faction.OfPlayer) || f.def.PermanentlyHostileTo(folk.def)) ? FactionRelationKind.Hostile : FactionRelationKind.Neutral;
                if (folk.RelationKindWith(f) != kind)
                {
                    folk.SetRelation(new FactionRelation(f, kind));
                    int goodwill = kind == FactionRelationKind.Hostile ? -100 : 0;
                    folk.RelationWith(f).baseGoodwill = goodwill;
                    f.RelationWith(folk).baseGoodwill = goodwill;
                }
                foreach (Map map in Find.Maps)
                    if (map.attackTargetsCache != null)
                        map.attackTargetsCache.Notify_FactionHostilityChanged(folk, f);
            }
            return folk;
        }

        /// <summary>A share of what's being researched. With nothing being researched, it's kept until something is.</summary>
        public static string GiveResearch(float share)
        {
            ResearchProjectDef now = Find.ResearchManager.GetProject();
            if (now == null)
            {
                Me.saved += share;
                return "SlopAdv_ResearchSaved".Translate();
            }
            float points = Mathf.Max(1f, now.Cost * share);
            Find.ResearchManager.AddProgress(now, points);
            return "SlopAdv_Research".Translate(points.ToString("F0"), now.LabelCap);
        }

        public static void Track(List<Pawn> woken, System.Func<Pawn, int> plot)
        {
            foreach (Pawn p in woken)
                if (p != null && !p.Dead && p.Faction != Faction.OfPlayer && !Me.people.Exists(s => s.pawn == p))
                    Me.people.Add(new Sleeper { pawn = p, plot = plot(p), wait = Rand.RangeInclusive(GenDate.TicksPerDay / 4, GenDate.TicksPerDay * 3 / 4) });
        }

        static bool Gone(Sleeper s)
        {
            Pawn p = s.pawn;
            // Somebody still weak is kept on the list, whoever they belong to now.
            if (p != null && !p.Dead && !p.Destroyed && p.health.hediffSet.HasHediff(AdvDefOf.SlopAdv_FeverWeakness))
                return false;
            return p == null || p.Dead || p.Destroyed || p.Faction == null || p.Faction == Faction.OfPlayer || p.IsPrisoner || p.IsSlave || p.MapHeld == null
                || p.HostileTo(Faction.OfPlayer);
        }

        static bool Ready(Pawn p)
        {
            return p.Spawned && !p.Downed && !p.InMentalState && !(p.InBed() && HealthAIUtility.ShouldSeekMedicalRest(p));
        }

        /// <summary>Nobody sets out with plague in them if they can help it.</summary>
        static bool Ill(Pawn p)
        {
            return p.health.hediffSet.HasHediff(HediffDefOf.Plague) && !p.health.immunity.ImmunityRecordExistsFull();
        }

        public override void GameComponentTick()
        {
            int now = Find.TickManager.TicksGame;
            if (now % 250 != 0)
                return;
            if (saved > 0f && Find.ResearchManager.GetProject() != null)
            {
                float share = saved;
                saved = 0f;
                Messages.Message(GiveResearch(share), MessageTypeDefOf.PositiveEvent);
            }
            conspiracy.Tick(now);
            visitors.RemoveAll(v => v.Done(now));
            if (people.Count == 0)
                return;
            // Also for those who have joined since.
            foreach (Sleeper s in people)
            {
                Hediff weak = s.pawn == null || s.pawn.Dead ? null : s.pawn.health.hediffSet.GetFirstHediffOfDef(AdvDefOf.SlopAdv_FeverWeakness);
                if (weak != null && (!s.pawn.health.hediffSet.HasHediff(HediffDefOf.Plague) || s.pawn.health.immunity.GetImmunity(HediffDefOf.Plague) >= 0.6f))
                    s.pawn.health.RemoveHediff(weak);
            }
            foreach (Sleeper s in people)
                if (s.plot > 0 && s.pawn != null && !s.pawn.Dead && s.pawn.Faction == Faction.OfPlayer)
                {
                    conspiracy.Joined(s.pawn, s.plot == 1, now);
                    s.plot = 0;
                }
            people.RemoveAll(Gone);
            foreach (Sleeper s in people)
            {
                Pawn p = s.pawn;
                Building_Bed bed = p.Spawned ? p.CurrentBed() : null;
                if (bed != null && (bed.Faction == Faction.OfPlayer || p.health.hediffSet.hediffs.Exists(h => h.IsTended())))
                    s.helped = true;
                if (p.health.hediffSet.hediffs.Exists(h => h.IsTended()))
                    s.helped = true;
                if (!Ready(p) || p.Faction != Folk())
                {
                    s.up = -1;
                    continue;
                }
                if (s.up < 0)
                    s.up = now;
                if (p.GetLord() != null)
                    continue;
                if (p.guest != null && p.guest.HostFaction == Faction.OfPlayer)
                    p.guest.SetGuestStatus(null);
                // Leaving takes them up the ladder first; on the surface they set off again.
                LordJob job = s.leaving ? (LordJob)new LordJob_ExitMapBest(LocomotionUrgency.Walk) : new LordJob_StayClose(p.Position);
                LordMaker.MakeNewLord(p.Faction, job, p.Map, new List<Pawn> { p });
            }
            Decide(now);
        }

        void Decide(int now)
        {
            List<Pawn> asking = new List<Pawn>();
            List<Pawn> leaving = new List<Pawn>();
            HashSet<Sleeper> seen = new HashSet<Sleeper>();
            foreach (Sleeper first in people.ToList())
            {
                if (seen.Contains(first))
                    continue;
                List<Sleeper> family = Family(first, seen);
                family.RemoveAll(s => s.leaving);
                if (family.Count == 0)
                    continue;
                if (family.Exists(s => s.asked >= 0))
                {
                    foreach (Sleeper s in family)
                        if (s.asked >= 0 && now - s.asked > Answer && Ready(s.pawn))
                            SetOff(s, leaving);
                    continue;
                }
                List<Sleeper> up = family.FindAll(s => s.up >= 0 && !Ill(s.pawn));
                if (!up.Exists(s => now - s.up > s.wait))
                    continue;
                // Nobody leaves without their own, ill or asleep, unless it goes on for days.
                if (up.Count < family.Count && !up.Exists(s => now - s.up > Patience))
                    continue;
                float chance = 0.25f + (family.Exists(s => s.helped) ? 0.3f : 0f) + (family.Exists(s => s.pawn.skills.GetSkill(SkillDefOf.Medicine).Level >= 12) ? 0.35f : 0f);
                if (family.Exists(s => s.plot > 0))
                    chance = 0.85f;    // they have nowhere better to go, and they like what they see
                bool ask = Rand.Chance(chance);
                foreach (Sleeper s in up)
                    if (ask)
                    {
                        s.asked = now;
                        asking.Add(s.pawn);
                    }
                    else
                        SetOff(s, leaving);
            }
            if (leaving.Count > 0)
            {
                Messages.Message("SlopAdv_SleepersLeave".Translate(leaving.Count), new LookTargets(leaving), MessageTypeDefOf.NeutralEvent);
                foreach (Letter l in Find.LetterStack.LettersListForReading.ToList())
                {
                    Letter_SleepersJoin q = l as Letter_SleepersJoin;
                    if (q != null && q.people.TrueForAll(p => leaving.Contains(p)))
                        Find.LetterStack.RemoveLetter(q);
                }
            }
            if (asking.Count > 0)
                Find.LetterStack.ReceiveLetter(new Letter_SleepersJoin(asking));
        }

        static void SetOff(Sleeper s, List<Pawn> leaving)
        {
            s.leaving = true;
            leaving.Add(s.pawn);
            Lord lord = s.pawn.GetLord();
            if (lord != null)
                lord.Notify_PawnLost(s.pawn, PawnLostCondition.LeftVoluntarily);
        }

        public static void Refuse(List<Pawn> refused)
        {
            foreach (Sleeper s in Me.people)
                if (refused.Contains(s.pawn))
                    SetOff(s, new List<Pawn>());
        }

        List<Sleeper> Family(Sleeper first, HashSet<Sleeper> seen)
        {
            List<Sleeper> family = new List<Sleeper> { first };
            seen.Add(first);
            for (int i = 0; i < family.Count; i++)
                foreach (Sleeper s in people)
                    if (!seen.Contains(s) && (Kin(family[i].pawn, s.pawn) || Kin(s.pawn, family[i].pawn)))
                    {
                        seen.Add(s);
                        family.Add(s);
                    }
            return family;
        }

        static bool Kin(Pawn a, Pawn b)
        {
            return a.relations != null && a.relations.DirectRelations.Exists(r => r.otherPawn == b && (r.def.familyByBloodRelation || r.def == PawnRelationDefOf.Spouse));
        }

        public override void ExposeData()
        {
            Scribe_Collections.Look(ref people, "people", LookMode.Deep);
            Scribe_Values.Look(ref saved, "saved");
            Scribe_Deep.Look(ref conspiracy, "conspiracy");
            Scribe_Collections.Look(ref visitors, "visitors", LookMode.Deep);
            if (Scribe.mode != LoadSaveMode.PostLoadInit)
                return;
            conspiracy = conspiracy ?? new Conspiracy();
            visitors = visitors ?? new List<Visitor>();
            people = people ?? new List<Sleeper>();
            people.RemoveAll(s => s == null || s.pawn == null);
        }
    }

    static class ImmunityExtensions
    {
        /// <summary>Through the worst of it: the body has learned to fight it.</summary>
        public static bool ImmunityRecordExistsFull(this ImmunityHandler h)
        {
            return h.GetImmunity(HediffDefOf.Plague) >= 1f;
        }
    }

    public class Letter_SleepersJoin : ChoiceLetter
    {
        public List<Pawn> people = new List<Pawn>();

        public Letter_SleepersJoin()
        {
        }

        public Letter_SleepersJoin(List<Pawn> asking)
        {
            def = LetterDefOf.NeutralEvent;
            people = asking;
            Label = "SlopAdv_JoinLabel".Translate();
            title = Label;
            Text = "SlopAdv_JoinText".Translate(asking.Select(p => p.Name.ToStringFull + ", " + p.story.TitleShortCap).ToLineList("  - "));
            lookTargets = new LookTargets(asking);
            ID = Find.UniqueIDsManager.GetNextLetterID();
        }

        public override IEnumerable<DiaOption> Choices
        {
            get
            {
                if (ArchivedOnly)
                {
                    yield return Option_Close;
                    yield break;
                }
                yield return new DiaOption("SlopAdv_JoinYes".Translate())
                {
                    resolveTree = true,
                    action = () =>
                    {
                        foreach (Pawn p in people)
                            if (p != null && !p.Dead && p.MapHeld != null && p.Faction != Faction.OfPlayer)
                                p.SetFaction(Faction.OfPlayer);
                        Find.LetterStack.RemoveLetter(this);
                    }
                };
                yield return new DiaOption("SlopAdv_JoinNo".Translate())
                {
                    resolveTree = true,
                    action = () =>
                    {
                        GameComponent_Sleepers.Refuse(people);
                        Find.LetterStack.RemoveLetter(this);
                    }
                };
                yield return Option_Postpone;
            }
        }

        public override void ExposeData()
        {
            base.ExposeData();
            Scribe_Collections.Look(ref people, "people", LookMode.Reference);
            if (Scribe.mode == LoadSaveMode.PostLoadInit)
                (people = people ?? new List<Pawn>()).RemoveAll(p => p == null);
        }
    }

    /// <summary>Keep near where they woke, eat, rest, and see to their own wounds.</summary>
    public class LordJob_StayClose : LordJob
    {
        IntVec3 spot;

        public LordJob_StayClose()
        {
        }

        public LordJob_StayClose(IntVec3 spot)
        {
            this.spot = spot;
        }

        public override bool AddFleeToil
        {
            get { return false; }
        }

        public override StateGraph CreateGraph()
        {
            StateGraph graph = new StateGraph();
            graph.AddToil(graph.StartingToil = new LordToil_StayClose(spot));
            return graph;
        }

        public override void ExposeData()
        {
            Scribe_Values.Look(ref spot, "spot");
        }
    }

    public class LordToil_StayClose : LordToil
    {
        readonly IntVec3 spot;

        public LordToil_StayClose(IntVec3 spot)
        {
            this.spot = spot;
        }

        public override IntVec3 FlagLoc
        {
            get { return spot; }
        }

        public override void UpdateAllDuties()
        {
            foreach (Pawn p in lord.ownedPawns)
                if (p.mindState != null)
                    p.mindState.duty = new PawnDuty(AdvDefOf.SlopAdv_StayClose, spot);
        }
    }
}
