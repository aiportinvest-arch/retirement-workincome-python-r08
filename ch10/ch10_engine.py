"""10장: 사이트 엔진의 mix, monthsTo 를 node 로 불러 파이썬 값과 맞춘다."""
import json
import math
import os
import random
import subprocess
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("사이트 소스가 없으면 ch10/out/ 출력을 읽는다")
    sys.exit(2)
ENGINE = Path(os.environ["AIPORT_ROOT"]) / "site" / "assets" / "wi-engine.js"
NODE = os.environ.get("NODE", "node")
JS = """const E=require(process.argv[1]);
const c=JSON.parse(require('fs').readFileSync(0,'utf8'));
console.log(JSON.stringify(c.map(a=>{const m=E.mix(a.a,a.s,a.rho);
return [m.sigma,m.alone,E.monthsTo(a.target,a.now,a.save)]})));"""
def py(c):
    total = sum(c["a"])
    if total <= 0:
        sig = alone = 0.0
    else:
        w = [x / total for x in c["a"]]
        own = sum((wi * si) ** 2 for wi, si in zip(w, c["s"]))
        alone = sum(wi * si for wi, si in zip(w, c["s"]))
        sig = math.sqrt(max(0.0, own + c["rho"] * (alone ** 2 - own)))  # 공통 상관의 짧은 식
    if c["target"] <= c["now"]:
        n = 0
    else:
        n = (c["target"] - c["now"]) / c["save"] if c["save"] > 0 else None
    return [sig, alone, n]
def main():
    first = {"a": [350, 50, 20], "s": [.15, .40, .10], "rho": 0.3, "target": 3120, "now": 2000, "save": 5000 / 12 * .1}
    rnd = random.Random(10)
    cases = [first]
    for _ in range(500):
        cases.append({"a": [rnd.choice([0, rnd.uniform(0, 900)]) for _ in range(3)],
                      "s": [rnd.uniform(0, .8) for _ in range(3)], "rho": rnd.random(),
                      "target": rnd.uniform(0, 9000), "now": rnd.uniform(0, 9000),
                      "save": rnd.choice([0, rnd.uniform(1, 500)])})
    out = subprocess.run([NODE, "-e", JS, str(ENGINE)], input=json.dumps(cases),
                         capture_output=True, text=True, check=True).stdout
    got = json.loads(out)
    bad = 0
    for c, js in zip(cases, got):
        for x, y in zip(js, py(c)):
            bad += not ((x is None and y is None) or (x is not None and y is not None and abs(x - y) <= 1e-9 * max(1, abs(y))))
    sig, alone, n = got[0]
    print(f"화면 처음 값: 전체 변동 {sig:.2%}, 가중 단순합 {alone:.2%}, 분산 효과 {alone - sig:.2%}")
    print(f"목표까지 {n:.2f}개월")
    print(f"{len(cases)}건 x 3값 대조, 불일치 {bad}건")
    sys.exit(1 if bad else 0)
if __name__ == "__main__":
    main()
