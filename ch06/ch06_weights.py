# 6장 (a) 가중 방식을 바꾸면 순위가 어떻게 뒤집히는지 본다. 직업과 업무 값은 가상이다.
jobs = {   # 직업: [(중요도, 자동화 비중 또는 None)]
    "직업 ㄱ": [(5, 0.8), (3, 0.1), (2, None)],
    "직업 ㄴ": [(5, 0.2), (3, 0.6), (2, 0.6)],
    "직업 ㄷ": [(4, 0.5), (4, 0.4), (2, 0.1)],
}
def delegated(tasks, hours):
    t = sum(hours)
    return sum(h * a for h, (_, a) in zip(hours, tasks) if a is not None) / t
def ranking(values):
    return {n: sum(v > values[n] for v in values.values()) + 1 for n in values}
ways = {
    "중요도": {n: delegated(k, [w for w, _ in k]) for n, k in jobs.items()},
    "균등": {n: delegated(k, [1] * len(k)) for n, k in jobs.items()},
}
mine = "직업 ㄴ"
ways["내 시간"] = dict(ways["중요도"])
ways["내 시간"][mine] = delegated(jobs[mine], [10, 70, 20])
for name, vals in ways.items():
    r = ranking(vals)
    print("%-4s " % name + "  ".join("%s %4.1f%%(%d위)" % (n, v * 100, r[n]) for n, v in vals.items()))
def spearman(a, b):
    ra, rb = ranking(a), ranking(b)
    n = len(a)
    return 1 - 6 * sum((ra[k] - rb[k]) ** 2 for k in a) / (n * (n * n - 1))   # 동순위가 없을 때
for name in ("균등", "내 시간"):
    print("중요도 대 %s 순위 상관 %.2f" % (name, spearman(ways["중요도"], ways[name])))
# 내 시간을 얼마나 옮기면 순위가 바뀌는가
for x in range(10, 81, 10):
    vals = dict(ways["중요도"])
    vals[mine] = delegated(jobs[mine], [90 - x, x, 10])
    print("둘째 업무 %2d%% -> %s %4.1f%%, %d위" % (x, mine, vals[mine] * 100, ranking(vals)[mine]))
# O07 처럼 차이를 'B − A' 로 쓸 때
a = {"score": 0.70, "pay": 4800, "years": 4}
b = {"score": 0.66, "pay": 3600, "years": 2}
print("B−A: 점수 %+.2f, 임금 %+d, 교육 %+d년" % (b["score"] - a["score"], b["pay"] - a["pay"], b["years"] - a["years"]))
print("B 임금이 20%% 낮으면 차이 %+d" % (b["pay"] * 0.8 - a["pay"]))
