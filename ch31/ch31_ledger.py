# 검증 화면의 숫자를 결과 파일에서 세고, 시험이 부르지 않는 엔진 함수를 찾는다.
import json, os, re, subprocess, sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("사이트 소스가 없으면 ch31/out/ 출력을 읽는다"); sys.exit(2)
ROOT = Path(ROOT)
NODE = os.environ.get("NODE", "node")
JS = """const fs=require('fs'),vm=require('vm'),P=require('path'),r=process.argv[1];
const rd=f=>fs.readFileSync(P.join(r,'site',f),'utf8'),w={__LANG:'ko',Intl,Math};w.window=w;vm.createContext(w);let S;w.WIUI={mount:s=>S=s};
for(const f of ['wi-engine','wi-model','wi-common','screens/E01'])vm.runInContext(rd('assets/'+f+'.js'),w);
let tb;S.calc({f:'all'},{charts:{table:(h,x)=>(tb=x,'')}});
console.log(JSON.stringify({rows:tb,api:Object.keys(w.WIE)}))"""

t = json.loads((ROOT / "site/data/wi_tests.json").read_text(encoding="utf-8"))
print(f"엔진 시험 {t['pass']}/{t['total']}")
for key in ("independent", "newdata", "kosis"):
    v = t[key]
    print(f"  {key}: {v['n']}건, 불일치 {v['bad']} {' '.join(v.get('ids', []))}")
names = [n for n, ok in t["list"]]
kinds = {"손계산 예제": [n for n in names if n[0] in "①②③④"]}
kinds["이름이 F로 시작"] = [n for n in names if n.startswith("F")]
kinds["그 밖"] = [n for n in names if all(n not in v for v in kinds.values())]
for k, v in kinds.items():
    print(f"{k} {len(v)}개")

run = subprocess.run([NODE, "-e", JS, str(ROOT)], capture_output=True, text=True,
                     encoding="utf-8", check=True)
data = json.loads(run.stdout)
count = {}
for _, kind, _ in data["rows"]:
    count[kind] = count.get(kind, 0) + 1
print("근거 장부", len(data["rows"]), "줄:", ", ".join(f"{k} {v}" for k, v in count.items()))
test = (ROOT / "test/engine.test.js").read_text(encoding="utf-8")
called = set(re.findall(r"E\.(\w+)\(", test))
untested = [f for f in data["api"] if f not in called]
print(f"엔진이 내보내는 함수 {len(data['api'])}개, 시험이 직접 부르는 것 {len(data['api']) - len(untested)}개")
print("직접 부르지 않는 것:", ", ".join(untested))
