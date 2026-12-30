using System.Collections.Generic;
using System.Linq;
using RimWorld;
using RimWorld.Planet;
using UnityEngine;
using Verse;
using Verse.AI.Group;

namespace SloppyAdventures
{
    public static class Vault
    {
        /// <summary>What may have happened in a vault. The clues say which.</summary>
        public static readonly string[] Stories = { "Quarantine", "Betrayal", "NotRight" };
        public const int CluesNeeded = 3;

        public static MapComponent_Vault At(Thing t)
        {
            Map map = t == null ? null : t.MapHeld;
            MapComponent_Vault s = map == null ? null : map.GetComponent<MapComponent_Vault>();
            return s == null || s.vault == null ? null : s;
        }

        public static void PutDoor(ThingDef def, IntVec3 c, Map map)
        {
            GenSpawn.Spawn(ThingMaker.MakeThing(def, def.MadeFromStuff ? ThingDefOf.Steel : null), c, map);
        }
    }

    /// <summary>Everything one vault remembers. Every map has one of these; on maps that aren't vaults it does nothing.</summary>
    public class MapComponent_Vault : MapComponent
    {
        public VaultDef vault;
        public Building_VaultHatch hatch;
        public IntVec3 origin;
        public bool power, solved, guessed, warned;
        public int dead;
        public List<string> clues = new List<string>();
        public List<Lord> machines = new List<Lord>();
        /// <summary>Only while the vault is being made: the people, the colour of each one's tag, and who is really ill.</summary>
        readonly List<Pawn> people = new List<Pawn>(), sick = new List<Pawn>();
        readonly List<string> tags = new List<string>();
        /// <summary>For the clues, which outlast the people: names, and everybody who came in ill.</summary>
        public List<Pawn> ashamed = new List<Pawn>();
        bool thanked;
        public string warden, doctorName, motherName, childName, illNames;
        /// <summary>The vault where one of them isn't right: which one, what it is, and the lists that clear the others.</summary>
        public Pawn wrongOne;
        public string threat;
        List<string> lists = new List<string>();
        List<Pawn> waiting;
        HashSet<IntVec3> foul;

        public MapComponent_Vault(Map map) : base(map)
        {
        }

        public IntVec3 Cell(int x, int y)
        {
            return new IntVec3(origin.x + x, 0, origin.z + vault.size.z - 1 - y);
        }

        public CellRect Area(VaultRoom r)
        {
            IntVec3 low = Cell(r[0], r[1] + r[3] - 1);
            return new CellRect(low.x, low.z, r[2], r[3]);
        }

        // ---------------------------------------------------------------- the sleepers

        public void MakePeople()
        {
            warden = NameOnly();
            if (vault.story == "Betrayal")
                MakeTraitors();
            else if (vault.story == "NotRight")
                MakeWrongOne();
            else
                MakeSick();
            waiting = people.InRandomOrder().ToList();
        }

        /// <summary>Everyone here signed the order but one, and a few have been ashamed of it ever since.</summary>
        void MakeTraitors()
        {
            Faction folk = GameComponent_Sleepers.Folk();
            for (int n = 0; n < vault.sleepers; n++)
            {
                Pawn p = null;
                for (int t = 0; t < 8 && (p == null || p.WorkTagIsDisabled(WorkTags.Violent)); t++)
                    p = Make(folk, null, Rand.Range(22f, 50f));
                foreach (SkillDef d in new[] { SkillDefOf.Shooting, SkillDefOf.Melee, n % 2 == 0 ? SkillDefOf.Construction : SkillDefOf.Crafting })
                {
                    SkillRecord r = p.skills.GetSkill(d);
                    if (!r.TotallyDisabled)
                        r.Level = Mathf.Max(r.Level, Rand.RangeInclusive(6, 11));
                }
                Add(p, null, false);
                if (n == 1 || n > 1 && Rand.Chance(0.08f))
                    ashamed.Add(p);
            }
            doctorName = people[0].Name.ToStringFull;    // gave the order
            motherName = people[1].Name.ToStringFull;    // wouldn't fire
            childName = people[2].Name.ToStringFull;     // kept the lists
            illNames = people.Where(p => p != people[1]).Select(p => p.Name.ToStringShort).ToCommaList(true);
        }

