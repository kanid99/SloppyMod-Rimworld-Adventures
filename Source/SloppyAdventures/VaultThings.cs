using System.Collections.Generic;
using System.Linq;
using RimWorld;
using UnityEngine;
using Verse;
using Verse.AI;

namespace SloppyAdventures
{
    /// <summary>Lit only while the vault has power.</summary>
    public class CompProperties_VaultLight : CompProperties
    {
        public CompProperties_VaultLight()
        {
            compClass = typeof(CompVaultLight);
        }
    }

    public class CompVaultLight : ThingComp, IThingGlower
    {
        public bool ShouldBeLitNow()
        {
            MapComponent_Vault v = Vault.At(parent);
            return v != null && v.power;
        }

        public override string CompInspectStringExtra()
        {
            return ShouldBeLitNow() ? null : "SlopAdv_NoPower".Translate().ToString();
        }
    }

    /// <summary>Something a colonist can be sent to do at a thing: right-click it, they walk over, work, and it happens.</summary>
    public abstract class CompProperties_VaultTask : CompProperties
    {
        [MustTranslate] public string task;
        public int ticks = 600;
        public SkillDef skill;
        public int minSkill;
        public float xp = 200f;
    }

    public abstract class CompVaultTask : ThingComp
    {
        public CompProperties_VaultTask Task
        {
            get { return (CompProperties_VaultTask)props; }
        }

        public abstract bool Available { get; }
        public abstract void Done(Pawn by);

        public virtual string TaskLabel
        {
            get { return Task.task; }
        }

        /// <summary>Asked first, for things that can't be undone.</summary>
        public virtual string Confirm
        {
            get { return null; }
        }

        public virtual int Ticks(Pawn p)
        {
            if (Task.skill == null || p.skills == null)
                return Task.ticks;
            return Mathf.RoundToInt(Task.ticks / Mathf.Lerp(0.6f, 1.8f, p.skills.GetSkill(Task.skill).Level / 20f));
        }

        public override IEnumerable<FloatMenuOption> CompFloatMenuOptions(Pawn p)
        {
            if (!Available || !p.IsColonistPlayerControlled)
                yield break;
            string label = TaskLabel;
            if (!p.CanReach(parent, PathEndMode.Touch, Danger.Deadly))
                yield return new FloatMenuOption(label + ": " + "NoPath".Translate().CapitalizeFirst(), null);
            else if (!p.health.capacities.CapableOf(PawnCapacityDefOf.Manipulation))
                yield return new FloatMenuOption(label + ": " + "Incapable".Translate().CapitalizeFirst(), null);
            else if (Task.skill != null && Task.minSkill > 0 && (p.skills == null || p.skills.GetSkill(Task.skill).Level < Task.minSkill))
                yield return new FloatMenuOption(label + ": " + "SlopAdv_NeedsSkill".Translate(Task.skill.label, Task.minSkill), null);
            else
                yield return FloatMenuUtility.DecoratePrioritizedTask(new FloatMenuOption(label, () =>
                {
                    System.Action go = () => p.jobs.TryTakeOrderedJob(JobMaker.MakeJob(AdvDefOf.SlopAdv_VaultTask, parent), JobTag.Misc);
                    if (Confirm == null)
                        go();
                    else
                        Find.WindowStack.Add(Dialog_MessageBox.CreateConfirmation(Confirm, go, true));
                }), p, parent);
        }

        public static CompVaultTask Of(Thing t)
        {
            ThingWithComps c = t as ThingWithComps;
            return c == null ? null : c.AllComps.OfType<CompVaultTask>().FirstOrDefault();
        }
    }

    public class JobDriver_VaultTask : JobDriver
    {
        public override bool TryMakePreToilReservations(bool errorOnFailed)
        {
            return pawn.Reserve(job.targetA, job, 1, -1, null, errorOnFailed);
        }

