import os
from pathlib import Path

ENTRY = (
    "3:00 PM. Your mug here. Empty since 11:15, I've been promoted "
    "to pen holder for two pens and a ruler. Refill me before I "
    "start enjoying the authority."
)
LIMIT = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