        /// <summary>
        /// One of twelve is something else. Each clue clears some of the others, and all of them together clear everybody
        /// but one. The game never says who is left.
        /// </summary>
        void MakeWrongOne()
        {
            Faction folk = GameComponent_Sleepers.Folk();
            for (int n = 0; n < vault.sleepers; n++)
                Add(Make(folk), null, false);
            wrongOne = people[0];
            threat = Visitor.Pick();
            doctorName = NameOnly();      // kept the watch log, and died in the chair
            motherName = NameOnly();      // ran the tests
            List<Pawn> o = people.Skip(1).ToList();
            lists.Add(Names(o[0], o[1], o[2], o[3], o[8]));      // on watch together when it happened
            lists.Add(Names(o[4], o[5], o[6], o[9]));            // both tests agree
            lists.Add(Names(wrongOne, o[1], o[7], o[10]));       // they don't
            lists.Add(Names(o[7], o[8], o[2]));                  // locked in, and seen, when the glass broke
            lists.Add(Names(wrongOne, o[9], o[10]));             // the warden's last three
            lists.Add(Names(o[10]));                             // sat with the dead, in sight of the watch
        }

        static string Names(params Pawn[] who)
        {
            return who.InRandomOrder().Select(p => p.Name.ToStringFull).ToCommaList(true);
        }

        void MakeSick()
        {
            Pawn doctor = null, mother, child;
            Faction folk = GameComponent_Sleepers.Folk();
            for (int n = 0; n < 12 && (doctor == null || doctor.WorkTagIsDisabled(WorkTags.Caring)); n++)
                doctor = Make(folk);
            SkillRecord medicine = doctor.skills.GetSkill(SkillDefOf.Medicine);
            medicine.Level = Mathf.Max(medicine.Level, Rand.RangeInclusive(12, 16));
            medicine.passion = Passion.Major;
            Add(doctor, "Green", false);
            mother = Make(folk, Gender.Female, Rand.Range(31f, 42f));
            NameTriple name = mother.Name as NameTriple;
            string family = name != null ? name.Last : null;
            child = ModsConfig.BiotechActive ? Make(folk, null, Rand.Range(7f, 11f), family, DevelopmentalStage.Child)
                : Make(folk, null, Rand.Range(16f, 18f), family);
            child.relations.AddDirectRelation(PawnRelationDefOf.Parent, mother);
            // She swapped their tags, so that her child would be woken with the well ones.
            Add(mother, "Red", false);
            Add(child, "Green", true);
            for (int n = 3; n < vault.sleepers; n++)
                Add(Make(folk), n % 3 == 0 ? "Red" : n % 3 == 1 ? "Amber" : "Green", n % 3 == 0 || n == 4 || n == 7);
            doctorName = doctor.Name.ToStringFull;
            motherName = mother.Name.ToStringFull;
            childName = child.Name.ToStringFull;
            illNames = sick.Select(p => p.Name.ToStringFull).ToCommaList(true);
        }

        static string NameOnly()
        {
            NameTriple n = PawnBioAndNameGenerator.GeneratePawnName(PawnGenerator.GeneratePawn(PawnKindDefOf.Villager)) as NameTriple;
            return n != null ? n.First + " " + n.Last : "Hollis Brandt";
        }

        static Pawn Make(Faction folk, Gender? gender = null, float? age = null, string last = null, DevelopmentalStage stage = DevelopmentalStage.Adult)
        {
            float years = age ?? Rand.Range(19f, 62f);
            return PawnGenerator.GeneratePawn(new PawnGenerationRequest(AdvDefOf.SlopAdv_Sleeper, folk, forceGenerateNewPawn: true, canGeneratePawnRelations: false,
                certainlyBeenInCryptosleep: true, fixedBiologicalAge: years, fixedChronologicalAge: years + Rand.Range(180f, 420f), fixedGender: gender,
                fixedLastName: last, developmentalStages: stage, forceRecruitable: true));
        }

        void Add(Pawn p, string tag, bool ill)
        {
            // They were scanned on the way in: nobody has anything else the matter.
            foreach (Hediff h in p.health.hediffSet.hediffs.Where(x => x.def == HediffDefOf.Plague).ToList())
                p.health.RemoveHediff(h);
            people.Add(p);
            tags.Add(tag);
            if (!ill)
                return;
            sick.Add(p);
            p.health.AddHediff(HediffDefOf.Plague).Severity = Rand.Range(0.12f, 0.26f);
        }

        public void Fill(Building_SleeperCasket casket)
        {
            if (waiting.NullOrEmpty())
                return;
            Pawn p = waiting.Pop();
            casket.TryAcceptThing(p, false);
            casket.tag = tags[people.IndexOf(p)];
        }

