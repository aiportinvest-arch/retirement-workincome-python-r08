"""S06 화면 함수를 node 로 불러 파이썬 집계와 맞추고, 빈 값의 경우를 본다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch19/out/ 출력을 읽는다")
    sys.exit(2)
data = Path(root) / "site" / "data"
sk = json.loads((data / "onet_skills.json").read_text(encoding="utf-8"))
occ = json.loads((data / "occ_onet.json").read_text(encoding="utf-8"))["occ"]

JS = r"""
const fs=require("fs"),vm=require("vm"),root=process.argv[1];
const rd=f=>fs.readFileSync(root+"/site/"+f,"utf8");
const D={}; for(const n of ["occ_onet","onet_skills"])
  D[n]=JSON.parse(rd("data/"+n+".json"));
const out=JSON.parse(process.argv[2]).map(soc=>{
  const w={__LANG:"ko",Intl,Math,console,matchMedia:()=>({matches:false})};
  w.window=w; vm.createContext(w);
  for(const f of ["wi-engine","wi-model","wi-common"])
    vm.runInContext(rd("assets/"+f+".js"),w);
  w.WIM.STORE.soc=soc; let S; w.WIUI={mount:s=>{S=s}};
  vm.runInContext(rd("assets/screens/S06.js"),w);
  const v={}; S.inputs(D,{}).forEach(d=>{v[d.id]=d.value});
  const F={n:(x,d=2)=>x.toFixed(d)};
  const r=S.calc(v,{D,F,esc:String,W:760,hbars:()=>"",
    charts:{table:()=>""}});
  return r.k.map(x=>x[1]);
});
console.log(JSON.stringify(out));
"""
missing = [o["c"] for o in occ if o["c"] not in sk["im"]]
picks = [o["c"] for o in occ[::40]] + ["15-1252.00", missing[0]]
node = os.environ.get("NODE", "node")
res = json.loads(subprocess.run(
    [node, "-e", JS, root, json.dumps(picks)], capture_output=True,
    text=True, encoding="utf-8", check=True).stdout)


def expect(c):
    by_code = {o["c"]: o for o in occ}
    mine = sk["im"].get(c) or [None] * 35
    agg = {}
    for j, _ in by_code[c]["n"][:3]:
        for i, im in enumerate(sk["im"].get(occ[j]["c"]) or []):
            gap = 0 if im is None else im - (mine[i] or 0)
            if gap > 0:
                e = agg.setdefault(i, [0, 0.0])
                e[0] += 1
                e[1] += gap
    return str(sum(1 for e in agg.values() if e[0] >= 2)), str(len(agg))


bad = [c for c, k in zip(picks, res) if (k[0], k[1]) != expect(c)]
print(f"직업 {len(picks)}개 대조, 불일치 {len(bad)}")
assert not bad
common = sorted(int(k[0]) for k in res[:-2])
print(f"표본 {len(common)}개 직업의 '공통 기술' 수: 최소 {common[0]}, "
      f"가운데 {common[len(common) // 2]}, 최대 {common[-1]}")
for label, k in (("처음 직업", res[-2]), ("기술 값 없는 직업", res[-1])):
    print(f"{label}: 공통 {k[0]}, 전체 {k[1]}, 1위 {k[2]}, 합 {k[3]}")
