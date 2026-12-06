"""프로필 수치 대조 테스트의 역방향 시험.

대조가 통과한다는 사실만으로는 그 대조가 무언가를 막고 있는지 알 수 없다.
이 스크립트는 저장소를 임시 폴더로 복사해 프로필 README 나 출처 README 를 한 곳씩 일부러
어긋나게 바꾸고, `tests/test_profile_numbers.py` 가 **FAIL 로 보고하는지** 확인한다.

출처 README 는 대조 테스트와 같은 방식으로 구한다(형제 폴더의 복제본 → 없으면 내려받기).
구하지 못한 출처에 의존하는 사례는 "건너뜀" 으로 표시하고 판정에서 뺀다. 네트워크가 없는
환경에서 거짓 실패를 내지 않기 위한 것이다.
사례 N00 은 출처를 복사하지 않은 채 돌려, 대조가 네트워크 경로로도 이뤄지는지 확인한다.

원본 파일은 바꾸지 않는다.

    python tests/selftest_profile_numbers.py
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

# Windows 기본 콘솔(cp949)에서는 한글 일부와 치환 문자를 찍다가 UnicodeEncodeError 로 죽는다.
# 판정이 아니라 출력 때문에 실패하는 것을 막는다.
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/qkrvlfg123/{repo}/HEAD/README.md"
SOURCES = [
    "keystroke-dynamics-parkinson-screening",
    "elderly-depression-screening",
    "ngs-variant-calling-pipeline",
    "omop-cdm-cohort-analysis",
    "AD-AlphaFold3-Reproduction",
]

# (사례, 설명, 바꿀 파일(프로필 폴더 기준), 찾을 문자열, 바꿀 문자열)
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

_sources: dict[str, str | None] = {}


def source_text(repo: str) -> str | None:
    """출처 README 를 구한다. 형제 폴더의 복제본이 있으면 그것, 없으면 내려받기."""
    if repo not in _sources:
        local = ROOT.parent / repo / "README.md"
        if local.is_file():
            _sources[repo] = local.read_text(encoding="utf-8")
        else:
            try:
                with urllib.request.urlopen(RAW.format(repo=repo), timeout=20) as resp:
                    _sources[repo] = resp.read().decode("utf-8")
            except (urllib.error.URLError, TimeoutError, OSError):
                _sources[repo] = None
    return _sources[repo]


def _stage(tmp: Path, with_sources: bool) -> Path:
    repo = tmp / "qkrvlfg123"
    (repo / "tests").mkdir(parents=True)
    shutil.copy(ROOT / "README.md", repo / "README.md")
    shutil.copy(ROOT / "tests" / "test_profile_numbers.py", repo / "tests" / "test_profile_numbers.py")
    if with_sources:
        for name in SOURCES:
            text = source_text(name)
            if text is not None:
                (tmp / name).mkdir(exist_ok=True)
                (tmp / name / "README.md").write_text(text, encoding="utf-8")
    return repo


def _run(repo: Path) -> tuple[int, str]:
    proc = subprocess.run([sys.executable, str(repo / "tests" / "test_profile_numbers.py")],
                          cwd=str(repo), capture_output=True, text=True,
                          encoding="utf-8", errors="replace")
    return proc.returncode, proc.stdout or ""


def run_case(rel: str, old: str, new: str) -> tuple[str, str]:
    tmp = Path(tempfile.mkdtemp(prefix="profile_selftest_"))
    try:
        repo = _stage(tmp, with_sources=True)
        target = (repo / rel).resolve()
        if not target.is_file():
            return "건너뜀", "출처 README 를 구하지 못해 적용할 수 없음"
        text = target.read_text(encoding="utf-8")
        if old not in text:
            return "덮이지 않음", f"바꿀 문자열을 찾지 못했다: {old!r}"
        target.write_text(text.replace(old, new, 1), encoding="utf-8")
        code, out = _run(repo)
        first = next((ln for ln in out.splitlines() if ln.startswith("FAIL")), "")
        return ("잡힘" if code != 0 and "FAIL" in out else "덮이지 않음"), first[:76]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def run_network_case() -> tuple[str, str]:
    """출처 복제본을 두지 않고 돌려, 네트워크로 읽은 출처와 대조가 이뤄지는지 확인한다."""
    tmp = Path(tempfile.mkdtemp(prefix="profile_selftest_net_"))
    try:
        repo = _stage(tmp, with_sources=False)
        target = repo / "README.md"
        target.write_text(target.read_text(encoding="utf-8")
                          .replace("LOOCV AUC 0.874", "LOOCV AUC 0.884", 1), encoding="utf-8")
        code, out = _run(repo)
        if "건너뜀" in out:
            return "건너뜀", "네트워크로 출처를 읽지 못함"
        first = next((ln for ln in out.splitlines() if ln.startswith("FAIL")), "")
        return ("잡힘" if code != 0 and "FAIL" in out else "덮이지 않음"), first[:76]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main() -> int:
    rows = [("N00", "출처 복제본 없이 네트워크로 대조") + run_network_case()]
    rows += [(cid, desc) + run_case(rel, old, new) for cid, desc, rel, old, new in CASES]
    width = max(len(d) for _, d, *_ in rows)
    print("프로필 수치 대조 테스트의 역방향 시험\n")
    print(f"{'ID':5s} {'바꾼 내용':{width}s} 결과")
    for cid, desc, status, detail in rows:
        print(f"{cid:5s} {desc:{width}s} {status}  {detail}")
    missed = [cid for cid, _, status, _ in rows if status == "덮이지 않음"]
    skipped = [cid for cid, _, status, _ in rows if status == "건너뜀"]
    caught = len([r for r in rows if r[2] == "잡힘"])
    print(f"\n{len(rows)}개 중 {caught}개를 대조가 잡아냈다."
          + (f" 건너뛴 사례(출처를 못 구함): {', '.join(skipped)}." if skipped else "")
          + (f" 덮이지 않은 사례: {', '.join(missed)}" if missed else " 덮이지 않은 사례 없음."))
    return 1 if missed else 0


if __name__ == "__main__":
    sys.exit(main())
