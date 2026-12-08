"""프로필 README 에 인용한 수치가 출처 저장소의 README 와 같은지 대조한다.

이 저장소는 자체 결과가 없고, 다른 저장소의 수치를 옮겨 적은 글이다. 출처 쪽을 고치고
이 글을 그대로 두면 두 곳이 어긋난 채 남는다(그 반대도 마찬가지). 그 어긋남을 잡는다.

대조 방식: "그 숫자가 어딘가에 있는지" 가 아니라, 양쪽에서 **같은 자리를 뽑아** 비교한다.
한 항목마다 프로필용 정규식과 출처용 정규식을 따로 두고, 뽑힌 값이 같아야 한다.
같은 숫자가 문서 다른 곳에 남아 있어도 지나가지 않도록 하기 위한 것이다.

출처 README 는 두 경로로 찾는다.
  1. 이 저장소와 같은 폴더에 출처 저장소가 복제돼 있으면 그 파일(`../<저장소>/README.md`)
  2. 없으면 raw.githubusercontent.com 에서 내려받음(공개 저장소)
둘 다 안 되면 그 출처는 "건너뜀" 으로 표시하고 나머지만 판정한다. 네트워크 없는 환경에서
거짓 실패를 내지 않기 위한 것이고, 건너뛴 출처는 화면에 남는다.

    python tests/test_profile_numbers.py
"""
from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
RAW = "https://raw.githubusercontent.com/qkrvlfg123/{repo}/HEAD/README.md"

SEP = r"(?:\\~|[–~-])+"  # 문서에 따라 0.789–0.942, 0.789\~0.942 로 적혀 있다

# (항목 이름, 출처 저장소, 프로필에서 뽑을 정규식, 출처에서 뽑을 정규식)
CLAIMS = [
    ("keystroke LOOCV AUC·신뢰구간", "keystroke-dynamics-parkinson-screening",
     r"LOOCV AUC (\d\.\d{3})\*\* \(95% CI (\d\.\d{3})" + SEP + r"(\d\.\d{3})\)",
     r"LOOCV AUC (\d\.\d{3}) \(95% CI (\d\.\d{3})" + SEP + r"(\d\.\d{3})\)"),
    ("keystroke 참여자 수", "keystroke-dynamics-parkinson-screening",
     r"공개 데이터 (\d+)명", r"공개 타이핑 데이터 (\d+)명"),
    ("keystroke 순열검정 p", "keystroke-dynamics-parkinson-screening",
     r"순열검정 p = (\d\.\d{3})", r"순열검정 p = (\d\.\d{3})"),
    ("keystroke Nested CV AUC", "keystroke-dynamics-parkinson-screening",
     r"Nested CV AUC (\d\.\d{3}) ± (\d\.\d{3})", r"\*\*(\d\.\d{3}) ± (\d\.\d{3})\*\*"),
    ("elderly 앙상블 AUROC·신뢰구간", "elderly-depression-screening",
     r"AUROC (\d\.\d{3})\*\* \(95% CI (\d\.\d{3})" + SEP + r"(\d\.\d{3})\)",
     r"AUROC (\d\.\d{3}) \(95% CI (\d\.\d{3})" + SEP + r"(\d\.\d{3})\)"),
    ("elderly 앞 800자 AUROC", "elderly-depression-screening",
     r"앞 800자\)에서는 (\d\.\d{3})", r"앞 800자\) (\d\.\d{3})"),
    ("elderly 화자 수", "elderly-depression-screening",
     r"구술 데이터 ([\d,]+)명", r"구술 데이터 ([\d,]+)명"),
    ("ngs SNP precision·recall", "ngs-variant-calling-pipeline",
     r"SNP precision (\d\.\d{3}) / recall (\d\.\d{3})",
     r"SNP precision (\d\.\d{3}) / recall (\d\.\d{3})"),
    ("omop 환자 수", "omop-cdm-cohort-analysis",
     r"Eunomia ([\d,]+)명", r"Synthea 합성 환자 ([\d,]+)명"),
    ("omop 위험도비·신뢰구간", "omop-cdm-cohort-analysis",
     r"RR (\d\.\d{2}), 95% CI (\d\.\d{2})" + SEP + r"(\d\.\d{2})",
     r"RR (\d\.\d{2}), 95% CI (\d\.\d{2})" + SEP + r"(\d\.\d{2})"),
    ("omop 코호트 인원", "omop-cdm-cohort-analysis",
     r"코호트 ([\d,]+)명", r"코호트 ([\d,]+)명"),
    ("omop 군별 발생률", "omop-cdm-cohort-analysis",
     r"celecoxib (\d\d\.\d)% 대 diclofenac (\d\d\.\d)%",
     r"celecoxib (\d\d\.\d)% 대 diclofenac (\d\d\.\d)%"),
    ("pillcheck 상호작용 규칙 수", "pillcheck",
     r"상호작용 규칙 (\d+)건", r"상호작용 규칙 (\d+)건"),
    ("pillcheck DDI 실험 PR-AUC", "pillcheck",
     r"한쪽만 새 약 (\d\.\d{3}), 둘 다 새 약 (\d\.\d{3})",
     r"한쪽만 새 약 (\d\.\d{3}), 둘 다 새 약 (\d\.\d{3})"),
    ("ngs SNP TP·FP·FN", "ngs-variant-calling-pipeline",
     r"SNP precision \d\.\d{3} / recall \d\.\d{3}\*\* \(TP (\d+), FP (\d+), FN (\d+)\)",
     r"\*\*SNP 정확도\*\*[^|]*\| precision \d\.\d{3} / recall \d\.\d{3} "
     r"\(TP (\d+), FP (\d+), FN (\d+)\)"),
    ("ngs 타깃 평균 depth", "ngs-variant-calling-pipeline",
     r"평균 depth (\d\d\.\d)x", r"평균 depth (\d\d\.\d)x"),
    ("workplace 2차 HRV LOSO AUC·신뢰구간", "workplace-stress-detection",
     r"2차 HRV 모델 LOSO AUC (\d\.\d{3})\*\* \(95% CI (\d\.\d{3})" + SEP + r"(\d\.\d{3})\)",
     r"2차 HRV 모델 LOSO AUC (\d\.\d{3})\*\* \(95% CI (\d\.\d{3})" + SEP + r"(\d\.\d{3})\)"),
    ("workplace 중복 제거 비율", "workplace-stress-detection",
     r"분 단위 중복 (\d+\.\d)% 를 제거",
     r"여러 번 전송된 행이 (\d+\.\d)%였다"),
    ("glp1 조합 수", "glp1-faers-signal-detection",
     r"약물 (\d)종 × 이상반응군 (\d+)개 = (\d+)개 조합",
     r"약물 (\d)종 × 이상반응군 (\d+)개 = (\d+)개 조합"),
    ("AD PILRA 순열검정 p", "AD-AlphaFold3-Reproduction",
     r"PILRA 구조 축 하나\(p = (\d\.\d{4})\)",
     r"PILRA 구조 축 하나\(라벨 순열검정 p = (\d\.\d{4})"),
]

