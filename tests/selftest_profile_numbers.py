"""프로필 수치 대조 테스트의 역방향 시험.

대조가 통과한다는 사실만으로는 그 대조가 무언가를 막고 있는지 알 수 없다.
이 스크립트는 저장소를 임시 폴더로 복사해 프로필 README 나 출처 README 를 한 곳씩 일부러
어긋나게 바꾸고, `tests/test_profile_numbers.py` 가 **FAIL 로 보고하는지** 확인한다.

사례 N00 은 출처 복제본을 두지 않고 돌려, 네트워크로 출처를 읽는 경로가 실제로 동작하는지
(=복제본이 없을 때도 대조가 이뤄지는지) 확인한다. 네트워크가 없으면 그 사례만 건너뛴다.

원본 파일은 바꾸지 않는다.

    python tests/selftest_profile_numbers.py
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    "keystroke-dynamics-parkinson-screening",
    "elderly-depression-screening",
    "ngs-variant-calling-pipeline",
    "omop-cdm-cohort-analysis",
    "AD-AlphaFold3-Reproduction",
]

# (사례, 설명, 바꿀 파일(프로필 기준 상대경로), 찾을 문자열, 바꿀 문자열)
CASES = [
    ("N01", "프로필의 LOOCV AUC 를 바꿈", "README.md", "LOOCV AUC 0.874", "LOOCV AUC 0.884"),
    ("N02", "프로필의 화자 수를 바꿈", "README.md", "5,819명", "5,919명"),
    ("N03", "프로필의 앙상블 AUROC 를 바꿈", "README.md", "AUROC 0.661", "AUROC 0.671"),
    ("N04", "프로필에서 인용 수치 한 개를 지움", "README.md", "p = 0.0079", "p = 유의"),
    ("N05", "프로필 링크의 계정 이름을 바꿈", "README.md",
     "https://github.com/qkrvlfg123/omop-cdm-cohort-analysis",
     "https://github.com/someone-else/omop-cdm-cohort-analysis"),
    ("N06", "출처 저장소의 README 수치를 바꿈", "../keystroke-dynamics-parkinson-screening/README.md",
     "LOOCV AUC 0.874", "LOOCV AUC 0.884"),
]


def _stage(tmp: Path, with_sources: bool) -> None:
    repo = tmp / "qkrvlfg123"
    (repo / "tests").mkdir(parents=True)
    shutil.copy(ROOT / "README.md", repo / "README.md")
    shutil.copy(ROOT / "tests" / "test_profile_numbers.py", repo / "tests" / "test_profile_numbers.py")
    if with_sources:
        for name in SOURCES:
            src = ROOT.parent / name / "README.md"
            if src.is_file():
                (tmp / name).mkdir(exist_ok=True)
                shutil.copy(src, tmp / name / "README.md")


def _run(repo: Path) -> tuple[int, str]:
    proc = subprocess.run([sys.executable, str(repo / "tests" / "test_profile_numbers.py")],
                          cwd=str(repo), capture_output=True, text=True,
                          encoding="utf-8", errors="replace")
    return proc.returncode, proc.stdout or ""


def run_case(rel: str, old: str, new: str) -> tuple[bool, str]:
    tmp = Path(tempfile.mkdtemp(prefix="profile_selftest_"))
    try:
        _stage(tmp, with_sources=True)
        target = (tmp / "qkrvlfg123" / rel).resolve()
        text = target.read_text(encoding="utf-8")
        if old not in text:
            return False, f"바꿀 문자열을 찾지 못했다: {old!r}"
        target.write_text(text.replace(old, new, 1), encoding="utf-8")
        code, out = _run(tmp / "qkrvlfg123")
        first = next((ln for ln in out.splitlines() if ln.startswith("FAIL")), "")
        return code != 0 and "FAIL" in out, first[:80]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def run_network_case() -> tuple[bool, str]:
    """출처 복제본 없이 돌려, 네트워크로 읽은 출처와 대조가 이뤄지는지 확인한다."""
    tmp = Path(tempfile.mkdtemp(prefix="profile_selftest_net_"))
    try:
        _stage(tmp, with_sources=False)
        repo = tmp / "qkrvlfg123"
        target = repo / "README.md"
        target.write_text(target.read_text(encoding="utf-8")
                          .replace("LOOCV AUC 0.874", "LOOCV AUC 0.884", 1), encoding="utf-8")
        code, out = _run(repo)
        if "건너뜀" in out and "keystroke" in out:
            return False, "네트워크로 출처를 읽지 못해 건너뜀"
        first = next((ln for ln in out.splitlines() if ln.startswith("FAIL")), "")
        return code != 0 and "FAIL" in out, first[:80]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main() -> int:
    rows = [("N00", "출처 복제본 없이 네트워크로 대조") + run_network_case()]
    rows += [(cid, desc) + run_case(rel, old, new) for cid, desc, rel, old, new in CASES]
    width = max(len(d) for _, d, *_ in rows)
    print("프로필 수치 대조 테스트의 역방향 시험\n")
    print(f"{'ID':5s} {'바꾼 내용':{width}s} 결과")
    for cid, desc, caught, detail in rows:
        print(f"{cid:5s} {desc:{width}s} {'잡힘' if caught else '덮이지 않음'}  {detail}")
    bad = [r[0] for r in rows if not r[2] and r[0] != "N00"]
    net = [r for r in rows if r[0] == "N00" and not r[2]]
    if net:
        print("\nN00 은 네트워크가 없으면 건너뛴다(판정에서 제외).")
    print(f"\n{len(rows)}개 중 {len([r for r in rows if r[2]])}개를 대조가 잡아냈다. "
          + (f"덮이지 않은 사례: {', '.join(bad)}" if bad else "덮이지 않은 사례 없음."))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
