"""시도별 높은 노출 비중을 자료 파일에서 다시 어림하고 화면 계산과 맞춰 본다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch23/out/ 출력을 읽는다")
    sys.exit(2)
site = Path(root) / "site"
ilo = json.loads((site / "data" / "occ_ilo.json").read_text(encoding="utf-8"))["occ"]
m08 = json.loads((site / "data" / "kosis_kr.json").read_text(encoding="utf-8"))["m08"]
grades = {}
for o in ilo:
    grades.setdefault(o["g"], []).append(o["m"])
order = sorted(grades, key=lambda g: sum(grades[g]) / len(grades[g]))
K2I = {1: "1", 2: "23", 3: "4", 4: "5", 5: "5", 6: "6", 7: "7", 8: "8", 9: "9"}

def ratios(top):
    out = {}
    for k, majors in K2I.items():
        jobs = [o for o in ilo if o["c"][0] in majors]
        out[k] = sum(o["g"] in top for o in jobs) / len(jobs)
    return out

def shares(f):
    rows = []
    for r in m08["r"]:
        high = round(sum(r["k"][str(k)] * f[k] for k in f), 1)
        rows.append((r["n"], high / r["k"]["0"], high, r["k"]["0"]))
    return sorted(rows, key=lambda z: -z[1])

f = ratios(order[-2:])
print("대분류별 높은 갈래 직업 비율:",
      ", ".join(f"{k}={v:.3f}" for k, v in f.items() if v > 0))
base = shares(f)
for name, s, high, total in base[:3] + base[-1:]:
    print(f"{name} {s:.1%} ({high}/{total}천명)")
nat = sum(z[2] for z in base) / sum(z[3] for z in base)
print(f"전국(인원 합산) {nat:.1%}, 시도 단순 평균 {sum(z[1] for z in base) / 17:.1%}")
JS = """const fs=require('fs'),vm=require('vm'),R=process.argv[1]+'/';
const w={__LANG:'ko',Intl,Math,console,matchMedia:()=>({matches:false})};w.window=w;vm.createContext(w);
const load=f=>vm.runInContext(fs.readFileSync(R+'assets/'+f,'utf8'),w);
['wi-engine.js','wi-model.js','wi-common.js'].forEach(load);let S;w.WIUI={mount:s=>S=s};load('screens/M08.js');
const D={};['occ_ilo','kosis_kr'].forEach(n=>D[n]=JSON.parse(fs.readFileSync(R+'data/'+n+'.json','utf8')));
const v={};S.inputs(D).forEach(d=>{if(d.id)v[d.id]=d.value});
const F={n:x=>String(x),pct:x=>(x*100).toFixed(1)+'%'};
const r=S.calc(v,{D,F,hbars:()=>'',charts:{table:()=>''}});console.log(JSON.stringify(r.k));"""
node = os.environ.get("NODE", "node")
k = json.loads(subprocess.run([node, "-e", JS, str(site)], capture_output=True,
                              text=True, encoding="utf-8", check=True).stdout)
print("화면 계산:", ", ".join(f"{a} {b}" for a, b in k[:3]))
assert k[0][1] == f"{nat * 100:.1f}%" and k[1][1] == f"{base[0][1] * 100:.1f}%"
print("파이썬 값과 화면 값 일치")
