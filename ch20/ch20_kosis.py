"""M01 이 곁에 놓는 KOSIS 평균을 읽고, 예시 분위 값과 견준다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch20/out/ 출력을 읽는다")
    sys.exit(2)
m01 = json.loads((Path(root) / "site/data/kosis_kr.json")
                 .read_text(encoding="utf-8"))["m01"]
PTS = [(10, 2600), (25, 3600), (50, 4800), (75, 6200), (90, 8200)]


def percentile_of(v):
    if v <= PTS[0][1]:
        return PTS[0][0]
    for (p0, a), (p1, b) in zip(PTS, PTS[1:]):
        if v <= b:
            return p0 + (p1 - p0) * (v - a) / (b - a)
    return PTS[-1][0]


def yearly(cell):
    return cell[0] * 12 / 10   # 월 임금(천원) -> 연 임금(만원)


print(f"자료 연도 {m01['prd']}, 직종 {len(m01['occ'])}개(전직종 포함)")
print("직종: 35~39세 연 임금(만원), 예시 분위 값에서의 위치")
for o in m01["occ"]:
    cell = o["a"]["35~39"]
    y = yearly(cell)
    print(f"  {o['n']}: {y:,.0f} -> {percentile_of(y):.0f}분위, "
          f"근로자 {cell[1]:,.0f}명")
pro = next(o for o in m01["occ"] if o["c"] == "2")
ages = [(a, yearly(c)) for a, c in pro["a"].items()
        if a != "전체" and c[0] is not None]
print("전문가 및 관련종사자, 연령별:",
      ", ".join(f"{a} {y:,.0f}" for a, y in ages))
