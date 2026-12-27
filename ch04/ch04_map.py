# 4장 (a) 기술 지도의 두 가지 고르기 규칙을 다시 쓴다. 기술·중요도·업무 값은 모두 가상이다.
tasks = {1: None, 2: 0.70, 3: 0.20, 4: None, 5: 0.55}     # 업무 번호: 자동화 비중
skills = [("글쓰기", 4.2), ("분석", 4.0), ("설득", 3.4), ("장비 조작", 2.1)]
def table(link):
    rows = []
    for name, w in skills:
        a = tasks[link[name]]
        rows.append((name, w, a, 0.0 if a is None else a))   # 관측 없음은 그림에서 0
    return rows
def summary(link, label):
    rows = table(link)
    hot = [n for n, w, _, y in rows if w >= 3 and y >= 0.5]
    keep = max(rows, key=lambda r: r[1] * (1 - r[3]))
    none = sum(a is None for _, _, a, _ in rows)
    print("[%s]" % label)
    for n, w, a, y in rows:
        print("  %-6s 중요도 %.1f  비중 %-4s  점수 w×(1−y)=%.2f" % (n, w, "없음" if a is None else "%.2f" % a, w * (1 - y)))
    print("  해당 기술 %d개 %s | 덜 대신되는 기술: %s | 관측 없음 %d개" % (len(hot), hot, keep[0], none))
    return len(hot), keep[0]
summary({"글쓰기": 1, "분석": 2, "설득": 3, "장비 조작": 4}, "순서대로 연결")
summary({"글쓰기": 2, "분석": 5, "설득": 3, "장비 조작": 4}, "내 판단으로 연결")
# 모든 연결을 다 해 보면 결론이 몇 가지로 갈리는가
from itertools import product
counts, winners = {}, {}
for choice in product(tasks, repeat=len(skills)):
    link = {n: c for (n, _), c in zip(skills, choice)}
    rows = table(link)
    hot = sum(w >= 3 and y >= 0.5 for _, w, _, y in rows)
    keep = max(rows, key=lambda r: r[1] * (1 - r[3]))[0]
    counts[hot] = counts.get(hot, 0) + 1
    winners[keep] = winners.get(keep, 0) + 1
total = len(tasks) ** len(skills)
print("가능한 연결 %d가지" % total)
print("해당 기술 수의 분포:", {k: counts[k] for k in sorted(counts)})
print("덜 대신되는 기술로 뽑힌 횟수:", winners)
