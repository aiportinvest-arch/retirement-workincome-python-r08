"""9장: 사이트 엔진의 pensionLoss, publicCut, runway(대기 기간)를 node 로 불러 맞춘다."""
import json
import os
import random
import subprocess
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("사이트 소스가 없으면 ch09/out/ 출력을 읽는다")
    sys.exit(2)
ENGINE = Path(os.environ["AIPORT_ROOT"]) / "site" / "assets" / "wi-engine.js"
NODE = os.environ.get("NODE", "node")
JS = """const E=require(process.argv[1]);
const c=JSON.parse(require('fs').readFileSync(0,'utf8'));
console.log(JSON.stringify(c.map(a=>[E.pensionLoss(a.p),E.publicCut(a.pub,a.p.gap,a.tot),E.runway(a.r).months])));"""
def py(a):
    p, r = a["p"], a["r"]
    loss = sum(p["rate"] * p["wage"] * (1 + p["g"]) ** max(0.0, p["years"] - m / 12) for m in range(1, p["gap"] + 1))
    cut = a["pub"] * min(p["gap"], a["tot"]) / a["tot"]
    bal, months = r["savings"], None
    for t in range(1, 121):
        gap = r["spend"] - (r["benefit"] if r["wait"] < t <= r["wait"] + r["months"] else 0)
        if months is None and bal - gap < 0 and gap > 0:
            months = t - 1 + bal / gap
        bal -= gap
    return [loss, cut, months]
def main():
    first = {"p": {"gap": 12, "rate": 0.085, "wage": 5000 / 12, "g": 0.03, "years": 27}, "pub": 100, "tot": 360,
             "r": {"savings": 2000, "spend": 260, "benefit": 200, "months": 5, "wait": 0}}
    rnd = random.Random(9)
    cases = [first]
    for _ in range(300):
        cases.append({"p": {"gap": rnd.randint(0, 36), "rate": rnd.uniform(0, .25), "wage": rnd.uniform(0, 2500),
                            "g": rnd.uniform(-.01, .07), "years": rnd.randint(0, 45)},
                      "pub": rnd.uniform(0, 300), "tot": rnd.randrange(120, 541, 12),
                      "r": {"savings": rnd.randint(0, 9000), "spend": rnd.randint(100, 900),
                            "benefit": rnd.randint(0, 400), "months": rnd.randint(0, 24), "wait": rnd.randint(0, 6)}})
    out = subprocess.run([NODE, "-e", JS, str(ENGINE)], input=json.dumps(cases),
                         capture_output=True, text=True, check=True).stdout
    got = json.loads(out)
    bad = 0
    for a, js in zip(cases, got):
        for x, y in zip(js, py(a)):
            bad += not ((x is None and y is None) or (x is not None and y is not None and abs(x - y) <= 1e-9 * max(1, abs(y))))
    loss, cut, months = got[0]
    print(f"화면 처음 값: 적립 차이 {loss:,.1f}만원, 공적연금 월 {cut:.2f}만원 감소, 버티는 기간 {months:.2f}개월")
    print(f"원금 {12 * .085 * 5000 / 12:,.0f}만원의 {loss / (12 * .085 * 5000 / 12):.2f}배")
    print(f"{len(cases)}건 x 3값 대조, 불일치 {bad}건")
    sys.exit(1 if bad else 0)
if __name__ == "__main__":
    main()
