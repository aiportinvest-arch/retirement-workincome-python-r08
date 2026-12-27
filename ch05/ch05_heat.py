# 5장 (b) 실제 자료로 열지도와 평균·범위를 다시 만들고 두 판을 견준다.
import json, os, sys
from pathlib import Path
if not os.environ.get("AIPORT_ROOT"):
    print("사이트 소스가 없으면 ch05/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"]) / "site"
ilo = json.loads((ROOT / "data" / "occ_ilo.json").read_text(encoding="utf-8"))["occ"]
BANDS = [(0, 0.2), (0.2, 0.3), (0.3, 0.4), (0.4, 0.5), (0.5, 1.01)]
mean = lambda xs: sum(xs) / len(xs)
def rows(width, key="m", only=""):
    out = {}
    for o in ilo:
        if o["c"].startswith(only) and o[key] is not None:
            out.setdefault(o["c"][:width], []).append(o[key])
    return dict(sorted(out.items()))
one = rows(1)
print("묶음 직업 평균  범위       <.2  .2-.3 .3-.4 .4-.5 >=.5")
for k, xs in one.items():
    sh = [round(sum(a <= x < b for x in xs) / len(xs) * 100) for a, b in BANDS]
    print("%s   %3d  %.3f %.2f~%.2f " % (k, len(xs), mean(xs), min(xs), max(xs)) + " ".join("%4d%%" % s for s in sh))
old = rows(1, "m23")
order = lambda d: [k for k in sorted(d, key=lambda k: -mean(d[k]))]
print("평균 순서 2025:", " ".join(order(one)))
print("평균 순서 2023:", " ".join(order(old)))
for k in ("2", "4"):
    print("묶음 %s 평균 2023 %.3f -> 2025 %.3f, 0.5 이상 %d -> %d개" % (k, mean(old[k]), mean(one[k]), sum(x >= 0.5 for x in old[k]), sum(x >= 0.5 for x in one[k])))
two = rows(2, only="2")
print("전문가(2) 안의 중분류:")
for k, xs in sorted(two.items(), key=lambda kv: -mean(kv[1])):
    print("  %s 직업 %2d 평균 %.3f 범위 %.2f~%.2f" % (k, len(xs), mean(xs), min(xs), max(xs)))
small = {k: len(v) for k, v in rows(2).items() if len(v) <= 3}
print("중분류 %d개 가운데 직업 3개 이하 %d개" % (len(rows(2)), len(small)))
# 묶음 안 흩어짐 대 묶음 사이 흩어짐
allm = mean([o["m"] for o in ilo])
total = sum((o["m"] - allm) ** 2 for o in ilo)
between = sum(len(xs) * (mean(xs) - allm) ** 2 for xs in one.values())
print("점수의 흩어짐 가운데 대분류 사이가 설명하는 몫 %.1f%%" % (between / total * 100))
