"""학비 회수(S03)의 식을 표준 라이브러리로 다시 쓴다. 입력은 모두 가상 값(만원)."""


def cash_flows(age=19, years=4, tuition=900, without=2400, with_=3600, end=65):
    """해마다의 (나이, 현금흐름). 다니는 해는 비용, 그 뒤는 임금 차."""
    flows = []
    for t in range(1, max(1, end - age) + 1):
        f = -(tuition + without) if t <= years else with_ - without
        flows.append((age + t, f))
    return flows


def evaluate(r=0.02, years=4, **kw):
    cost = gain = running = 0.0
    breakeven = None
    for t, (age, f) in enumerate(cash_flows(years=years, **kw), 1):
        d = f / (1 + r) ** t
        if t <= years:
            cost -= d
        else:
            gain += d
        running += d
        if breakeven is None and t > years and running >= 0:
            breakeven = age
    return gain - cost, cost, gain, breakeven


def show(label, **kw):
    npv, cost, gain, be = evaluate(**kw)
    print(f"{label}: NPV {npv:,.0f}, 비용 {cost:,.0f}, "
          f"이득 {gain:,.0f}, 분기 {be}")


show("처음 값")
show("임금 차 절반", with_=3000)
show("임금 차 0", with_=2400)
show("할인율 0%", r=0.0)
show("할인율 5%", r=0.05)
show("2년 과정", years=2)
show("30세에 시작", age=30)

npv, cost, gain, be = evaluate()
tuition_pv = sum(900 / 1.02 ** t for t in range(1, 5))
print(f"비용 가운데 학비 {tuition_pv / cost:.0%}, "
      f"포기한 임금 {1 - tuition_pv / cost:.0%}")
# 임금 차는 NPV 에 정비례하므로 0 이 되는 임금 차는 한 번에 구해진다
print(f"NPV 가 0 이 되는 연 임금 차 {1200 * cost / gain:,.1f}만원")

print("손익분기 해 앞뒤의 누적(할인):")
running = 0.0
for t, (age, f) in enumerate(cash_flows(), 1):
    running += f / 1.02 ** t
    if age in (23, 24, be - 1, be):
        print(f"  {age}세  {running:>9,.0f}")
