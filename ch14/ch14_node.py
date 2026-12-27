"""14장 (b): 사이트 엔진의 pv 와 맞추고 본전 임금을 찾는다."""
import json, os, subprocess, sys
from pathlib import Path
if not os.environ.get("AIPORT_ROOT"):
    print("사이트 소스가 없으면 ch14/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"])
CASES = [(g, w) for g in (0, 6, 24, 48) for w in (5000, 5300, 6000)]
JS = """const E=require('./site/assets/wi-engine.js');
const out=JSON.parse(process.argv[1]).map(([gap,neu])=>{
 const off=t=>Math.max(0,Math.min(1,gap/12-(t-1)));
 return E.pv(t=>neu*(1-off(t)),0.02,27)-800-E.pv(5000,0.02,27);});
console.log(JSON.stringify(out));"""

def diff(gap, new, r=0.02):
    d = -800.0
    for t in range(1, 28):
        pay = new * (1 - max(0, min(1, gap / 12 - (t - 1))))
        d += (pay - 5000) / (1 + r) ** t
    return d

run = subprocess.run(
    [os.environ.get("NODE", "node"), "-e", JS, json.dumps(CASES)],
    cwd=ROOT, capture_output=True, text=True, check=True)
pairs = zip(CASES, json.loads(run.stdout))
worst = max(abs(diff(g, w) - v) for (g, w), v in pairs)
print(f"엔진과 비교 {len(CASES)}가지, 가장 큰 차이 {worst:.1e}")
for gap in (0, 6, 12, 24):
    d0, d1 = diff(gap, 0), diff(gap, 1000)  # 임금에 대해 직선
    even = -d0 / (d1 - d0) * 1000
    print(f"공백 {gap:>2}개월 본전 임금 {even:,.0f}만원"
          f" (지금의 {even / 5000:.1%})")
for r in (0.0, 0.02, 0.05, 0.08):
    print(f"할인율 {r:.0%}: 차이 {diff(6, 5300, r):+,.0f}")
