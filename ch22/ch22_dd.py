"""M04 의 이중 차이를 다시 쓰고 흔들림의 크기를 어림한다. 인원은 가상 값."""
import math

BASE = [(1000, 940), (4000, 4080), (800, 820), (3500, 3600)]
NAMES = ("높은 노출·청년", "높은 노출·기타", "낮은 노출·청년", "낮은 노출·기타")


def changes(groups):
    return [b / a - 1 if a > 0 else 0.0 for a, b in groups]


def double_diff(groups):
    g = changes(groups)
    return (g[0] - g[1]) - (g[2] - g[3])


def with_later(groups, i, later):
    out = list(groups)
    out[i] = (out[i][0], later)
    return out


for name, g in zip(NAMES, changes(BASE)):
    print(f"{name}: {g:+.2%}")
print(f"이중 차이 {double_diff(BASE) * 100:+.1f}%p")
for i, later in ((2, 752), (2, 780), (0, 1000), (3, 3400)):
    d = double_diff(with_later(BASE, i, later))
    print(f"{NAMES[i]} 나중 인원 {later}: {d * 100:+.1f}%p")
# 이중 차이가 0 이 되는 낮은 노출 청년의 나중 인원
g = changes(BASE)
zero = 800 * (1 + g[3] + (g[0] - g[1]))
print(f"0 이 되는 낮은 노출 청년 나중 인원 {zero:.1f}")


def rough_se(groups):
    """셈한 인원이 푸아송 흔들림을 가진다고 놓은 어림값(화면에는 없음)."""
    return math.sqrt(sum(1 / a + 1 / b for a, b in groups))


for scale in (0.1, 1, 10, 100):
    groups = [(a * scale, b * scale) for a, b in BASE]
    print(f"인원 x{scale}: 이중 차이 {double_diff(groups) * 100:+.1f}%p, "
          f"어림 표준오차 {rough_se(groups) * 100:.1f}%p")