_cache: dict[str, str | None] = {}


def _source_readme(repo: str) -> str | None:
    if repo not in _cache:
        local = ROOT.parent / repo / "README.md"
        if local.is_file():
            _cache[repo] = local.read_text(encoding="utf-8")
        else:
            try:
                with urllib.request.urlopen(RAW.format(repo=repo), timeout=20) as resp:
                    _cache[repo] = resp.read().decode("utf-8")
            except (urllib.error.URLError, TimeoutError, OSError):
                _cache[repo] = None
    return _cache[repo]


def _extract(text: str, pattern: str) -> tuple[str, ...]:
    """정규식에 걸린 값을 돌려준다. 여러 번 걸리면 모두 같아야 한다."""
    found = re.findall(pattern, text)
    assert found, f"다음 자리를 찾지 못했다: {pattern}"
    values = [f if isinstance(f, tuple) else (f,) for f in found]
    assert len(set(values)) == 1, f"같은 자리의 값이 문서 안에서 서로 다르다: {set(values)}"
    return values[0]


def test_profile_patterns_all_match():
    """대조 목록의 모든 자리가 프로필 README 에서 실제로 뽑혀야 한다(목록이 낡지 않도록)."""
    for name, _repo, profile_pattern, _src in CLAIMS:
        try:
            _extract(README, profile_pattern)
        except AssertionError as e:
            raise AssertionError(f"{name}: {e}") from None


def test_quoted_numbers_match_source_repositories():
    """프로필에서 뽑은 값과 출처에서 뽑은 값이 같아야 한다."""
    skipped, bad = [], []
    for name, repo, profile_pattern, source_pattern in CLAIMS:
        source = _source_readme(repo)
        if source is None:
            skipped.append(repo)
            continue
        mine = _extract(README, profile_pattern)
        theirs = _extract(source, source_pattern)
        if mine != theirs:
            bad.append(f"{name}: 프로필 {mine} vs {repo} {theirs}")
    if skipped:
        print(f"      건너뜀(출처를 읽지 못함): {', '.join(sorted(set(skipped)))}")
    assert not bad, "; ".join(bad)
    assert len(set(skipped)) < len({c[1] for c in CLAIMS}), "출처를 하나도 읽지 못해 대조한 항목이 없다"


def test_repository_links_point_to_own_account():
    """본문의 저장소 링크가 본인 계정을 가리켜야 한다."""
    links = re.findall(r"https://github\.com/([\w-]+)/([\w.-]+)", README)
    assert links, "저장소 링크를 찾지 못했다"
    owners = {owner for owner, _ in links}
    assert owners == {"qkrvlfg123"}, owners
    for repo in {c[1] for c in CLAIMS}:
        assert any(name == repo for _, name in links), f"{repo} 링크가 없다"


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"PASS  {name}")
        except AssertionError as e:
            failed += 1
            print(f"FAIL  {name}: {e}")
    print(f"\n{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)
