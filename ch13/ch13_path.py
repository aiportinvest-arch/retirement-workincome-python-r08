"""13장 (a): 경로 규칙을 다시 쓴다. 그래프와 유사도는 가상 값이다."""
import heapq, itertools, random

G = {"나": [("가", 0.40), ("나1", 0.22), ("다", 0.30)],
     "가": [("목표", 0.16)], "나1": [("목표", 0.21)],
     "다": [("라", 0.50)], "라": [("목표", 0.55)], "목표": []}

def path(g, frm, to, th, hops):  # 단계 최소, 같으면 약한 고리 최대
    best, front = None, [([frm], 1.0)]
    for _ in range(hops):
        nxt = {}
        for p, m in front:
            for j, s in g[p[-1]]:
                if s < th or j in p:
                    continue
                c = (p + [j], min(m, s))
                if j == to:
                    best = c if not best or c[1] > best[1] else best
                elif j not in nxt or nxt[j][1] < c[1]:
                    nxt[j] = c
        if best:
            return best
        front = list(nxt.values())

def by_distance(g, frm, to):  # 버린 대안: 1-s 의 합이 최소
    heap, seen = [(0.0, [frm])], set()
    while heap:
        d, p = heapq.heappop(heap)
        if p[-1] == to:
            return p, d
        if p[-1] not in seen:
            seen.add(p[-1])
            for j, s in g[p[-1]]:
                heapq.heappush(heap, (d + 1 - s, p + [j]))

for th in (0.15, 0.25):
    for hops in (2, 3):
        r = path(G, "나", "목표", th, hops)
        text = " > ".join(r[0]) + f" ({r[1]:.2f})" if r else "없음"
        print(f"문턱 {th}, {hops}단계까지: {text}")
p, d = by_distance(G, "나", "목표")
print(f"거리 합 최소: {' > '.join(p)} (거리 {d:.2f})")

# 가지치기 점검: 무작위 그래프에서 모든 길을 다 세어 비교
random.seed(1)
bad = 0
for _ in range(2000):
    g = {i: [(j, random.random()) for j in random.sample(range(7), 3)
             if j != i] for i in range(7)}
    found = None
    for k in range(1, 4):  # 단계가 적은 것부터
        ms = []
        for mid in itertools.permutations(range(1, 6), k - 1):
            p = [0, *mid, 6]
            s = [dict(g[a]).get(b, 0) for a, b in zip(p, p[1:])]
            if min(s) >= 0.3:
                ms.append(min(s))
        if ms:
            found = (k, max(ms))
            break
    r = path(g, 0, 6, 0.3, 3)
    bad += found != ((len(r[0]) - 1, r[1]) if r else None)
print("무작위 2000개에서 전수 탐색과 다른 경우:", bad)
