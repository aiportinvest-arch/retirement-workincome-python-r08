# 2장 (a) '대신·도움·관측 없음'에서 읽을 수 있는 범위를 손으로 따라간다. 직업 값은 모두 가상이다.
def view(sub, aug, none):
    seen = sub + aug
    return {
        "low": sub,                      # 관측 없는 시간은 대신이 0
        "high": sub + none,              # 관측 없는 시간이 모두 대신
        "seen": sub / seen if seen else None,  # 관측된 시간 안에서의 대신 몫
    }
jobs = {
    "직업 가": (0.10, 0.23, 0.67),
    "직업 나": (0.18, 0.12, 0.70),
    "직업 다": (0.22, 0.43, 0.35),
    "직업 라": (0.05, 0.02, 0.93),
}
for name, v in jobs.items():
    r = view(*v)
    print("%s: 대신 %2d%% 도움 %2d%% 없음 %2d%% | 범위 %2.0f~%2.0f%% | 관측 안 대신 몫 %4.1f%%" % (
        name, *[round(x * 100) for x in v], r["low"] * 100, r["high"] * 100, r["seen"] * 100))
def order(key):
    return [n for n, v in sorted(jobs.items(), key=lambda kv: -key(*kv[1]))]
print("대신 비중 순    :", " > ".join(order(lambda s, a, n: s)))
print("관측 안 몫 순   :", " > ".join(order(lambda s, a, n: s / (s + a))))
print("상한 순         :", " > ".join(order(lambda s, a, n: s + n)))
def above(x, y):
    """x 의 최솟값이 y 의 최댓값보다 크면 가정과 무관하게 x 가 크다."""
    return view(*jobs[x])["low"] > view(*jobs[y])["high"]
pairs = [(x, y) for x in jobs for y in jobs if x != y and above(x, y)]
print("가정과 무관하게 순서가 정해지는 쌍:", pairs or "없음")
# 가운데 값을 고르는 두 방법: 큰 순 목록의 n//2 번째 대 통계의 중앙값
def site_mid(xs):
    xs = sorted(xs, reverse=True)
    return xs[len(xs) // 2]
def median(xs):
    xs = sorted(xs)
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2
for xs in ([30, 25, 12, 4], [30, 25, 12, 8, 4]):
    print("목록 %s -> 화면 방식 %s, 중앙값 %s" % (xs, site_mid(xs), median(xs)))
