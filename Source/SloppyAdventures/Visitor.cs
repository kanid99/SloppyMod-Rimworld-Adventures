using System.Collections.Generic;
using System.Linq;
using RimWorld;
using RimWorld.Planet;
using UnityEngine;
using Verse;
using Verse.AI.Group;

namespace SloppyAdventures
{
    /// <summary>
    /// What was asleep in the casket, once somebody has woken it. It follows them home. Some days later, in the middle of the
    /// night with most of the colony asleep, it's simply there. If the one it hides in lives in the colony, it comes out of them.
    /// </summary>
    public class Visitor : IExposable
    {
        const int Day = GenDate.TicksPerDay;
        Pawn host;
        string threat;
        int strike, letterAt = -1;
        bool warned;
        LookTargets where;

        public Visitor()
        {
        }

        public Visitor(Pawn host, string threat)
        {
            this.host = host;
            this.threat = threat;
            strike = Find.TickManager.TicksGame + Rand.RangeInclusive(4 * Day, 13 * Day);
        }

        /// <summary>What it can be. Without Anomaly it's only ever a person, which is bad enough.</summary>
        public static string Pick()
        {
            if (!ModsConfig.AnomalyActive)
                return "Killer";
            return new[] { "Metalhorror", "Sightstealers", "Fleshbeasts", "Devourer", "Gorehulk", "Revenant", "Killer" }.RandomElement();
        }

        public void Hurry()
        {
            strike = Find.TickManager.TicksGame;
        }

        bool AtHome
        {
            get { return host != null && !host.Dead && host.Spawned && host.Map.IsPlayerHome && (host.Faction == Faction.OfPlayer || host.HostFaction == Faction.OfPlayer); }
        }

        /// <summary>True when there's nothing left to wait for.</summary>
        public bool Done(int now)
        {
            if (letterAt >= 0)
            {
                if (now < letterAt)
                    return false;
                Find.LetterStack.ReceiveLetter("SlopAdv_VisitorLabel".Translate(), ("SlopAdv_Visitor_" + threat).Translate(), LetterDefOf.ThreatBig, where);
                return true;
            }
            // Killed before it could: that was the end of it.
            if (host != null && host.Dead)
                return true;
            Map home = AtHome ? host.Map : Find.Maps.Where(m => m.IsPlayerHome && m.mapPawns.FreeColonistsSpawnedCount > 0).OrderByDescending(m => m.mapPawns.FreeColonistsSpawnedCount).FirstOrDefault();
            if (home == null)
                return false;
            if (!warned && now > strike - 3 * Day / 2)
            {
                warned = true;
                Messages.Message(("SlopAdv_VisitorHint" + Rand.RangeInclusive(1, 3)).Translate(), MessageTypeDefOf.NeutralEvent);
            }
            if (now < strike)
                return false;
            int hour = GenLocalDate.HourInteger(home);
            List<Pawn> all = home.mapPawns.FreeColonistsSpawned.ToList();
            List<Pawn> asleep = all.Where(p => !p.Awake() && p != host).ToList();
            if (hour > 3 && hour < 23 || asleep.Count == 0 || asleep.Count < all.Count * 0.6f)
                return false;
            Pawn victim = asleep.Where(p => p.GetRoom() != null && !p.GetRoom().PsychologicallyOutdoors).RandomElementWithFallback() ?? asleep.RandomElement();
            Arrive(home, victim);
            letterAt = now + 750;    // nobody tells you; you find out
            return false;
        }

