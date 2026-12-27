"""KOSIS 직업×연령 자료로 M03 의 지수를 다시 구하고 전체와 견준다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch21/out/ 출력을 읽는다")
    sys.exit(2)
m03 = json.loads((Path(root) / "site/data/kosis_kr.json")
                 .read_text(encoding="utf-8"))["m03"]
occ = {o["c"]: o for o in m03["occ"]}
AGE = ("청년", "중간", "고령")


def index(row):
    if row[0] is None or row[0] == 0 or row[-1] is None:
        return None
    return row[-1] / row[0] * 100


print("시점:", ", ".join(m03["prd"]))
for code in ("0", "2", "22", "23", "41", "91"):
    o = occ[code]
    ix = " / ".join(f"{a} {index(r):.1f}" for a, r in zip(AGE, o["y"]))
    print(f"{code:>2} {o['n']}: {ix}")
for code in ("0", "22"):
    y = occ[code]["y"]
    share = [y[0][t] / sum(r[t] for r in y) for t in (0, 4)]
    print(f"{code} 청년층 몫 {share[0]:.1%} -> {share[1]:.1%}")
young = [(c, index(o["y"][0])) for c, o in occ.items() if len(c) == 2]
ok = sorted((v, c) for c, v in young if v is not None)
print(f"중분류 {len(young)}개 가운데 청년층 지수를 낼 수 있는 것 {len(ok)}개, "
      f"100 아래 {sum(1 for v, _ in ok if v < 100)}개")
print(f"가장 낮음 {occ[ok[0][1]]['n']} {ok[0][0]:.1f}")
print(f"가장 높음 {occ[ok[-1][1]]['n']} {ok[-1][0]:.1f}")
blank = [o for o in m03["occ"]
         if any(v is None for r in o["y"] for v in r)]
for o in blank:
    print(f"빈 칸: {o['c']} {o['n']} 청년층 {o['y'][0]}")
