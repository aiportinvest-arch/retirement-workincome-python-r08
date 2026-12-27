"""15장 (a): 본업과 병행의 월 소득과 변동(가상 입력, 만원)."""
import math
K = 52 / 12  # 한 달의 주 수

def mix(h1=35, h2=8, v1=0.10, v2=0.45, rho=0.2):
    a, b = h1 * 2.2 * K, h2 * 2.0 * K  # 시간당 2.2만, 2만원
    x, y = a / (a + b), b / (a + b)
    var = (x * v1) ** 2 + (y * v2) ** 2 + 2 * rho * x * v1 * y * v2
    return a + b, math.sqrt(var), y

total, sigma, share = mix()
print(f"월 {total:.1f}  변동 {sigma:.1%}  병행 비중 {share:.1%}"
      f"  나쁜 해 {total * (1 - sigma):.0f}")
print("병행시간  월소득  변동")
for h in (0, 4, 8, 12, 16, 20):
    t, s, _ = mix(h2=h)
    print(f"{h:>6}  {t:>6.0f}  {s:.1%}")
print("병행 변동:", ", ".join(
    f"{v:.0%}→{mix(v2=v)[1]:.1%}" for v in (0.10, 0.15, 0.45, 0.90)))
print("상관:", ", ".join(
    f"{r}→{mix(rho=r)[1]:.1%}" for r in (0.0, 0.2, 0.6, 1.0)))
print("변동이 가장 작은 병행 비중(변동 10%, 45%)")
for rho in (0.0, 0.2, 0.3):
    cov = rho * 0.10 * 0.45
    y = (0.01 - cov) / (0.01 + 0.45 ** 2 - 2 * cov)
    print(f"  상관 {rho}: {max(0, y):.1%}")
print("주 43시간 고정")
for h2 in (0, 8, 16, 24):
    t, s, _ = mix(h1=43 - h2, h2=h2)
    print(f"  병행 {h2:>2}시간: {t:.0f}만원, 변동 {s:.1%}")