        protected override IEnumerable<Toil> MakeNewToils()
        {
            this.FailOnDespawnedOrNull(TargetIndex.A);
            this.FailOn(() => { CompVaultTask c = CompVaultTask.Of(TargetThingA); return c == null || !c.Available; });
            yield return Toils_Goto.GotoThing(TargetIndex.A, PathEndMode.Touch);
            CompVaultTask task = CompVaultTask.Of(TargetThingA);
            Toil work = Toils_General.Wait(task == null ? 60 : task.Ticks(pawn), TargetIndex.A);
            work.WithProgressBarToilDelay(TargetIndex.A);
            work.FailOnCannotTouch(TargetIndex.A, PathEndMode.Touch);
            yield return work;
            yield return Toils_General.Do(() =>
            {
                CompVaultTask c = CompVaultTask.Of(TargetThingA);
                if (c == null || !c.Available)
                    return;
                if (c.Task.skill != null && pawn.skills != null)
                    pawn.skills.Learn(c.Task.skill, c.Task.xp);
                c.Done(pawn);
            });
        }
    }

    /// <summary>A way that's welded, chained or sealed. Opened, it's an ordinary door.</summary>
    public class CompProperties_Barrier : CompProperties_VaultTask
    {
        public bool opensWithPower;
        [MustTranslate] public string warning;

        public CompProperties_Barrier()
        {
            compClass = typeof(CompBarrier);
        }
    }

    public class CompBarrier : CompVaultTask
    {
        public CompProperties_Barrier Props
        {
            get { return (CompProperties_Barrier)props; }
        }

        public override bool Available
        {
            get { return parent.Spawned; }
        }

        public override void Done(Pawn by)
        {
            Open(by);
        }

        public void Open(Pawn by)
        {
            Map map = parent.Map;
            IntVec3 at = parent.Position;
            parent.Destroy();
            Vault.PutDoor(ThingDefOf.Door, at, map);
        }

        public override string CompInspectStringExtra()
        {
            return Props.warning;
        }
    }

    public class CompProperties_VaultGenerator : CompProperties_VaultTask
    {
        public CompProperties_VaultGenerator()
        {
            compClass = typeof(CompVaultGenerator);
        }
    }

    public class CompVaultGenerator : CompVaultTask
    {
        public override bool Available
        {
            get { MapComponent_Vault v = Vault.At(parent); return v != null && !v.power; }
        }

        public override void Done(Pawn by)
        {
            Vault.At(parent).PowerOn();
        }

        public override string CompInspectStringExtra()
        {
            return (Available ? "SlopAdv_GeneratorOff" : "SlopAdv_GeneratorOn").Translate();
        }
    }

    /// <summary>Something that tells part of what happened. The words come from the people really asleep here.</summary>
    public class CompProperties_Clue : CompProperties_VaultTask
    {
        [NoTranslate] public string key;
        public ThingDef loot;
        public IntRange count = IntRange.One;

        public CompProperties_Clue()
        {
            compClass = typeof(CompClue);
        }
    }

    public class CompClue : CompVaultTask
    {
        bool read;

        CompProperties_Clue Props
        {
            get { return (CompProperties_Clue)props; }
        }

        public override bool Available
        {
            get { return Vault.At(parent) != null; }
        }

        public override string TaskLabel
        {
            get { return read ? "SlopAdv_ReadAgain".Translate().ToString() : Task.task; }
        }

        public override int Ticks(Pawn p)
        {
            return read ? 60 : base.Ticks(p);
        }

        public override void Done(Pawn by)
        {
            MapComponent_Vault v = Vault.At(parent);
            if (!read && Props.loot != null)
            {
                Thing t = ThingMaker.MakeThing(Props.loot);
                t.stackCount = Props.count.RandomInRange;
                GenPlace.TryPlaceThing(t, by.Position, parent.Map, ThingPlaceMode.Near);
            }
            read = true;
            v.Found(Props.key);
            Show(v);
        }

