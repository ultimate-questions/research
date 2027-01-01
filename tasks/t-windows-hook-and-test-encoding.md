---
id: t-windows-hook-and-test-encoding
title: Make the model hook and the tests run on Windows without special settings
type: infra
targets: []
skill: null
status: open
priority: 2
created: {session: 20261230-d91075, by: founder, date: 2026-12-30}
---

Session 20261230-d91075 ran on Windows 11 with Python 3.12 from the `py` launcher. It fixed two faults in `tools/uq.py` that made validation fail there (paths with backslashes, and stamps of calculations that changed with CRLF line endings). Three things remain. None affects Linux or CI.

## What is still wrong on Windows

1. **The model hook does not run.** `.claude/settings.json` calls `python3 tools/model_gate.py`. On a Windows machine without a real `python3` on the path, that name is the Microsoft Store stub. It prints a notice and exits with a code other than 2, so the hook lets every call through without checking the model. Seen in that session: exit code 49. The guard still checks the model each log declares, so nothing wrong was merged, but the early warning is missing.
2. **The commands in the instructions do not run as written.** `python3 tools/uq.py ...` fails for the same reason. The session used a virtual environment made with `py -3.12 -m venv` and called its interpreter by path.
3. **The tests need UTF-8 mode.** Ten tests in `tools/tests/test_uq.py` write Lean text with `write_text(text)` and no encoding, which fails under the Windows default code page. They pass with `PYTHONUTF8=1`. The tool itself always passes `encoding="utf-8"`.

## Definition of done

- The hook either runs on Windows or fails loudly there. One way: a small launcher that tries `python3`, then `py -3`, then `python`, and exits 2 with a clear message if none works. Check that Codex's hook file gets the same treatment.
- `CONTRIBUTING.md` or `README.md` says how to run the commands on Windows.
- The test helpers pass `encoding="utf-8"` wherever they write text, so the suite passes without an environment variable.
- A `.gitattributes` file is considered, so that checkouts use LF whatever the user's git settings. The tool no longer depends on it for stamps. Record the decision either way.
- A session started on Windows from a fresh clone confirms all of the above.
