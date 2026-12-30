using System.Collections.Generic;
using System.Linq;
using RimWorld;
using RimWorld.Planet;
using UnityEngine;
using Verse;
using Verse.AI.Group;

namespace SloppyAdventures
{
    /// <summary>The way down. Which vault lies below is settled when it's first seen, so it can't change with a second look.</summary>
    public class Building_VaultHatch : MapPortal
    {
        public VaultDef vault;

        public VaultDef Vault
        {
            get
            {
                if (vault == null)
                    vault = DefDatabase<VaultDef>.AllDefsListForReading.RandomElementByWeight(v => v.weight);
                return vault;
            }
        }

        public override void ExposeData()
        {
            base.ExposeData();
            Scribe_Defs.Look(ref vault, "vault");
        }
    }

    /// <summary>Digs out the vault and furnishes it.</summary>
    public class GenStep_Vault : GenStep
    {
        public override int SeedPart
        {
            get { return 718230941; }
        }

        public override void Generate(Map map, GenStepParams parms)
        {
            Building_VaultHatch hatch = PocketMapUtility.currentlyGeneratingPortal as Building_VaultHatch;
            MapComponent_Vault state = map.GetComponent<MapComponent_Vault>();
            if (hatch == null || state == null)
            {
                Log.Error("[SloppyMods Adventures] A vault was asked for without a hatch leading to it.");
                return;
            }
            VaultDef vault = hatch.Vault;
            state.vault = vault;
            state.hatch = hatch;
            state.origin = new IntVec3((map.Size.x - vault.size.x) / 2, 0, (map.Size.z - vault.size.z) / 2);
            Site site = hatch.Map.Parent as Site;
            float points = site != null && site.parts.Count > 0 ? site.parts[0].parms.threatPoints : 500f;
            Shell(map, state);
            state.MakePeople();
            List<IntVec3> machines = new List<IntVec3>();
            foreach (VaultRoom room in vault.rooms)
                Furnish(map, state, room, machines);
            Machines(map, state, machines, points);
        }

        static void Shell(Map map, MapComponent_Vault s)
        {
            HashSet<IntVec3> inside = new HashSet<IntVec3>();
            foreach (VaultRoom r in s.vault.rooms)
                inside.UnionWith(s.Area(r));
            Dictionary<IntVec3, ThingDef> doors = new Dictionary<IntVec3, ThingDef>();
            foreach (string line in s.vault.doors)
            {
                string[] p = line.Split(' ');
                doors[s.Cell(int.Parse(p[0]), int.Parse(p[1]))] = DefDatabase<ThingDef>.GetNamed(p[2]);
            }
            HashSet<IntVec3> walls = new HashSet<IntVec3>();
            foreach (IntVec3 c in inside)
                foreach (IntVec3 d in GenAdj.AdjacentCells)
                    if (!inside.Contains(c + d) && !doors.ContainsKey(c + d))
                        walls.Add(c + d);
            foreach (IntVec3 c in inside.Concat(walls).Concat(doors.Keys))
                Clear(c, map, s.vault.palette.floor);
            foreach (IntVec3 c in walls)
                GenSpawn.Spawn(s.vault.palette.wall, c, map);
            foreach (KeyValuePair<IntVec3, ThingDef> d in doors)
                Vault.PutDoor(d.Value, d.Key, map);
        }

        public static void Clear(IntVec3 c, Map map, TerrainDef floor, RoofDef roof = null)
        {
            foreach (Thing t in c.GetThingList(map).ToList())
                if (t.def.destroyable && !(t is Pawn))
                    t.Destroy();
            map.terrainGrid.SetTerrain(c, floor);
            map.roofGrid.SetRoof(c, roof ?? RoofDefOf.RoofRockThick);
        }

