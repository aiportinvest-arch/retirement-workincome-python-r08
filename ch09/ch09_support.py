"""9장: 상한이 걸린 지원금, 대기 기간, 빠진 연금 적립을 다시 계산한다(가상 입력)."""
def monthly_support(annual, rate, cap):
    raw = annual / 12 * rate
    return raw, (min(raw, cap) if cap > 0 else raw)
def runway(savings, spend, benefit=0, months=0, wait=0, horizon=600):
    bal, low = savings, savings
    for t in range(1, horizon + 1):
        gap = spend - (benefit if wait < t <= wait + months else 0)
        if bal - gap < 0 and gap > 0:
            return t - 1 + bal / gap, low
        bal -= gap
        if t <= wait + months:
            low = min(low, bal)
    return None, low
def pension_loss(gap, rate, wage, g, years):
    """공백 m 번째 달의 적립금이 은퇴까지 (1+g) 로 불어난 값의 합."""
    return sum(rate * wage * (1 + g) ** max(0, years - m / 12) for m in range(1, gap + 1))
def main():
    income, spend, savings = 5000, 260, 2000
    print("상한(0=없음)  월 지원  5개월 총액  버티는 기간")
    for cap in (0, 250, 200, 150, 100):
        raw, u = monthly_support(income, 0.6, cap)
        m, _ = runway(savings, spend, u, 5)
        print(f"{cap:>6}  {u:>8.1f}  {u * 5:>9,.0f}  {m:>8.2f}개월")

    print("\n대기 개월  버티는 기간  지급이 끝나는 달까지의 최저 잔액")
    for wait in (0, 1, 3, 6):
        m, low = runway(savings, spend, 200, 5, wait)
        print(f"{wait:>6}  {m:>8.2f}개월  {low:>8,.0f}")

    m, _ = runway(savings + 1000, spend, 200, 5)
    print(f"\n한 번에 1,000만원을 더 받으면 {m:.2f}개월")

    wage = income / 12
    print(f"\n12개월 공백, 적립률 8.5%, 빠지는 원금 {12 * 0.085 * wage:,.0f}만원")
    print("수익률  은퇴까지 27년  은퇴까지 5년")
    for g in (0.0, 0.01, 0.03, 0.05):
        a, b = (pension_loss(12, 0.085, wage, g, y) for y in (27, 5))
        print(f"{g:>5.0%}  {a:>10,.0f}  {b:>10,.0f}")
if __name__ == "__main__":
    main()
