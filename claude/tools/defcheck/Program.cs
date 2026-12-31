using System; using System.IO; using System.Linq; using System.Reflection; using System.Xml; using System.Collections.Generic; using Verse; using RimWorld; using SloppyAdventures;
static class P {
 static bool Out(string text){ if(text.Contains("find parent node")&&!text.Contains("SlopAdv")) return false; Console.WriteLine("  LOG "+(text.Length>420?text.Substring(0,420):text)); return false; }
 static void Find(string typeName, ref Type __result){ if(__result==null) __result=typeof(VaultDef).Assembly.GetType(typeName) ?? typeof(VaultDef).Assembly.GetType("SloppyAdventures."+typeName); }
 static bool Skip()=>false;
 static void Main(string[] a){
  var h=new HarmonyLib.Harmony("t"); 
  foreach(var m in new[]{"Error","Warning","Message"}) h.Patch(typeof(Log).GetMethod(m,new[]{typeof(string)}), prefix:new HarmonyLib.HarmonyMethod(typeof(P).GetMethod("Out",BindingFlags.NonPublic|BindingFlags.Static)));
  foreach(var m in typeof(DeepProfiler).GetMethods(BindingFlags.Public|BindingFlags.Static).Where(x=>x.Name=="Start"||x.Name=="End")) h.Patch(m, prefix:new HarmonyLib.HarmonyMethod(typeof(P).GetMethod("Skip",BindingFlags.NonPublic|BindingFlags.Static)));
  foreach(var m in typeof(GenTypes).GetMethods(BindingFlags.Public|BindingFlags.NonPublic|BindingFlags.Static).Where(x=>x.Name.StartsWith("GetTypeInAnyAssembly"))) h.Patch(m, postfix:new HarmonyLib.HarmonyMethod(typeof(P).GetMethod("Find",BindingFlags.NonPublic|BindingFlags.Static)));
  h.Patch(typeof(LongEventHandler).GetMethod("ExecuteWhenFinished"), prefix:new HarmonyLib.HarmonyMethod(typeof(P).GetMethod("Skip",BindingFlags.NonPublic|BindingFlags.Static)));
  var pd=typeof(Prefs).GetField("data",BindingFlags.NonPublic|BindingFlags.Static); pd.SetValue(null,Activator.CreateInstance(pd.FieldType));
  try{ typeof(Assembly).ToString(); typeof(GenTypes).Assembly.GetTypes(); Console.WriteLine("game types load"); }catch(ReflectionTypeLoadException e){ foreach(var s in e.LoaderExceptions.Select(x=>x.Message).Distinct().Take(12)) Console.WriteLine("MISSING "+s); }
  var all=GenTypes.AllTypes; foreach(var t in typeof(VaultDef).Assembly.GetTypes()) if(!all.Contains(t)) all.Add(t);
  var doc=new XmlDocument(); doc.AppendChild(doc.CreateElement("Defs")); int ours=0;
  void Add(string f,bool mine){ var d=new XmlDocument(); d.LoadXml(File.ReadAllText(f).TrimStart('\uFEFF')); foreach(XmlNode n in d.DocumentElement.ChildNodes) if(n is XmlElement){ var i=(XmlElement)doc.ImportNode(n,true); foreach(XmlElement q in i.SelectNodes("descendant-or-self::*[@MayRequire or @MayRequireAnyOf]").Cast<XmlElement>().ToList()){ q.RemoveAttribute("MayRequire"); q.RemoveAttribute("MayRequireAnyOf"); } if(mine){ i.SetAttribute("MINE","1"); ours++; } doc.DocumentElement.AppendChild(i);} }
  foreach(var f in Directory.GetFiles(a[1],"*.xml",SearchOption.AllDirectories).Where(x=>x.Contains("/Defs/"))) Add(f,false);
  foreach(var f in Directory.GetFiles(a[0],"*.xml",SearchOption.AllDirectories)) Add(f,true);
  foreach(XmlNode n in doc.DocumentElement.ChildNodes) XmlInheritance.TryRegister(n,null);
  XmlInheritance.Resolve();
  int ok=0,bad=0; var made=new List<Def>();
  foreach(XmlElement n in doc.DocumentElement.ChildNodes){ bool mine=n.GetAttribute("MINE")=="1"; n.RemoveAttribute("MINE");
   if(!mine) continue; try{ var d=DirectXmlToObjectNew.DefFromNodeNew(n,null); if(d!=null){ ok++; made.Add(d);} }catch(Exception e){ bad++; Console.WriteLine("FAILED "+n.Name+" "+n["defName"]?.InnerText+": "+(e.InnerException??e).ToString().Split('\n')[0]); } }
  Console.WriteLine($"ours: {ours} nodes, {ok} made, {bad} failed");
  var names=new HashSet<string>(doc.DocumentElement.ChildNodes.Cast<XmlElement>().Select(n=>n["defName"]?.InnerText).Where(n=>n!=null));
  var wanted=(System.Collections.IEnumerable)typeof(DirectXmlCrossRefLoader).GetField("wantedRefs",BindingFlags.NonPublic|BindingFlags.Static).GetValue(null);
  var miss=new SortedSet<string>(); foreach(var w in wanted){ foreach(var f in w.GetType().GetFields(BindingFlags.NonPublic|BindingFlags.Public|BindingFlags.Instance)){ var v=f.GetValue(w); if(v is string q&&f.Name.ToLower().Contains("defname")&&!names.Contains(q)) miss.Add(q); if(v is IEnumerable<string> l) foreach(var q2 in l) if(!names.Contains(q2)) miss.Add(q2); } }
  Console.WriteLine("not in the files here: "+string.Join(" ",miss));
  foreach(var d in made){ try{ foreach(var e in d.ConfigErrors()) Console.WriteLine($"CONFIG {d.defName}: {e}"); }catch(Exception e){ Console.WriteLine($"config of {d.defName} threw {e.Message}"); } }
  foreach(var v in made.OfType<VaultDef>()) Console.WriteLine($"{v.defName} {v.size} {v.rooms.Count} rooms, first [{v.rooms[0][0]},{v.rooms[0][1]},{v.rooms[0][2]},{v.rooms[0][3]}] {v.doors.Count} doors");
 } }
