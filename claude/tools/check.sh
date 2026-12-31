#!/bin/bash
# Builds the mod and runs every check. Nothing is written into the repo but Assemblies/Adventures.dll.
#   claude/tools/check.sh <refs> <data> [workshop folder] [game art folder]
# refs: folder with only the game's Assembly-CSharp.dll, UnityStubs.dll and 0Harmony.dll
# ENGINE=<folder>: the other DLLs from the game's own folder (Brutal.*, and so on), which the def check needs to run
# data: the game's Data folder (or a copy holding the Defs folders of Core and the DLCs)
set -e
R=$(cd "$(dirname "$0")/../.." && pwd); G=$(cd "$1" && pwd); D=$(cd "$2" && pwd); W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
cp -r "$R/claude/tools" "$W/t"; sed -i "s#\$(MSBuildThisFileDirectory)../../../#$R/#" "$W/t/defcheck/defcheck.csproj"
echo "== build"; dotnet build "$R/Source/SloppyAdventures" -c Release -p:GameRefs="$G" -v q --nologo 2>&1 | grep -E "error|Warn|Error" || true
echo "== game members the mod uses (want: 0 different)"; dotnet run --project "$W/t/refcheck" -- "$R/Assemblies/Adventures.dll" "$G" | tail -5
echo "== defs through the game's own loader (want: 0 failed)"; dotnet build "$W/t/defcheck" -p:GameRefs="$G" -o "$W/dc" -v q --nologo 2>&1 | grep -E " error " || true
cp -n "${ENGINE:-$G}"/*.dll "$W/dc/" 2>/dev/null || true
dotnet "$W/dc/defcheck.dll" "$R/Defs" "$D" | grep -v "stat base more than once\|^config of" || true
for v in PlagueHospital TheFort TheWatchtower; do echo "== $v"; python3 "$R/Source/Tools/vault_preview.py" SlopAdv_Vault_$v "/tmp/$v.png" "$D" "${@:3}"; done
