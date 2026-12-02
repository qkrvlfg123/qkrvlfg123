# 박혜윤

AUC가 잘 나오면 먼저 의심한다. 누수·중복·라벨 오류를 직접 찾아내고, 바로잡은 뒤의 숫자만 기록에 남긴다.
의생명과학 전공과 암 연구실 경험으로, 데이터가 사람의 몸에서 어떻게 만들어지는지부터 읽고 분석을 설계한다.

의생명과학 학사 · 암 연구실 경험 · 관심: 의료 데이터 기반 ML/DL · 임상 데이터 · 신약

## ⭐ 대표 프로젝트

### 1. [workplace-stress-detection](https://github.com/qkrvlfg123/workplace-stress-detection) — 키보드·마우스 + 손가락 PPG(HRV) 2단계 업무 스트레스 감지

- **실사용 수집 데이터 LOSO AUC 0.48 → 0.62** (직전 1분 창 → 직전 30분 평균 + 개인 기준선 보정). 보관 파일로 지금 재현되는 값 0.649 (95% CI 0.572\~0.744)
- **2차 HRV 모델 LOSO AUC 0.722** (95% CI 0.686\~0.760 · 60초 757창 · 4피처)
- **개인화 자동화 파이프라인** — 야간 배치로 개인 기준선을 갱신해 다음 날 판정에 반영
- 검증: 분 단위 중복 44.2% 제거, 무작위 분할(AUC 0.657)과 사람 단위 분할(0.621)의 차이를 DeLong 검정으로 확인(p < 0.0001) 후 사람 단위 값을 대표값으로 채택
- 한계: 표본 31명, 순열검정 p = 0.10 으로 통계적 유의에는 미달
- 데스크톱 펫 서비스 케어퐁(CarePong)의 데이터 분석 파트. 팀 프로젝트 · 데이터 분석·모델링 담당 (앱·백엔드·수집 서버는 범위 밖)

### 2. [keystroke-dynamics-parkinson-screening](https://github.com/qkrvlfg123/keystroke-dynamics-parkinson-screening) — 타이핑 패턴 기반 파킨슨 선별

- **LOOCV AUC 0.874** (95% CI 0.789\~0.942) · 공개 데이터 85명 · 누름 시간 변동 3피처 · 순열검정 p = 0.005
- **피처·모델 선택까지 교차검증 안에 넣은 Nested CV AUC 0.849 ± 0.105** — 고정 피처로 잰 값과의 차이 약 0.03 이 선택 편향의 크기
- **학습 데이터 오류 1건을 발표 뒤 발견해 결측 처리·재학습** (AUC 0.860 → 0.874). 발표 당시 값을 지우지 않고 변경 전·후로 나란히 표기
- SHAP 으로 피처 기여를 해석하고, 확률을 0\~100점 건강 점수 · 3구간 판정으로 바꿔 데모 앱에 연결
- 팀 프로젝트 · 모델 선정·학습·검증·점수화·SHAP 담당

### 3. [elderly-depression-screening](https://github.com/qkrvlfg123/elderly-depression-screening) — 고령자 구술 텍스트 우울 위험 선별

- **AI-Hub 고령자 구술 데이터 5,819명** (JSON 약 11.5만 개 → 화자 단위 통합 · 1.24억 자)
- **한국어 사전학습 모델 41개 학습·비교 후 4모델 앙상블** (KoBigBird 2개 + KLUE-RoBERTa + KLUE-BERT)
- **배포 앙상블 AUROC 0.661** (95% CI 0.625\~0.697) · 서비스 입력 분량(앞 800자)에서는 0.604
- 검증: TF-IDF + 로지스틱 회귀(0.645)와의 차이가 신뢰구간 안이라 "모델을 키운 이득은 거의 없음"을 결론에 명시. 한 화자에 정답이 여럿인 라벨 불일치 4명 제외
- FastAPI 추론 서버, 행복지수 0\~100 · 3구간 판정으로 서비스 연결
- 팀 프로젝트 · 데이터 분석(데이터 구축·학습·평가·추론 서버) 담당 · 팀 서비스 데모: https://sarangbang-autobiography.vercel.app/

## 그 외 프로젝트

**의료 · 임상 데이터**
- [health-diet-recommendation-engine](https://github.com/qkrvlfg123/health-diet-recommendation-engine) — 질환·약물–식품 상호작용 규칙 기반 건강 메뉴 추천 엔진. 엔진이 쓰는 규칙 63개(질환 39 + 약물 24), 근거 문헌 60건, 회귀 테스트 27개. 데모 출력에서 오답을 발견해 매칭 로직을 다시 작성 · 팀 프로젝트, 데이터셋·규칙 로직 담당 · 팀 서비스 데모: https://kiobridge-app-swart.vercel.app/
- [pillcheck](https://github.com/qkrvlfg123/pillcheck) — 여러 약을 함께 복용할 때의 위험을 출처가 붙은 규칙으로 점검하는 서비스. 식약처 DUR OpenAPI 실시간 조회, 판정은 LLM 아닌 규칙 데이터. 구조 기반 DDI 예측 실험(LightGBM)에서 중복 쌍 406건 제거·약물 단위 분할로 누수를 차단하고 S1/S2/S3 상황별로 따로 평가 · 개인 풀스택 프로젝트
- [omop-cdm-cohort-analysis](https://github.com/qkrvlfg123/omop-cdm-cohort-analysis) — OMOP-CDM 공개 데이터(Eunomia 2,694명)에서 SQL 21개로 NSAID 신규 사용자 코호트를 정의하고 위장관 출혈 발생률 분석. 보정 전 차이(RR 1.32)가 적응증 교란임을 기저 특성 균형(SMD)·층화로 확인 · 개인 프로젝트

**오믹스 · 구조생물정보**
- [ngs-variant-calling-pipeline](https://github.com/qkrvlfg123/ngs-variant-calling-pipeline) — FASTQ → QC → 정렬 → 변이검출 → 주석 → 정확도 검증까지 한 명령으로 재현되는 Snakemake 파이프라인. GIAB HG001 chr10 미니 패널에서 SNP precision 1.000 / recall 0.990, Indel 1.000 / 1.000 · 개인 프로젝트
- [single-cell-spatial-transcriptomics](https://github.com/qkrvlfg123/single-cell-spatial-transcriptomics) — PBMC3k scRNA-seq(2,638세포 → 9개 세포타입)와 Visium 마우스 뇌(2,683spot → 19개 공간 도메인) 분석. 단핵구 아형 차등발현에서 시퀀싱 깊이 편향을 발견해 downsampling 으로 보정(DE 유전자 277개 → 50개) · 개인 프로젝트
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
