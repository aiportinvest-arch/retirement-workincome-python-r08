# 두 집단의 노출 차이를 '구성'과 '묶음 안' 두 몫으로 나눈다(가상 값).
GROUPS = ["사무", "전문", "현장"]
WA = {"사무": 0.40, "전문": 0.30, "현장": 0.30}     # 집단 A 의 직업 구성
WB = {"사무": 0.15, "전문": 0.30, "현장": 0.55}     # 집단 B 의 직업 구성
# 각 묶음 안에서 '노출이 높은 직업'에 있는 비율
SAME = {"사무": 0.60, "전문": 0.20, "현장": 0.02}
B_OWN = {"사무": 0.70, "전문": 0.10, "현장": 0.02}  # B 는 묶음 안에서 맡는 일이 다르다

def high(weight, rate):
    return sum(weight[g] * rate[g] for g in GROUPS)

def split(wa, ra, wb, rb):
    comp = sum((wa[g] - wb[g]) * rb[g] for g in GROUPS)     # 구성의 몫
    within = sum(wa[g] * (ra[g] - rb[g]) for g in GROUPS)   # 묶음 안의 몫
    return comp, within

def alt_split(wa, ra, wb, rb):
    comp = sum((wa[g] - wb[g]) * ra[g] for g in GROUPS)     # 기준 비율을 A 로
    within = sum(wb[g] * (ra[g] - rb[g]) for g in GROUPS)
    return comp, within

for title, rb in (("묶음 안이 같다고 둘 때", SAME), ("묶음 안이 다를 때", B_OWN)):
    a, b = high(WA, SAME), high(WB, rb)
    print(f"[{title}] A {a:.1%}  B {b:.1%}  차이 {(a - b) * 100:.2f}%p")
    for label, f in (("기준=B", split), ("기준=A", alt_split)):
        c, w = f(WA, SAME, WB, rb)
        assert abs(c + w - (a - b)) < 1e-12
        print(f"   {label}: 구성 {c * 100:+.2f}%p, 묶음 안 {w * 100:+.2f}%p")

print("한 묶음의 비중만 A 값으로 바꾸기(합을 다시 100%로)")
base = high(WA, SAME)
for g in GROUPS:
    w = dict(WB)
    w[g] = WA[g]
    total = sum(w.values())
    b = sum(w[k] * SAME[k] for k in GROUPS) / total
    print(f"   {g}: 입력 합 {total:.0%} -> 남는 차이 {(base - b) * 100:+.2f}%p")
