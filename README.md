# 박혜윤

AUC가 잘 나오면 먼저 의심한다. 누수·중복·라벨 오류를 직접 찾아내고, 바로잡은 뒤의 숫자만 기록에 남긴다.
의생명과학 전공과 암 연구실 경험으로, 데이터가 사람의 몸에서 어떻게 만들어지는지부터 읽고 분석을 설계한다.

의생명과학 학사 · 암 연구실 경험 · 관심: 의료 데이터 기반 ML/DL · 임상 데이터 · 신약

## ⭐ 대표 프로젝트

기여 범위가 분명한 개인 프로젝트 셋. 팀 프로젝트는 아래 "그 외 프로젝트" 에 담당 역할과 함께 적었다.

### 1. [pillcheck](https://github.com/qkrvlfg123/pillcheck) — 여러 약을 함께 복용할 때의 위험을 출처가 붙은 규칙으로 점검

- **식약처 DUR OpenAPI 실시간 조회로 판정** — 제품을 품목기준코드로 변환(허가정보 API)한 뒤 병용금기·노인주의·임부금기를 조회. 판정은 LLM이 아니라 규칙 데이터. 서비스키는 서버 환경변수로만 쓰고 응답·화면에 노출하지 않음
- **출처가 붙은 자체 상호작용 규칙 23건** — 심각도 HIGH 8 / MEDIUM 13 / LOW 2, 근거수준 강 2 / 중 15 / 약 6, 검증 상태 원문확인 12 / 기전추론 11. DUR 병용금기는 절대 금기만 등재하므로 자체 규칙을 대체하지 않는다는 점을 구분해 표기
- **DUR에 없는 조합을 추리는 구조 기반 DDI 예측 실험(LightGBM)** — PR-AUC 한쪽만 새 약 0.481, 둘 다 새 약 0.292 (양성 비율 0.13 대비). 상황을 나눠 따로 평가해 "새 약에 약하다" 를 숫자로 드러냄
- 누수 점검: 중복 쌍 406건 제거, 구조가 같은 약물 28개를 같은 분할에 배치, 학습·시험 겹침을 실행 시 `assert` 로 확인. 불균형은 가중치 대신 임계값 조정 + PR-AUC 평가
- 개인 풀스택 프로젝트

### 2. [omop-cdm-cohort-analysis](https://github.com/qkrvlfg123/omop-cdm-cohort-analysis) — OMOP-CDM 코호트 정의와 적응증 교란 확인

- **Eunomia 2,694명에서 SQL 21개로 신규 사용자 코호트 2,630명 정의** — 탈락한 64명은 전부 "지표일이 관찰기간 밖". 선정 흐름을 단계별 표로 남김
- **1년 내 위장관 출혈 누적 발생률 celecoxib 19.7% 대 diclofenac 14.9%** (RR 1.32, 95% CI 1.09\~1.59)
- **그 차이를 약의 효과로 읽지 않았다** — celecoxib 군의 소화성 궤양 과거력이 36.6%, diclofenac 군은 15.9%(SMD 0.48). 층화하면 과거력 없는 층에서 9.8% 대 14.5%로 **방향이 뒤집혀** 적응증 교란으로 결론
- 검증: 연속 복용 기간 묶기를 CDM 내장 `drug_era` 와 대조해 4,304건 일치, 제외 조건을 `NOT EXISTS`·`LEFT JOIN`·`EXCEPT` 세 방식으로 짜 같은 수 확인, ACHILLES 집계와 코호트 인원 교차 확인
- 같은 SQL 을 MIMIC-IV demo OMOP 에 수정 없이 실행해 CDM 의 이식성과 한계(용어 사전 부재, 관찰기간 중앙값 65일)를 함께 확인 · 개인 프로젝트

### 3. [ngs-variant-calling-pipeline](https://github.com/qkrvlfg123/ngs-variant-calling-pipeline) — 한 명령으로 완주하는 germline 변이검출 파이프라인

