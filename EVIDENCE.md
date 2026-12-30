# Evidence and limitations

## Merge verification

The merge inventory is a dated snapshot from GitHub's public pull-request API. [contributions.json](contributions.json) records the source URL, exact merge timestamp and merge commit for each accepted contribution. A link to an open PR is not evidence that it has been accepted.

To inspect an individual record with the authenticated GitHub CLI:

```sh
gh api repos/elevenlabs/elevenlabs-js/pulls/484 \
  --jq '{html_url,merged,merged_at,merge_commit_sha}'
```

The public PRs and advisories are the authoritative sources; this portfolio does not replace them.

The 30 December snapshot contains twelve accepted GitHub PRs in five external repositories. Seven accepted GitLab merge requests are verified separately and excluded from those GitHub totals. Each provider's records retain the original merge timestamp, commit and public URL. Craft CMS advisory PR #13188 merged on 29 December at 23:08:18 UTC, commit `1bdbe67cd838b67a2d773d32760b366f40fa40a0`; this adds an accepted PR inside an already-counted repository.

Standard Webhooks #397 was synchronized with upstream on 30 December, commit `9673ab36416e45313626fe6669ec50c3f3092b81`. The Ruby workflow conflict was resolved while retaining upstream's Ruby matrix. Local Python 118, JavaScript 97, Ruby 98, Go suite and Rust 30 unit + 2 integration tests passed. Workflow YAML parsed and normalized action references matched upstream's actions.lock. GitHub confirmed `mergeable: true`; its blocked status still requires maintainer action. These checks verify existing functional behavior and interoperability, not cryptographic security.

## Validation evidence

### Supabase Storage

