"""11장: 건강검진 한 장의 세 값을 한 함수로 다시 계산한다(가상 가구 셋)."""
import math
def runway(savings, spend, benefit, months, side=0):
    bal = savings
    for t in range(1, 601):
        gap = spend - (benefit if t <= months else 0) - side
        if bal - gap < 0 and gap > 0:
            return t - 1 + bal / gap
        bal -= gap
    return None
def lost(income, r, n, d, k=5):
    return sum(d * income / (1 + r) ** t for t in range(k + 1, n + 1))
def payback(tuition, income, idle, up, r):
    cost = tuition + income * idle / 12
    if up <= 0:
        return cost, None, None
    if r == 0:
        return cost, cost / up, cost / up
    disc = -math.log(1 - r * cost / up) / math.log(1 + r) if r * cost < up else None
    return cost, cost / up, disc
def years(x):
    return "회수 안 됨" if x is None else f"{x:.3f}년"
def check(name, savings, spend, income, n, d=0.1, up=400):
    m = runway(savings, spend, 180, 6)
    cost, simple, disc = payback(800, income, 3, up, 0.02)
    print(f"[{name}] 버티기 {'소진 없음' if m is None else f'{m:.2f}개월'}"
          f" / 소득 차이 -{lost(income, 0.02, n, d):,.0f}만원 / 회수 {years(simple)}, 할인 {years(disc)}")
def main():
    check("처음 값", 2000, 260, 5000, 27)
    check("저축 두 배", 4000, 260, 5000, 27)
    check("은퇴까지 10년", 2000, 260, 5000, 10)
    print("\n마친 뒤 연 증가액별 회수(비용 2,050만원)")
    for up in (600, 400, 300, 200, 100, 50, 41):
        _, simple, disc = payback(800, 5000, 3, up, 0.02)
        print(f"{up:>4}  할인 없이 {years(simple):>9}  할인 {years(disc)}")
    print(f"\n할인 회수가 가능한 증가액의 하한 rK = {0.02 * 2050:.0f}만원")
    print(f"5.125 를 둘째 자리로: {5.125:.2f}")
if __name__ == "__main__":
    main()
