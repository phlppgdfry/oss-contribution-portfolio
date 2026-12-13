"""Measure an ElevenLabs play.py file's byte collection without a real player."""

import argparse
import hashlib
import importlib.util
import json
import platform
import statistics
import sys
import time
from pathlib import Path
from unittest.mock import patch


class Sink:
    def write(self, data: bytes) -> int:
        return len(data)

    def flush(self) -> None:
        pass

    def close(self) -> None:
        pass


class Player:
    def __init__(self, *args: object, **kwargs: object) -> None:
        self.stdin = Sink()

    def wait(self) -> int:
        return 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("play_module", type=Path, help="Path to the SDK's play.py")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--sizes-mib", type=int, nargs="+", default=[1, 2, 4, 8])
    args = parser.parse_args()
    if args.repeats < 1 or any(size < 1 for size in args.sizes_mib):
        parser.error("repeats and sizes must be positive")

    spec = importlib.util.spec_from_file_location("bench_play", args.play_module)
    if spec is None or spec.loader is None:
        parser.error("could not load the supplied Python module")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    chunk = b"x" * 1024
    rows = []
    with (
        patch.object(module, "is_installed", return_value=True),
        patch.object(module.subprocess, "Popen", Player),
    ):
        for size in args.sizes_mib:
            samples = []
            for _ in range(args.repeats):
                started = time.perf_counter()
                audio = module.stream(iter([chunk] * (size * 1024)))
                samples.append(time.perf_counter() - started)
                assert type(audio) is bytes
                assert audio == chunk * (size * 1024)

            rows.append(
                {
                    "mib": size,
                    "chunk_bytes": len(chunk),
                    "seconds": samples,
                    "median": statistics.median(samples),
                }
            )

    report = {
        "python": sys.version,
        "platform": platform.platform(),
        "module_sha256": hashlib.sha256(args.play_module.read_bytes()).hexdigest(),
        "scope": "byte collection with no-op player; not end-to-end playback",
        "rows": rows,
    }
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
