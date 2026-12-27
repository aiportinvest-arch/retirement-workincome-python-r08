# 6장 (b) 실제 자료로 O07 의 두 직업과 O08 의 세 가정 순위를 만들고, node 의 사이트 화면 함수와 맞춘다.
import json, math, os, subprocess, sys
from pathlib import Path
if not os.environ.get("AIPORT_ROOT"):
    print("사이트 소스가 없으면 ch06/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"]) / "site"
load = lambda n: json.loads((ROOT / "data" / (n + ".json")).read_text(encoding="utf-8"))
ilo, onet = load("occ_ilo")["occ"], load("occ_onet")["occ"]
for c in ("2413", "4110"):
    o = next(x for x in ilo if x["c"] == c)
    pct = sum(x["m"] < o["m"] for x in ilo) / len(ilo)
    print("%s %-22s 2025 %.2f 2023 %.2f 분위 %.0f%% 업무 %d개" % (c, o["t"], o["m"], o["m23"], pct * 100, len(o["k"])))
def hours(o, way):
    if way == "eq":
        return [1] * len(o["k"])
    s = sum(k[1] for k in o["k"])
    return [math.floor(k[1] / s * 100 + 0.5) for k in o["k"]]
def sub(o, h):
    return sum(x * k[2] for x, k in zip(h, o["k"]) if k[2] is not None) / sum(h)
rank = lambda v, i: sum(z > v[i] for z in v) + 1
ME = "15-1252.00"
for cov in (10, 40, 80):
    lst = [o for o in onet if o["c"] == ME or o["cov"] * 100 >= cov]
    i = next(n for n, o in enumerate(lst) if o["c"] == ME)
    A = [sub(o, hours(o, "imp")) for o in lst]
    B = [sub(o, hours(o, "eq")) for o in lst]
    move = [abs(rank(A, n) - rank(B, n)) for n in range(len(lst))]
    print("연결 비중 %2d%% 이상: %3d개, 내 순위 중요도 %3d · 균등 %3d, 순위 변화 중앙 %d 최대 %d" % (cov, len(lst), rank(A, i), rank(B, i), sorted(move)[len(move) // 2], max(move)))
me = next(o for o in onet if o["c"] == ME)
h = hours(me, "imp")
lst = [o for o in onet if o["c"] == ME or o["cov"] >= 0.4]
i = next(n for n, o in enumerate(lst) if o["c"] == ME)
print("내 직업 시간 비중의 최대/최소 %d/%d" % (max(h), min(h)))
h[1] = 28
vals = [sub(o, h if o["c"] == ME else hours(o, "imp")) for o in lst]
print("내 시간(2번 28): 대신 %.1f%%, 순위 %d -> %d / %d" % (vals[i] * 100, rank([sub(o, hours(o, "imp")) for o in lst], i), rank(vals, i), len(lst)))
# 사이트 화면 O08 의 calc 를 node 에서 그대로 실행해 핵심 값을 받는다
JS = """const fs=require('fs'),path=require('path'),vm=require('vm');const R=process.argv[1];
const w={__LANG:'ko',Intl,Math,console,matchMedia:()=>({matches:false})};w.window=w;vm.createContext(w);
let S;w.WIUI={mount:s=>{S=s},esc:String};
for(const f of ['wi-engine.js','wi-model.js','wi-common.js','screens/O08.js'])vm.runInContext(fs.readFileSync(path.join(R,'assets',f),'utf8'),w);
const D={occ_onet:JSON.parse(fs.readFileSync(path.join(R,'data','occ_onet.json'),'utf8'))};
const F={n:(x,d=2)=>x.toFixed(d),pct:(x,d=1)=>(x*100).toFixed(d)+'%'};
const ctx={D,F,esc:String,hbars:()=>'',charts:{table:()=>''}};
const v={};S.inputs(D).forEach(d=>{if(d.id)v[d.id]=d.value});v.soc='15-1252.00';
console.log(JSON.stringify(S.calc(v,ctx).k.map(k=>k[1])))"""
r = subprocess.run([os.environ.get("NODE", "node"), "-e", JS, str(ROOT)], capture_output=True, text=True, encoding="utf-8", check=True)
print("사이트 O08 처음 값:", " | ".join(json.loads(r.stdout)))
py = ["%.1f%%" % (sub(lst[i], hours(lst[i], w)) * 100) for w in ("imp", "eq")]
assert py == json.loads(r.stdout)[:2]
print("파이썬 계산과 일치:", " | ".join(py))
