# Reproduce the ElevenLabs stream-buffer measurement

[PR #962](https://github.com/elevenlabs/elevenlabs-python/pull/962) replaces repeated immutable-byte concatenation with a growing buffer. The [standalone script](../scripts/benchmark_stream_audio.py) runs either version of the SDK's `play.py` with the same no-op player. It needs Python 3.9+ and no third-party packages, mpv, audio device or API key.

Run these commands from this portfolio's root in a POSIX shell. They export the actual source files from the original base and submitted commit, without modifying an SDK checkout:

```sh
git clone --filter=blob:none https://github.com/elevenlabs/elevenlabs-python.git sdk-bench
git -C sdk-bench fetch origin pull/962/head
git -C sdk-bench show b16b782776e905fa84db6f6d785a1ff8d3843a00:src/elevenlabs/play.py > /tmp/elevenlabs-base-play.py
git -C sdk-bench show 520f41591bd25dcde7c46974ffb172fdbbdc8cc8:src/elevenlabs/play.py > /tmp/elevenlabs-buffer-play.py

python3 scripts/benchmark_stream_audio.py /tmp/elevenlabs-base-play.py --output /tmp/base-stream.json
python3 scripts/benchmark_stream_audio.py /tmp/elevenlabs-buffer-play.py --output /tmp/buffer-stream.json
```

Run the two measurements sequentially on the same interpreter and machine. The defaults use 1 KiB chunks, sizes of 1, 2, 4 and 8 MiB, and three samples per size. `--repeats` and `--sizes-mib` can select other positive values.

Each JSON report records every sample, the median, Python/platform details and a SHA-256 hash of the supplied module. Each run also checks that the result is `bytes` and contains the complete expected audio. It does not impose a timing threshold or assert a universal speedup.

The recorded original Python 3.12.13/macOS measurement for 8 MiB was 1.247 s before and 0.014 s after. Results vary with the interpreter, allocator and machine load. The timer includes the function's loop, no-op writes/flushes and returned-buffer construction; playback, network and model-service time are excluded. Both versions still retain the entire returned audio, so this is not a peak-memory reduction claim.

Correctness of real subprocess/pipe output is checked separately by the tests in the upstream PR. This script supports reproducing the performance observation; it is not an upstream CI result or maintainer approval.
