"""M03 의 지수 계산을 다시 쓰고 빈 값이 어떻게 보이는지 본다. 가상 값."""


def screen_index(raw):
    """화면과 같은 약속: 빈 값은 0, 첫 값이 0이면 지수는 100."""
    vals = [0 if x is None else x for x in raw]
    return [x / vals[0] * 100 if vals[0] > 0 else 100.0 for x in vals]


def honest_index(raw):
    """빈 값은 빈 채로, 첫 값이 없거나 0이면 지수를 만들지 않는다."""
    if not raw[0]:
        return [None] * len(raw)
    return [None if x is None else x / raw[0] * 100 for x in raw]


def show(name, raw):
    def text(seq):
        return " ".join("  --" if v is None else f"{v:5.1f}" for v in seq)
    print(f"{name}")
    print("  화면식:", text(screen_index(raw)))
    print("  고친식:", text(honest_index(raw)))


show("보통", [200.0, 190.0, 185.0, 196.0, 188.0])
show("처음이 빈 칸", [None, None, 4.0, 5.0, 3.0])
show("중간이 빈 칸", [20.0, None, 22.0, 25.0, 24.0])
show("처음이 유난히 낮음", [150.0, 190.0, 185.0, 196.0, 188.0])

# 같은 인원 증가라도 작은 집단의 지수는 크게 움직인다
for base in (10, 100, 1000):
    print(f"처음 {base:>4}천 명에서 5천 명 늘면 지수 {(base + 5) / base * 100:.1f}")
# 지수를 한 해 평균 변화율로 바꾸면 (4년 간격)
for ix in (94.7, 132.5, 208.0):
    print(f"지수 {ix}: 연평균 {(ix / 100) ** (1 / 4) - 1:+.1%}")
