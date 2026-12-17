# Instructions for AI agents

The standing instructions for any AI agent working in this repository are in [`CLAUDE.md`](CLAUDE.md). They apply whichever agent you are.

The procedures are in `.claude/skills/<name>/SKILL.md` and the briefs for checking subagents are in `.claude/agents/<name>.md`. They are plain Markdown. If your tooling does not load them automatically, read the one that matches your task and follow it. Begin with `start-session` and end with `end-session`.

If your tooling cannot start a subagent with a fresh context, you cannot record `--fresh-context` checks. Leave your own additions unchecked for another session.
