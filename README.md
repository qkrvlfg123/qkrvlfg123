# 박혜윤

AUC가 잘 나오면 먼저 의심한다. 누수·중복·라벨 오류를 직접 찾아내고, 바로잡은 뒤의 숫자만 기록에 남긴다.
의생명과학 전공과 암 연구실 경험으로, 데이터가 사람의 몸에서 어떻게 만들어지는지부터 읽고 분석을 설계한다.

의생명과학 학사 · 암 연구실 경험 · 관심: 의료 데이터 기반 ML/DL · 임상 데이터 · 신약

## ⭐ 대표 프로젝트

대표 프로젝트 넷. 팀 프로젝트는 담당 범위를 함께 적었고, 공부 중인 영역은 아래 "학습 중인 영역" 에 따로 묶었다.

### 1. [workplace-stress-detection](https://github.com/qkrvlfg123/workplace-stress-detection) — 키보드·마우스와 손가락 PPG 로 업무 스트레스를 감지

- **2단계 구조.** 1차는 키보드·마우스 행동(로지스틱 회귀), 2차는 손가락 PPG 에서 뽑은 HRV. 1차로 상시 감지하고, 신호가 뜨면 2차로 확인하는 설계
- 실사용 수집 데이터에서 **LOSO AUC 0.48 → 0.62** — 직전 1분 창을 직전 30분 평균으로 바꾸고 개인 기준선 보정(shrinkage)을 더한 결과. **2차 HRV 모델 LOSO AUC 0.722** (95% CI 0.686\~0.760)
- **같은 사람이 양쪽에 들어가는 것을 막았다.** 분 단위 중복 44.2% 를 제거하고, 무작위 분할(0.657)과 사람 단위 분할(0.621)의 차이를 DeLong 검정(p < 0.0001)으로 확인해 **낮은 쪽인 사람 단위 값을 대표값으로** 채택
- **유의 미달을 그대로 적었다.** 표본 31명, 순열검정 p = 0.10. 사람 안에서만 라벨을 섞은 귀무 평균이 0.551 이라 기준선도 0.5 가 아니라 약 0.55 로 본다. 확실한 근거는 공개 데이터(SWELL 0.63)이고 자체 데이터는 그 방향을 재현한 것으로 둔다
- **측정 대상을 "업무 부하" 로 한정했다.** 자가보고 스트레스를 라벨로 두면 AUC 0.482, 지수와 자가보고의 상관은 r = 0.009. 체감 스트레스를 맞힌다고 말할 수 없어 서비스 문구도 "평소보다 몰리는 구간 알림" 으로 정했다
- 배포까지 간 서비스 — 브라우저 데모, 클라이언트 릴리스, 백엔드 문서가 공개로 남아 있다 · 팀 프로젝트(케어퐁), 데이터 분석·모델링 담당

### 2. [elderly-depression-screening](https://github.com/qkrvlfg123/elderly-depression-screening) — 구술 전사 텍스트에서 우울 위험을 선별하고 추론 API로 서빙

- **AI-Hub 고령자 구술 데이터 5,819명**(JSON 약 11.5만 개 → 화자 단위 1.24억 자)을 화자 단위로 통합하고, 구어 전사문이라 문장부호가 불규칙한 점을 KSSDS 문장 분리로 보정한 뒤 문장 경계로 청킹
- 한국어 사전학습 Transformer 4종(KoBigBird ×2 · KLUE-RoBERTa · KLUE-BERT)을 파인튜닝해 평균 앙상블. 배포 앙상블 **AUROC 0.661** (95% CI 0.625\~0.697), 서비스 입력 분량(앞 800자)에서는 0.604
- **모델을 키운 이득이 거의 없다고 결론에 적었다** — TF-IDF + 로지스틱이 0.645 이고 앙상블과의 차이가 신뢰구간 안. 발표값 0.674 는 평가 화자로 조합을 고른 값이라 0.661 로 정정
- 학습·평가·서빙이 **청킹과 집계를 같은 모듈(`common.py`)로 공유**하고, 그 공유가 깨지지 않았는지를 검사 스크립트가 CI에서 확인. FastAPI `/predict` 가 원점수 → 행복지수 → 3단계 등급까지 반환
- 모델 가중치와 원본 데이터는 라이선스(AI-Hub 재배포 금지)로 저장소에 넣지 않았다. 저장소에서 확인되는 것은 코드 · 결과 JSON · 검증이며, 서버를 그대로 띄우려면 가중치가 따로 필요
- 팀 프로젝트, 데이터 구축·학습·평가·추론 API 담당

### 3. [keystroke-dynamics-parkinson-screening](https://github.com/qkrvlfg123/keystroke-dynamics-parkinson-screening) — 타이핑 리듬으로 파킨슨 위험을 선별

