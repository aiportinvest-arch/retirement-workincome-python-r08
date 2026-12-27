# 나라별 F10(갈래 비중)을 가상의 직업표로 다시 쓴다. 표준 라이브러리만 쓴다.
import math

# 가상 직업표: 대분류 -> [(갈래 높이 0~3, 점수)]
OCC = {"전문": [(1, 0.30), (2, 0.45)], "사무": [(3, 0.60), (3, 0.55), (2, 0.40), (0, 0.20)],
       "현장": [(0, 0.10), (0, 0.15), (0, 0.12)]}
MIX = {"전문": 30, "사무": 20, "현장": 40}      # 고용 비중(가상, 합 90)
UNLINKED = 10                                    # 어느 직업에도 못 붙인 고용

def rows_for(mix, half=None):
    rows = []
    for g, share in mix.items():
        each = share / len(OCC[g])               # 직업 수로 똑같이 나눈다
        if g == half:
            each /= 2
        rows += [(each, grade, score) for grade, score in OCC[g]]
    rows.append((UNLINKED, None, None))
    return rows

def grade_shares(rows):
    total = sum(e for e, _, _ in rows)
    out = {}
    for e, grade, _ in rows:
        out[grade] = out.get(grade, 0) + e / total
    return out, total

def high_two(rows):
    s, _ = grade_shares(rows)
    return s.get(2, 0) + s.get(3, 0)

rows = rows_for(MIX)
shares, total = grade_shares(rows)
print(f"분모(연결 안 된 고용 포함) = {total:.0f}")
for k in (0, 1, 2, 3, None):
    print(f"  갈래 {'연결 안 됨' if k is None else k}: {shares.get(k, 0):.1%}")
linked = [r for r in rows if r[2] is not None]
mean = sum(e * s for e, _, s in linked) / sum(e for e, _, _ in linked)
print(f"높은 두 갈래 {high_two(rows):.1%}, 고용 가중 점수 {mean:.3f}(연결된 고용만)")
half = high_two(rows_for(MIX, half="사무"))
print(f"사무 고용을 절반으로 {half:.1%} (분모도 함께 줄어든다)")

def js_round(x):
    return math.floor(x + 0.5)                   # 자바스크립트 Math.round

pay = {"전문": 1.8, "사무": 1.0, "현장": 0.7}
for name, rnd in (("Math.round 방식", js_round), ("파이썬 round", round)):
    wage = {g: rnd(m * 3500 / 100) * 100 for g, m in pay.items()}
    avg = sum(MIX[g] * wage[g] for g in MIX) / sum(MIX.values())
    print(f"{name}: 현장 임금 {wage['현장']}, 가중 평균 {avg:,.1f}")
