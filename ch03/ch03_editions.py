# 3장 (b) 실제 자료의 두 판 순위 상관·큰 차이·미국 두 측정을 계산하고, node 의 사이트 순위 상관과 맞춘다.
import json, os, subprocess, sys
from pathlib import Path
if not os.environ.get("AIPORT_ROOT"):
    print("사이트 소스가 없으면 ch03/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"]) / "site"
load = lambda n: json.loads((ROOT / "data" / (n + ".json")).read_text(encoding="utf-8"))
ilo, onet, obs = load("occ_ilo")["occ"], load("occ_onet")["occ"], load("occ_obs")["x"]
js = "const E=require(process.argv[1]);const q=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(q.map(p=>E.spearman(p[0],p[1]))))"
def spearman(pairs):
    r = subprocess.run([os.environ.get("NODE", "node"), "-e", js, str(ROOT / "assets" / "wi-engine.js")], input=json.dumps(pairs), capture_output=True, text=True, encoding="utf-8", check=True)
    return json.loads(r.stdout)
both = [o for o in ilo if o["m23"] is not None]
x, y = [o["m23"] for o in both], [o["m"] for o in both]
seen, cov, ex = set(), [], []
for o in onet:
    k = o["c"][:7]
    if k in obs and k not in seen and o["cov"]:
        seen.add(k)
        cov.append(o["cov"])
        ex.append(obs[k])
rho, us = spearman([[x, y], [cov, ex]])
print("두 판 모두 점수가 있는 직업 %d개, 순위 상관 %.4f" % (len(both), rho))
for g in (0.02, 0.1, 0.2):
    big = [o for o in both if abs(o["m"] - o["m23"]) >= g]
    up = sum(o["m"] > o["m23"] for o in big)
    print("차이 %.2f 이상 %3d개 (오른 것 %3d, 내린 것 %3d)" % (g, len(big), up, len(big) - up))
edge = [o["c"] for o in both if round(abs(o["m"] - o["m23"]), 4) >= 0.1 and abs(o["m"] - o["m23"]) < 0.1]
print("반올림하면 0.10 인데 빠지는 직업:", edge)
print("평균 점수 2023 %.3f -> 2025 %.3f" % (sum(x) / len(x), sum(y) / len(y)))
top = max(both, key=lambda o: abs(o["m"] - o["m23"]))
print("가장 크게 달라진 직업 %s %s %.2f -> %.2f" % (top["c"], top["t"], top["m23"], top["m"]))
print("미국 직업 %d개(6자리), 연결 비중 대 관측 노출 순위 상관 %.4f" % (len(cov), us))
print("관측 노출 0 인 직업 %d개 / %d" % (sum(v == 0 for v in ex), len(ex)))
pos = [(a, b) for a, b in zip(cov, ex) if b > 0]
print("관측 노출이 0 이 아닌 %d개만: 순위 상관 %.4f" % (len(pos), spearman([[[a for a, _ in pos], [b for _, b in pos]]])[0]))
for t in (0.3, 0.4, 0.5, 0.6):
    print("점수 %.1f 이상 %3d개 / %d" % (t, sum(o["m"] >= t for o in ilo), len(ilo)))
tasks = [k for o in onet for k in o["k"]]
print("O*NET 업무 %d개 가운데 사용 기록 있음 %d개 (%.1f%%)" % (len(tasks), sum(k[2] is not None for k in tasks), sum(k[2] is not None for k in tasks) / len(tasks) * 100))