- **공개 데이터 85명**(파킨슨 42 / 대조 43)에서 원시 키입력 177,513행을 1인 1행으로 요약하고, 지표 후보에서 누름시간 변동 **피처 3개**(`hold_std` · `left_cv` · `hold_p90`)까지 좁힘
- **LOOCV AUC 0.874** (95% CI 0.789\~0.942) · **순열검정 p = 0.005** — 누적 기여는 hold_std 0.797 → +left_cv 0.858 → +hold_p90 0.874
- 피처·모델 선택까지 교차검증 안에 넣은 **Nested CV AUC 0.849 ± 0.105** 로 선택 편향의 크기(약 0.03)를 함께 제시. 다른 데이터셋으로 바꿔 검증 0.944 / 0.856
- **라벨 누수 변수 4개를 먼저 뺐다** — `updrs108` · `afTap` · `sTap` · `nqScore` 는 진단 과정에서 나온 값이라 쓰면 성능이 올라가지만 선별 목적에 맞지 않음
- 발표 뒤 학습 데이터 1건의 왼손 지표 오기록을 발견해 결측 처리하고 재학습. 변경 전 결과를 `results/before_fix/` 에 남겨 전·후를 나란히 표기
- 학습된 모델과 컷오프가 저장소에 있어 `streamlit run app.py` 로 바로 실행 · 팀 프로젝트, 모델 선정·학습·검증·점수화·SHAP 담당

### 4. [pillcheck](https://github.com/qkrvlfg123/pillcheck) — 여러 약을 함께 복용할 때의 위험을 출처가 붙은 규칙으로 점검

