"""S06 의 집계를 자료 파일만으로 다시 하고 정렬 규칙을 바꿔 본다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch19/out/ 출력을 읽는다")
    sys.exit(2)
data = Path(root) / "site" / "data"
sk = json.loads((data / "onet_skills.json").read_text(encoding="utf-8"))
occ = json.loads((data / "occ_onet.json").read_text(encoding="utf-8"))["occ"]
names = [s[1] for s in sk["skills"]]
code = "15-1252.00"
me = next(o for o in occ if o["c"] == code)
cands = [occ[j] for j, _ in me["n"][:3]]


def levels(c):
    row = sk["im"].get(c)
    return {} if row is None else {
        n: v for n, v in zip(names, row) if v is not None}


def collect(cur, others):
    mine, agg = levels(cur), {}
    for o in others:
        for name, im in levels(o["c"]).items():
            gap = max(0, im - mine.get(name, 0))
            if gap > 0:
                e = agg.setdefault(name, [0, 0.0])
                e[0] += 1
                e[1] += gap
    return agg


agg = collect(code, cands)
print("후보:", " / ".join(o["t"] for o in cands))
print(f"기술 {len(names)}개, 차이 있는 기술 {len(agg)}개")
for k in (3, 2, 1):
    print(f"  후보 {k}곳에서 차이: {sum(1 for e in agg.values() if e[0] == k)}개")
by_count = sorted(agg.items(), key=lambda z: (-z[1][0], -z[1][1]))
by_sum = sorted(agg.items(), key=lambda z: -z[1][1])
print("(곳 수, 합) 정렬:", [n for n, _ in by_count[:4]])
print("합만으로 정렬:   ", [n for n, _ in by_sum[:4]])
top_a = {n for n, _ in by_count[:12]}
top_b = {n for n, _ in by_sum[:12]}
print(f"상위 12개 가운데 겹치는 것 {len(top_a & top_b)}개, "
      f"합만 정렬에만 있는 것 {sorted(top_b - top_a)}")
lead, (k, s) = by_count[0]
print(f"1위 {lead}: 지금 {levels(code)[lead]}, 후보 "
      f"{[levels(o['c'])[lead] for o in cands]}, 합 {s:.2f}")
missing = [o for o in occ if o["c"] not in sk["im"]]
print(f"O*NET 직업 {len(occ)}개 가운데 기술 값이 없는 직업 {len(missing)}개")
empty = collect(missing[0]["c"], cands)
print(f"지금 직업이 그중 하나면 차이 있는 기술 {len(empty)}개, "
      f"두 곳 이상 {sum(1 for e in empty.values() if e[0] >= 2)}개")
# 차이가 큰 것과 요구 수준이 높은 것은 다르다
for name, (k, s) in by_count[:4]:
    lv = [levels(o["c"]).get(name, 0) for o in cands]
    print(f"  {name}: 후보 평균 중요도 {sum(lv) / 3:.2f}, 차이 합 {s:.2f}")
mine = levels(code)
for cut in (0.0, 0.25, 0.5):
    n = sum(1 for name in names
            if sum(1 for o in cands
                   if levels(o["c"]).get(name, 0) - mine.get(name, 0) > cut) >= 2)
    print(f"차이가 {cut} 보다 큰 곳이 두 곳 이상인 기술 {n}개")
