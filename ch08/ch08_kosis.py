"""8장: 구직기간 통계를 읽고, 사이트 엔진의 runway, emergency 를 node 로 불러 맞춘다."""
import json
import os
import random
import subprocess
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("사이트 소스가 없으면 ch08/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"]) / "site"
NODE = os.environ.get("NODE", "node")
JS = """const E=require(process.argv[1]);
const c=JSON.parse(require('fs').readFileSync(0,'utf8'));
console.log(JSON.stringify(c.map(a=>[E.runway(a.p).months,E.emergency(a.p,a.T)])));"""
def py(p, T):
    bal, out, need = p["savings"], None, 0.0
    for t in range(1, p["horizon"] + 1):
        u = p["benefit"] if t <= p["months"] else 0
        gap = p["spend"] - u - p["side"]
        if out is None and bal - gap < 0 and gap > 0:
            out = t - 1 + bal / gap
        bal -= gap
        need += max(0, gap) if t <= T else 0
    return out, need
def main():
    q = json.loads((ROOT / "data" / "kosis_kr.json").read_text(encoding="utf-8"))["i03"]
    print("연도  실업자(천명)  6개월 이상 비중  12개월 이상 비중")
    for k, year in enumerate(q["prd"]):
        total = q["s"]["00"][k]
        print(f"{year}  {total:>10,.1f}  {q['s']['35'][k] / total:>13.1%}  {q['s']['40'][k] / total:>14.1%}")
    rnd = random.Random(8)
    cases = [{"p": {"savings": 2000, "spend": 260, "benefit": 180, "months": 6, "side": 0, "horizon": 600}, "T": 12}]
    for _ in range(300):
        cases.append({"p": {"savings": rnd.randint(0, 90000), "spend": rnd.randint(1, 900),
                            "benefit": rnd.randint(0, 400), "months": rnd.randint(0, 24),
                            "side": rnd.randint(0, 300), "horizon": 600}, "T": rnd.randint(1, 24)})
    out = subprocess.run([NODE, "-e", JS, str(ROOT / "assets" / "wi-engine.js")], input=json.dumps(cases),
                         capture_output=True, text=True, check=True).stdout
    bad = 0
    for case, (m, need) in zip(cases, json.loads(out)):
        pm, pneed = py(case["p"], case["T"])
        same_m = (m is None and pm is None) or (m is not None and pm is not None and abs(m - pm) < 1e-9)
        bad += not (same_m and abs(need - pneed) < 1e-9)
    m, need = json.loads(out)[0]
    print(f"\n화면 처음 값: 버티는 기간 {m:.2f}개월, 12개월 필요 금액 {need:,}만원")
    print(f"난수 포함 {len(cases)}건 대조, 불일치 {bad}건")
    sys.exit(1 if bad else 0)
if __name__ == "__main__":
    main()
