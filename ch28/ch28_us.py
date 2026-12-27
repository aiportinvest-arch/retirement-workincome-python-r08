# 미국(N02) 화면을 실제 ILO 직업 자료로 다시 계산하고 사이트 함수와 맞춘다.
import json, os, subprocess, sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("사이트 소스가 없으면 ch28/out/ 출력을 읽는다"); sys.exit(2)
ROOT = Path(ROOT)
NODE = os.environ.get("NODE", "node")
# 화면 파일을 node 안에서 불러 calc() 결과만 받는 작은 하네스
JS = """const fs=require('fs'),vm=require('vm'),P=require('path'),[r,q]=process.argv.slice(1);
const rd=f=>fs.readFileSync(P.join(r,'site',f),'utf8'),D={occ_ilo:JSON.parse(rd('data/occ_ilo.json'))};
console.log(JSON.stringify(JSON.parse(q).map(t=>{const w={__LANG:t.lang,Intl,Math};w.window=w;vm.createContext(w);let S;w.WIUI={mount:s=>S=s};
for(const f of ['engine','model','common','nation','screens/N02'])vm.runInContext(rd('assets/'+(f.includes('/')?f:'wi-'+f)+'.js'),w);
const v={};S.inputs(D).forEach(d=>{if(d.id)v[d.id]=d.value});Object.assign(v,t.set);let tb;
const c={D,esc:String,F:{n:(x,d=2)=>x.toFixed(d),pct:(x,d=1)=>(x*100).toFixed(d)+'%',money:w.WIM.money},hbars:()=>'',charts:{table:(h,x)=>(tb=x,'')}};
const o=S.calc(v,c);return {k:o.k.map(x=>x[1]),wrong:o.so[3],rows:tb.length,pay:tb.slice(0,2).map(x=>x[3])}})))"""

def site(queries):
    p = subprocess.run([NODE, "-e", JS, str(ROOT), json.dumps(queries)], capture_output=True,
                       text=True, encoding="utf-8", check=True)
    return json.loads(p.stdout)

occ = json.loads((ROOT / "site" / "data" / "occ_ilo.json").read_text(encoding="utf-8"))["occ"]
grades = {}
for o in occ:
    grades.setdefault(o["g"], []).append(o["m"])
order = sorted(grades, key=lambda g: sum(grades[g]) / len(grades[g]))
TOP = order[-2:]
MIX = [11, 24, 15, 10, 17, 1, 9, 6, 7]          # 화면의 예시 비중(대분류 1~9)
total = sum(MIX)
hi = mean = 0.0
print("대분류  직업  높은 갈래  비중  보탠 몫")
for k, share in enumerate(MIX, 1):
    group = [o for o in occ if o["c"][0] == str(k)]
    n_top = sum(o["g"] in TOP for o in group)
    part = share / total * n_top / len(group)
    hi += part
    mean += share / total * sum(o["m"] for o in group) / len(group)
    print(f"  {k}     {len(group):3d}     {n_top:3d}     {share:3d}%  {part * 100:5.2f}%p")
print(f"파이썬: 높은 두 갈래 {hi:.1%}, 고용 가중 점수 {mean:.2f}")
ko, half, sub, en, es = site([{"lang": "ko", "set": {}}, {"lang": "ko", "set": {"m4": 20}},
                              {"lang": "ko", "set": {"lv": "2"}}, {"lang": "en", "set": {}},
                              {"lang": "es", "set": {}}])
print("화면(ko):", " / ".join(ko["k"]))
assert ko["k"][0] == f"{hi:.1%}" and ko["k"][1] == f"{mean:.2f}"
print("사무 지원 10 -> 20:", " / ".join(half["k"]))
print("중분류 표의 줄 수:", sub["rows"], "/ 위 요약값:", sub["k"][0])
print("영어 판 임금:", en["k"][3], en["pay"], "/ 스페인어 판:", es["k"][3], es["pay"])
print(ko["wrong"])
