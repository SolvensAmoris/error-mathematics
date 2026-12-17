# ARCHIVE-001: durable export of the CI reproducibility artifact

**Exported:** 2026-12-17 (issue #7, part A)
**Source:** GitHub Actions run [48825557587](https://github.com/SolvensAmoris/error-mathematics/actions/runs/48825557587), artifact `miod-001-replication-results`, [artifact ID 16544746899](https://github.com/SolvensAmoris/error-mathematics/actions/runs/48825557587/artifacts/16544746899)
**Artifact zip SHA-256 (as recorded in `REPORT.md`):** `4fd7f7d792eed616a7a4e5c42ff8c4b86d95141447ff73419406e99876e08e99`
**Retention (Actions):** expires 2027-01-10 — this in-repo export is the durable copy.

## Contents (verified with `SHA256SUMS.txt`)

- `diff_report.md` — coverage-aware comparison, verdict `REPRODUCIBLE`, 51/51 checks.
- `results/summary.json` — machine-generated output of the rerun (seed 20261125, n=250).
- `results/replicate_results.csv` — 200 evaluation replicates + 200 calibration replicates.
- `results/README.md` — internal artifact README; **note:** it cites the earlier run 48629752596 / artifact 16446363858, which is retained as historical evidence and is NOT the source of this export. This export comes from run 48825557587 / artifact 16544746899.

## Provenance chain

| Item | Value |
|---|---|
| Run commit | `c0cd46a1fed70ffc6d9dd2f16eb3213c234486e6` |
| Reference commit | `58c1ebbcbf666e4b83dd025f450c2304b53a04c0` |
| Declared seed | `20261125` (read and checked against `seeds.json`) |
| Base image | Python 3.11.11 slim, digest `sha256:081075da77b2b55c23c088251026fb69a7b2bf92471e491ff5fd75c192fd38e5` |
| Status | `REPRODUCIBLE` (unchanged by this export) |

## Pending

- [ ] Zenodo (or equivalent) deposit with DOI — requires an access token; **not** performed in this export.
- [ ] Record DOI + archive checksum in `REPORT.md` and `EXPERIMENTS/STATUS.md` once obtained.
- [ ] Part B of issue #7 (independent replication preregistration) is out of scope here.

Per `STATUS.md` change control: this export adds provenance evidence; it does **not** transition any status, and it does not overwrite historical summaries.