        /// <summary>Somebody woke. In a vault of traitors, they have a story ready about the bodies.</summary>
        public void Woke(List<Pawn> woken)
        {
            GameComponent_Sleepers.Track(woken, p => vault.story != "Betrayal" ? 0 : ashamed.Contains(p) ? 2 : 1);
            if (wrongOne != null && woken.Contains(wrongOne))
                GameComponent_Sleepers.Follow(wrongOne, threat);
            if (vault.story != "Betrayal" || thanked || woken.Count == 0)
                return;
            thanked = true;
            Find.LetterStack.ReceiveLetter("SlopAdv_ThanksLabel".Translate(), (ashamed.Contains(woken[0]) ? "SlopAdv_ThanksAshamed" : "SlopAdv_Thanks").Translate(woken[0].Named("PAWN")), LetterDefOf.NeutralEvent, woken[0]);
        }

        // ---------------------------------------------------------------- clues

        public string ClueText(string key)
        {
            if (vault.story == "NotRight")
            {
                if (key == "Bodies")
                    key += "_" + threat;
                return ("SlopAdv_Clue_" + key).Translate(doctorName, motherName, lists[0], lists[1], lists[2], lists[3], lists[4], lists[5]);
            }
            return ("SlopAdv_Clue_" + key).Translate(doctorName, motherName, childName, illNames, warden, dead);
        }

        public void Found(string key)
        {
            if (clues.Contains(key))
                return;
            clues.Add(key);
            if (clues.Count == Vault.CluesNeeded && !guessed)
                Messages.Message("SlopAdv_EnoughClues".Translate(), MessageTypeDefOf.PositiveEvent);
        }

        public string Knowledge
        {
            get
            {
                return (solved ? "SlopAdv_Know_Solved" : guessed ? "SlopAdv_Know_Wrong" : clues.Count >= Vault.CluesNeeded ? "SlopAdv_Know_Theory" : "SlopAdv_Know_Nothing")
                    .Translate(clues.Count);
            }
        }

        public void Ask()
        {
            DiaNode node = new DiaNode("SlopAdv_Ask".Translate(clues.Count));
            foreach (string story in Vault.Stories)
            {
                string s = story;
                DiaOption o = new DiaOption(("SlopAdv_Story_" + s).Translate()) { resolveTree = true };
                o.action = () => Answer(s);
                node.options.Add(o);
            }
            node.options.Add(new DiaOption("SlopAdv_NotYet".Translate()) { resolveTree = true });
            Find.WindowStack.Add(new Dialog_NodeTree(node, true, false, "SlopAdv_AskLabel".Translate()));
        }

        void Answer(string story)
        {
            if (guessed)
                return;
            guessed = true;
            solved = story == vault.story;
            if (!solved)
            {
                Find.LetterStack.ReceiveLetter("SlopAdv_WrongLabel".Translate(), "SlopAdv_WrongText".Translate(), LetterDefOf.NeutralEvent);
                return;
            }
            string learned = GameComponent_Sleepers.GiveResearch(Rand.Range(0.1f, 0.3f));
            Find.LetterStack.ReceiveLetter("SlopAdv_RightLabel".Translate(), ("SlopAdv_Right_" + vault.textKey).Translate(warden, doctorName) + "\n\n" + learned, LetterDefOf.PositiveEvent);
            Site site = hatch == null || hatch.Map == null ? null : hatch.Map.Parent as Site;
            if (site != null)
                QuestUtility.SendQuestTargetSignals(site.questTags, "VaultSolved", site.Named("SUBJECT"));
        }

        // ---------------------------------------------------------------- power and plague

        public void PowerOn()
        {
            if (power)
                return;
            power = true;
            foreach (Building b in map.listerThings.AllThings.OfType<Building>().ToList())
            {
                if (!b.Spawned)
                    continue;
                CompBarrier door = b.GetComp<CompBarrier>();
                if (door != null && door.Props.opensWithPower)
                    door.Open(null);
                else if (b.GetComp<CompVaultLight>() != null)
                    b.BroadcastCompSignal("PowerTurnedOn");
            }
            bool woke = false;
            foreach (Lord lord in machines)
            {
                if (lord == null || !map.lordManager.lords.Contains(lord) || lord.ownedPawns.Count == 0)
                    continue;
                woke = true;
                foreach (Pawn p in lord.ownedPawns.ToList())
                {
                    CompCanBeDormant sleep = p.GetComp<CompCanBeDormant>();
                    if (sleep != null)
                        sleep.WakeUp();
                }
                lord.Notify_DormancyWakeup();
            }
            Find.LetterStack.ReceiveLetter("SlopAdv_PowerLabel".Translate(), (woke ? "SlopAdv_PowerTextMachines" : "SlopAdv_PowerText").Translate(),
                woke ? LetterDefOf.ThreatSmall : LetterDefOf.NeutralEvent);
        }

