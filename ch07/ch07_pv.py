"""7장: 소득의 현재가치와 '몇 년 뒤 감소'를 표준 라이브러리만으로 다시 쓴다(가상 입력)."""
def pv(income, r, n, g=0.0):
    """해마다 g 로 오르는 소득 n 년치를 할인율 r 로 지금 가치에 옮긴다."""
    return sum(income * (1 + g) ** (t - 1) / (1 + r) ** t for t in range(1, n + 1))
def loss(income, r, n, k, d, g=0.0):
    """k 년이 지난 뒤(k+1 년째)부터 소득이 비율 d 만큼 줄 때 빠지는 현재가치."""
    return sum(d * income * (1 + g) ** (t - 1) / (1 + r) ** t for t in range(k + 1, n + 1))
def pv_closed(income, r, n):
    """성장률이 0 일 때만 쓰는 연금 현가식."""
    return income * n if r == 0 else income * (1 - (1 + r) ** -n) / r
def main():
    income, r, n = 5000, 0.02, 27  # 가상 가구: 35세, 62세 은퇴
    base = pv(income, r, n)
    print(f"그대로 {base:,.0f}만원 (닫힌 식 {pv_closed(income, r, n):,.0f}만원)")

    print("\n[시작하는 해 x 줄어드는 비율] 빠지는 금액, 만원")
    cuts = (0.1, 0.2, 0.3)
    print("몇 년 뒤" + "".join(f"{int(d * 100):>9}%" for d in cuts))
    for k in (0, 5, 10, 15, 20):
        print(f"{k:>7}" + "".join(f"{loss(income, r, n, k, d):>10,.0f}" for d in cuts))

    print("\n[할인율] 그대로 / 5년 뒤 10% 감소분 / 감소분의 비율")
    for rate in (0.0, 0.015, 0.02, 0.04):
        b, x = pv(income, rate, n), loss(income, rate, n, 5, 0.1)
        print(f"r={rate:.3f}  {b:>9,.0f}  {x:>7,.0f}  {x / b:.1%}")

    # 닫힌 식의 차로 감소분을 구하는 지름길은 성장률이 0 일 때만 맞다
    short = 0.1 * (pv_closed(income, r, n) - pv_closed(income, r, 5))
    print(f"\n지름길 d x (PV(n) - PV(k)), g=0   : {short:,.0f}")
    print(f"해마다 더한 값, g=0               : {loss(income, r, n, 5, 0.1):,.0f}")
    print(f"해마다 더한 값, g=+0.01           : {loss(income, r, n, 5, 0.1, 0.01):,.0f}")
if __name__ == "__main__":
    main()
