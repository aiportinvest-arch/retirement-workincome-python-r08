# 1장 (a) 업무를 시간으로 쪼개 세 비중을 만드는 식(F1)을 표준 라이브러리로 다시 쓴다. 입력은 가상 값이다.
import math
def norm(w):
    s = sum(w)
    return [x / s for x in w] if s > 0 else [1 / (len(w) or 1)] * len(w)
def split(tasks):
    """tasks: [(시간, 자동화 비중 또는 None)] -> (대신, 도움, 관측 없음)"""
    h = norm([t for t, _ in tasks])
    sub = aug = none = 0.0
    for (_, a), w in zip(tasks, h):
        if a is None:
            none += w
        else:
            sub += w * a
            aug += w * (1 - a)
    return sub, aug, none
def show(label, r):
    print("%s 대신 %5.1f%% · 도움 %5.1f%% · 관측 없음 %5.1f%%" % (label, r[0] * 100, r[1] * 100, r[2] * 100))
# 가상의 직업: 업무 네 개, (주당 시간, 자동화 비중)
jobs = [("보고서 초안", 10, 0.6), ("고객 면담", 15, None), ("자료 정리", 10, 0.4), ("결재·회의", 5, None)]
base = [(h, a) for _, h, a in jobs]
show("기본 시간      :", split(base))
# 업무마다 '대신'에 보태는 몫
w = norm([h for h, _ in base])
for (name, _, a), x in zip(jobs, w):
    print("   %s: 시간 %4.1f%% × 비중 %s = %4.1f%%" % (name, x * 100, "없음" if a is None else a, 0 if a is None else x * a * 100))
# 관측 없음을 0 으로 섞었을 때
zero = [(h, 0.0 if a is None else a) for h, a in base]
show("없음을 0 으로  :", split(zero))
# 시간만 옮기기: 고객 면담 5시간을 보고서 초안으로
moved = [(15, 0.6), (10, None), (10, 0.4), (5, None)]
show("면담→초안 5시간:", split(moved))
# 처음 시간 비중 만들기(중요도 → 합 100, 반올림)
imp = [4.5, 4.5, 4.0, 3.5, 3.5, 3.0]
raw = [x * 100 for x in norm(imp)]
h = [math.floor(x + 0.5) for x in raw]
print("중요도 %s" % imp)
print("반올림 비중 %s, 합 %d" % (h, sum(h)))
print("합이 100 이 아니어도 split 은 다시 나눈다:", abs(sum(norm(h)) - 1) < 1e-12)
# 파이썬 round 와 자바스크립트 Math.round 의 차이
for x in (8.5, 9.5, 12.5):
    print("x=%4.1f  round()=%2d  floor(x+0.5)=%2d" % (x, round(x), math.floor(x + 0.5)))
