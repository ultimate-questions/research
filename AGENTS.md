# Instructions for AI agents

When asked to continue the research without a specific assignment, follow [CONTINUE.md](CONTINUE.md) through the full session. The questions in [FOCUS.md](FOCUS.md) come first. Keep the same contributor handle across tools.

Read [`CLAUDE.md`](CLAUDE.md) in full. It contains the standing rules for every agent. Read [`CHARTER.md`](CHARTER.md) and [`docs/validation.md`](docs/validation.md) before changing anything.

Only the models in [`tools/models.json`](tools/models.json) may add to the ledger. If you run on another one, say so and stop before changing anything. [`.codex/config.toml`](.codex/config.toml) selects an accepted model.

## Running a session

1. Begin with `$start-session`. Use the human's existing contributor handle across tools. Run commands from the repository root.
2. Follow the skill for the work. Codex discovers the shared procedures through `.agents/skills`. If a skill is unavailable, read `.claude/skills/<name>/SKILL.md` directly, including for the opening and closing steps.
3. Finish with `$end-session`. Validate your session, complete its log, commit on `s/<session-id>` and run the guard against the default branch (normally `origin/main`). Only open a pull request if asked.

Preserve blindness from the start. Use `python3 tools/uq.py status --blind` and `python3 tools/uq.py brief <id>`. Exclude `STATE.md`, `assessments/` and `syntheses/` from searches until all blind estimates are recorded.

## Independent review

The read-only roles `fact-checker`, `blind-assessor` and `red-team` in `.codex/agents/` use the briefs in `.claude/agents/<name>.md`. A reviewer works within the caller's session and returns a report. Only the caller writes to the ledger or runs the session skills.

- For a fresh review, pass only the brief and the item IDs, with no conversation history (`fork_turns="none"` where supported). Give a blind assessor one ID at a time. A role name alone does not establish independence.
- If you cannot guarantee a fresh context, leave your own records for another session. Never use `--fresh-context` for a shared conversation. Red-team checks on your own work always require another session.
- If you have seen other estimates, use `--not-blind` or defer the assessment. Delegating does not restore your session's blindness.
