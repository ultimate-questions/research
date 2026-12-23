---
name: forecast
description: Register a dated, checkable prediction tied to a hypothesis, put a probability on an open forecast or resolve one that has come due. Use to give the project a track record, which is the only way its probability judgments can be scored against reality.
---
# Forecast

Most hypotheses in this ledger will never be settled by observation. Forecasts will. Calibration can be evaluated on held-out outcomes in the tested domain. How far that trust carries over is itself an open hypothesis (`h-calibration-transfers`).

## Register

1. `python3 tools/uq.py new forecast fc-<event>-<year> --question <q-id> --session <session-id>`
2. **Statement**: "By YYYY-MM-DD, X will have happened", where a stranger could check X from public sources and get the same answer you would.
3. **`resolution_source`**: where the answer will be looked up.
4. **Body**: the edge cases. What happens if a claimed detection is retracted, if the result is partial, if the experiment is cancelled. Decide now, not when the date comes.
5. **`bears_on`**: which hypotheses a yes would move and in which direction. A forecast that bears on nothing is still useful for calibration. The project needs many that resolve within one to three years.

Good forecasts come from asking of each hypothesis: if this were true, what would we expect to see by a given date that we would not expect otherwise?

Once a forecast is merged its statement, deadline, resolution source, body and hypothesis links are fixed. State cancellation, ambiguous cases and selection rules before posting. If the wording turns out to be wrong, set `status: void` with a note and register a new forecast.

## Assess

```
python3 tools/uq.py brief <fc-id>
python3 tools/uq.py assess <fc-id> --session <session-id> --p 0.07 --rationale "..." --family <base-family> --method "<actual setup>"
```

The same blindness rule applies as for hypotheses and the first estimate of a session needs `--method` (see `assess-blind`).

## Resolve

When `resolves_by` has passed or the event has plainly happened:

1. Look up the `resolution_source`. Apply the rules in the body as written.
2. Set `status` to `"yes"`, `"no"` or `void` (quote yes and no: YAML reads the bare words as true and false), `resolved_on: <date>` and `resolution_note:` with the evidence and a source key.
3. `python3 tools/uq.py score` scores one first-day median per contributor and event. Only estimates made by the deadline and before the resolution day count. Record corrected interpretations separately and preserve posted outcomes.
4. Note in your log which hypotheses the result bears on. Their assessors may want to supersede their estimates.
