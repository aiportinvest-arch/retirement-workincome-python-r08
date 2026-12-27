"""전국 직업 대분류 취업자에서 화면의 17.2%를 다시 만들고 가정의 폭을 잰다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch27/out/ 출력을 읽는다")
    sys.exit(2)
data = Path(root) / "site" / "data"
ilo = json.loads((data / "occ_ilo.json").read_text(encoding="utf-8"))["occ"]
n01 = json.loads((data / "kosis_kr.json").read_text(encoding="utf-8"))["n01"]
k = n01["k"]
g = {}
for o in ilo:
    g.setdefault(o["g"], []).append(o["m"])
ORDER = sorted(g, key=lambda x: sum(g[x]) / len(g[x]))
TOP = ORDER[-2:]
LINK = {"1": "1", "2": "23", "3": "4", "4": "5", "5": "5",
        "6": "6", "7": "7", "8": "8", "9": "9"}
total = sum(k[c] for c in LINK)
pct = {m: 0.0 for m in "1234567890"}
for c, majors in LINK.items():
    size = {m: sum(o["c"][0] == m for o in ilo) for m in majors}
    for m in majors:
        pct[m] += k[c] * size[m] / sum(size.values()) / total * 100
pct = {m: round(v * 10) / 10 for m, v in pct.items()}
print("기준", n01["prd"], "| ISCO 비중(1~9,0):", list(pct.values()),
      "| 합", round(sum(pct.values()), 1))
rows = [(pct[o["c"][0]] / sum(p["c"][0] == o["c"][0] for p in ilo), o)
        for o in ilo if pct[o["c"][0]] > 0]
w = sum(e for e, _ in rows)
share = {x: sum(e for e, o in rows if o["g"] == x) / w for x in ORDER}
for x in ORDER:
    print(f"  {x:20} {share[x]:.1%}")
hi = share[TOP[0]] + share[TOP[1]]
score = sum(e * o["m"] for e, o in rows) / w
clerk = sum(e for e, o in rows if o["g"] in TOP and o["c"][0] == "4") / w
print(f"높은 두 갈래 {hi:.1%}, 가중 점수 {score:.2f}, 그중 사무 지원 {clerk * 100:.2f}%p")

# 대분류 안 고용이 균등하지 않을 때의 양 끝: 높은 갈래 직업에 몰거나 피한다
low = high = 0.0
for m in "123456789":
    jobs = [o for o in ilo if o["c"][0] == m]
    flags = [o["g"] in TOP for o in jobs]
    low += pct[m] * all(flags)
    high += pct[m] * any(flags)
print(f"균등 가정을 버리면 높은 두 갈래는 {low / w:.1%} ~ {high / w:.1%}")
