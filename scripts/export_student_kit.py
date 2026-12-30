"""Build the student laboratory repository from the filled-in labs (course repository).

    python scripts/export_student_kit.py ../BAM-Applied-Math-Lab

The filled-in labs live in `labs-solved/`. Each file `labs/labNN.py` there is a MASTER: it runs
as the solved lab, and it carries the student template inside markers:

    # @@solution
    return r * x ...                      <- kept in the solved lab, removed from the template
    # @@template
    #| # TODO: return the derivative      <- becomes real code in the template
    #| raise NotImplementedError("Step 1")
    # @@end

The script copies the provided files (app, dashboard, tests, configuration) unchanged and writes the
templates. Files that belong only to the student repository (README, SETUP, requirements, workflows)
are not touched. So the solved labs and the templates can never drift apart.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "labs-solved"
PROVIDED = ["app.py", "update.py", "pytest.ini", "dashboard", "tests", ".streamlit"]
# requirements.txt, check_setup.py, README.md, SETUP.md, .gitignore and .github belong to the student repository.


def make_template(master: str) -> str:
    out, mode = [], "keep"
    for line in master.split("\n"):
        tag = line.strip()
        if tag == "# @@solution":
            mode = "solution"
        elif tag == "# @@template":
            mode = "template"
        elif tag == "# @@end":
            mode = "keep"
        elif mode == "keep":
            out.append(line)
        elif mode == "template":
            indent = line[: len(line) - len(line.lstrip())]
            body = line.strip()
            assert body.startswith("#|"), f"template lines must start with '#|': {line!r}"
            out.append(indent + body[3:] if len(body) > 2 else "")
    return "\n".join(out)


def main(target: Path) -> None:
    for name in PROVIDED:
        src, dst = ROOT / name, target / name
        if src.is_dir():
            if dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
        else:
            shutil.copy2(src, dst)
    (target / "labs").mkdir(exist_ok=True)
    (target / "labs" / "__init__.py").write_text("", encoding="utf-8")
    for master in sorted((ROOT / "labs").glob("lab*.py")):
        (target / "labs" / master.name).write_text(make_template(master.read_text(encoding="utf-8")), encoding="utf-8")
        print("template written:", master.name)
    print("provided files copied:", ", ".join(PROVIDED))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]).resolve())
