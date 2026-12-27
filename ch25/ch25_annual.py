"""10년 증감률을 연평균으로 바꾸는 식과 지수 경로를 다시 쓴다(가상 값)."""


def annual(ten_year_pct):
    return (1 + ten_year_pct / 100) ** 0.1 - 1


def path(ten_year_pct, years=10):
    a = annual(ten_year_pct)
    return [100 * (1 + a) ** t for t in range(years + 1)]


print("10년 증감   연평균(복리)   10으로 나눈 값")
for g in (-30.0, -10.0, 5.0, 15.0, 30.0, 100.0):
    print(f"{g:+7.1f}%   {annual(g) * 100:+8.2f}%   {g / 10:+8.2f}%")

# 검산: 연평균을 열 번 곱하면 원래 10년 증감이 된다
for g in (-30.0, 15.0, 100.0):
    assert abs(path(g)[-1] - 100 * (1 + g / 100)) < 1e-9
print("연평균 10번 곱 = 10년 증감: 확인")

job, all_jobs = 12.0, 2.0
print(f"\n직업 {job:+.1f}%, 전체 {all_jobs:+.1f}% (가상)")
print(f"차이 {job - all_jobs:+.1f}%p, 상대 비율 "
      f"{(1 + job / 100) / (1 + all_jobs / 100):.3f}배")
print("1,000명은 10년 뒤 "
      f"{1000 * (1 + job / 100):.0f}명, 전체 속도라면 {1000 * (1 + all_jobs / 100):.0f}명")
p = path(job)
q = path(all_jobs)
print("지수 경로(해, 직업, 전체):")
for t in (0, 3, 5, 8, 10):
    print(f"  {t:2d}  {p[t]:6.1f}  {q[t]:6.1f}")

# 전망이 틀렸을 때: 10년 증감을 10%p 낮춰 본다
print(f"10%p 낮으면 1,000명은 {1000 * (1 + (job - 10) / 100):.0f}명")
