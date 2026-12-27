"""16장 (a): 비중 가중 노출과 퍼짐의 식(대표값은 가상 점수)."""
import math

def major(shares, scores):
    w = [s / sum(shares) for s in shares]
    mean = sum(a * b for a, b in zip(w, scores))
    var = sum(a * (b - mean) ** 2 for a, b in zip(w, scores))
    return mean, math.sqrt(var)

GROUP = [0.36, 0.39, 0.35, 0.26]  # 관리자·전문가·기술공·서비스
MIXES = {"A": [10, 60, 20, 10], "B": [5, 40, 40, 15],
         "C": [5, 20, 15, 60]}
for name, m in MIXES.items():
    mean, sd = major(m, GROUP)
    print(f"전공 {name}: 가중 {mean:.3f}  퍼짐 {sd:.3f}")

# 어떤 구성도 대표값의 최소~최대 밖으로 나가지 못한다
grid = [(a, b, c, 100 - a - b - c)
        for a in range(0, 101, 5) for b in range(0, 101 - a, 5)
        for c in range(0, 101 - a - b, 5)]
means = [major(m, GROUP)[0] for m in grid]
print(f"구성 {len(grid)}가지: {min(means):.3f} ~ {max(means):.3f}")

# 평균이 같아도 속은 다를 수 있다
for label, scores in (("고른 전공", [0.36, 0.36]),
                      ("갈린 전공", [0.12, 0.60])):
    mean, sd = major([50, 50], scores)
    print(f"{label}: 가중 {mean:.2f}  퍼짐 {sd:.2f}")
# 합이 100 이 아니어도 비율만 남는다
print(f"30/20 → {major([30, 20], [0.5, 0.6])[0]:.3f},"
      f" 60/40 → {major([60, 40], [0.5, 0.6])[0]:.3f}")
