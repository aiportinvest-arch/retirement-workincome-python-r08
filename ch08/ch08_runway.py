"""8장: 달마다 잔액을 빼 가며 버티는 기간과 비상자금을 다시 계산한다(가상 입력)."""
def support(t, benefit, months, wait=0):
    return benefit if wait < t <= wait + months else 0
def runway(savings, spend, benefit=0, months=0, side=0, horizon=600):
    """잔액이 처음 0 아래로 내려가는 시점(개월). 끝까지 남으면 None."""
    bal = savings
    for t in range(1, horizon + 1):
        gap = spend - support(t, benefit, months) - side
        if bal - gap < 0 and gap > 0:
            return t - 1 + bal / gap
        bal -= gap
    return None
def emergency(spend, T, benefit=0, months=0, side=0):
    return sum(max(0, spend - support(t, benefit, months) - side) for t in range(1, T + 1))
def show(m):
    return "소진 없음" if m is None else f"{m:.2f}개월"
def main():
    savings, spend, benefit, months = 2000, 260, 180, 6  # 만원, 가상 가구
    print("달  지원  부족액  잔액")
    bal = savings
    for t in range(1, 13):
        u = support(t, benefit, months)
        bal -= spend - u
        if t in (1, 6, 7, 11, 12):
            print(f"{t:>2}  {u:>4}  {spend - u:>5}  {bal:>6,}")

    base = runway(savings, spend, benefit, months)
    print(f"\n버티는 기간 {show(base)}, 지원 없으면 {show(runway(savings, spend))}")
    print(f"식으로: 6 + (2000 - 6 x 80) / 260 = {6 + (2000 - 6 * 80) / 260:.2f}")

    print("\n[바꿔 보기]")
    for label, kw in (("지출 10% 증가", dict(spend=spend * 1.1)),
                      ("지출 10% 감소", dict(spend=spend * 0.9)),
                      ("지원 3개월", dict(months=3)),
                      ("부수입 80", dict(side=80)),
                      ("부수입 260", dict(side=260))):
        args = dict(savings=savings, spend=spend, benefit=benefit, months=months)
        args.update(kw)
        print(f"{label}: {show(runway(**args))}")

    print("\n공백 개월  필요 금액  부족분")
    for T in (3, 6, 9, 12, 24):
        need = emergency(spend, T, benefit, months)
        print(f"{T:>6}  {need:>9,}  {max(0, need - savings):>7,}")
if __name__ == "__main__":
    main()
