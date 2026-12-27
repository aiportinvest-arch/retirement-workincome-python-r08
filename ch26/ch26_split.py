"""일대다 연결의 가중을 바꾸면 결과가 얼마나 달라지는지 실제 자료로 본다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch26/out/ 출력을 읽는다")
    sys.exit(2)
data = Path(root) / "site" / "data"
ilo = json.loads((data / "occ_ilo.json").read_text(encoding="utf-8"))["occ"]
k = json.loads((data / "kosis_kr.json").read_text(encoding="utf-8"))["n01"]["k"]
g = {}
for o in ilo:
    g.setdefault(o["g"], []).append(o["m"])
TOP = sorted(g, key=lambda x: sum(g[x]) / len(g[x]))[-2:]


def jobs(major):
    return [o for o in ilo if o["c"][0] == major]


def high(major):
    return sum(o["g"] in TOP for o in jobs(major)) / len(jobs(major))


def mean(major):
    return sum(o["m"] for o in jobs(major)) / len(jobs(major))


# 한국 대분류 -> ISCO 대분류. 2번 칸만 둘로 갈라진다.
ONE = {"1": "1", "3": "4", "4": "5", "5": "5", "6": "6",
       "7": "7", "8": "8", "9": "9"}
total = sum(k[c] for c in "123456789")


def national(share_to_isco2):
    hi = sum(k[c] * high(i) for c, i in ONE.items())
    sc = sum(k[c] * mean(i) for c, i in ONE.items())
    for i, w in (("2", share_to_isco2), ("3", 1 - share_to_isco2)):
        hi += k["2"] * w * high(i)
        sc += k["2"] * w * mean(i)
    return hi / total, sc / total


n2, n3 = len(jobs("2")), len(jobs("3"))
print(f"ISCO 2 직업 {n2}개(높은 갈래 {high('2'):.1%}), "
      f"ISCO 3 직업 {n3}개(높은 갈래 {high('3'):.1%})")
print(f"전문가 칸 {k['2']}천명 = 전체의 {k['2'] / total:.1%}")
for label, w in (("직업 수 비율(화면)", n2 / (n2 + n3)), ("절반씩", 0.5),
                 ("전부 ISCO 2", 1.0), ("전부 ISCO 3", 0.0)):
    hi, sc = national(w)
    print(f"  {label:14} 높은 두 갈래 {hi:.1%}, 가중 점수 {sc:.3f}")
