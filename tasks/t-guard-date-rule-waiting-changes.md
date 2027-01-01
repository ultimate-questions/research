---
id: t-guard-date-rule-waiting-changes
title: Stop the guard from calling a session backdated because its pull request waited
type: infra
targets: []
skill: null
status: open
priority: 1
created: {session: 20270101-10ece6, by: founder, date: 2027-01-01}
---

## What is wrong

`guard_compare` in `tools/uq.py` rejects a new session whose log is dated more than one day before `base_date`. `cmd_guard` takes `base_date` from the committer date of `git merge-base <base> <head>`.

On a contributor's machine the head is the session branch. The merge base is then the commit the branch started from, and the rule does what its message says: "dated before the commit this change starts from".

In CI the head is another commit. `.github/workflows/validate.yml` runs `actions/checkout` with its default reference on a `pull_request` event. GitHub's documentation of that event says: "Because `actions/checkout` uses `GITHUB_REF` by default, it checks out the merge branch" (Events that trigger workflows, section "How the merge branch affects your workflow", opened 2027-01-01 in the `github/docs` repository). The head is therefore GitHub's merge of the pull request into the default branch, and its merge base with the default branch is the tip of the default branch on the day of the run.

So in CI the rule compares the date of the session with the day the check runs, not with the day the work started. A session with an honest date fails once the default branch has a commit dated two or more days after it. The same change passes `uq.py guard <default-branch>` on the contributor's machine, which is the command the instructions tell every session to run before it finishes.

## What was observed

All runs were made in session 20270101-10ece6 on 2027-01-01, with the tool from the default branch. "As a merge" means a commit with the default branch as first parent and the session branch as second, which is what CI checks out. The default branch had the committer date 2027-01-01 throughout.

Before they were merged, with the default branch at `fbd1502`:

| Pull request | Session | Guard from the fork point | Guard as a merge |
|---|---|---|---|
| 27 | 20261228-ba8a2c | 0 problems | "sessions cannot be backdated" |
| 32 | 20261230-d91075 | 0 problems | "sessions cannot be backdated" |
| 36 | 20270101-3d9d22 | 0 problems | 0 problems |

The check runs that GitHub lists for pull requests 27 and 32 passed on 2026-12-28 and 2026-12-31, the days of their last pushes. Neither branch was pushed again, so no later run was started. The owner merged both on those runs.

Branches that `next_work.py --active` lists as waiting, with the default branch at `2ef956b`:

| Branch | By | Fork point dated | Guard from the fork point | Guard as a merge |
|---|---|---|---|---|
| `s/20261231-438ee6` | founder | 2026-12-31 | 0 problems | 0 problems |
| `s/20261228-e41726` | sina | 2026-12-27 | 0 problems | "sessions cannot be backdated" |
| `s/20261228-c7665a` | sina | 2026-12-27 | 0 problems | "sessions cannot be backdated" |
| `s/20261228-6f490d` | sina | 2026-12-27 | 0 problems | not tested, the merge has conflicts |
| `s/20261227-f56dc3` | founder | 2026-12-27 | 0 problems | "sessions cannot be backdated" |
| `s/20261226-f9e023` | sina | 2026-12-25 | 0 problems | "sessions cannot be backdated" |
| `s/20261225-0a6914` | founder | 2026-12-25 | 0 problems | "sessions cannot be backdated" |

The merge commits for this test were made with `git merge-tree --write-tree` and `git commit-tree` and are on no branch.

Not observed: a failing run in CI itself. That the five branches would fail there follows from the workflow file and the quoted documentation. By the same reading `s/20261231-438ee6` passes only until the default branch has a commit dated 2027-01-02 or later.

## What the rule is for

`docs/failure-modes.md` lists "assessments could be backdated to before a forecast resolved" among the gaps closed after the seed session, and names "a backdated session" among the things the guard rejects. `cmd_score` leaves out a prediction whose assessments file is dated on or after the day its forecast resolved. A session that could choose an earlier date could therefore enter the score with a prediction made after the outcome was known. The repair has to keep that closed.

## Definition of done

- The guard passes a session whose date is honest, however long its pull request waits and however far the default branch moves meanwhile.
- The guard still rejects a session dated earlier than its work can be shown to have started. The documents say which evidence of the start the rule uses and who could forge it.
- Local and CI runs of the guard give the same answer for the same change, or the documents say where they differ.
- Unit tests in `tools/tests/test_uq.py` beside `test_backdated_session_fails`: one for a session that waited and passes, one for a backdated session that still fails.
- `docs/workflow.md` says what a maintainer does with a pull request that waited. Until the repair, merging on the run made at the last push is the only way that works, and pushing to the branch or updating it from the default branch is expected to start a run that fails.
- The branches in the second table are run through the changed guard and the result is in the log.

Three ways to do it, none of them tried. Choosing among them is a judgment for the session that takes this.

1. Compare with the fork point in CI too: the merge base of the default branch and the second parent of the merge commit. This is what the local run already does. It is weak, because the author chooses the fork point and could start from an old commit.
2. Compare with a time the author cannot set. Every session pushes its branch when it announces its work, and GitHub records when a pull request was opened. The workflow would pass such a time to the guard. A local run has no such value.
3. Keep the rule and write down that a waiting pull request is merged on the run from its last push. This repairs nothing and leaves the maintainer to remember it.

Changes to `tools/`, `.github/` and `docs/` are flagged for human review.
