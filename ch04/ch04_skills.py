# 4장 (b) 실제 자료에서 상위 6개 기술을 뽑고, 연결을 바꿨을 때의 결과를 본다.
import json, os, sys
from pathlib import Path
if not os.environ.get("AIPORT_ROOT"):
    print("사이트 소스가 없으면 ch04/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"]) / "site"
load = lambda n: json.loads((ROOT / "data" / (n + ".json")).read_text(encoding="utf-8"))
onet = {o["c"]: o for o in load("occ_onet")["occ"]}
sk = load("onet_skills")
def top(code, k=6):
    v = sk["im"].get(code)
    if not v:
        return []
    rows = [(s[0], s[1], im) for s, im in zip(sk["skills"], v) if im is not None]
    return sorted(rows, key=lambda r: (-r[2], r[0]))[:k]
me = onet["15-1252.00"]
six = top(me["c"])
for i, (sid, name, im) in enumerate(six):
    a = me["k"][i % len(me["k"])][2]
    print("%d. %-28s %s 중요도 %.2f  업무 %d  %s" % (i + 1, name, sid, im, i + 1, "관측 없음" if a is None else "비중 %.3f" % a))
ties = [n for _, n, im in top(me["c"], 35) if im == six[-1][2]]
print("6번째와 중요도가 같은(%.2f) 기술 %d개: %s" % (six[-1][2], len(ties), ", ".join(ties)))
seen = [(i + 1, k[2]) for i, k in enumerate(me["k"]) if k[2] is not None]
print("사용 기록이 있는 업무:", ", ".join("%d(%.3f)" % x for x in seen))
for no, a in seen:
    hot = sum(im >= 3 and a >= 0.5 for _, _, im in six)
    keep = max(six, key=lambda r: r[2] * (1 - a))[1]
    print("여섯 기술을 모두 업무 %2d 에 연결: 해당 기술 %d개, 뽑힌 기술 %s" % (no, hot, keep))
def hot_default(code):
    o = onet[code]
    n = 0
    for i, (_, _, im) in enumerate(top(code)):
        a = o["k"][i % len(o["k"])][2]
        n += im >= 3 and a is not None and a >= 0.5
    return n
codes = [c for c in onet if c in sk["im"] and onet[c]["k"]]
res = [hot_default(c) for c in codes]
print("기술 자료가 있는 직업 %d개 / O*NET %d개" % (len(codes), len(onet)))
print("처음 연결에서 해당 기술 0개 %d개, 1개 %d개, 2개 이상 %d개" % (res.count(0), res.count(1), sum(r >= 2 for r in res)))
none_all = sum(all(onet[c]["k"][i % len(onet[c]["k"])][2] is None for i in range(len(top(c)))) for c in codes)
print("처음 연결에서 여섯 기술이 모두 관측 없음인 직업 %d개" % none_all)
