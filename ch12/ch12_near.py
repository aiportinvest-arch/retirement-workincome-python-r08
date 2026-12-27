"""12장 (b): 자료의 이웃 목록으로 T01 의 표를 다시 만든다."""
import json, os, statistics, sys
from pathlib import Path
if not os.environ.get("AIPORT_ROOT"):
    print("사이트 소스가 없으면 ch12/out/ 출력을 읽는다")
    sys.exit(2)
DATA = Path(os.environ["AIPORT_ROOT"]) / "site" / "data"
OCC = json.loads((DATA / "occ_onet.json").read_text("utf-8"))["occ"]
BY = {o["c"]: o for o in OCC}

def sub(o):  # 중요도를 시간 비중으로 삼아 '대신' 합
    imp = [k[1] for k in o["k"]]
    h = [int(100 * w / sum(imp) + 0.5) for w in imp]
    return sum(a * (k[2] or 0) for a, k in zip(h, o["k"])) / sum(h)

for code in ("15-1252.00", "29-1141.00"):
    me = BY[code]
    for n in (12, 30):
        near = [(OCC[i], s) for i, s in me["n"][:n]]
        low = sum((sub(o) if o["cov"] > 0 else 0) < sub(me)
                  for o, _ in near)
        print(f"{me['t']} n={n}: 첫 {near[0][1]:.3f}"
              f" 평균 {sum(s for _, s in near) / n:.3f}")
        print(f"  '대신' {sub(me):.1%}, 낮은 후보 {low}/{n},"
              f" 관측 0인 이웃 {sum(o['cov'] == 0 for o, _ in near)}")
top = [o["n"][0][1] for o in OCC]
print(f"직업 {len(OCC)}개, 1위 유사도 중앙값"
      f" {statistics.median(top):.3f}, 0.5 미만 "
      f"{sum(t < 0.5 for t in top)}개")
print(f"30위 유사도 중앙값"
      f" {statistics.median(o['n'][-1][1] for o in OCC):.3f}")
print(f"관측 비율 0인 직업 {sum(o['cov'] == 0 for o in OCC)}개")
blank = sum(o["cov"] > 0 and all(k[2] is None for k in o["k"])
            for o in OCC)
print(f"비율은 있는데 12개 업무에 기록이 없는 직업 {blank}개")
nurse = BY["29-1141.00"]
used = sum(k[2] is not None for k in nurse["k"])
print(f"간호사: 비율 {nurse['cov']:.3f}, 12개 중 기록 {used}개")
first = [o["n"][0][0] for o in OCC]
mutual = sum(first[j] == i for i, j in enumerate(first))
print(f"서로가 서로의 1위인 직업 {mutual}개")
