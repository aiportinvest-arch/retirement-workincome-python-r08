# 중남미 21개국 자료를 직접 읽어 평균·순위를 내고 화면(N04) 값과 맞춘다.
import json, os, subprocess, sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("사이트 소스가 없으면 ch29/out/ 출력을 읽는다"); sys.exit(2)
ROOT = Path(ROOT)
NODE = os.environ.get("NODE", "node")
JS = """const fs=require('fs'),vm=require('vm'),P=require('path'),[r,q]=process.argv.slice(1);
const rd=f=>fs.readFileSync(P.join(r,'site',f),'utf8'),D={lac_ilo:JSON.parse(rd('data/lac_ilo.json'))};
console.log(JSON.stringify(JSON.parse(q).map(set=>{const w={__LANG:'ko',Intl,Math};w.window=w;vm.createContext(w);let S;w.WIUI={mount:s=>S=s};
for(const f of ['wi-engine','wi-model','wi-common','screens/N04'])vm.runInContext(rd('assets/'+f+'.js'),w);
const v={};S.inputs(D).forEach(d=>v[d.id]=d.value);Object.assign(v,set);let st;
const c={D,F:{n:(x,d=2)=>x.toFixed(d)},hbars:()=>'',stack:x=>(st=x,''),charts:{table:()=>''}};
const o=S.calc(v,c);return {k:o.k.map(x=>x[1]),concl:o.concl.replace(/<[^>]+>/g,''),stack:st[0]}})))"""

rows = json.loads((ROOT / "site/data/lac_ilo.json").read_text(encoding="utf-8"))["rows"]
lac = [r for r in rows if not r["hic"]]
hic = next(r for r in rows if r["hic"])
mex = next(r for r in lac if r["id"] == "Mexico")
jobs = sum(r["j"] for r in lac)
out = subprocess.run([NODE, "-e", JS, str(ROOT), json.dumps([{"what": w} for w in "tagu"])],
                     capture_output=True, text=True, encoding="utf-8", check=True)
names = {"t": "합계", "a": "자동화", "g": "보조", "u": "미정"}
print(f"나라 {len(lac)}개, 고용 합 {jobs:.2f}백만 명")
for w, res in zip("tagu", json.loads(out.stdout)):
    mean = sum(r[w] for r in lac) / len(lac)
    wm = sum(r[w] * r["j"] for r in lac) / jobs
    order = sorted(lac, key=lambda r: (-r[w], -r["t"]))
    rank = order.index(mex) + 1
    above = sum(r[w] > mex[w] for r in lac)
    tied = sum(r[w] == mex[w] for r in lac)
    assert res["k"] == [f"{mex[w]}%", f"{mean:.1f}%", f"{wm:.1f}%", f"{hic[w]}%"]
    assert f"{rank}번째" in res["concl"]
    print(f"{names[w]}: 멕시코 {mex[w]}% 순위 {rank} (더 큰 나라 {above}, 자신 포함 같은 값 {tied}) "
          f"평균 {mean:.1f} 가중 {wm:.1f} 범위 {min(r[w] for r in lac)}~{max(r[w] for r in lac)}")
    if w == "t":
        _, fracs = res["stack"]
        shown = [f"{x:.0%}" for x in fracs]
        print("  세 갈래 그림의 멕시코 글자:", shown, "/ 자료 값:", [mex[c] for c in "agu"])
off = [(r["n"][0], r["a"] + r["g"] + r["u"] - r["t"]) for r in lac if r["a"] + r["g"] + r["u"] != r["t"]]
print("세 칸의 합이 합계와 다른 나라:", ", ".join(f"{n}({d:+d})" for n, d in off))
big = sorted(lac, key=lambda r: -r["j"])[:2]
rest = [r for r in lac if r not in big]
print("고용 큰 두 나라:", ", ".join(f"{r['n'][0]} {r['j'] / jobs:.1%}" for r in big))
print(f"두 나라를 뺀 가중 평균 {sum(r['t'] * r['j'] for r in rest) / sum(r['j'] for r in rest):.1f}%")
