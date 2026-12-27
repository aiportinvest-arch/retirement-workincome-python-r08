# N05 의 예시 구성을 실제 ILO 직업 자료에 얹어 차이를 쪼개고 화면과 맞춘다.
import json, os, subprocess, sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("사이트 소스가 없으면 ch30/out/ 출력을 읽는다"); sys.exit(2)
ROOT = Path(ROOT)
NODE = os.environ.get("NODE", "node")
JS = """const fs=require('fs'),vm=require('vm'),P=require('path'),[r,q]=process.argv.slice(1);
const rd=f=>fs.readFileSync(P.join(r,'site',f),'utf8'),D={occ_ilo:JSON.parse(rd('data/occ_ilo.json'))};
console.log(JSON.stringify(JSON.parse(q).map(set=>{const w={__LANG:'ko',Intl,Math};w.window=w;vm.createContext(w);let S;w.WIUI={mount:s=>S=s};
for(const f of ['wi-engine','wi-model','wi-common','screens/N05'])vm.runInContext(rd('assets/'+f+'.js'),w);
const v={};S.inputs(D).forEach(d=>{if(d.id)v[d.id]=d.value});Object.assign(v,set);
const c={D,esc:String,F:{n:(x,d=2)=>x.toFixed(d),pct:(x,d=1)=>(x*100).toFixed(d)+'%'},hbars:()=>'',charts:{table:()=>''}};
return S.calc(v,c).k.map(x=>x[1])})))"""

occ = json.loads((ROOT / "site/data/occ_ilo.json").read_text(encoding="utf-8"))["occ"]
score = {}
for o in occ:
    score.setdefault(o["g"], []).append(o["m"])
top = sorted(score, key=lambda g: sum(score[g]) / len(score[g]))[-2:]
rate = []                                   # 대분류 1~9 안에서 높은 두 갈래인 직업 비율
for k in "123456789":
    group = [o for o in occ if o["c"][0] == k]
    rate.append(sum(o["g"] in top for o in group) / len(group))
A = [7, 18, 14, 20, 20, 2, 3, 3, 13]        # 화면의 예시 구성
B = [12, 18, 14, 4, 11, 3, 16, 12, 10]

def high(w):
    return sum(x * r for x, r in zip(w, rate)) / sum(w)

gap = high(A) - high(B)
print(f"파이썬: A {high(A):.1%}, B {high(B):.1%}, 차이 {gap * 100:.1f}%p")
NAMES = "관리 전문 기술 사무 서비스 농림 기능 장치 단순".split()
print("묶음  안의 비율  A-B  차이의 몫  그 칸만 A 값으로")
for i, name in enumerate(NAMES):
    part = (A[i] / sum(A) - B[i] / sum(B)) * rate[i]
    w = B[:]
    w[i] = A[i]
    print(f"{name}  {rate[i]:6.1%} {A[i] - B[i]:+4d}  {part * 100 + 0.0:+6.2f}%p  "
          f"{(high(A) - high(w)) * 100:5.2f}%p (합 {sum(w)})")
scaled = [x * (100 - A[3]) / (100 - B[3]) for x in B]
scaled[3] = A[3]
print(f"사무만 A 값, 나머지를 줄여 합 100: 차이 {(high(A) - high(scaled)) * 100:.2f}%p")
q = [{}, {"g1_4": 20}, {f"g1_{i + 1}": x for i, x in enumerate(A)}]
out = subprocess.run([NODE, "-e", JS, str(ROOT), json.dumps(q)], capture_output=True,
                     text=True, encoding="utf-8", check=True)
for label, k in zip(("처음 값", "B 사무 20", "B = A"), json.loads(out.stdout)):
    print(f"화면 {label}: A {k[0]}, B {k[1]}, 차이 {k[2]}, 입력 합 {k[3]}")
assert json.loads(out.stdout)[0][2] == f"{gap * 100:.1f}%p"
