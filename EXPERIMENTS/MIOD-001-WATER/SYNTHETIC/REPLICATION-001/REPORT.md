# REPLICATION-001 report

**Status:** `ESPECIFICADO`  
**Verdict:** `PENDIENTE`  
**Reference commit:** `58c1ebbcbf666e4b83dd025f450c2304b53a04c0`  
**Reference summary:** `../pilot_summary.json`  
**Source program:** `../miod_synthetic.py`  
**Declared seed:** `20261125`  
**Authoring date:** 2026-12-10  
**Author attribution:** repository project, SolvensAmoris

## Scope

This replication attempts to rerun the synthetic indicator evaluation only. It does not execute the physical water/vibration protocol and cannot establish physical reorganization, causal identity, historical continuity, or phenomenal continuity.

## Environment

The original pilot summary does not record Python or NumPy versions. This replication pins Python 3.11.11, pip 24.0, NumPy 1.26.4, and the resolved base-image digest. It cannot claim equivalence to the original runtime.

## Execution record

The first GitHub Actions run successfully built the pinned Docker image and verified the status-registry gate. The replication runner then stopped before tests and simulation because the source manifest was still a bootstrap placeholder. The manifest has since been populated from the exact baseline file contents. A subsequent workflow run is required to verify the hashes, execute tests, and produce a comparison.

No synthetic rerun result or reproduction verdict is currently claimed.

## Required completion evidence

1. GitHub Actions verifies every source hash in `MANIFEST.sha256`.
2. The original unit tests complete successfully.
3. The synthetic evaluation produces summary and replicate-level CSV outputs.
4. The field-by-field comparison writes a verdict to `diff_report.md`.
5. Preserve the outputs and update this report only from the observed run.

A failed or partial comparison must be recorded as such. Do not alter the reference pilot to obtain agreement.
