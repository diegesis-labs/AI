"""Repository-root launcher for the music segment embedding pipeline."""

from __future__ import annotations

import sys
from pathlib import Path


def main() -> int:
    source_root = Path(__file__).resolve().parent / "src"
    sys.path.insert(0, str(source_root))
    from diegesis_ai.music.cli import main as pipeline_main

    return pipeline_main()


if __name__ == "__main__":
    raise SystemExit(main())
