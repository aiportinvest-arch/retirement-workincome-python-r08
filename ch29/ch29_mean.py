# 나라 비교의 평균·순위·반올림·누적 막대를 가상의 네 나라로 확인한다.
COUNTRY = [  # 이름, 자동화, 보조, 미정 (% 소수), 고용(백만 명) — 모두 가상
    ("가", 2.4, 14.4, 18.4, 20.0),
    ("나", 4.6, 12.6, 17.6, 1.0),
    ("다", 3.2, 10.2, 21.2, 0.5),
    ("라", 1.4, 8.4, 15.4, 40.0),
]
rows = []
for name, a, g, u, j in COUNTRY:
    shown = (round(a), round(g), round(u))
    total = round(a + g + u)                 # 합계는 반올림 전 값으로 낸다
    rows.append({"n": name, "a": shown[0], "g": shown[1], "u": shown[2], "t": total, "j": j})

print("나라  자동화 보조 미정  합계  세 칸의 합  어긋남")
for r in rows:
    s = r["a"] + r["g"] + r["u"]
    print(f"  {r['n']}    {r['a']:4d} {r['g']:4d} {r['u']:4d} {r['t']:5d}   {s:6d}    {s - r['t']:+d}")

def mean(key):
    return sum(r[key] for r in rows) / len(rows)

def weighted(key):
    return sum(r[key] * r["j"] for r in rows) / sum(r["j"] for r in rows)

for key, label in (("t", "합계"), ("a", "자동화")):
    print(f"{label}: 단순 평균 {mean(key):.2f}, 고용 가중 평균 {weighted(key):.2f}")

def ranking(key):
    return [r["n"] for r in sorted(rows, key=lambda r: (-r[key], -r["t"]))]

print("합계 순위:", ranking("t"))
print("미정 순위:", ranking("u"))
print("입력 순서를 뒤집은 합계 순위:",
      [r["n"] for r in sorted(rows[::-1], key=lambda r: (-r["t"], -r["t"]))])

# 누적 막대: 너비에 쓴 값을 글자에도 그대로 쓰면 눈금 배율이 글자에 남는다
value, full = 14, 50                          # 보조 14%, 막대 끝 = 50%
frac = value / full
print(f"막대 너비 {frac * 100:.0f}% (끝이 {full}%) / 글자로 찍히면 {frac:.0%} / 참값 {value}%")
