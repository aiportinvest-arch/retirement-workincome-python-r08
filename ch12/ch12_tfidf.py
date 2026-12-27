"""12장 (a): TF-IDF 코사인. 업무 문장과 중요도는 가상 값이다."""
import collections
import math
STOP = {"and", "for", "to"}
JOBS = {
    "개발자": [(4.5, "write and test software code"),
              (4.0, "design software systems for users")],
    "검사원": [(4.2, "test software and report defects"),
              (3.0, "write test plans for users")],
    "회계원": [(4.4, "prepare financial reports"),
              (3.5, "review accounts and report errors")]}
tf = {k: collections.Counter() for k in JOBS}
for name, tasks in JOBS.items():
    for weight, text in tasks:  # 낱말마다 업무 중요도를 더한다
        for word in text.split():
            if len(word) >= 3 and word not in STOP:
                tf[name][word] += weight
df = collections.Counter(w for bag in tf.values() for w in bag)
def vector(bag, idf):
    x = {w: (1 + math.log(n))
         * (math.log(len(tf) / df[w]) if idf else 1)
         for w, n in bag.items()}
    size = math.sqrt(sum(v * v for v in x.values()))
    return {w: v / size for w, v in x.items()}
def part(a, b):  # 낱말마다 유사도에 보탠 몫
    return {w: v * b[w] for w, v in a.items() if w in b}
for label, idf in (("TF-IDF", True), ("IDF 없이", False)):
    V = {k: vector(v, idf) for k, v in tf.items()}
    print(label + ":", ", ".join(
        f"{k} {sum(part(V['개발자'], V[k]).values()):.3f}"
        for k in ("검사원", "회계원")))
    top = sorted(part(V["개발자"], V["검사원"]).items(),
                 key=lambda kv: -kv[1])
    print("  검사원과의 몫:",
          ", ".join(f"{w} {s:.3f}" for w, s in top[:4]))
