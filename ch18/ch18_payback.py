"""재교육 회수(S04)의 식을 표준 라이브러리로 다시 쓴다. 가상 값(만원)."""
import math


def total_cost(tuition=800, income=5000, lost=3):
    return tuition + income * lost / 12


def simple_years(cost, up):
    return cost / up if up > 0 else None


def discounted_years(cost, up, r):
    """cost = up * (1 - (1+r)**-N) / r 를 N 에 대해 푼 값."""
    if up <= 0:
        return None
    if r == 0:
        return cost / up
    if r * cost >= up:
        return None
    return -math.log(1 - r * cost / up) / math.log(1 + r)


def running(cost, up, r, years):
    total, path = -cost, [-cost]
    for t in range(1, years + 1):
        total += up / (1 + r) ** t
        path.append(total)
    return path


def text(x):
    return "회수 안 됨" if x is None else f"{x:.2f}년"


K = total_cost()
print(f"총비용 {K:,.0f} = 학비 800 + 잃은 소득 {K - 800:,.0f} "
      f"(몫 {(K - 800) / K:.0%})")
print("증가액   할인 없이   할인 반영(2%)")
for up in (41, 100, 200, 400, 800):
    print(f"{up:>5}   {text(simple_years(K, up)):>9}   "
          f"{text(discounted_years(K, up, 0.02)):>9}")
path = running(K, 400, 0.02, 20)
first = next(t for t, v in enumerate(path) if v >= 0)
print(f"해 단위 누적이 처음 0 이상: {first}년째 "
      f"({path[first - 1]:,.0f} -> {path[first]:,.0f})")
print(f"20년 누적 {path[20]:,.0f}")
for lost in (0, 3, 12):
    k = total_cost(lost=lost)
    print(f"무소득 {lost:>2}개월: 비용 {k:>5,.0f}, "
          f"회수 {text(discounted_years(k, 400, 0.02))}")
# 소득이 높은 사람은 같은 과정이라도 비용이 크다
for income in (3000, 5000, 9000):
    k = total_cost(income=income)
    print(f"연 소득 {income}: 비용 {k:>5,.0f}, "
          f"회수 {text(discounted_years(k, 400, 0.02))}")
