# 1장 (b) 실제 자료를 읽어 O01·O02 의 처음 값을 다시 계산하고, node 로 사이트 엔진의 split 과 맞춘다.
import json, math, os, subprocess, sys
from pathlib import Path
if not os.environ.get("AIPORT_ROOT"):
    print("사이트 소스가 없으면 ch01/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"]) / "site"
load = lambda n: json.loads((ROOT / "data" / (n + ".json")).read_text(encoding="utf-8"))
ilo, onet, obs = load("occ_ilo")["occ"], load("occ_onet")["occ"], load("occ_obs")["x"]
# O01: 직업 점수와 분위
o = next(x for x in ilo if x["c"] == "2512")
scores = [t[2] for t in o["k"]]
below = sum(1 for x in ilo if x["m"] < o["m"])
print("%s | 2025 %.2f | 2023 %.2f | 갈래 %s" % (o["t"], o["m"], o["m23"], o["g"]))
print("업무 %d개 단순 평균 %.4f, 직업 점수와 차이 %.4f" % (len(scores), sum(scores) / len(scores), abs(sum(scores) / len(scores) - o["m"])))
print("더 낮은 직업 %d / %d = %.1f%%, 같은 점수 %d개" % (below, len(ilo), below / len(ilo) * 100, sum(1 for x in ilo if x["m"] == o["m"]) - 1))
gap = [abs(sum(t[2] for t in x["k"]) / len(x["k"]) - x["m"]) for x in ilo]
print("전체 직업: 평균과 점수 차 최대 %.4f, 0.005 초과 %d개" % (max(gap), sum(g > 0.005 for g in gap)))
# O02: 중요도 비중
s = next(x for x in onet if x["c"] == "15-1252.00")
tot = sum(k[1] for k in s["k"])
h = [math.floor(k[1] / tot * 100 + 0.5) for k in s["k"]]
print("O*NET 업무 %d개, 처음 시간 비중 %s (합 %d)" % (len(h), h, sum(h)))
def split(h, a):
    t = sum(h)
    sub = sum(x * v for x, v in zip(h, a) if v is not None) / t
    aug = sum(x * (1 - v) for x, v in zip(h, a) if v is not None) / t
    return [sub, aug, 1 - sub - aug]
auto = [k[2] for k in s["k"]]
mine = split(h, auto)
print("대신 %.1f%% · 도움 %.1f%% · 관측 없음 %.1f%%" % tuple(x * 100 for x in mine))
print("사용 기록이 있는 업무 번호:", [i + 1 for i, v in enumerate(auto) if v is not None])
h2 = list(h)
h2[1] = 28
moved = split(h2, auto)
print("2번 눈금 28 -> 대신 %.1f%% · 도움 %.1f%% · 관측 없음 %.1f%%" % tuple(x * 100 for x in moved))
print("미국 직업 관측 노출 %.3f" % obs["15-1252"])
# 사이트 엔진과 대조
js = "const E=require(process.argv[1]);const q=JSON.parse(process.argv[2]);console.log(JSON.stringify(q.map(t=>E.split(t))))"
q = [[{"h": x, "a": a} for x, a in zip(hh, auto)] for hh in (h, h2)]
r = subprocess.run([os.environ.get("NODE", "node"), "-e", js, str(ROOT / "assets" / "wi-engine.js"), json.dumps(q)], capture_output=True, text=True, encoding="utf-8", check=True)
diff = max(abs(a - b) for site, py in zip(json.loads(r.stdout), (mine, moved)) for a, b in zip((site["sub"], site["aug"], site["none"]), py))
print("사이트 split 과 최대 차이 %.1e" % diff)
assert diff < 1e-12
