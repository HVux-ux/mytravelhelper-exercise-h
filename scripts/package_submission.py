"""Package tracked source/evidence plus the separate Exercise A PDF."""

from pathlib import Path
import subprocess
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "MyTravelHelper_Submission.zip"
PDF = ROOT / "Exercise_A_Report.pdf"

if not PDF.is_file():
    raise SystemExit("The copied Exercise A PDF is missing")

tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode("utf-8").split("\0")
with ZipFile(ARCHIVE, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
    for relative in filter(None, tracked):
        path = ROOT / relative
        if not path.is_file():
            raise SystemExit(f"Tracked file missing: {relative}")
        archive.write(path, f"MyTravelHelper/{relative}")
    archive.write(PDF, "MyTravelHelper/Exercise_A_Report.pdf")

print(f"{ARCHIVE} ({len(list(filter(None, tracked))) + 1} files)")