        void Show(MapComponent_Vault v)
        {
            Find.WindowStack.Add(new Dialog_MessageBox(v.ClueText(Props.key), title: parent.LabelCap));
        }

        public override IEnumerable<Gizmo> CompGetGizmosExtra()
        {
            MapComponent_Vault v = Vault.At(parent);
            if (v == null)
                yield break;
            if (read)
                yield return new Command_Action { defaultLabel = "SlopAdv_ReadAgain".Translate(), defaultDesc = "SlopAdv_ReadAgainDesc".Translate(), icon = TexButton.Info, action = () => Show(v) };
            foreach (Gizmo g in AskGizmo(v))
                yield return g;
        }

        public static IEnumerable<Gizmo> AskGizmo(MapComponent_Vault v)
        {
            if (v.guessed)
                yield break;
            Command_Action ask = new Command_Action { defaultLabel = "SlopAdv_AskLabel".Translate(), defaultDesc = "SlopAdv_AskDesc".Translate(), icon = TexButton.Search, action = v.Ask };
            if (v.clues.Count < Vault.CluesNeeded)
                ask.Disable("SlopAdv_MoreClues".Translate(v.clues.Count, Vault.CluesNeeded));
            yield return ask;
        }

        public override string CompInspectStringExtra()
        {
            MapComponent_Vault v = Vault.At(parent);
            return v == null ? null : v.Knowledge;
        }

        public override void PostExposeData()
        {
            Scribe_Values.Look(ref read, "read");
        }
    }

    /// <summary>End it for whoever is inside. If the clues were read well, that's mercy or good sense; if not, it's murder.</summary>
    public class CompProperties_SwitchOff : CompProperties_VaultTask
    {
        public CompProperties_SwitchOff()
        {
            compClass = typeof(CompSwitchOff);
        }
    }

    public class CompSwitchOff : CompVaultTask
    {
        Pawn Inside
        {
            get { Building_Casket c = parent as Building_Casket; return c == null ? null : c.ContainedThing as Pawn; }
        }

        public override bool Available
        {
            get { return Inside != null; }
        }

        public override string Confirm
        {
            get { return Inside == null ? null : "SlopAdv_SwitchOffConfirm".Translate(Inside.Named("PAWN")).ToString(); }
        }

        public override void Done(Pawn by)
        {
            Pawn p = Inside;
            MapComponent_Vault v = Vault.At(parent);
            bool wrong = v != null && v.wrongOne == p;
            string name = p.LabelShort;
            p.Kill(null);
            if (wrong)
            {
                Find.LetterStack.ReceiveLetter("SlopAdv_SwitchedWrongLabel".Translate(), ("SlopAdv_SwitchedWrong_" + v.threat).Translate(name), LetterDefOf.PositiveEvent, parent);
                return;
            }
            Messages.Message("SlopAdv_SwitchedOff".Translate(name), parent, MessageTypeDefOf.NegativeEvent);
            foreach (Pawn c in parent.Map.mapPawns.FreeColonistsSpawned)
                if (c.needs != null && c.needs.mood != null)
                    c.needs.mood.thoughts.memories.TryGainMemory(ThoughtMaker.MakeThought(AdvDefOf.SlopAdv_SwitchedOffSleeper, c == by ? 1 : 0));
        }
    }

    /// <summary>A gun or two that nobody came back for.</summary>
    public class CompProperties_WeaponLocker : CompProperties_VaultTask
    {
        public CompProperties_WeaponLocker()
        {
            compClass = typeof(CompWeaponLocker);
        }
    }

    public class CompWeaponLocker : CompVaultTask
    {
        bool empty;

        public override bool Available
        {
            get { return !empty; }
        }

