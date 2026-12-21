# AnyIO shutdown logging: independent reproduction

The [COMMENT review](https://github.com/agronholm/anyio/pull/1568#pullrequestreview-6433568881) compares the original contributor's logging alternative with its own base. It is not approval, authorship of the fix, or an accepted contribution in this portfolio's merge count.

- Base: `cd66e1acced287597684533bc558d6ee7adf4bd4`.
- Proposed head: `75a00b1ef2dfda62d1b1f5599f5a2ab05292f662`.
- Recorded environment: Python 3.13.17, pytest 9.2.0, macOS ARM64.

Use a checkout of [AnyIO](https://github.com/agronholm/anyio) at each pinned revision and a Python environment containing pytest and the project's dependencies. Run the same [probe file](anyio-shutdown-cases.py) against both. Replace the three paths below with the checkout, environment and probe paths:

```sh
PYTHONPATH=/path/to/anyio/src PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 /path/to/venv/bin/python -m pytest -c /dev/null -p anyio.pytest_plugin /path/to/anyio-shutdown-cases.py -v --log-cli-level=ERROR
```

Check that `anyio.__file__` is inside the intended checkout's `src/anyio` directory before comparing results. This avoids accidentally testing a different installed version.

| Observation | Base | Proposed head |
|---|---|---|
| Four probe tests | All pass | All pass |
| `ValueError: review-task-shutdown` logged | No | Yes |
| `RuntimeError: review-generator-shutdown` logged | No | Yes |
| Healthy test after each shutdown error | Passes | Passes |

The probes coordinate with events and retain the async generator until shutdown; they do not use sleeps or mock AnyIO internals. Separately, the existing `tests/test_pytest_plugin.py` passed with 47 tests on base and 48 on the head, including the contributor's new regression.

These are local results. No full-suite, cross-platform, other-Python-version or custom exception-handler replacement claim is made. The files and review were prepared with OpenAI Codex (GPT-6) assistance. Publication of the COMMENT review was authorized by the account owner.
