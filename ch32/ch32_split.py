# 탭 파일 하나를 표시 줄로 잘라 화면 파일을 만드는 빌드 단계를 흉내 낸다(가상 화면).
import re

META = [("A", [("A01", "첫 화면"), ("A02", "둘째 화면")]), ("B", [("B01", "셋째 화면")])]
TABS = {
    "A": "//== A01\nshow('a1');\n//== A02\nshow('a2');\n",
    "B": "// 머리말은 버려진다\n//== B01\nshow('b1');\n",
}

def build(meta, tabs):
    files = {}
    order = []
    for group, _ in meta:
        parts = re.split(r"^//== (\w+)\n", tabs[group], flags=re.M)
        for sid, body in zip(parts[1::2], parts[2::2]):
            files[sid + ".js"] = "(function () {\n" + body.rstrip() + "\n})();\n"
            order.append(sid)
    want = [sid for _, screens in meta for sid, _ in screens]
    missing, extra = set(want) - set(order), set(order) - set(want)
    if order != want:
        raise ValueError(f"목록과 다름: 빠짐 {sorted(missing)} 남음 {sorted(extra)}")
    return files

files = build(META, TABS)
print("만든 파일:", ", ".join(files))
print("B01.js 의 첫 줄:", files["B01.js"].splitlines()[0], "/ 머리말 포함:", "머리말" in files["B01.js"])

BROKEN = {
    "표시 줄 오타": {**TABS, "A": "//== A01\nshow('a1');\n//=A02\nshow('a2');\n"},
    "화면 순서 뒤바뀜": {**TABS, "A": "//== A02\nshow('a2');\n//== A01\nshow('a1');\n"},
    "목록에 없는 화면": {**TABS, "B": "//== B01\nshow('b1');\n//== B02\nshow('b2');\n"},
}
for label, tabs in BROKEN.items():
    try:
        build(META, tabs)
        print(label, "-> 통과(잡지 못함)")
    except ValueError as e:
        print(label, "->", e)