        static void Furnish(Map map, MapComponent_Vault s, VaultRoom room, List<IntVec3> machines)
        {
            VaultRoomDef look = room.versions.RandomElement();
            for (int j = 0; j < look.rows.Count; j++)
                for (int i = 0; i < look.rows[j].Length; i++)
                {
                    char c = look.rows[j][i];
                    if (c == '.' || c == ',')
                        continue;
                    VaultPaletteDef.Key k = s.vault.palette.Get(c);
                    if (k == null || !Rand.Chance(k.chance))
                        continue;
                    IntVec3 at = s.Cell(room[0] + i, room[1] + j);
                    if (k.machine)
                        machines.Add(at);
                    else if (k.skeleton)
                        s.dead += Skeleton(at, map) ? 1 : 0;
                    else
                        Put(k.thing, at, k.rot, map, s);
                }
            CellRect area = s.Area(room);
            foreach (string line in look.mess)
            {
                string[] p = line.Split(' ');
                ThingDef filth = DefDatabase<ThingDef>.GetNamedSilentFail(p[0]);
                for (int n = filth == null ? 0 : int.Parse(p[1]); n > 0; n--)
                    FilthMaker.TryMakeFilth(area.RandomCell, map, filth);
            }
            for (int n = look.dead.RandomInRange; n > 0; n--)
            {
                IntVec3 c;
                if (area.Cells.Where(x => x.Standable(map) && x.GetFirstItem(map) == null).TryRandomElement(out c))
                    s.dead += Skeleton(c, map) ? 1 : 0;
            }
        }

        public static bool Skeleton(IntVec3 c, Map map)
        {
            // Two years or more: nothing is left but bones.
            Corpse body = RoomGenUtility.SpawnCorpse(c, PawnKindDefOf.Villager, Rand.RangeInclusive(120, 600) * GenDate.TicksPerDay, map,
                DamageDefOf.Blunt, bloodFilthRange: IntRange.One);
            return body != null;
        }

        /// <summary>Stand a thing with its top left tile at a cell, whichever way it faces.</summary>
        static void Put(ThingDef def, IntVec3 topLeft, Rot4 rot, Map map, MapComponent_Vault s)
        {
            // A single picture is drawn upside down if it faces south, so only things with a front are turned.
            if (def.graphicData != null && def.graphicData.graphicClass != typeof(Graphic_Multi))
                rot = rot == Rot4.South ? Rot4.North : rot;
            int w = rot.IsHorizontal ? def.size.z : def.size.x, h = rot.IsHorizontal ? def.size.x : def.size.z;
            CellRect want = new CellRect(topLeft.x, topLeft.z - h + 1, w, h);
            foreach (IntVec3 c in want.ExpandedBy(1))
                if (GenAdj.OccupiedRect(c, rot, def.size) == want)
                {
                    Thing t = ThingMaker.MakeThing(def, def.MadeFromStuff ? GenStuff.DefaultStuffFor(def) : null);
                    GenSpawn.Spawn(t, c, map, rot);
                    Building_SleeperCasket casket = t as Building_SleeperCasket;
                    if (casket != null)
                        s.Fill(casket);
                    if (t is PocketMapExit)
                        MapGenerator.PlayerStartSpot = c;
                    return;
                }
        }

        static void Machines(Map map, MapComponent_Vault s, List<IntVec3> spots, float points)
        {
            if (Faction.OfMechanoids == null || spots.Count == 0)
                return;
            float each = Mathf.Clamp(points * 0.6f / spots.Count, 100f, 900f);
            foreach (IntVec3 spot in spots)
            {
                Lord lord = LordMaker.MakeNewLord(Faction.OfMechanoids, new LordJob_StructureThreatCluster(Faction.OfMechanoids, spot, 10f, true, true), map);
                foreach (PawnKindDef kind in PawnUtility.GetCombatPawnKindsForPoints(MechClusterGenerator.MechKindSuitableForCluster, each, k => 1f / k.combatPower).ToList())
                {
                    IntVec3 c;
                    if (!GenRadial.RadialCellsAround(spot, 4f, true).Where(x => x.InBounds(map) && x.Standable(map) && x.GetFirstPawn(map) == null
                        && GenSight.LineOfSight(spot, x, map)).TryRandomElement(out c))
                        continue;
                    Pawn mech = PawnGenerator.GeneratePawn(kind, Faction.OfMechanoids, map.Tile);
                    GenSpawn.Spawn(mech, c, map);
                    lord.AddPawn(mech);
                }
                s.machines.Add(lord);
            }
        }
    }

    /// <summary>What stands on the surface: a small fortified entrance, its door welded from outside.</summary>
    public class GenStep_VaultEntrance : GenStep
    {
        const int Wide = 9, Tall = 9;

        public override int SeedPart
        {
            get { return 718230942; }
        }

