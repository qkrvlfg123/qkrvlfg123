### 안녕하세요, 박혜윤입니다

의생명과학 전공 → 의료·생체신호 데이터 분석·ML
**관심 분야** &nbsp;임상 데이터 · 실사용근거(RWE) · 신약
**주로 쓰는 것** &nbsp;Python · SQL · scikit-learn · PyTorch · Transformers · FastAPI

성능이 잘 나오면 일단 의심하는 편입니다. 저장소마다 사전 정의(`SPEC`)와 판단 기록(`DECISIONS`), 재실행 일치 결과를 같이 둡니다.

### 돌아가는 것

| 서비스 | 내용 |
|---|---|
| [파킨슨 타이핑 선별](https://keystroke-dynamics-parkinson-screening.streamlit.app) | 타이핑 리듬으로 위험도 점수화 (Streamlit) |
| [케어퐁 데모](https://carepong-demo.vercel.app) | 브라우저에서 키·마우스 과부하 지수 산출, 전송 없음 |
| [약물 상호작용 음성 비서](https://voice-assistant-qkrvlfg123.vercel.app) | 말로 묻고 음성으로 답하는 DUR 점검 |
| [사랑방 자서전](https://sarangbang-autobiography.vercel.app/) | 고령자 구술 자서전 (팀 서비스, 분석 파트 담당) |
| [KioBridge](https://kiobridge-app-swart.vercel.app/) | 고령자 키오스크 보조 (팀 서비스, 추천 엔진 담당) |

### 대표 프로젝트

| 저장소 | 내용 |
|---|---|
| [workplace-stress-detection](https://github.com/qkrvlfg123/workplace-stress-detection) | 키·마우스 + 손가락 PPG로 업무 부하 감지. 중복 44.2% 제거 후 LOSO AUC 0.62 |
| [elderly-depression-screening](https://github.com/qkrvlfg123/elderly-depression-screening) | 구술 전사 텍스트 우울 위험 선별 + 추론 API. AUROC 0.661 |
| [keystroke-dynamics-parkinson-screening](https://github.com/qkrvlfg123/keystroke-dynamics-parkinson-screening) | 타이핑 리듬 기반 파킨슨 선별. LOOCV AUC 0.874 |
| [pillcheck](https://github.com/qkrvlfg123/pillcheck) | 식약처 DUR 기반 약물 상호작용 점검. 자체 규칙 23건 전건 출처 표기 |

검증 설계와 한계, 팀 프로젝트의 담당 범위는 각 저장소 README에 있습니다.
그 외: [glp1-faers-signal-detection](https://github.com/qkrvlfg123/glp1-faers-signal-detection) · [health-diet-recommendation-engine](https://github.com/qkrvlfg123/health-diet-recommendation-engine) · [marswalk-mars-eva-data](https://github.com/qkrvlfg123/marswalk-mars-eva-data)

<details>
<summary><b>학습 중 — 공개 데이터로 돌려 보는 중인 분야</b></summary>

맡아서 한 일이 아니라 학습 기록입니다.

- [omop-cdm-cohort-analysis](https://github.com/qkrvlfg123/omop-cdm-cohort-analysis) — OMOP-CDM 코호트 정의와 적응증 교란 (층화 시 방향 역전)
- [ngs-variant-calling-pipeline](https://github.com/qkrvlfg123/ngs-variant-calling-pipeline) — germline 변이검출 (Snakemake)
- [single-cell-spatial-transcriptomics](https://github.com/qkrvlfg123/single-cell-spatial-transcriptomics) — scRNA-seq·Visium 공간 도메인
- [AD-AlphaFold3-Reproduction](https://github.com/qkrvlfg123/AD-AlphaFold3-Reproduction) — AlphaFold3 구조 예측 재현

</details>

### Skills

- **검증·통계** &nbsp;LOSO/GroupKFold · Nested CV · 부트스트랩 CI · 순열검정 · DeLong · SHAP
- **데이터** &nbsp;pandas/numpy · scipy · DuckDB · LightGBM
- **임상 데이터** &nbsp;OMOP-CDM · R (ACHILLES)
- **오믹스** &nbsp;Snakemake · GATK · Scanpy · Squidpy
- **서비스** &nbsp;FastAPI · Streamlit · Next.js · Supabase

### 연락

qkrvlfg123@gmail.com
