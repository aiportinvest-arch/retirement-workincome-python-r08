# 화면 목록 원본을 읽어 파일 유무와 자료 사용을 세고 E04 의 표와 견준다.
import json, os, re, subprocess, sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("사이트 소스가 없으면 ch32/out/ 출력을 읽는다"); sys.exit(2)
ROOT = Path(ROOT)
NODE = os.environ.get("NODE", "node")
JS = """const fs=require('fs'),vm=require('vm'),P=require('path'),r=process.argv[1];
const rd=f=>fs.readFileSync(P.join(r,'site',f),'utf8'),w={__LANG:'ko',Intl,Math};w.window=w;vm.createContext(w);let S;w.WIUI={mount:s=>S=s};
for(const f of ['wi-engine','wi-model','wi-common','screens/E04'])vm.runInContext(rd('assets/'+f+'.js'),w);
const D={};for(const n of ['occ_ilo','occ_onet'])D[n]=JSON.parse(rd('data/'+n+'.json'));let tb;
S.calc({f:'all'},{D,F:{n:x=>String(x)},charts:{table:(h,x)=>(tb=x,'')}});console.log(JSON.stringify(tb))"""

meta = (ROOT / "src/screens_meta.py").read_text(encoding="utf-8")
ids = re.findall(r'\("([OITSMNVE]\d\d)","([^"]*)"', meta)
tabs = {}
for sid, _ in ids:
    tabs[sid[0]] = tabs.get(sid[0], 0) + 1
print(f"화면 {len(ids)}개:", " ".join(f"{k}{v}" for k, v in tabs.items()))
screens = ROOT / "site/assets/screens"
miss = [s for s, _ in ids if not (screens / f"{s}.js").exists()
        or not (ROOT / f"site/app/{s}.html").exists()]
print("파일이 빠진 화면:", miss or "없음")
use = {}
for sid, _ in ids:
    src = (screens / f"{sid}.js").read_text(encoding="utf-8")
    m = re.search(r"data:\s*\[([^\]]*)\]", src)
    names = re.findall(r'"(\w+)"', m.group(1)) if m else []
    if "WIN.country" in src:                      # 나라 화면은 공용 파일이 자료를 고른다
        names = ["occ_ilo"] + (["kosis_kr"] if sid == "N01" else [])
    for n in names:
        use.setdefault(n, []).append(sid)
for n, s in sorted(use.items(), key=lambda x: -len(x[1])):
    print(f"  {n}: {len(s)}개 화면")
used = {s for v in use.values() for s in v}
print("자료 파일을 하나도 읽지 않는 화면:", len(ids) - len(used), "개")
run = subprocess.run([NODE, "-e", JS, str(ROOT)], capture_output=True, text=True,
                     encoding="utf-8", check=True)
rows = json.loads(run.stdout)
linked = [r for r in rows if r[2] == "연결됨"]
print(f"E04 원천 {len(rows)}개, 연결됨 {len(linked)}개({len(linked) / len(rows):.0%})")

def expand(text):
    out = set()
    for a, b in re.findall(r"([A-Z]\d\d)(?:~([A-Z]\d\d))?", text):
        out |= {f"{a[0]}{i:02d}" for i in range(int(a[1:]), int((b or a)[1:]) + 1)}
    return out

listed = expand(rows[0][3])
real = set(use["occ_ilo"])
print("ILO 점수 파일을 읽는데 E04 첫 줄에 없는 화면:", " ".join(sorted(real - listed)))
print("E04 첫 줄에 있는데 그 파일을 읽지 않는 화면:", " ".join(sorted(listed - real)) or "없음")
