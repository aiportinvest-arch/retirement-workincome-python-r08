"""M04 화면 함수를 node 로 불러 가장자리 입력을 넣어 본다."""
import json
import os
import subprocess
import sys

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch22/out/ 출력을 읽는다")
    sys.exit(2)

JS = r"""
const fs=require("fs"),vm=require("vm"),root=process.argv[1];
const rd=f=>fs.readFileSync(root+"/site/"+f,"utf8");
const out=JSON.parse(process.argv[2]).map(set=>{
  const w={__LANG:"ko",Intl,Math,console,matchMedia:()=>({matches:false})};
  w.window=w; vm.createContext(w);
  for(const f of ["wi-engine","wi-model","wi-common"])
    vm.runInContext(rd("assets/"+f+".js"),w);
  let S; w.WIUI={mount:s=>{S=s}};
  vm.runInContext(rd("assets/screens/M04.js"),w);
  const v={}; S.inputs({}).forEach(d=>{if(d.id)v[d.id]=d.value});
  Object.assign(v,set);
  const F={n:w.WIM.num,pct:(x,d)=>w.WIM.num(x*100,d)+"%"};
  const r=S.calc(v,{F,hbars:()=>"",charts:{table:()=>""}});
  return {dd:r.k[0][1],young:r.k[1][1],n:r.k[3][1],now:r.so[0]};
});
console.log(JSON.stringify(out));
"""
cases = [("처음 값", {}), ("낮은 노출 청년 752", {"b2": 752}),
         ("높은 노출 청년 처음 0", {"a0": 0}),
         ("낮은 노출 청년 처음 0", {"a2": 0}),
         ("인원 10분의 1", {"a0": 100, "b0": 94, "a1": 400, "b1": 408,
                        "a2": 80, "b2": 82, "a3": 350, "b3": 360})]
node = os.environ.get("NODE", "node")
res = json.loads(subprocess.run(
    [node, "-e", JS, root, json.dumps([c[1] for c in cases])],
    capture_output=True, text=True, encoding="utf-8", check=True).stdout)
for (label, _), x in zip(cases, res):
    print(f"{label}: 이중 차이 {x['dd']}, 높은 노출 청년 {x['young']}, "
          f"처음 합 {x['n']}")
print(res[2]["now"])
