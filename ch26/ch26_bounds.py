"""연결 비중과 빠진 몫이 결과를 얼마나 열어 두는지 계산한다(가상 고용)."""

# 묶음별 (전체 고용, 연결된 고용). 화면의 처음 값과 같은 예시다.
BLOCKS = [(300, 260), (200, 150), (150, 100), (100, 60)]
LOW, HIGH = 0.09, 0.70   # ILO 직업 점수의 최저와 최고


def coverage(blocks):
    total = sum(t for t, _ in blocks)
    linked = sum(min(l, t) for t, l in blocks)
    return total, linked, linked / total


total, linked, cov = coverage(BLOCKS)
print(f"전체 {total}, 연결 {linked}, 연결 비중 {cov:.1%}, 빠진 고용 {total - linked}")
for i, (t, l) in enumerate(BLOCKS, 1):
    print(f"  묶음 {i}: {l}/{t} = {l / t:.0%}, 빠짐 {t - l}")


def interval(cov, mean_linked):
    miss = 1 - cov
    return (cov * mean_linked + miss * LOW,
            cov * mean_linked + miss * HIGH)


print("\n연결된 직업의 평균을 0.30으로 가정할 때 전체 평균의 가능한 범위")
for c in (cov, 0.90, 0.50, 0.25):
    lo, hi = interval(c, 0.30)
    print(f"  연결 {c:.0%}: {lo:.3f} ~ {hi:.3f} (폭 {hi - lo:.2f})")

# 분모를 바꾸면 같은 연결 고용도 다른 비중이 된다
print("\n연결 고용이 같고 전체가 1,000 이면", f"{linked / 1000:.0%}")
# 입력 실수: 연결이 전체보다 크면 전체로 잘라낸다
print("연결 320 / 전체 300 입력은", f"{min(320, 300) / 300:.0%} 로 계산")

# 빠진 고용에 연결 평균을 채워 넣으면 범위가 점 하나로 줄어든다
filled = cov * 0.30 + (1 - cov) * 0.30
print(f"평균 채우기: {filled:.3f} (범위 정보가 사라진다)")
