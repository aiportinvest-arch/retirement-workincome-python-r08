"""분위 보간(M01)과 실질 임금(M02)을 다시 쓴다. 분위 값은 가상 값(만원)."""

PTS = [(10, 2600), (25, 3600), (50, 4800), (75, 6200), (90, 8200)]


def percentile_of(pts, v):
    if v <= pts[0][1]:
        return pts[0][0]
    for (p0, a), (p1, b) in zip(pts, pts[1:]):
        if v <= b:
            return p0 + (p1 - p0) * (v - a) / (b - a) if b > a else p1
    return pts[-1][0]


for income in (2000, 2600, 3600, 5000, 6200, 8200, 9000):
    print(f"임금 {income}: {percentile_of(PTS, income):.1f}분위")
for k in (0.9, 1.1):
    scaled = [(p, x * k) for p, x in PTS]
    print(f"분위 값 x{k}: 임금 5000 은 {percentile_of(scaled, 5000):.1f}분위")
# 25분위 칸에 7000 을 잘못 넣으면: 화면은 값만 다시 정렬해서 쓴다
wrong = [2600, 7000, 4800, 6200, 8200]
resorted = list(zip((10, 25, 50, 75, 90), sorted(wrong)))
print("잘못 넣은 값 정렬 뒤:", [x for _, x in resorted],
      f"-> {percentile_of(resorted, 5000):.1f}분위")


def real_path(income, wage, price, years):
    return [income * ((1 + wage) / (1 + price)) ** t for t in range(years + 1)]


for wage, price in ((0.04, 0.03), (0.03, 0.03), (0.02, 0.05)):
    real = real_path(5000, wage, price, 10)
    print(f"명목 {wage:.0%} 물가 {price:.0%}: 10년 뒤 실질 {real[-1]:,.0f} "
          f"({real[-1] / 5000 - 1:+.1%}), 해마다 "
          f"{(1 + wage) / (1 + price) - 1:+.2%}")
