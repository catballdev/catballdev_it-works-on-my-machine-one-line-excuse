"""Write the competition one-line excuse verbatim to the make.fun output directory.

Reads line.txt beside this script and emits a deterministic, world-readable entry.txt.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured make.fun output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt beside this script to entry.txt in the target output directory."""
    # Resolve line.txt relative to this script so cwd changes do not break lookup.
    source_path = Path(__file__).resolve().parent / "line.txt"

    # Ensure the target output directory exists before writing entry.txt.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy raw bytes for deterministic output and make entry.txt world-readable (0644).
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