        public override void Done(Pawn by)
        {
            empty = true;
            for (int n = Rand.RangeInclusive(1, 2); n > 0; n--)
            {
                ThingDef gun;
                if (!DefDatabase<ThingDef>.AllDefsListForReading.Where(d => d.IsRangedWeapon && !d.weaponTags.NullOrEmpty() && !d.destroyOnDrop && d.equipmentType == EquipmentType.Primary
                    && (d.techLevel == TechLevel.Industrial || d.techLevel == TechLevel.Spacer) && d.tradeability != Tradeability.None && d.BaseMarketValue > 150f && d.BaseMarketValue < 1600f)
                    .TryRandomElementByWeight(d => d.techLevel == TechLevel.Spacer ? 0.5f : 1f, out gun))
                    return;
                Thing t = ThingMaker.MakeThing(gun, gun.MadeFromStuff ? GenStuff.DefaultStuffFor(gun) : null);
                CompQuality q = t.TryGetComp<CompQuality>();
                if (q != null)
                    q.SetQuality(QualityUtility.GenerateQualityTraderItem(), ArtGenerationContext.Outsider);
                GenPlace.TryPlaceThing(t, by.Position, parent.Map, ThingPlaceMode.Near);
            }
        }

        public override string CompInspectStringExtra()
        {
            return empty ? "SlopAdv_Empty".Translate().ToString() : null;
        }

        public override void PostExposeData()
        {
            Scribe_Values.Look(ref empty, "empty");
        }
    }

    /// <summary>A casket with somebody in it, and the tag they were given.</summary>
    public class Building_SleeperCasket : Building_CryptosleepCasket
    {
        static readonly Dictionary<string, Color> Colors = new Dictionary<string, Color>
        {
            { "Green", new Color(0.36f, 0.62f, 0.32f) }, { "Amber", new Color(0.85f, 0.62f, 0.2f) }, { "Red", new Color(0.72f, 0.22f, 0.18f) }
        };

        public string tag;

        public override void ExposeData()
        {
            base.ExposeData();
            Scribe_Values.Look(ref tag, "tag");
        }

        protected override void DrawAt(Vector3 drawLoc, bool flip = false)
        {
            base.DrawAt(drawLoc, flip);
            Color color;
            if (tag == null || !Colors.TryGetValue(tag, out color))
                return;
            drawLoc.y += 0.05f;
            drawLoc.x += 0.24f;
            drawLoc.z -= 0.42f;
            GraphicDatabase.Get<Graphic_Single>("SloppyAdventures/Props/Tag", ShaderDatabase.Cutout, new Vector2(0.42f, 0.42f), color).Draw(drawLoc, Rot4.North, this);
        }

        public override void EjectContents()
        {
            List<Pawn> woken = innerContainer.OfType<Pawn>().ToList();
            base.EjectContents();
            MapComponent_Vault v = Vault.At(this);
            if (v != null)
                v.Woke(woken);
            foreach (Pawn p in woken)
                if (!p.Dead && p.health.hediffSet.HasHediff(HediffDefOf.Plague) && !p.health.hediffSet.HasHediff(AdvDefOf.SlopAdv_FeverWeakness))
                {
                    p.health.AddHediff(AdvDefOf.SlopAdv_FeverWeakness);
                    Messages.Message("SlopAdv_WokeIll".Translate(p.Named("PAWN")), p, MessageTypeDefOf.NegativeEvent);
                }
        }

        public override string GetInspectString()
        {
            Pawn p = ContainedThing as Pawn;
            string text = "";
            if (tag != null)
                text = ("SlopAdv_Tag_" + tag).Translate();
            if (p != null)
                text += "\n" + "SlopAdv_NamePlate".Translate(p.Name.ToStringFull);
            MapComponent_Vault v = Vault.At(this);
            if (v != null)
                text += "\n" + v.Knowledge;
            return text.Trim();
        }

        public override IEnumerable<Gizmo> GetGizmos()
        {
            foreach (Gizmo g in base.GetGizmos())
                yield return g;
            MapComponent_Vault v = Vault.At(this);
            if (v != null)
                foreach (Gizmo g in CompClue.AskGizmo(v))
                    yield return g;
        }
    }
}
