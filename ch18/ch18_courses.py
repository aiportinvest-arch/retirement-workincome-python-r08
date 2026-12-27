"""S05 의 과정 세 개를 화면 함수로 구하고, 순서가 뒤집히는 지점을 찾는다."""
import json
import math
import os
import subprocess
import sys

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch18/out/ 출력을 읽는다")
    sys.exit(2)

JS = r"""
const fs=require("fs"),vm=require("vm"),root=process.argv[1];
const rd=f=>fs.readFileSync(root+"/site/"+f,"utf8");
const w={__LANG:"ko",Intl,Math,console,matchMedia:()=>({matches:false})};
w.window=w; vm.createContext(w);
for(const f of ["wi-engine","wi-model","wi-common"])
  vm.runInContext(rd("assets/"+f+".js"),w);
let S; w.WIUI={mount:s=>{S=s}};
vm.runInContext(rd("assets/screens/S05.js"),w);
const D={occ_ilo:JSON.parse(rd("data/occ_ilo.json"))};
const v=Object.assign({},w.WIM.profile());
S.inputs(D,{}).concat(S.shared.map(w.WIM.shared))
 .forEach(d=>{if(d.id)v[d.id]=d.value});
let rows;
const F={n:(x,d=2)=>x.toFixed(d),money:w.WIM.money};
const ctx={D,F,W:760,esc:String,
  charts:{line:()=>"",table:(h,r)=>{rows=r;return ""}}};
const r=S.calc(v,ctx);
console.log(JSON.stringify({v,rows,wrong:r.so[3]}));
"""
node = os.environ.get("NODE", "node")
res = json.loads(subprocess.run([node, "-e", JS, root], capture_output=True,
                                text=True, encoding="utf-8", check=True).stdout)
v = res["v"]
r = v["r"] / 100
for row in res["rows"]:
    print("화면:", " | ".join(row[:4]), "| 노출", row[5])


def ten(i, scale=1.0, years=10):
    cost = v[f"c{i}"] + v["income"] * v[f"m{i}"] / 12
    annuity = sum(1 / (1 + r) ** t for t in range(1, years + 1))
    return v[f"u{i}"] * scale * annuity - cost


for scale in (1.0, 0.9, 0.8, 0.5):
    vals = [ten(i, scale) for i in range(3)]
    best = max(range(3), key=lambda i: vals[i])
    print(f"증가액 x{scale}: " + " / ".join(f"{x:,.0f}" for x in vals)
          + f" -> 과정 {best + 1}")
# 과정 1 과 2 가 같아지는 증가액 배율
a10 = sum(1 / (1 + r) ** t for t in range(1, 11))
k0 = v["c0"] + v["income"] * v["m0"] / 12
k1 = v["c1"] + v["income"] * v["m1"] / 12
print(f"과정 1·2 가 같아지는 배율 {(k1 - k0) / ((v['u1'] - v['u0']) * a10):.3f}")
for years in (5, 8, 9, 10, 15):
    gap = ten(1, years=years) - ten(0, years=years)
    print(f"{years:>2}년 누적에서 과정 2 - 과정 1 = {gap:>7,.0f}만원")
print("화면의 '틀리면' 줄:", res["wrong"])
