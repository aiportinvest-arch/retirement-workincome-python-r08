"""미국 판 S03: 전공 763행의 임금 중앙값을 넣어 화면 함수와 파이썬을 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch17/out/ 출력을 읽는다")
    sys.exit(2)
rows = json.loads((Path(root) / "site/data/fos_us.json")
                  .read_text(encoding="utf-8"))["rows"]

# 화면 파일을 가짜 창(vm) 안에 올리고 등록된 calc 를 직접 부른다
JS = r"""
const fs=require("fs"),vm=require("vm"),root=process.argv[1];
const rd=f=>fs.readFileSync(root+"/site/"+f,"utf8");
const w={__LANG:"en",Intl,Math,console,matchMedia:()=>({matches:false})};
w.window=w; vm.createContext(w);
for(const f of ["wi-engine","wi-model","wi-common"])
  vm.runInContext(rd("assets/"+f+".js"),w);
let S; w.WIUI={mount:s=>{S=s}};
vm.runInContext(rd("assets/screens/S03.js"),w);
const D={fos_us:JSON.parse(rd("data/fos_us.json"))};
const base=Object.assign({},w.WIM.profile());
S.inputs(D,{}).concat(S.shared.map(w.WIM.shared))
 .forEach(d=>{if(d.id)base[d.id]=d.value});
const F={n:(x)=>String(x),money:x=>x.toFixed(2)};
const ctx={D,F,W:760,charts:{line:()=>"",table:()=>""}};
const out=D.fos_us.rows.map(e=>{
  const r=S.calc(Object.assign({},base,{fld:e.k}),ctx);
  return [+r.k[0][1], r.k[3][1]];
});
console.log(JSON.stringify({base,out}));
"""
node = os.environ.get("NODE", "node")
res = json.loads(subprocess.run([node, "-e", JS, root], capture_output=True,
                                text=True, encoding="utf-8", check=True).stdout)
b = res["base"]
r, years = b["r"] / 100, b["len"]
n = b["end"] - b["age"]
pv_cost = sum((b["tuition"] + b["without"]) / (1 + r) ** t
              for t in range(1, years + 1))
annuity = sum(1 / (1 + r) ** t for t in range(years + 1, n + 1))
mine = [(e["m"] - b["without"]) * annuity - pv_cost for e in rows]
worst = max(abs(a - s[0]) for a, s in zip(mine, res["out"]))
print(f"전공×학위 {len(rows)}행, 화면과 파이썬 NPV 차이 최대 {worst:.2f}달러")
assert worst < 0.01
print(f"처음 입력: 학비 {b['tuition']}, 대안 임금 {b['without']}, "
      f"재학 {years}년, {b['age']}~{b['end']}세, 할인율 {b['r']}%")
print(f"NPV 가 0 이 되는 졸업 뒤 임금 {b['without'] + pv_cost / annuity:,.0f}달러")
for lv, name in (("2", "전문학사"), ("3", "학사"), ("5", "석사")):
    part = [(e, v) for e, v in zip(rows, mine) if e["lv"] == lv]
    med = sorted(v for _, v in part)[len(part) // 2]
    neg = sum(1 for _, v in part if v < 0)
    print(f"{name}: {len(part)}행, NPV 가운데 값 {med / 1000:,.0f}천달러, "
          f"음수 {neg}행")
ranked = sorted(zip(rows, mine), key=lambda z: z[1])
for label, (e, v) in (("가장 낮음", ranked[0]), ("가장 높음", ranked[-1])):
    print(f"{label}: 코드 {e['k']}, 중앙값 {e['m']:,}, NPV {v / 1000:,.0f}천달러")
