# 엔진 식을 따로 구현해 난수로 대조하고, 일부러 틀린 식이 잡히는지 본다.
import json, math, os, random, subprocess, sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("사이트 소스가 없으면 ch31/out/ 출력을 읽는다"); sys.exit(2)
NODE = os.environ.get("NODE", "node")
JS = """const E=require(process.argv[1]),c=JSON.parse(require('fs').readFileSync(0,'utf8'));
console.log(JSON.stringify(c.map(([f,a])=>E[f](...a))))"""

def pv(Y, r, n):
    return sum(Y / (1 + r) ** t for t in range(1, n + 1))

def loss(Y, r, n, k, d):
    return sum(d * Y / (1 + r) ** t for t in range(k + 1, n + 1))

def emergency(p, T):
    return sum(max(0, p["spend"] - (p["benefit"] if t <= p["months"] else 0) - p["side"])
               for t in range(1, T + 1))

rnd = random.Random(31)
cases = []
for _ in range(100):
    Y, r, n = rnd.uniform(0, 1e5), rnd.choice([0, 0.02, 0.05]), rnd.randint(0, 40)
    cases.append(["pv", [Y, r, n]])
    cases.append(["loss", [Y, r, n, rnd.randint(0, 15), rnd.uniform(-0.3, 0.6)]])
    p = {"spend": rnd.uniform(0, 500), "benefit": rnd.uniform(0, 300),
         "months": rnd.randint(0, 12), "side": rnd.uniform(0, 100)}
    cases.append(["emergency", [p, rnd.randint(1, 24)]])
lib = Path(ROOT) / "site" / "assets" / "wi-engine.js"
run = subprocess.run([NODE, "-e", JS, str(lib)], input=json.dumps(cases),
                     capture_output=True, text=True, check=True)
got = json.loads(run.stdout)

def mismatches(funcs):
    bad = {}
    for (name, args), js in zip(cases, got):
        if not math.isclose(funcs[name](*args), js, rel_tol=1e-9, abs_tol=1e-9):
            bad[name] = bad.get(name, 0) + 1
    return bad

GOOD = {"pv": pv, "loss": loss, "emergency": emergency}
print(f"난수 {len(cases)}건, 불일치: {mismatches(GOOD) or '없음'}")
MUTANTS = {
    "pv 를 t=0 부터 센다": {"pv": lambda Y, r, n: sum(Y / (1 + r) ** t for t in range(n))},
    "감소를 k 해부터 센다": {"loss": lambda Y, r, n, k, d:
                       sum(d * Y / (1 + r) ** t for t in range(max(k, 1), n + 1))},
    "음수 부족분을 그대로 더한다": {"emergency": lambda p, T: sum(
        p["spend"] - (p["benefit"] if t <= p["months"] else 0) - p["side"]
        for t in range(1, T + 1))},
}
for label, change in MUTANTS.items():
    bad = mismatches({**GOOD, **change})
    print(f"틀린 식 [{label}] 불일치 {sum(bad.values())}/100")
zero = [c for c in cases if c[0] == "pv" and c[1][1] == 0]
print(f"그 가운데 r=0 인 pv 입력 {len(zero)}건: t=0 부터 세어도 값이 같아 못 잡는다")
ex2, ex3 = pv(83680, 0.02, 20), loss(83680, 0.02, 20, 5, 0.1)
print(f"예제 2 {ex2:,.2f} (기대 1,368,000 ±500), 차이 {ex2 - 1368000:+.2f}")
print(f"예제 3 {ex3:,.2f} (기대 97,400 ±50), 차이 {ex3 - 97400:+.2f}")
for r in (0.0, 0.02, 0.03):
    print(f"  r={r:.0%}: 예제 2 {pv(83680, r, 20):>12,.0f}  예제 3 {loss(83680, r, 20, 5, 0.1):>8,.0f}")
