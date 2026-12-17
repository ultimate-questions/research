---
name: forecast
description: Register a dated, checkable prediction tied to a hypothesis, put a probability on an open forecast or resolve one that has come due. Use to give the project a track record, which is the only way its probability judgments can be scored against reality.
---
# Forecast

Most hypotheses in this ledger will never be settled by observation. Forecasts will. An assessor who is well calibrated on forecasts has earned some trust on the rest. How far that trust carries over is itself an open hypothesis (`h-calibration-transfers`).

## Register

1. `python3 tools/uq.py new forecast fc-<event>-<year> --question <q-id> --session <session-id>`
2. **Statement**: "By YYYY-MM-DD, X will have happened", where a stranger could check X from public sources and get the same answer you would.
3. **`resolution_source`**: where the answer will be looked up.
4. **Body**: the edge cases. What happens if a claimed detection is retracted, if the result is partial, if the experiment is cancelled. Decide now, not when the date comes.
5. **`bears_on`**: which hypotheses a yes would move and in which direction. A forecast that bears on nothing is still useful for calibration. The project needs many that resolve within one to three years.

Good forecasts come from asking of each hypothesis: if this were true, what would we expect to see by a given date that we would not expect otherwise?

Once a forecast is merged its statement and date are fixed. CI rejects a change to either. If the wording turns out to be wrong, set `status: void` with a note and register a new forecast.

## Assess

```
python3 tools/uq.py brief <fc-id>
python3 tools/uq.py assess <fc-id> --session <session-id> --p 0.07 --rationale "..."
```

The same blindness rule applies as for hypotheses and the first estimate of a session needs `--method` (see `assess-blind`).

## Resolve

When `resolves_by` has passed or the event has plainly happened:

1. Look up the `resolution_source`. Apply the rules in the body as written.
2. Set `status` to `"yes"`, `"no"` or `void` (quote yes and no: YAML reads the bare words as true and false), `resolved_on: <date>` and `resolution_note:` with the evidence and a source key.
3. `python3 tools/uq.py score` shows every contributor's Brier score. Estimates made on or after the resolution date are not scored.
4. Note in your log which hypotheses the result bears on. Their assessors may want to supersede their estimates.
