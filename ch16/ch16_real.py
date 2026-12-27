"""16장 (b): ILO 점수로 S01 과 S02 의 값을 다시 낸다."""
import json, os, statistics, sys
from pathlib import Path
if not os.environ.get("AIPORT_ROOT"):
    print("사이트 소스가 없으면 ch16/out/ 출력을 읽는다")
    sys.exit(2)
DATA = Path(os.environ["AIPORT_ROOT"]) / "site" / "data"
OCC = json.loads((DATA / "occ_ilo.json").read_text("utf-8"))["occ"]
BY = {o["c"]: o for o in OCC}

def s01(rows):
    return sum(w * BY[c]["m"] for c, w in rows) / sum(w for _, w in rows)

ROWS = [("2411", 30), ("2413", 25), ("3313", 20),
        ("4110", 15), ("3322", 10)]
print(f"S01 처음 값 {s01(ROWS):.3f},"
      f" 5번을 9112 로 {s01(ROWS[:4] + [('9112', 10)]):.3f},"
      f" 1순위 제외 {s01(ROWS[1:]):.3f}")
print("대분류 직업수  평균  최소  최대  표준편차")
mean = {}
for g in "1235":
    v = [o["m"] for o in OCC if o["c"][0] == g]
    mean[g] = sum(v) / len(v)
    print(f"{g:>4} {len(v):>6}  {mean[g]:.3f}  {min(v):.2f}"
          f"  {max(v):.2f}  {statistics.pstdev(v):.3f}")

def s02(shares):
    return sum(x * mean[g] for x, g in zip(shares, "1235")) / sum(shares)

a, b, c = (s02(x) for x in
           ([10, 60, 20, 10], [5, 40, 40, 15], [5, 20, 15, 60]))
print(f"S02 A {a:.3f} B {b:.3f} C {c:.3f}, A-C {a - c:.3f}")
pro = sorted((o for o in OCC if o["c"][0] == "2"),
             key=lambda o: o["m"])
for o in (pro[0], pro[-1]):
    print(f"전문가 {o['m']:.2f} {o['c']} {o['t']}")
