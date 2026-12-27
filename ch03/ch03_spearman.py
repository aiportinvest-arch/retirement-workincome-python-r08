# 3장 (a) 동순위 평균을 쓰는 순위 상관을 다시 쓰고, 순위 상관이 무엇에 둔감한지 본다. 점수는 가상이다.
import math
def ranks(a):
    order = sorted(range(len(a)), key=lambda i: a[i])
    r = [0.0] * len(a)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and a[order[j + 1]] == a[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def corr(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    a = sum((p - mx) * (q - my) for p, q in zip(x, y))
    b = sum((p - mx) ** 2 for p in x)
    c = sum((q - my) ** 2 for q in y)
    return a / math.sqrt(b * c)
old = [0.10, 0.20, 0.20, 0.30, 0.40, 0.65]
new = [0.15, 0.25, 0.30, 0.45, 0.50, 0.55]
print("옛 판 순위:", ranks(old))
print("새 판 순위:", ranks(new))
print("점수 상관(피어슨) %.4f, 순위 상관 %.4f" % (corr(old, new), corr(ranks(old), ranks(new))))
shift = [v * 0.5 + 0.3 for v in old]
curve = [v ** 3 for v in old]
print("눈금을 옮기고 줄임 : 순위 상관 %.4f" % corr(ranks(old), ranks(shift)))
print("눈금을 세제곱      : 피어슨 %.4f, 순위 상관 %.4f" % (corr(old, curve), corr(ranks(old), ranks(curve))))
zero = [r - 1 for r in ranks(old)]
print("순위를 0부터 세도 같은가: %s" % (abs(corr(zero, ranks(new)) - corr(ranks(old), ranks(new))) < 1e-12))
# 문턱 '0.10 이상 달라짐'과 부동소수점
for a, b in ((0.65, 0.55), (0.38, 0.28), (0.41, 0.31), (0.30, 0.40), (0.34, 0.44)):
    d = abs(b - a)
    print("%.2f→%.2f 차이 %.17f  >=0.10: %-5s 반올림 뒤: %s" % (a, b, d, d >= 0.1, round(d, 2) >= 0.1))