- **식약처 DUR OpenAPI 실시간 조회로 판정** — 제품을 품목기준코드로 변환(허가정보 API)한 뒤 병용금기·노인주의·임부금기를 조회. 판정은 LLM이 아니라 규칙 데이터. 서비스키는 서버 환경변수로만 쓰고 응답·화면에 노출하지 않음
- **출처가 붙은 자체 상호작용 규칙 23건** — 심각도 HIGH 8 / MEDIUM 13 / LOW 2, 근거수준 강 2 / 중 15 / 약 6, 검증 상태 원문확인 12 / 기전추론 11. DUR 병용금기는 절대 금기만 등재하므로 자체 규칙을 대체하지 않는다는 점을 구분해 표기
- **말로 묻는 화면까지 배포** — [음성 비서](https://voice-assistant-qkrvlfg123.vercel.app) 는 브라우저 음성 인식으로 받아쓰고 약물 4축 엔진의 판정을 음성으로 읽어 준다. Vercel 서버리스 함수로 올라가 있고 키 없이 동작. 배포 번들이 원본 엔진과 같은지는 회귀 테스트가 파일 단위로 대조
- **DUR에 없는 조합을 추리는 구조 기반 DDI 예측 실험(LightGBM)** — PR-AUC 한쪽만 새 약 0.481, 둘 다 새 약 0.292 (양성 비율 0.13 대비). 상황을 나눠 따로 평가해 "새 약에 약하다" 를 숫자로 드러냄
- 누수 점검: 중복 쌍 406건 제거, 구조가 같은 약물 28개를 같은 분할에 배치, 학습·시험 겹침을 실행 시 `assert` 로 확인. 불균형은 가중치 대신 임계값 조정 + PR-AUC 평가
- 개인 풀스택 프로젝트

## 분석을 남기는 방식

결과만 올리지 않고, 같은 결과가 다시 나오는지와 판단의 근거가 남아 있는지를 저장소마다 같은 기준으로 확인한다.

- **목표·규칙 선행 정의(SPEC)와 판단 기록(DECISIONS)** — 기준값을 왜 그 값으로 두었는지, 고려한 대안과 영향까지 적는다. 분석이 끝난 뒤 정리한 문서는 **사후 정리 문서임을 문서 머리에 밝힌다.**
- **재실행 일치** — 같은 조건으로 두 번 돌리는 것으로는 부족해서, 조건을 하나 바꿔(해시 시드, 작업 폴더 경로, 스레드 수) 돌린 뒤 산출물을 바이트 단위로 비교하고 커밋된 결과와도 대조한다.
  - 이 확인으로 **재현되지 않던 산출물 2건을 찾아 고쳤다** — 선언한 파이프라인이 실제 실행 명령과 달랐던 것, 커밋된 데모 결과가 코드로 재생성되지 않던 것.
- **검증 도구를 반대 방향으로 시험** — 수치를 일부러 어긋나게 바꿔 대조 도구가 잡아내는지 확인하고, 잡지 못하는 범위는 근거와 함께 적는다. 이 프로필의 숫자도 출처 저장소와 자동 대조한다(`tests/`).
- **불리한 결과를 지우지 않는다** — 발표 뒤 발견한 학습 데이터 오류, 큰 모델의 이득이 신뢰구간 안이었다는 결론, 통계적 유의에 미달한 표본 모두 그대로 남겼다.

## 그 외 프로젝트

**의료 · 임상 데이터**
- [glp1-faers-signal-detection](https://github.com/qkrvlfg123/glp1-faers-signal-detection) — GLP-1 수용체작용제 네 약물의 이상반응 신고 비교.
  - FAERS 공개본에서 약물 4종 × 이상반응군 14개 = 56개 조합의 ROR·PRR·IC 를 계산하고, **약과 무관한 음성 대조를 약마다 따로 계산해 그 약의 바탕으로 사용**했다.
  - 1.0 을 기준으로 읽으면 신고 환경이 다른 약끼리 비교되므로, 바탕 대비로 바꾼 뒤 앞 단계의 해석 하나가 받쳐지지 않는 것을 확인해 그대로 기록.
  - 판정 근거는 해설 기사가 아니라 식약처·FDA 허가사항 원문과 보도자료로 고정 · 개인 프로젝트
- [health-diet-recommendation-engine](https://github.com/qkrvlfg123/health-diet-recommendation-engine) — 질환·약물–식품 상호작용 규칙 기반 건강 메뉴 추천 엔진.
  - 규칙 63개(질환 39 + 약물 24), 근거 문헌 60건, 회귀 테스트 27개.
  - 데모 출력에서 오답을 발견해 매칭 로직을 다시 작성 · 팀 프로젝트, 데이터셋·규칙 로직 담당

## 학습 중인 영역

공개 데이터로 직접 돌려 보며 익히는 중인 분야. 위의 대표 프로젝트와 달리 담당 업무가 아니라 학습 기록이다.

**임상 데이터 규격 · 유전체**
- [omop-cdm-cohort-analysis](https://github.com/qkrvlfg123/omop-cdm-cohort-analysis) — OMOP-CDM 코호트 정의와 적응증 교란 확인.
  - Eunomia 2,694명에서 SQL 21개로 신규 사용자 코호트 2,630명을 정의하고, 1년 내 위장관 출혈 누적 발생률 celecoxib 19.7% 대 diclofenac 14.9% (RR 1.32, 95% CI 1.09\~1.59) 산출.
  - **그 차이를 약의 효과로 읽지 않았다** — 소화성 궤양 과거력이 36.6% 대 15.9%(SMD 0.48)로 갈려 있고, 층화하면 과거력 없는 층에서 방향이 뒤집혀 적응증 교란으로 결론.
  - 같은 SQL 을 MIMIC-IV demo OMOP 에 수정 없이 실행해 이식성과 한계를 함께 확인 · 개인 프로젝트
- [ngs-variant-calling-pipeline](https://github.com/qkrvlfg123/ngs-variant-calling-pipeline) — FASTQ 에서 해석 리포트까지 한 명령으로 완주하는 germline 변이검출 파이프라인(Snakemake).
  - GIAB HG001 정답 세트 대비 **SNP precision 1.000 / recall 0.990** (TP 492, FP 0, FN 5), 타깃 평균 depth 58.6x.
  - **놓친 변이 5개가 전부 같은 이유였고**(hard filter 의 `MQ < 40`, 다섯 개 모두 CYP2C 유사 유전자 구간), 평가 데이터에 맞춰 필터를 고치지 않고 원인과 맞교환을 기록.
  - precision 1.000 이 나온 조건도 의심해 데이터 준비 경로에서 이유를 찾아 한계에 적음 · 개인 프로젝트

**오믹스 · 구조생물정보**
- [single-cell-spatial-transcriptomics](https://github.com/qkrvlfg123/single-cell-spatial-transcriptomics) — PBMC3k scRNA-seq(2,638세포 → 9개 세포타입)와 Visium 마우스 뇌(2,683spot → 19개 공간 도메인) 분석.
  - 좌표를 입력으로 쓰지 않고 발현만으로 도메인을 찾아 인접 spot 일치율 0.724(라벨 무작위 0.064)로 검증.
  - 단핵구 아형 차등발현에서 시퀀싱 깊이 편향을 발견해 downsampling 으로 보정(DE 유전자 277개 → 50개) · 개인 프로젝트
- [AD-AlphaFold3-Reproduction](https://github.com/qkrvlfg123/AD-AlphaFold3-Reproduction) — 알츠하이머 인과 단백질의 AlphaFold3 구조 예측(Yao et al. 2024) 재현.
  - 구조 3단백질 × 결합 2복합체를 음성 대조군 기반 라벨 순열검정으로 검정해, 변이 감별이 확인된 사례는 PILRA 구조 축 하나(p = 0.0079)뿐임을 제시 · 2인 팀, Boltz-2 축 확장·2×2 교차검증·검정 재설계 담당

**공간 데이터**
- [marswalk-mars-eva-data](https://github.com/qkrvlfg123/marswalk-mars-eva-data) — 화성 Jezero EVA 생명점수 격자 3,067칸(칸 160m).
  - USGS 지질맵·CRISM 광물맵·CTX DEM·THEMIS 열관성·PhysioNet 등 공개 데이터를 같은 좌표계·격자로 수집·정제·정렬 · NASA Space Apps 2026(team-navis) 데이터 파트, 팀 출품작 Tech Innovator Recognition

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
