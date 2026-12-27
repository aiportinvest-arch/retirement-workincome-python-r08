# 2장 (b) 실제 자료로 같은 직업군 비교를 다시 만들고 문턱을 바꿔 본다. node 로 사이트 split 과 맞춘다.
import json, math, os, subprocess, sys
from pathlib import Path
if not os.environ.get("AIPORT_ROOT"):
    print("사이트 소스가 없으면 ch02/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"]) / "site"
onet = json.loads((ROOT / "data" / "occ_onet.json").read_text(encoding="utf-8"))["occ"]
def hours(o):
    s = sum(k[1] for k in o["k"])
    return [math.floor(k[1] / s * 100 + 0.5) for k in o["k"]]
def split(o):
    h = hours(o)
    t = sum(h)
    sub = sum(x * k[2] for x, k in zip(h, o["k"]) if k[2] is not None) / t
    aug = sum(x * (1 - k[2]) for x, k in zip(h, o["k"]) if k[2] is not None) / t
    return sub, aug, 1 - sub - aug
me = next(o for o in onet if o["c"] == "15-1252.00")
m = split(me)
group = [o for o in onet if o["c"] != me["c"] and o["c"][:2] == "15" and o["k"]]
print("15 직업군의 다른 직업 %d개, 내 연결 비중 %.1f%%" % (len(group), me["cov"] * 100))
print("내 값: 대신 %.1f%% 도움 %.1f%% 없음 %.1f%%" % tuple(x * 100 for x in m))
for mn in (0, 20, 30, 40, 50, 60):
    peers = sorted((split(o) for o in group if o["cov"] * 100 >= mn), key=lambda s: -s[0])
    rank = sum(1 for s in peers if s[0] > m[0]) + 1
    mid = peers[len(peers) // 2][0] if peers else m[0]
    print("문턱 %2d%%: 비교 %2d개, 순위 %2d / %2d, 가운데 %4.1f%%" % (mn, len(peers), rank, len(peers) + 1, mid * 100))
low = sorted(group, key=lambda o: o["cov"])[:len(group) // 2]
high = sorted(group, key=lambda o: o["cov"])[len(group) // 2:]
for name, part in (("연결 비중 아래 절반", low), ("연결 비중 위 절반  ", high)):
    print("%s: 평균 대신 %.1f%%" % (name, sum(split(o)[0] for o in part) / len(part) * 100))
js = "const E=require(process.argv[1]);const fs=require('fs');const q=JSON.parse(fs.readFileSync(0,'utf8'));console.log(JSON.stringify(q.map(t=>E.split(t).sub)))"
q = [[{"h": h, "a": k[2]} for h, k in zip(hours(o), o["k"])] for o in [me] + group]
r = subprocess.run([os.environ.get("NODE", "node"), "-e", js, str(ROOT / "assets" / "wi-engine.js")], input=json.dumps(q), capture_output=True, text=True, encoding="utf-8", check=True)
diff = max(abs(a - split(o)[0]) for a, o in zip(json.loads(r.stdout), [me] + group))
print("직업 %d개의 '대신' 값을 사이트 엔진과 대조, 최대 차이 %.1e" % (len(q), diff))
assert diff < 1e-12
