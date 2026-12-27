"""14장 (a): 옮길 때와 그대로일 때의 현재가치(가상 입력, 만원)."""
INCOME, NEW, TUITION = 5000, 5300, 800

def off(t, gap):  # t 번째 해에 소득이 빠지는 비율
    return max(0.0, min(1.0, gap / 12 - (t - 1)))

def run(gap=6, new=NEW, years=27, r=0.02):
    a, b, first = 0.0, -TUITION, None
    for t in range(1, years + 1):
        a += INCOME / (1 + r) ** t
        b += new * (1 - off(t, gap)) / (1 + r) ** t
        if first is None and b >= a:
            first = t
    return a, b, first

a, b, first = run()
wage = sum((NEW - INCOME) / 1.02 ** t for t in range(1, 28))
lost = -sum(NEW * off(t, 6) / 1.02 ** t for t in range(1, 28))
print(f"그대로 {a:,.0f}  옮김 {b:,.0f}  차이 {b - a:+,.0f}")
print(f"  임금 차 {wage:+,.0f}  공백 {lost:+,.0f}"
      f"  학비 {-TUITION:+,}  앞서는 해 {first}")
print("공백(개월)  차이(만원)  앞서는 해")
for gap in (0, 6, 12, 18, 24):
    a, b, first = run(gap)
    print(f"{gap:>8}  {b - a:>+10,.0f}  {first or '없음':>6}")
print("남은 해  차이(만원)")
for years in (7, 12, 13, 17, 27):
    a, b, _ = run(years=years)
    print(f"{years:>6}  {b - a:>+10,.0f}")
a, b, _ = run(new=INCOME)
print(f"새 임금이 지금과 같으면 {b - a:+,.0f}")
