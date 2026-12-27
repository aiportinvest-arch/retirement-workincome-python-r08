"""전망 표를 읽어 분류 단계별 증가·감소 직업 수를 세고 화면 계산과 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch25/out/ 출력을 읽는다")
    sys.exit(2)
site = Path(root) / "site"
d = json.loads((site / "data" / "keis_occ.json").read_text(encoding="utf-8"))
rows, total = d["rows"], d["all"]
print("자료:", d["data_as_of"])
print(f"전체 {total['e24']} -> {total['e34']} 천명 ({total['g']:+.3f}%)")
NAME = {1: "중분류", 2: "소분류", 3: "세분류"}
for lv in (1, 2, 3):
    part = [r for r in rows if r["lv"] == lv]
    up = sum(r["g"] > 0 for r in part)
    down = sum(r["g"] < 0 for r in part)
    above = sum(r["g"] > total["g"] for r in part)
    print(f"{NAME[lv]} {len(part)}개: 증가 {up}, 감소 {down}, "
          f"전체 평균 초과 {above}")
mid = [r for r in rows if r["lv"] == 1]
mid.sort(key=lambda r: -r["g"])
for r in mid[:3] + mid[-3:]:
    print(f"  {r['c']} {r['t']} {r['g']:+.1f}%")
net = sum(r["e34"] - r["e24"] for r in mid)
print(f"중분류 증감 합 {net:+.1f}천명, 전체 증감 {total['e34'] - total['e24']:+.1f}천명")

JS = """const fs=require('fs'),vm=require('vm'),R=process.argv[1]+'/';
const w={__LANG:'ko',Intl,Math,console,matchMedia:()=>({matches:false})};w.window=w;vm.createContext(w);
const load=f=>vm.runInContext(fs.readFileSync(R+'assets/'+f,'utf8'),w);
['wi-engine.js','wi-model.js','wi-common.js'].forEach(load);let S;w.WIUI={mount:s=>S=s};load('screens/M07.js');
const D={};['occ_ilo','keis_occ'].forEach(n=>D[n]=JSON.parse(fs.readFileSync(R+'data/'+n+'.json','utf8')));
const F={n:(x,d=2)=>x.toFixed(d),pct:(x,d=1)=>(x*100).toFixed(d)+'%'};
const ctx={D,F,esc:String,W:760,charts:{line:()=>'',table:()=>''}};
console.log(JSON.stringify(['22','42','52'].map(c=>S.calc({ke:c,occ:'2512'},ctx).k.slice(0,3).map(z=>z[1]))));"""
node = os.environ.get("NODE", "node")
screen = json.loads(subprocess.run([node, "-e", JS, str(site)], capture_output=True,
                                   text=True, encoding="utf-8", check=True).stdout)
for code, got in zip(("22", "42", "52"), screen):
    g = next(r["g"] for r in rows if r["c"] == code)
    want = [f"{g:.1f}%", f"{((1 + g / 100) ** 0.1 - 1) * 100:.2f}%"]
    assert got[:2] == want
    print(f"화면 {code}: 10년 {got[0]}, 연 {got[1]}, 전체 연 {got[2]} (일치)")
