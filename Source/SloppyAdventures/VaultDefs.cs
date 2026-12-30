using System;
using System.Collections.Generic;
using RimWorld;
using Verse;
using Verse.AI;

namespace SloppyAdventures
{
    /// <summary>A whole vault: which rooms it has, where they are and what joins them. See Defs/Vaults.</summary>
    public class VaultDef : Def
    {
        /// <summary>What really happened here: one of Vault.Stories.</summary>
        [NoTranslate] public string story;
        /// <summary>Which of the truths in the language file belongs to this vault: SlopAdv_Right_(this).</summary>
        [NoTranslate] public string textKey;
        public IntVec2 size;
        public VaultPaletteDef palette;
        public List<VaultRoom> rooms = new List<VaultRoom>();
        [NoTranslate] public List<string> doors = new List<string>();
        public int sleepers = 12;
        public float weight = 1f;

        public override IEnumerable<string> ConfigErrors()
        {
            foreach (string e in base.ConfigErrors())
                yield return e;
            if (palette == null)
                yield return "no palette";
            foreach (VaultRoom r in rooms)
                if (r.versions.NullOrEmpty())
                    yield return "room " + r.name + " has no versions";
        }
    }

    public class VaultRoom
    {
        [NoTranslate] public string name;
        /// <summary>x, y, width, height, with y counted down from the top.</summary>
        [NoTranslate] public string rect;
        /// <summary>Plague lingers in the filth here.</summary>
        public bool contaminated;
        public List<VaultRoomDef> versions = new List<VaultRoomDef>();
        [Unsaved] int[] box;

        public int this[int i]
        {
            get
            {
                if (box == null)
                    box = Array.ConvertAll(rect.Trim('(', ')', ' ').Split(','), int.Parse);
                return box[i];
            }
        }
    }

    /// <summary>One way a room can look: a map of it in letters.</summary>
    public class VaultRoomDef : Def
    {
        [NoTranslate] public List<string> rows = new List<string>();
        /// <summary>Dirt and litter to scatter: "Filth_Dirt 8".</summary>
        [NoTranslate] public List<string> mess = new List<string>();
        public IntRange dead = IntRange.Zero;
    }

    public class VaultPaletteDef : Def
    {
        public class Key
        {
            public ThingDef thing;
            public Rot4 rot;
            public float chance = 1f;
            public bool machine, skeleton;
        }

        public TerrainDef floor;
        public ThingDef wall;
        [NoTranslate] public List<string> keys = new List<string>();
        [Unsaved] Dictionary<char, Key> found;

        public Key Get(char c)
        {
            if (found == null)
            {
                found = new Dictionary<char, Key>();
                foreach (string line in keys)
                {
                    string[] p = line.Split(' ');
                    Key k = new Key { machine = p[1] == "machine", skeleton = p[1] == "skeleton" };
                    if (!k.machine && !k.skeleton)
                    {
                        k.thing = DefDatabase<ThingDef>.GetNamedSilentFail(p[1]);
                        if (k.thing == null)
                        {
                            Log.Warning("[SloppyMods Adventures] " + defName + ": no such thing as " + p[1] + "; leaving it out.");
                            continue;
                        }
                    }
                    k.rot = p[2] == "N" ? Rot4.North : p[2] == "E" ? Rot4.East : p[2] == "W" ? Rot4.West : Rot4.South;
                    if (p.Length > 3)
                        k.chance = float.Parse(p[3], System.Globalization.CultureInfo.InvariantCulture);
                    found[p[0][0]] = k;
                }
            }
            return found.TryGetValue(c);
        }
    }

    [DefOf]
    public static class AdvDefOf
    {
        public static JobDef SlopAdv_VaultTask;
        public static DutyDef SlopAdv_StayClose;
        public static ThingDef SlopAdv_VaultHatch;
        public static ThingDef SlopAdv_WeldedDoor;
        public static SitePartDef SlopAdv_SealedVault;
        public static FactionDef SlopAdv_Sleepers;
        public static FactionDef SlopAdv_Traitors;
        public static PawnKindDef SlopAdv_Sleeper;
        public static HediffDef SlopAdv_FeverWeakness;
        public static ThoughtDef SlopAdv_SwitchedOffSleeper;

        static AdvDefOf()
        {
            DefOfHelper.EnsureInitializedInCtor(typeof(AdvDefOf));
        }
    }
}