        public override void MapComponentTick()
        {
            if (vault == null || Find.TickManager.TicksGame % 250 != 0)
                return;
            if (foul == null)
            {
                foul = new HashSet<IntVec3>();
                foreach (VaultRoom r in vault.rooms)
                    if (r.contaminated)
                        foul.UnionWith(Area(r));
            }
            List<Pawn> all = map.mapPawns.AllPawnsSpawned.ToList();
            foreach (Pawn p in all)
            {
                if (!p.RaceProps.Humanlike || !p.RaceProps.IsFlesh || p.health.hediffSet.HasHediff(HediffDefOf.Plague))
                    continue;
                float risk = 0f;
                if (foul.Contains(p.Position))
                {
                    if (!warned && p.IsColonist)
                    {
                        warned = true;
                        Find.LetterStack.ReceiveLetter("SlopAdv_FoulLabel".Translate(), "SlopAdv_FoulText".Translate(p.Named("PAWN")), LetterDefOf.NegativeEvent, p);
                    }
                    int filth = GenRadial.RadialCellsAround(p.Position, 3.9f, true).Where(c => c.InBounds(map)).SelectMany(c => c.GetThingList(map))
                        .Count(t => t.def == ThingDefOf.Filth_Vomit || t.def == ThingDefOf.Filth_CorpseBile);
                    risk = Mathf.Min(filth, 6) * 0.0012f;
                }
                if (all.Exists(o => o != p && o.Position.InHorDistOf(p.Position, 2.9f) && o.health.hediffSet.HasHediff(HediffDefOf.Plague)))
                    risk += 0.0015f;
                if (risk <= 0f || !Rand.Chance(risk * p.health.immunity.DiseaseContractChanceFactor(HediffDefOf.Plague)))
                    continue;
                p.health.AddHediff(HediffDefOf.Plague);
                if (p.Faction == Faction.OfPlayer)
                    Find.LetterStack.ReceiveLetter("SlopAdv_CaughtLabel".Translate(p.Named("PAWN")), "SlopAdv_CaughtText".Translate(p.Named("PAWN")), LetterDefOf.NegativeEvent, p);
            }
        }

        public override void ExposeData()
        {
            Scribe_Defs.Look(ref vault, "vault");
            if (vault == null)
                return;
            if (Scribe.mode == LoadSaveMode.Saving)
                machines.RemoveAll(l => l == null || !map.lordManager.lords.Contains(l));
            Scribe_References.Look(ref hatch, "hatch");
            Scribe_Values.Look(ref origin, "origin");
            Scribe_Values.Look(ref power, "power");
            Scribe_Values.Look(ref solved, "solved");
            Scribe_Values.Look(ref guessed, "guessed");
            Scribe_Values.Look(ref warned, "warned");
            Scribe_Values.Look(ref dead, "dead");
            Scribe_Values.Look(ref thanked, "thanked");
            Scribe_Collections.Look(ref ashamed, "ashamed", LookMode.Reference);
            Scribe_Values.Look(ref warden, "warden");
            Scribe_Collections.Look(ref clues, "clues", LookMode.Value);
            Scribe_Collections.Look(ref machines, "machines", LookMode.Reference);
            Scribe_Values.Look(ref illNames, "illNames");
            Scribe_References.Look(ref wrongOne, "wrongOne");
            Scribe_Values.Look(ref threat, "threat");
            Scribe_Collections.Look(ref lists, "lists", LookMode.Value);
            Scribe_Values.Look(ref doctorName, "doctorName");
            Scribe_Values.Look(ref motherName, "motherName");
            Scribe_Values.Look(ref childName, "childName");
            if (Scribe.mode != LoadSaveMode.PostLoadInit)
                return;
            clues = clues ?? new List<string>();
            machines = machines ?? new List<Lord>();
            lists = lists ?? new List<string>();
            ashamed = ashamed ?? new List<Pawn>();
        }
    }
}
