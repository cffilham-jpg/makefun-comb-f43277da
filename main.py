"""Write and validate a single sales line in the configured output directory.
The comb pitch makes its value about shine, keeping the absurd sale confident.
"""

import hashlib
import os
import tempfile
from pathlib import Path

TEXT = 'Premium comb, $40 — for the shine, not the hair.'
CHAR_LIMIT = 199


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    for candidate in (Path("/output"), Path("out")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return Path(tempfile.mkdtemp(prefix="makefun-comb-f43277da-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != TEXT:
        raise ValueError("entry.txt content does not match TEXT")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("entry.txt length must be 1-199 characters")
    if text.endswith("\n"):
        raise ValueError("entry.txt must not end with a newline")
    if text != text.strip():
        raise ValueError("entry.txt must not have leading or trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(TEXT.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
