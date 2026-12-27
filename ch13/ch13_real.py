"""13장 (b): T03 경로를 자료로 풀고 사이트 엔진과 맞춘다."""
import json, os, subprocess, sys
from pathlib import Path
if not os.environ.get("AIPORT_ROOT"):
    print("사이트 소스가 없으면 ch13/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"])
FILE = ROOT / "site" / "data" / "occ_onet.json"
OCC = json.loads(FILE.read_text("utf-8"))["occ"]
ME = next(i for i, o in enumerate(OCC) if o["c"] == "15-1252.00")

def path(to, th):  # ME 에서 2단계까지
    near = [(j, s) for j, s in OCC[ME]["n"] if s >= th]
    if any(j == to for j, _ in near):
        return [ME, to]
    via = [(min(s, t), -k, j) for k, (j, s) in enumerate(near)
           for i, t in OCC[j]["n"] if i == to and t >= th]
    return [ME, max(via)[2], to] if via else None

mine = {j for j, _ in OCC[ME]["n"]}
first = OCC[ME]["n"][0][0]
far = next(j for j, _ in OCC[first]["n"] if j != ME and j not in mine)
print("처음 목표:", OCC[far]["t"])
for th in (0.15, 0.23, 0.24):
    p = path(far, th)
    print(f"  문턱 {th}:",
          f"{OCC[p[1]]['t']} 경유" if p else "없음")

JS = """const E=require('./site/assets/wi-engine.js');
const O=require('./site/data/occ_onet.json').occ;
const me=+process.argv[1], out={};
for (const th of [0.15,0.25]) out[th]=O.map((o,to)=>
  to===me?null:E.path(i=>O[i].n,me,to,th,2));
console.log(JSON.stringify(out));"""
run = subprocess.run([os.environ.get("NODE", "node"), "-e", JS, str(ME)],
                     cwd=ROOT, capture_output=True, text=True, check=True)
js = json.loads(run.stdout)
for th in (0.15, 0.25):
    py = [None if t == ME else path(t, th) for t in range(len(OCC))]
    diff = sum(a != b for a, b in zip(py, js[str(th)]))
    one = sum(1 for p in py if p and len(p) == 2)
    two = sum(1 for p in py if p and len(p) == 3)
    print(f"문턱 {th}: 1단계 {one}, 2단계 {two},"
          f" 못 닿음 {len(OCC) - 1 - one - two}, 엔진과 다름 {diff}")
links = [{j for j, _ in o["n"]} for o in OCC]
back = sum(i in links[j] for i in range(len(OCC)) for j in links[i])
total = sum(len(x) for x in links)
print(f"연결 {total:,}개 중 되돌아오는 연결이 있는 것 {back / total:.0%}")
