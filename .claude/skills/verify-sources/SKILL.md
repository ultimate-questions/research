---
name: verify-sources
description: Check records against the sources they cite and record the result. Use on records written by another session or contributor, or dispatch the fact-checker subagent to check records written in the current session.
---

# Verify sources

This is the main defence against the most common failure of AI-assisted research: a confident citation that does not say what is claimed.

## Choose what to check

```
python3 tools/uq.py gaps --skill verify-sources --not-by <handle>
```

A check counts more the further you are from whoever wrote the record: another contributor in another session (tier 3), the same contributor in another session (tier 2), a subagent with a fresh context in the author's session (tier 1).

You cannot verify a record you wrote or revised in this session yourself. Hand it to the `fact-checker` subagent, do not tell it what you expect it to find and record its verdict with `--fresh-context`. That takes the record to L2. Anything higher needs another session.

## For each record

1. **Open the source itself.** Use the `url`, `doi`, `pmid` or `pmcid` in `sources/`, or find the paper. These count as the source: the publisher's page, the MEDLINE record on PubMed or Europe PMC, the arXiv version of the same paper and an open copy of the published article. A search-engine snippet, a press release or a quotation on another site does not. Say in your note which copy and which version you opened.
2. **An abstract supports only what the abstract says.** If any part of the statement is in the full text only, you need the full text.
3. **Find the passage** that the `locator` or `quote` points to. The locator is part of what you check.
4. **Compare number by number.** Every figure, unit, sample size, date and name in the statement must be in the source. Recompute any number the record derives from the source's figures and say in your note that it is derived.
5. **Check the scope.** The statement must not say more than the source: no causal claim from a correlation, no "studies show" from one study, no dropped qualifier that changes the meaning, no "would" where the source says "could".
6. **Look for what happened next**: retraction, correction, erratum, failed replication, published critique. Look at the comment and erratum links of the PubMed or Europe PMC record, at the journal page and at the arXiv version history. Write "searched, none found" or "not searched". A sound citation of a retracted paper fails.

## Decide

- **pass**: every number, name, date and asserted fact in the statement is supported at the place the locator names. Differences of wording that do not change the meaning go in the note.
- **fail**: something in the statement is contradicted by the source or absent from it. A figure that differs in the last digit is a fail. So is a locator that is wrong, or that covers only part of the statement: give the right locator in the note.
- **could not verify**: you could not open the source, or not the part the statement needs. Record no check. Say in your log what you tried. Do not work around a paywall or a bot challenge.

The body of a record is not part of the verdict. If it contains a factual claim that is wrong or has no source, say so in your note and in your log. If the source contradicts itself, say where.

## Record the result

```
python3 tools/uq.py check <record-id> --type source-verified --result pass|fail \
  --session <session-id> --note "<which copy you opened and what you matched or found wrong>" --write
```

The note must let a third person repeat what you did. Where you can, quote the matched words.

On a `fail`, do not quietly repair the record and then pass it. Record the fail. Then either leave the repair to the author or repair it yourself, add yourself to `revisions:` and leave the new wording for someone else to verify. A repair removes the fail, because the fail was about the old content.

## Finish

`python3 tools/uq.py validate --session <session-id>`. List in your log every record that failed and why and every source you could not open.