[PR #1616](https://github.com/supabase/storage/pull/1616) describes the failing-before/passing-after cancellation cases, native file experiments and broader macOS, Linux and PostgreSQL checks. Its linked [engineering report](https://github.com/phlppgdfry/storage-engineering-lab/blob/main/reports/completion-2026-10-28.md) records commands and environment details.

Successful-upload performance equivalence was not established. Reduced source bytes in a cancellation workload are not a physical-I/O or production-speed claim. The original validation runs were not repeated during portfolio preparation.

### ElevenLabs JS

[PR #484](https://github.com/elevenlabs/elevenlabs-js/pull/484) records 29 passing Jest cases, a build, focused formatting/linting, a strict TypeScript check and documentation-link checks. The contribution is application-side teaching code in documentation paths, not a change to generated SDK implementation or a live model evaluation.

### Advisory analysis

The accepted changes concern existing public advisories. Release/commit or published-bundle comparisons support their metadata corrections. The vulnerability reporters and original fix authors remain distinct from the advisory analyst.

Public credit records:

- [Ammonia — GHSA-m6mh-2hw2-555x](https://github.com/advisories/GHSA-m6mh-2hw2-555x)
- [Snipe-IT — GHSA-fc33-6w3q-538h](https://github.com/advisories/GHSA-fc33-6w3q-538h)
- [music-metadata APEv2 — GHSA-53v6-4h7p-p4gj](https://github.com/advisories/GHSA-53v6-4h7p-p4gj)
- [music-metadata ID3v2 — GHSA-jjpr-9cvf-cq55](https://github.com/advisories/GHSA-jjpr-9cvf-cq55)
- [Seroval — GHSA-p6vx-979v-rg4c](https://github.com/advisories/GHSA-p6vx-979v-rg4c)

For a concrete review record, [Seroval PR #12021](https://github.com/github/advisory-database/pull/12021) contains an APPROVED review by a human and successful checks on the submitted head.

### Pending Standard Webhooks work

[PR #397](https://github.com/standard-webhooks/standard-webhooks/pull/397) documents the shared fixture, independent generator, fixed-clock loaders and local validation. Twenty-eight vectors are checked in each of five languages: 140 vector checks, not 140 separately registered test functions. Rust uses two integration-test loops.

Local checks include Python 3.10–3.15 with 118 tests per version, JavaScript with 89 tests, Rust with 30 unit tests plus two integration-test functions, and Ruby with 91 examples. A Linux Ruby 3.4 build/test run used the repository's original lockfile. Local results are not described as an upstream CI approval or merge.

### Pending pytest work

**Current follow-up, 27 December:** the review-requested safe exception representation is published on the existing PR branch. Two new subprocess regressions fail on the preceding PR head and pass with the fix: a member whose `__str__` raises no longer causes `INTERNALERROR`, and a multiline message keeps the debugger hint on one line. The selected-member behavior and custom-debugger contract are preserved. The local Python 3.13 debugger suite reports 65 passed, 2 xfailed and 4 xpassed; three focused cases pass on Python 3.10, 3.13 and 3.14. Applicable repository pre-commit hooks, including Mypy and Ruff, pass. The new commit subsequently completed all 35 hosted headchecks successfully. Human re-review and merge remain pending. Historical CI observations follow.

[PR #15523](https://github.com/pytest-dev/pytest/pull/15523) includes regression tests, an issue-numbered changelog, documentation, authorship and AI attribution. The initial [full test workflow](https://github.com/pytest-dev/pytest/actions/runs/46908139285) passed; Codecov confirmed 100% patch coverage.

A subsequent workflow on the same head failed an existing PDB test after it printed the expected local value and then timed out waiting for EOF. The [follow-up analysis](https://github.com/pytest-dev/pytest/pull/15523#issuecomment-7360127142) records baseline/patched comparisons on macOS and Linux and their limits. These did not reproduce the entire Ubuntu CI workload or prove the root cause. The later failure is not hidden behind the earlier successful run.

### Pending ElevenLabs audio-buffer optimization

[PR #962](https://github.com/elevenlabs/elevenlabs-python/pull/962), commit `520f41591bd25dcde7c46974ffb172fdbbdc8cc8`, changes audio collection from repeated immutable-byte concatenation to a growing `bytearray`, converted to `bytes` once at return. Ten playback tests passed locally, including three real subprocess/pipe cases covering empty input, skipped `None` chunks and 4,096 varied chunks. Targeted mypy, Ruff and diff checks passed.

The recorded Python 3.12.13/macOS microbenchmark used 1 KiB chunks, a no-op player and three samples per size. Median collection time for 8 MiB changed from 1.247 s to 0.014 s. It isolates byte accumulation; it does not measure mpv playback, network performance or the ElevenLabs service. The complete returned audio remains in memory, and the final conversion copies the buffer, so no reduction in peak memory is claimed. Bugbot completed successfully on this head; no upstream test-suite result or human approval is inferred from that automated review.

[Reproduction commands](benchmarks/stream-audio.md) pin both source commits and use a standalone standard-library script. It records individual samples and source hashes; fresh results are separate observations rather than replacements for the historical measurement above.

### AnyIO shutdown-error review

The [public COMMENT review](https://github.com/agronholm/anyio/pull/1535#pullrequestreview-6222529362) validates head `c3dff3f69110138bbe1162186700c0c3e3247310` against base `f94ec6b176929a5b3e4e5cc85cc394e62ba5d700` on Python 3.13.17/macOS ARM64. The same four cases pass silently on base; on the proposed fix the two shutdown-error cases fail with the intended exceptions and the two following healthy tests pass. Those two failures are the desired evidence that errors are reported. Import paths were checked against both checkouts. Existing plugin tests passed outside the sandbox: 47 on base, 48 on the reviewed head.

The review does not cover the full suite, other Python versions/platforms or the separate process-pool race handling added by the author. The fix belongs to the original contributor. This review is not counted as a merge or another accepted external repository.

## Updating this portfolio

1. Recheck the relevant upstream PR's merge status, commit and review history.
2. Update the dated JSON snapshot and prose consistently.
3. Keep pending work visibly pending until a real upstream merge is verified.
4. Attribute historical test runs to their original source, and preserve material limitations.
5. Keep private reports, local credentials, browser state and non-public review material out of this repository.

### Standard Webhooks: Go extension (3 December 2026)

[Commit b528b90](https://github.com/standard-webhooks/standard-webhooks/pull/397/commits/b528b90) adds Go as the fifth loader for the unchanged 28-case fixture. Go 1.25.0 passed the full suite (49 passing test/subtest events); Go 1.27.4 passed with the race detector, and Go vet passed on 1.25. Go 1.21.0 passed the existing 19 tests, excluding the build-tagged new loader; on current macOS ARM64 this required external linking. The module minimum is unchanged. Wrong-clock and wrong-key fault injections were detected, followed by restored-fixture success. A separate Go 1.25 CI job was added; these local results do not establish Linux hosted-CI success.

### Supabase savepoint merge (3 December 2026)

[PR #1758](https://github.com/supabase/storage/pull/1758) merged at 11:12:08 UTC, commit `90955b8bc020c46affc11b3c3320dc329442baaf`, as verified through the public PR API. Its test counts and database measurements are attributed to the PR record; they were not rerun to prepare this portfolio. This is a second accepted contribution within the existing Supabase Storage repository and does not increase the unique-repository count.

Maintainer ferhatelmas [approved the savepoint PR](https://github.com/supabase/storage/pull/1758#pullrequestreview-6168527982) and reported adding the missed vector support and moving the export point. Those final maintainer additions are distinct from the original contribution.

### Standard Webhooks: Linux Go validation (4 December 2026)

The unchanged head of [PR #397](https://github.com/standard-webhooks/standard-webhooks/pull/397) also passed the full Go 1.25.0 test executable on Linux x86_64 (49 passing test/subtest events, including all 28 vectors) and the Go 1.21.0 executable (19 existing tests; shared loader excluded). Static Linux binaries were cross-compiled on macOS ARM64 and executed in a network-disabled, read-only Debian Bookworm container under Docker Desktop. The fixture hash was unchanged. These runs do not establish native x86_64 builds, Ubuntu hosted-CI success or Linux race-detector coverage. The results have been added to the upstream PR description and verified by reading it back.

### Ammonia affected-range merge (verified 13 December 2026)

[PR #12207](https://github.com/github/advisory-database/pull/12207) merged on 7 December at 17:53:55 UTC, commit `275dbd416d7f6b2afcc6e739f50188c7004b3884`. It corrects the affected ranges for existing vulnerable releases 3.3.2, 4.1.0 and 4.1.1. The [public advisory](https://github.com/advisories/GHSA-m6mh-2hw2-555x) credits `phlppgdfry` as an analyst. This is the fifth accepted advisory-metadata correction, not a claim of discovering the vulnerability or implementing the upstream security fix. It adds one merge within an existing contributed repository; the unique-repository total remains three.

### Poetry Core marker merge (verified 21 December 2026)

[PR #1006](https://github.com/python-poetry/poetry-core/pull/1006) merged on 20 December at 10:51:10 UTC, commit `233f32c65f825def07dbe037a952b8ae32b9adae`. GitHub's PR API confirms the merge by maintainer radoering. This is the fourth unique external repository with an accepted contribution and the ninth merge overall. The PR describes 20 regression cases (18 failing on the original source), 2,974 passing full-suite tests, seven skips and clean targeted checks; these are the recorded implementation results, not fresh portfolio test runs.

A [fresh focused verification on 22 December](https://github.com/phlppgdfry/python-packaging-differential/tree/efeefe8/verification) checks the eight original differential findings: the published 2.5.0 release rejects all eight, while the exact merge commit parses them and returns all expected booleans. PyPI and GitHub's latest release were still 2.5.0 on that date. These eight checks are separate from the historical 20 regression cases and the full suite above; a merged fix is not described as an already published release.

### Pending Boltons documentation

[PR #907](https://github.com/mahmoud/boltons/pull/907), head `2167cbf5148a9830bd270b7ffb8c97f2b01a9540`, adds five documentation lines without changing executable behavior. Local isolated processes for New York and Lord Howe demonstrate the fold limitation. The HTML build succeeded with pre-existing documentation/configuration warnings. The published patch and description were read back on 20 December. It remains pending and is excluded from accepted totals.