- **FASTQ → QC → 정렬 → 변이검출 → 필터 → 주석 → 정확도 검증까지 Snakemake rule 22개로 자동 실행**
- **GIAB HG001 정답 세트 대비 SNP precision 1.000 / recall 0.990** (TP 492, FP 0, FN 5), Indel 1.000 / 1.000. chr10 미니 패널 504 kb(암 유전자 3개 + 약물유전체 2개), 타깃 평균 depth 58.6x
- **놓친 변이 5개가 전부 같은 이유였다** — 검출은 됐지만 hard filter 의 `MQ < 40` 에서 탈락, 다섯 개 모두 CYP2C 유사 유전자 구간. **평가 데이터에 맞춰 필터를 고치지 않고** 원인과 맞교환을 기록
- **좋은 수치가 나온 조건을 의심했다** — precision 1.000 의 이유를 데이터 준비 경로(이미 정렬된 BAM 에서 타깃 구간만 원격 슬라이싱)에서 찾아 "정확도가 낙관적일 수 있다" 를 한계에 함께 적음
- 약물유전체 다섯 자리를 GIAB 정답과 자동 대조해 CYP2C19 `*2` het, CYP2C9 `*2` het 검출. star allele 은 확정이 아닌 **추정**으로 표기하고 추정인 이유를 명시 · 개인 프로젝트

## 분석을 남기는 방식

결과만 올리지 않고, 같은 결과가 다시 나오는지와 판단의 근거가 남아 있는지를 저장소마다 같은 기준으로 확인한다.

- **목표·규칙 선행 정의(SPEC)와 판단 기록(DECISIONS)** — 기준값을 왜 그 값으로 두었는지, 고려한 대안과 영향까지 적는다. 분석이 끝난 뒤 정리한 문서는 **사후 정리 문서임을 문서 머리에 밝힌다.**
- **재실행 일치** — 같은 조건으로 두 번 돌리는 것으로는 부족해서, 조건을 하나 바꿔(해시 시드, 작업 폴더 경로, 스레드 수) 돌린 뒤 산출물을 바이트 단위로 비교하고 커밋된 결과와도 대조한다. 이 확인으로 **재현되지 않던 산출물 2건을 찾아 고쳤다** — 선언한 파이프라인이 실제 실행 명령과 달랐던 것, 커밋된 데모 결과가 코드로 재생성되지 않던 것.
- **검증 도구를 반대 방향으로 시험** — 수치를 일부러 어긋나게 바꿔 대조 도구가 잡아내는지 확인하고, 잡지 못하는 범위는 근거와 함께 적는다. 이 프로필의 숫자도 출처 저장소와 자동 대조한다(`tests/`).
- **불리한 결과를 지우지 않는다** — 발표 뒤 발견한 학습 데이터 오류, 큰 모델의 이득이 신뢰구간 안이었다는 결론, 통계적 유의에 미달한 표본 모두 그대로 남겼다.

## 그 외 프로젝트

