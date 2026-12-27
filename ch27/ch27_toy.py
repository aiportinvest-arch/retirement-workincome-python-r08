"""균등 배분과 갈래 비중 계산을 작은 가상 분류로 손에 잡히게 다시 쓴다."""

# 가상 ISCO 직업: (대분류, 갈래, 점수). 갈래 H 가 높은 갈래다.
JOBS = [("A", "H", 0.60), ("A", "L", 0.40),
        ("B", "H", 0.55), ("B", "L", 0.20), ("B", "L", 0.15), ("B", "L", 0.10),
        ("C", "L", 0.12), ("C", "L", 0.18)]
# 한국식 가상 대분류 -> 위 ISCO 대분류. 칸 '전문'은 A, B 둘에 걸친다.
LINK = {"전문": ["A", "B"], "사무": ["A"], "노무": ["C"]}
EMP = {"전문": 600.0, "사무": 300.0, "노무": 100.0}


def members(major):
    return [j for j in JOBS if j[0] == major]


def to_isco(emp):
    total = sum(emp.values())
    out = {}
    for name, majors in LINK.items():
        count = sum(len(members(m)) for m in majors)
        for m in majors:
            out[m] = out.get(m, 0.0) + emp[name] * len(members(m)) / count / total * 100
    return out


def shares(isco):
    rows = []
    for m, e in isco.items():
        for _, grade, score in members(m):
            rows.append((e / len(members(m)), grade, score))
    total = sum(r[0] for r in rows)
    high = sum(r[0] for r in rows if r[1] == "H") / total
    mean = sum(r[0] * r[2] for r in rows) / total
    return total, high, mean


isco = to_isco(EMP)
print("ISCO 비중(%):", {k: round(v, 1) for k, v in isco.items()})
total, high, mean = shares(isco)
print(f"합 {total:.1f}, 높은 갈래 {high:.1%}, 가중 점수 {mean:.3f}")

half = dict(EMP, 사무=EMP["사무"] / 2)
_, high2, mean2 = shares(to_isco(half))
print(f"사무 절반: 높은 갈래 {high2:.1%}, 가중 점수 {mean2:.3f}")

# 반올림한 비중을 그대로 넣어도 비중은 합으로 나누므로 거의 같다
rounded = {k: round(v, 1) for k, v in isco.items()}
t3, high3, _ = shares(rounded)
print(f"반올림 입력: 합 {t3:.1f}, 높은 갈래 {high3:.1%}")
