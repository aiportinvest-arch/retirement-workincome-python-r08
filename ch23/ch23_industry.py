"""업종 네 개의 변화율과 노출 비중을 다시 계산한다(값은 화면의 예시 값)."""

# (이름, 처음 인원, 나중 인원, 높은 노출 직업 비중)
BASE = [("정보·통신", 500, 505, 0.55), ("금융·보험", 400, 398, 0.60),
        ("제조", 2000, 1990, 0.20), ("보건·복지", 1500, 1580, 0.15)]


def summary(rows):
    chg = [(n, b / a - 1 if a > 0 else 0.0, s, a, b) for n, a, b, s in rows]
    by_share = sorted(chg, key=lambda r: -r[2])
    total_a = sum(r[3] for r in chg)
    total_b = sum(r[4] for r in chg)
    weighted = sum(r[2] * r[4] for r in chg) / total_b
    return by_share, total_b / total_a - 1, weighted


by_share, total, weighted = summary(BASE)
for rank, (n, g, s, _, _) in enumerate(by_share, 1):
    print(f"{rank}. {n:6} 노출 {s:.0%}  변화 {g:+.1%}")
print(f"전체 변화 {total:+.1%}, 고용 가중 노출 비중 {weighted:.1%}")


def top_change(rows):
    n, g, *_ = summary(rows)[0][0]
    return f"{n} {g:+.1%}"


print("\n[한 칸만 바꿔 보기] 노출이 가장 높은 업종의 변화")
print("  처음 값               ", top_change(BASE))
for i, (n, a, b, s) in enumerate(BASE):
    hit = list(BASE)
    hit[i] = (n, a, b * 0.95, s)
    print(f"  {n} 나중 인원 -5%   ", top_change(hit))
hit = list(BASE)
hit[2] = ("제조", 2000, 1990, 0.70)
print("  제조 노출 20% -> 70%  ", top_change(hit))
