"""16장 (b): 멕시코 판 S01 이 읽는 전공 x 직업 표를 요약한다."""
import json, os, statistics, sys
from pathlib import Path
if not os.environ.get("AIPORT_ROOT"):
    print("사이트 소스가 없으면 ch16/out/ 출력을 읽는다")
    sys.exit(2)
DATA = Path(os.environ["AIPORT_ROOT"]) / "site" / "data"
ROWS = json.loads((DATA / "enoe_fos.json").read_text("utf-8"))["rows"]

def stats(row):
    o = row["o"]  # [직업 코드, 비중(%), 표본 수]
    return {"1위 직업 비중": o[0][1],
            "상위 5개 비중": sum(z[1] for z in o[:5]),
            "30명 미만 칸": sum(z[1] for z in o if z[2] < 30),
            "집중 지수": sum((z[1] / 100) ** 2 for z in o)}

S = [stats(r) for r in ROWS]
print(f"전공 {len(ROWS)}개, 표본 {sum(r['n'] for r in ROWS):,}명")
for key in S[0]:
    v = [s[key] for s in S]
    d = 3 if key == "집중 지수" else 1
    print(f"{key}: 최소 {min(v):.{d}f} / 중앙"
          f" {statistics.median(v):.{d}f} / 최대 {max(v):.{d}f}")
first = ROWS[0]
print(f"첫 전공 {first['c']}: n={first['n']:,},"
      f" 직업 {len(first['o'])}개,"
      f" 1위 {first['o'][0][0]} {first['o'][0][1]}%")
none30 = sum(all(z[2] < 30 for z in r["o"]) for r in ROWS)
print(f"30명 이상인 칸이 하나도 없는 전공 {none30}개")
print(f"전공 표본의 중앙값 "
      f"{statistics.median(r['n'] for r in ROWS):.0f}명")
