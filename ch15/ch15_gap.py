"""15장 (b): 기술 중요도 자료로 T06 의 차이 표를 다시 만든다."""
import json, os, statistics, sys
from pathlib import Path
if not os.environ.get("AIPORT_ROOT"):
    print("사이트 소스가 없으면 ch15/out/ 출력을 읽는다")
    sys.exit(2)
DATA = Path(os.environ["AIPORT_ROOT"]) / "site" / "data"
SK = json.loads((DATA / "onet_skills.json").read_text("utf-8"))
OCC = json.loads((DATA / "occ_onet.json").read_text("utf-8"))["occ"]

def skills(code):  # {기술 id: (중요도, 이름)}
    return {s[0]: (x, s[1]) for s, x
            in zip(SK["skills"], SK["im"].get(code, []))
            if x is not None}

def gaps(me, target, lower=0.0):
    mine = skills(me)
    top = sorted(skills(target).items(),
                 key=lambda kv: (-kv[1][0], kv[0]))[:8]
    return [(max(0, need - max(0, mine.get(i, (0,))[0] - lower)), n)
            for i, (need, n) in top]

ME = "15-1252.00"
for code, label in (("17-2061.00", "하드웨어"), ("11-3021.00", "관리자")):
    for lower in (0.0, 0.5):
        g = gaps(ME, code, lower)
        big, name = max(g)
        print(f"{label}(낮춤 {lower}): 준비 {sum(x > 0 for x, _ in g)}개,"
              f" 합 {sum(x for x, _ in g):.2f}, {name} {big:.2f}")
near = [OCC[i]["c"] for i, _ in
        next(o for o in OCC if o["c"] == ME)["n"][:12]]
tot = [sum(x for x, _ in gaps(ME, c)) for c in near if skills(c)]
print(f"이웃 {len(tot)}개 차이 합: {min(tot):.2f}"
      f" / 중앙 {statistics.median(tot):.2f} / {max(tot):.2f}")
both = [sum(x for x, _ in gaps(c, ME)) for c in near if skills(c)]
print(f"반대 방향(이웃→개발자) 중앙 {statistics.median(both):.2f}")
print(f"기술 {len(SK['skills'])}개, 값 없는 직업",
      sum(not skills(o["c"]) for o in OCC), "개")