        public override void Generate(Map map, GenStepParams parms)
        {
            CellRect rect = Pick(map);
            TerrainDef floor = DefDatabase<TerrainDef>.GetNamedSilentFail("AncientConcrete") ?? TerrainDefOf.Concrete;
            foreach (IntVec3 c in rect.ExpandedBy(1))
                GenStep_Vault.Clear(c, map, floor, null);
            foreach (IntVec3 c in rect.ExpandedBy(1))
                map.roofGrid.SetRoof(c, rect.Contains(c) ? RoofDefOf.RoofConstructed : null);
            IntVec3 door = new IntVec3(rect.CenterCell.x, 0, rect.minZ);
            ThingDef wall = DefDatabase<ThingDef>.GetNamedSilentFail("AncientFortifiedWall") ?? ThingDefOf.Wall;
            foreach (IntVec3 c in rect.EdgeCells)
                if (c != door)
                    GenSpawn.Spawn(ThingMaker.MakeThing(wall, wall.MadeFromStuff ? ThingDefOf.Steel : null), c, map);
            Vault.PutDoor(AdvDefOf.SlopAdv_WeldedDoor, door, map);
            Building_VaultHatch hatch = (Building_VaultHatch)GenSpawn.Spawn(AdvDefOf.SlopAdv_VaultHatch, rect.CenterCell, map);
            // Whoever welded it never went anywhere.
            GenStep_Vault.Skeleton(door + new IntVec3(1, 0, -1), map);
            bool betrayed = hatch.Vault.story == "Betrayal";
            if (betrayed)
                foreach (IntVec3 c in GenRadial.RadialCellsAround(door + new IntVec3(0, 0, -4), 4.5f, true).Where(x => x.InBounds(map) && x.z < door.z && x.x != door.x && x.Standable(map))
                    .InRandomOrder().Take(6).ToList())
                    GenStep_Vault.Skeleton(c, map);
            foreach (string s in betrayed ? new[] { "SlopAdv_Luggage", "SlopAdv_Luggage", "SlopAdv_Luggage", "SlopAdv_WhiteFlag", "SlopAdv_Papers", "AncientBarrel", "RubblePile", "RubblePile" }
                : new[] { "SlopAdv_Luggage", "SlopAdv_Luggage", "SlopAdv_Gurney", "SlopAdv_DripStand", "SlopAdv_Papers", "SlopAdv_OldChair", "SlopAdv_OldChair", "RubblePile", "RubblePile" })
            {
                ThingDef def = DefDatabase<ThingDef>.GetNamedSilentFail(s);
                IntVec3 c;
                if (def != null && GenRadial.RadialCellsAround(door + new IntVec3(0, 0, -5), 5.5f, true).Where(x => x.InBounds(map) && x.x != door.x
                    && GenAdj.OccupiedRect(x, Rot4.North, def.size).ExpandedBy(1).InBounds(map)
                    && GenAdj.OccupiedRect(x, Rot4.North, def.size).Cells.All(y => y.Standable(map) && !rect.ExpandedBy(1).Contains(y) && y.GetFirstBuilding(map) == null && y.GetFirstItem(map) == null))
                    .TryRandomElement(out c))
                    GenSpawn.Spawn(def, c, map, Rot4.North);
            }
            List<CellRect> used;
            if (!MapGenerator.TryGetVar("UsedRects", out used))
                MapGenerator.SetVar("UsedRects", used = new List<CellRect>());
            used.Add(rect.ExpandedBy(1));
        }

        static CellRect Pick(Map map)
        {
            CellRect best = CellRect.CenteredOn(map.Center, Wide, Tall);
            int bestRock = int.MaxValue;
            for (int n = 0; n < 300; n++)
            {
                IntVec3 c = map.Center + new IntVec3(Rand.RangeInclusive(-n / 4, n / 4), 0, Rand.RangeInclusive(-n / 4, n / 4));
                CellRect r = CellRect.CenteredOn(c, Wide, Tall);
                // The yard in front of the door counts too.
                CellRect all = new CellRect(r.minX - 1, r.minZ - 9, Wide + 2, Tall + 10);
                if (!all.InBounds(map) || all.Cells.Any(x => x.GetTerrain(map).IsWater || !x.SupportsStructureType(map, TerrainAffordanceDefOf.Heavy)))
                    continue;
                int rock = all.Cells.Count(x => x.GetEdifice(map) != null);
                if (rock == 0)
                    return r;
                if (rock < bestRock)
                {
                    bestRock = rock;
                    best = r;
                }
            }
            return best;
        }
    }
}
