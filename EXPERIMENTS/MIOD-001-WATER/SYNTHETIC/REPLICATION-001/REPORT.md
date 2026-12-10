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

The original pilot summary does not record Python or NumPy versions. This replication therefore pins a new environment in `Dockerfile` and `environment.lock`; it cannot claim byte-for-byte equivalence to the original runtime.

## Execution record

No container execution has been performed while preparing this branch. No output is represented as observed, reproduced, or independently tested. The result files and verdict remain pending until the container is built and run.

## Required completion evidence

1. Build the container from this directory.
2. Generate and review `MANIFEST.sha256` from the baseline source files.
3. Run `./run.sh` after committing the manifest.
4. Preserve `results/summary.json`, `results/replicate_results.csv`, and `diff_report.md`.
5. Change the status only after reviewing the comparison and execution record.

A failed or partial comparison must be recorded as such. Do not alter the reference pilot to obtain agreement.