**의료 · 임상 데이터**
- [workplace-stress-detection](https://github.com/qkrvlfg123/workplace-stress-detection) — 키보드·마우스 + 손가락 PPG(HRV) 2단계 업무 스트레스 감지. 실사용 수집 데이터에서 LOSO AUC 0.48 → 0.62(직전 1분 창 → 직전 30분 평균 + 개인 기준선 보정), 2차 HRV 모델 LOSO AUC 0.722(95% CI 0.686\~0.760). 분 단위 중복 44.2% 제거, 무작위 분할(0.657)과 사람 단위 분할(0.621)의 차이를 DeLong 검정(p < 0.0001)으로 확인해 사람 단위 값을 대표값으로 채택. 표본 31명·순열검정 p = 0.10 으로 유의 미달임을 명시 · 팀 프로젝트(케어퐁), 데이터 분석·모델링 담당
- [keystroke-dynamics-parkinson-screening](https://github.com/qkrvlfg123/keystroke-dynamics-parkinson-screening) — 타이핑 패턴 기반 파킨슨 선별. **LOOCV AUC 0.874** (95% CI 0.789\~0.942) · 공개 데이터 85명 · 순열검정 p = 0.005. 피처·모델 선택까지 교차검증 안에 넣은 **Nested CV AUC 0.849 ± 0.105** 로 선택 편향의 크기(약 0.03)를 함께 제시. 학습 데이터 오류 1건을 발표 뒤 발견해 재학습하고 변경 전·후를 나란히 표기 · 팀 프로젝트, 모델 선정·학습·검증·점수화·SHAP 담당
- [elderly-depression-screening](https://github.com/qkrvlfg123/elderly-depression-screening) — 고령자 구술 텍스트 우울 위험 선별. AI-Hub 구술 데이터 5,819명(JSON 약 11.5만 개 → 화자 단위 1.24억 자), 한국어 사전학습 모델 41개 비교 후 4모델 앙상블. 배포 앙상블 **AUROC 0.661** (95% CI 0.625\~0.697), 서비스 입력 분량(앞 800자)에서는 0.604. TF-IDF + 로지스틱(0.645)과의 차이가 신뢰구간 안이라 "모델을 키운 이득은 거의 없음"을 결론에 명시 · 팀 프로젝트, 데이터 구축·학습·평가·추론 서버 담당
- [health-diet-recommendation-engine](https://github.com/qkrvlfg123/health-diet-recommendation-engine) — 질환·약물–식품 상호작용 규칙 기반 건강 메뉴 추천 엔진. 규칙 63개(질환 39 + 약물 24), 근거 문헌 60건, 회귀 테스트 27개. 데모 출력에서 오답을 발견해 매칭 로직을 다시 작성 · 팀 프로젝트, 데이터셋·규칙 로직 담당

**오믹스 · 구조생물정보**
- [single-cell-spatial-transcriptomics](https://github.com/qkrvlfg123/single-cell-spatial-transcriptomics) — PBMC3k scRNA-seq(2,638세포 → 9개 세포타입)와 Visium 마우스 뇌(2,683spot → 19개 공간 도메인) 분석. 좌표를 입력으로 쓰지 않고 발현만으로 도메인을 찾아 인접 spot 일치율 0.724(라벨 무작위 0.064)로 검증. 단핵구 아형 차등발현에서 시퀀싱 깊이 편향을 발견해 downsampling 으로 보정(DE 유전자 277개 → 50개) · 개인 프로젝트
- [AD-AlphaFold3-Reproduction](https://github.com/qkrvlfg123/AD-AlphaFold3-Reproduction) — 알츠하이머 인과 단백질의 AlphaFold3 구조 예측(Yao et al. 2024) 재현. 구조 3단백질 × 결합 2복합체를 음성 대조군 기반 라벨 순열검정으로 검정해, 변이 감별이 확인된 사례는 PILRA 구조 축 하나(p = 0.0079)뿐임을 제시 · 2인 팀, Boltz-2 축 확장·2×2 교차검증·검정 재설계 담당

**공간 데이터**
- [marswalk-mars-eva-data](https://github.com/qkrvlfg123/marswalk-mars-eva-data) — 화성 Jezero EVA 생명점수 격자 3,067칸(칸 160m). USGS 지질맵·CRISM 광물맵·CTX DEM·THEMIS 열관성·PhysioNet 등 공개 데이터를 같은 좌표계·격자로 수집·정제·정렬 · NASA Space Apps 2026(team-navis) 데이터 파트, 팀 출품작 Tech Innovator Recognition

## Skills

**핵심** — Python · SQL · scikit-learn · PyTorch · Transformers

- 검증 · 통계: 사람 단위 교차검증(LOSO·GroupKFold) · Nested CV · 부트스트랩 신뢰구간 · 순열검정 · DeLong 검정 · SHAP
- 데이터: pandas/numpy · scipy · DuckDB · LightGBM
- 임상 데이터: OMOP-CDM · R (ACHILLES)
- 오믹스: Snakemake · BWA-MEM2 · GATK · bcftools · SnpEff · Scanpy · Squidpy
- 구조생물정보: AlphaFold3 · Boltz-2 · PyMOL
- 공간 데이터: rasterio · shapely/pyogrio · GeoJSON · 래스터/벡터 정제
- 서비스: FastAPI · Flask · Streamlit · Next.js · Supabase · RAG

## 연락

- 이메일: qkrvlfg123@gmail.com