        void Arrive(Map home, Pawn victim)
        {
            bool within = AtHome;
            IntVec3 at = within ? host.Position : victim.Position;
            float points = Mathf.Clamp(StorytellerUtility.DefaultThreatPointsNow(home) * 0.5f, 150f, 2500f);
            List<Pawn> what = new List<Pawn>();
            LordJob job = null;
            Faction side = Faction.OfEntities;
            switch (threat)
            {
                case "Metalhorror":
                    what.Add(PawnGenerator.GeneratePawn(new PawnGenerationRequest(PawnKindDefOf.Metalhorror, Faction.OfEntities)));
                    break;
                case "Revenant":
                    what.Add(PawnGenerator.GeneratePawn(new PawnGenerationRequest(PawnKindDefOf.Revenant, Faction.OfEntities, PawnGenerationContext.NonPlayer, home.Tile)));
                    break;
                case "Fleshbeasts":
                    what = FleshbeastUtility.GetFleshbeastsForPoints(points, home);
                    job = new LordJob_FleshbeastAssault();
                    break;
                case "Sightstealers":
                    what = Group(PawnGroupKindDefOf.Sightstealers, points, home);
                    job = new LordJob_SightstealerAssault();
                    break;
                case "Devourer":
                    what = Group(PawnGroupKindDefOf.Devourers, points, home);
                    job = new LordJob_DevourerAssault();
                    break;
                case "Gorehulk":
                    what = Group(PawnGroupKindDefOf.Gorehulks, points, home);
                    job = new LordJob_GorehulkAssault();
                    break;
                default:
                    side = GameComponent_Sleepers.People(AdvDefOf.SlopAdv_Traitors);
                    job = new LordJob_AssaultColony(side, canKidnap: false, canTimeoutOrFlee: false, canSteal: false);
                    if (within)
                        host.SetFaction(side);
                    else
                        what.Add(PawnGenerator.GeneratePawn(new PawnGenerationRequest(AdvDefOf.SlopAdv_Sleeper, side, forceGenerateNewPawn: true, mustBeCapableOfViolence: true)));
                    Arm(within ? host : what[0]);
                    break;
            }
            foreach (Pawn p in what)
            {
                IntVec3 c;
                if (!GenRadial.RadialCellsAround(at, 3.9f, false).Where(x => x.InBounds(home) && x.Standable(home) && x.GetFirstPawn(home) == null && GenSight.LineOfSight(at, x, home))
                    .TryRandomElement(out c) && !CellFinder.TryFindRandomCellNear(at, home, 8, x => x.Standable(home), out c))
                    c = at;
                GenSpawn.Spawn(p, c, home, Rot4.Random);
            }
            if (threat == "Killer" && within)
                what.Add(host);
            CompMetalhorror horror = threat == "Metalhorror" ? what[0].TryGetComp<CompMetalhorror>() : null;
            if (horror != null)
            {
                // The game keeps track of where each one came from, and can't lead it without that.
                horror.emergedFrom = host ?? victim;
                horror.implantSource = new ImplantSource(null, "InsectImplant", null);
                what[0].ageTracker.LockCurrentLifeStageIndex(1);
                what[0].ageTracker.AgeBiologicalTicks = what[0].ageTracker.AgeChronologicalTicks = 60 * GenDate.TicksPerHour;
                horror.FindOrCreateEmergedLord();
            }
            if (job != null && what.Count > 0)
                LordMaker.MakeNewLord(side, job, home, what);
            // It was never a person, only wearing one.
            if (within && threat != "Killer")
            {
                FilthMaker.TryMakeFilth(at, home, ThingDefOf.Filth_Blood, 6);
                host.Kill(null);
            }
            where = new LookTargets(victim);
        }

        static void Arm(Pawn p)
        {
            ThingDef knife = DefDatabase<ThingDef>.GetNamedSilentFail("MeleeWeapon_Knife");
            if (knife != null && p.equipment != null && p.equipment.Primary == null)
                p.equipment.AddEquipment((ThingWithComps)ThingMaker.MakeThing(knife, ThingDefOf.Steel));
        }

        static List<Pawn> Group(PawnGroupKindDef kind, float points, Map map)
        {
            return PawnGroupMakerUtility.GeneratePawns(new PawnGroupMakerParms
            {
                groupKind = kind,
                tile = map.Tile,
                faction = Faction.OfEntities,
                points = Mathf.Max(points, Faction.OfEntities.def.MinPointsToGeneratePawnGroup(kind) * 1.05f)
            }).ToList();
        }

        public void ExposeData()
        {
            Scribe_References.Look(ref host, "host");
            Scribe_Values.Look(ref threat, "threat");
            Scribe_Values.Look(ref strike, "strike");
            Scribe_Values.Look(ref letterAt, "letterAt", -1);
            Scribe_Values.Look(ref warned, "warned");
            Scribe_Deep.Look(ref where, "where");
        }
    }
}
