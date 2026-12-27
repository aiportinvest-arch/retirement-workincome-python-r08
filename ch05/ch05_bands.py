# 5장 (a) 점수 구간 비율을 다시 쓰고, 구간 경계와 가중이 그림을 어떻게 바꾸는지 본다. 값은 가상이다.
BANDS = [(0, 0.2), (0.2, 0.3), (0.3, 0.4), (0.4, 0.5), (0.5, 1.01)]
def shares(xs, bands):
    return [sum(a <= x < b for x in xs) / len(xs) for a, b in bands]
groups = {
    "묶음 갑": [0.12, 0.28, 0.33, 0.41, 0.62],
    "묶음 을": [0.36, 0.38, 0.39, 0.40, 0.42],
    "묶음 병": [0.10, 0.11, 0.20, 0.30, 1.00],
}
for name, xs in groups.items():
    print("%s 평균 %.3f 구간 %s" % (name, sum(xs) / len(xs), ["%3.0f%%" % (s * 100) for s in shares(xs, BANDS)]))
# 끝 경계가 1.0 이면 1.00 점 직업이 사라진다
short = BANDS[:-1] + [(0.5, 1.0)]
print("끝이 1.01 일 때 병의 합 %.0f%%, 1.0 일 때 %.0f%%" % (sum(shares(groups["묶음 병"], BANDS)) * 100, sum(shares(groups["묶음 병"], short)) * 100))
# 경계를 옮기면 '을'의 칸이 어떻게 달라지는가
for edge in (0.38, 0.40, 0.41):
    bands = [(0, edge), (edge, 1.01)]
    lo, hi = shares(groups["묶음 을"], bands)
    print("경계 %.2f: 아래 %3.0f%% 위 %3.0f%%" % (edge, lo * 100, hi * 100))
# 직업 수 평균과 사람 수 가중 평균
jobs = [("직업 1", 0.62, 10), ("직업 2", 0.20, 70), ("직업 3", 0.55, 5), ("직업 4", 0.15, 15)]
simple = sum(s for _, s, _ in jobs) / len(jobs)
weighted = sum(s * n for _, s, n in jobs) / sum(n for _, _, n in jobs)
print("직업 수 평균 %.3f, 사람 수 가중 평균 %.3f" % (simple, weighted))
print("0.5 이상: 직업 %.0f%%, 사람 %.0f%%" % (
    sum(s >= 0.5 for _, s, _ in jobs) / len(jobs) * 100,
    sum(n for _, s, n in jobs if s >= 0.5) / sum(n for _, _, n in jobs) * 100))
# 분류 단계: 앞자리로 묶기
codes = {"2511": 0.57, "2512": 0.53, "2611": 0.33, "2621": 0.41}
for width in (1, 2):
    keys = sorted({c[:width] for c in codes})
    print("앞 %d자리:" % width, {k: round(sum(v for c, v in codes.items() if c.startswith(k)) / sum(c.startswith(k) for c in codes), 3) for k in keys})
