"""10장: 저축 목표까지 걸리는 달과 소득원 분산을 다시 계산한다(가상 입력)."""
import math
def months_to(target, now, save):
    if target <= now:
        return 0
    return (target - now) / save if save > 0 else None
def sigma(amounts, vols, rho):
    total = sum(amounts)
    w = [a / total for a in amounts]
    var = sum(w[i] * w[j] * vols[i] * vols[j] * (1 if i == j else rho)
              for i in range(len(w)) for j in range(len(w)))
    return math.sqrt(max(var, 0))
def main():
    target, now, month_pay = 12 * 260, 2000, 5000 / 12
    print("저축률  월 저축  목표까지")
    for s in (0, 5, 10, 15, 20, 30):
        n = months_to(target, now, month_pay * s / 100)
        print(f"{s:>5}%  {month_pay * s / 100:>6.1f}  " + ("도달 없음" if n is None else f"{n:.1f}개월"))
    n = months_to(12 * 234, now, (month_pay * 10 / 100) + 26)
    print(f"지출을 10% 줄여 그만큼 더 모으면: {n:.1f}개월")

    vols = (0.15, 0.40, 0.10)
    base = (350, 50, 20)
    w = [a / sum(base) for a in base]
    print("\n비중 " + " / ".join(f"{x:.3f}" for x in w))
    for i in range(3):
        for j in range(i, 3):
            v = w[i] * w[j] * vols[i] * vols[j] * (1 if i == j else 0.3 * 2)
            print(f"  분산 항 ({i},{j}) = {v:.6f}")
    print(f"전체 변동 {sigma(base, vols, 0.3):.2%}")

    print("\n부업 월 금액(합 420 유지)  변동(상관 0.3)  변동(상관 1)")
    for side in (0, 20, 50, 100, 150, 200):
        a = (400 - side, side, 20)
        print(f"{side:>6}  {sigma(a, vols, 0.3):>12.2%}  {sigma(a, vols, 1):>12.2%}")

    best = min(range(0, 401), key=lambda x: sigma((400 - x, x, 20), vols, 0.3))
    print(f"상관 0.3 에서 변동이 가장 작은 부업 금액: {best}")
if __name__ == "__main__":
    main()
