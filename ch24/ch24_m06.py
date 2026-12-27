"""화면의 처음 값(직업 8개)을 자료 파일 점수로 다시 계산하고 엔진 함수와 맞춘다."""
import json
import math
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch24/out/ 출력을 읽는다")
    sys.exit(2)
site = Path(root) / "site"
ilo = json.loads((site / "data" / "occ_ilo.json").read_text(encoding="utf-8"))["occ"]
score = {o["c"]: o["m"] for o in ilo}
# 화면의 처음 값: 직업 코드와 예시 고용 변화(%)
start = [("4110", -3), ("4311", -2), ("2512", 1), ("2411", 0),
         ("5223", -1), ("2221", 3), ("7411", 2), ("9112", 1)]
x = [score[c] for c, _ in start]
y = [float(g) for _, g in start]

def corr(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    a = sum((u - mx) * (v - my) for u, v in zip(x, y))
    return a / math.sqrt(sum((u - mx) ** 2 for u in x)
                         * sum((v - my) ** 2 for v in y))

JS = """const E=require(process.argv[1]);const [x,y]=JSON.parse(process.argv[2]);
console.log(JSON.stringify([E.corr(x,y),E.slope(x,y).b,E.spearman(x,y)]));"""
node = os.environ.get("NODE", "node")
engine = str((site / "assets" / "wi-engine.js").resolve())
rho, b, rank = json.loads(subprocess.run(
    [node, "-e", JS, engine, json.dumps([x, y])],
    capture_output=True, text=True, check=True).stdout)
print(f"엔진: 상관 {rho:.2f}, 점수 0.1당 {b / 10:.2f}%p, 순위 상관 {rank:.2f}")
assert abs(rho - corr(x, y)) < 1e-12
print("파이썬 상관과 일치")
loo = [corr(x[:i] + x[i + 1:], y[:i] + y[i + 1:]) for i in range(8)]
print("한 직업씩 빼면:", ", ".join(f"{v:.2f}" for v in loo))
print(f"범위 {min(loo):.2f} ~ {max(loo):.2f}")

def flip(i):
    for v in [k / 2 for k in range(40, -41, -1)]:
        z = y[:i] + [v] + y[i + 1:]
        if corr(x, z) > 0:
            return v
    return None

print("직업 8의 변화를 0.5%p씩 낮출 때 상관이 처음 양수가 되는 값:", flip(7))
for v in (-5.0, -8.0, -10.0):
    z = y[:7] + [v]
    print(f"  직업 8 = {v:+.1f}%: 상관 {corr(x, z):+.2f}")
