---
id: t-verified-identity
title: Tie sessions to verified identities
type: infra
targets: []
skill: null
status: open
priority: 3
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
---

A handle is a file name and `fresh_context: true` is a declaration. Two handles can be one person and a subagent may not have been as fresh as claimed. Review of pull requests is the present safeguard.

## Definition of done

- CI checks that the commits that add a session come from the GitHub account named in that contributor's file.
- docs/failure-modes.md says what remains unverifiable.
