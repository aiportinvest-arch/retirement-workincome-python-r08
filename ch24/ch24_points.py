"""상관·기울기·순위 상관을 표준 라이브러리로 다시 쓰고 작은 표본의 흔들림을 본다(가상 값)."""
import math

def corr(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    a = sum((u - mx) * (v - my) for u, v in zip(x, y))
    b = sum((u - mx) ** 2 for u in x)
    c = sum((v - my) ** 2 for v in y)
    return a / math.sqrt(b * c) if b and c else None

def slope(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    b = sum((u - mx) ** 2 for u in x)
    return sum((u - mx) * (v - my) for u, v in zip(x, y)) / b

def ranks(a):
    s = sorted(a)
    return [s.index(v) + (s.count(v) + 1) / 2 for v in a]

# 직업 여섯 개의 가상 (점수, 변화%)
x = [0.10, 0.20, 0.30, 0.40, 0.50, 0.60]
y = [2.0, 1.0, 1.5, -0.5, -1.0, -2.0]
print(f"상관 {corr(x, y):+.2f}, 기울기 {slope(x, y):+.2f}%/점, "
      f"순위 상관 {corr(ranks(x), ranks(y)):+.2f}")

print("\n[한 점씩 빼기]")
for i in range(len(x)):
    xs = x[:i] + x[i + 1:]
    ys = y[:i] + y[i + 1:]
    print(f"  {i + 1}번 제외: 상관 {corr(xs, ys):+.2f}, 기울기 {slope(xs, ys):+.2f}")

print("\n[첫 점의 값만 바꾸기]")
for v in (2.0, -2.0, -6.0, -10.0):
    z = [v] + y[1:]
    print(f"  {v:+5.1f}%: 상관 {corr(x, z):+.2f}, 순위 상관 "
          f"{corr(ranks(x), ranks(z)):+.2f}")
