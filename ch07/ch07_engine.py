"""7장: 사이트 엔진의 pv, loss 를 node 로 불러 파이썬 값과 맞춘다(난수 입력 400건)."""
import json
import os
import random
import subprocess
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("사이트 소스가 없으면 ch07/out/ 출력을 읽는다")
    sys.exit(2)
ENGINE = Path(os.environ["AIPORT_ROOT"]) / "site" / "assets" / "wi-engine.js"
NODE = os.environ.get("NODE", "node")

JS = """const E=require(process.argv[1]);
const c=JSON.parse(require('fs').readFileSync(0,'utf8'));
console.log(JSON.stringify(c.map(a=>{const Y=t=>a.income*Math.pow(1+a.g,t-1);
return [E.pv(Y,a.r,a.n),E.loss(Y,a.r,a.n,a.k,a.d)]})));"""
def py(a):
    flow = [a["income"] * (1 + a["g"]) ** (t - 1) / (1 + a["r"]) ** t for t in range(1, a["n"] + 1)]
    return [sum(flow), a["d"] * sum(flow[a["k"]:])]
def run(cases):
    out = subprocess.run([NODE, "-e", JS, str(ENGINE)], input=json.dumps(cases),
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)
def main():
    screen = {"income": 5000, "r": 0.02, "n": 27, "k": 5, "d": 0.1, "g": 0.0}
    grown = dict(screen, g=0.01)
    rnd = random.Random(8)
    cases = [screen, grown]
    for _ in range(400):
        cases.append({"income": rnd.uniform(0, 30000), "r": rnd.choice([0, .01, .02, .05]),
                      "n": rnd.randint(0, 45), "k": rnd.randint(0, 20),
                      "d": rnd.uniform(-.3, .6), "g": rnd.uniform(-.03, .04)})
    got = run(cases)
    worst = 0.0
    for a, js in zip(cases, got):
        for x, y in zip(js, py(a)):
            worst = max(worst, abs(x - y) / max(1.0, abs(y)))
    for name, a, js in (("화면 처음 값", screen, got[0]), ("성장률 1%", grown, got[1])):
        print(f"{name}: 현재가치 {js[0]:,.0f}만원, 감소분 {js[1]:,.0f}만원, 남는 값 {js[0] - js[1]:,.0f}만원")
    print(f"대조 {len(cases)}건, 가장 큰 상대 차이 {worst:.1e}")
    print("통과" if worst < 1e-9 else "불일치")
    sys.exit(0 if worst < 1e-9 else 1)
if __name__ == "__main__":
    main()
