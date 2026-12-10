# Field-by-field replication comparison

**Verdict:** `PENDING`  
**Reference:** `../pilot_summary.json`  
**Actual:** `results/summary.json`  
**Rate tolerance:** ±0.005 absolute (±0.5 percentage points).  
**Count tolerance:** exact integer equality.  
**Threshold tolerance:** absolute difference ≤ 1e-12.  
**Status:** No rerun output exists yet; no comparison has been performed.

The comparator maps the legacy compact pilot schema to the current program's structured output. Missing fields, unexpected nulls, and absent scenarios are reported as mismatches, not silently skipped.

Allowed final verdicts:
- `REPRODUCIDO`: every required comparison passes.
- `PARCIAL`: some comparisons pass and some fail or are unavailable.
- `NO REPRODUCIDO`: required comparisons fail materially or the run cannot be completed.

A pending report is not a fourth scientific verdict; it means the comparison has not occurred.
