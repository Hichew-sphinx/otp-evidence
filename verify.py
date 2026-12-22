"""Check release files and compare actual program output to the archived runs."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEXT = {".txt", ".md", ".py", ".csv", ".html"}


def main():
    lines = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    if not lines:
        raise SystemExit("Empty manifest")
    for line in lines:
        sha, name = line.split("  ", 1)
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise SystemExit(f"Missing or invalid file: {name}")
        blob = path.read_bytes()
        if hashlib.sha256(blob).hexdigest() != sha:
            if path.suffix not in TEXT or hashlib.sha256(blob.replace(b"\r\n", b"\n")).hexdigest() != sha:
                raise SystemExit(f"Checksum mismatch: {name}")
    for script, archived in [("review.py", "run.txt"), ("compare.py", "sensitivity.txt")]:
        actual = subprocess.check_output([sys.executable, script], cwd=ROOT, text=True)
        if actual != (ROOT / "results" / archived).read_text(encoding="utf-8"):
            raise SystemExit(f"Replay differs: {script}")
    print(f"{len(lines)} files and 2 replays: PASS")


if __name__ == "__main__":
    main()
