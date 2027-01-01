---
id: t-test-helper-python-310
title: Make the cleanup helper of the tests work on Python 3.10 and 3.11, or raise the stated minimum
type: infra
targets: []
skill: null
status: open
priority: 2
created: {session: 20270101-10ece6, by: founder, date: 2027-01-01}
---

## What is wrong

`README.md` says: "You need Python 3.10 or later with PyYAML."

`Mini.close` in `tools/tests/test_uq.py` calls `shutil.rmtree(self.root, onexc=writable_then_retry)`. Session 20261230-d91075 added the callback so that the tests can remove the read-only files of git on Windows. The Python documentation says of `shutil.rmtree`: "Changed in version 3.12: Added the onexc parameter, deprecated onerror." (https://docs.python.org/3.12/library/shutil.html, opened 2027-01-01. The pages for 3.10 and 3.11 do not contain the word `onexc`.)

`Base.setUp` registers `Mini.close` as a cleanup, and 12 of the 14 test classes in the file build on `Base`. On Python 3.10 and 3.11 the call is therefore expected to raise `TypeError` for an unknown keyword argument in the cleanup of every one of their tests.

Not observed. CI runs Python 3.12, and the machine of session 20270101-10ece6 has 3.12 only. There all 162 tests pass, with 1 skipped. No run on 3.10 or 3.11 was made.

The suite otherwise allows for older versions: one test is skipped below 3.11 because it needs `tomllib`.

## Definition of done

One of these two. The second needs the owner's agreement.

- The helper works on every version the README names. The callback ignores its third argument, so the same function can be passed as `onexc` from 3.12 on and as `onerror` before that.
- Or the README names 3.12 as the minimum, every other place that states a version agrees with it, and the skip for `tomllib` is removed.

Then:

- The suite is run once on the lowest version the README names after the change, and the log gives the result.
- Consider running the unit tests in CI on that lowest version as well as on 3.12, and record the decision either way. A change to `.github/` is flagged for human review.

The same file is the subject of `t-windows-hook-and-test-encoding`. One session can take both.
