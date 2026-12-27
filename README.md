# AI와 내 일, 증거만큼만 걱정하라 — 파이썬 코드판(퇴직연금 시리즈 8권)의 코드

지은이 Jason Lee. 책에 실린 실험 스크립트와 실행 결과를 장별로 모은 저장소입니다.

## 구성

| 폴더 | 장 | 스크립트 |
|---|---|---|
| `ch01/` | 1장 직업 이름이 아니라 업무를 본다 | ch01_data.py, ch01_split.py |
| `ch02/` | 2장 자동화와 보조는 다르다 | ch02_bounds.py, ch02_peers.py |
| `ch03/` | 3장 지수마다 답이 다르다 | ch03_editions.py, ch03_spearman.py |
| `ch04/` | 4장 기술 지도 | ch04_map.py, ch04_skills.py |
| `ch05/` | 5장 직업군 열지도 | ch05_bands.py, ch05_heat.py |
| `ch06/` | 6장 직업 비교와 가정 바꾸기 | ch06_rank.py, ch06_weights.py |
| `ch07/` | 7장 소득 시나리오 | ch07_engine.py, ch07_pv.py |
| `ch08/` | 8장 공백과 비상자금 | ch08_kosis.py, ch08_runway.py |
| `ch09/` | 9장 지원 제도와 연금 | ch09_engine.py, ch09_support.py |
| `ch10/` | 10장 저축과 소득원 분산 | ch10_engine.py, ch10_mix.py |
| `ch11/` | 11장 내 돈 건강검진 | ch11_check.py, ch11_screens.py |
| `ch12/` | 12장 인접 직업 지도 | ch12_near.py, ch12_tfidf.py |
| `ch13/` | 13장 후보와 경로 | ch13_path.py, ch13_real.py |
| `ch14/` | 14장 옮기면 평생 소득은 | ch14_move.py, ch14_node.py |
| `ch15/` | 15장 부업과 점검표 | ch15_gap.py, ch15_mix.py |
| `ch16/` | 16장 전공에서 직업으로 | ch16_enoe.py, ch16_formula.py, ch16_real.py |
| `ch17/` | 17장 학비는 회수되는가 | ch17_fields.py, ch17_npv.py |
| `ch18/` | 18장 재교육의 손익분기 | ch18_courses.py, ch18_payback.py |
| `ch19/` | 19장 먼저 배울 것 | ch19_screen.py, ch19_skills.py |
| `ch20/` | 20장 임금의 분포와 추이 | ch20_kosis.py, ch20_percentile.py |
| `ch21/` | 21장 연령별 고용 | ch21_ages.py, ch21_index.py |
| `ch22/` | 22장 청년 채용의 신호 | ch22_dd.py, ch22_screen.py |
| `ch23/` | 23장 업종과 지역 | ch23_industry.py, ch23_region.py |
| `ch24/` | 24장 노출과 실제 고용 변화 | ch24_m06.py, ch24_points.py |
| `ch25/` | 25장 전망 읽는 법 | ch25_annual.py, ch25_keis.py |
| `ch26/` | 26장 분류표를 잇는 일 | ch26_bounds.py, ch26_split.py |
| `ch27/` | 27장 한국 | ch27_korea.py, ch27_toy.py |
| `ch28/` | 28장 미국 | ch28_f10.py, ch28_us.py |
| `ch29/` | 29장 멕시코와 중남미 | ch29_lac.py, ch29_mean.py |
| `ch30/` | 30장 집단 차이는 직업 구성에서 나온다 | ch30_gap.py, ch30_n05.py |
| `ch31/` | 31장 근거·검증과 이 책의 한계 | ch31_ledger.py, ch31_random.py |
| `ch32/` | 32장 자료 안내와 화면 찾아보기 | ch32_index.py, ch32_split.py |

각 장 폴더의 `out/` 에 저자의 환경에서 실제로 돌려 얻은 출력이 있습니다.

## 실행

환경: Python 3.10 이상(표준 라이브러리만 사용). 일부 스크립트는 Node.js(저자 환경 v24)도 씁니다(`node` 가 PATH 에 있어야 함).

```
python -B ch01/ch01_data.py
```

- 가상 자료를 쓰는 스크립트는 다른 자료 없이 돕니다.
- 사이트 자료를 읽는 스크립트는 환경변수 `AIPORT_ROOT`(사이트 소스 루트: `site/`, `test/`, `src/` 를 가진 폴더)를 지정해야 돕니다. 이 저장소에는 사이트 소스와 수집 자료가 들어 있지 않습니다. 변수가 없으면 안내 한 줄을 찍고 종료 코드 2 로 끝납니다. 이때는 각 `out/` 의 출력을 읽으십시오.
- 스크립트는 읽는 폴더에 쓰지 않습니다. `python -B` 로 돌리십시오.
- 과거 자료로 계산한 연구·교육용 결과이며 투자 권유가 아닙니다.

## 라이선스

MIT (LICENSE)
