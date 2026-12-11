# Historical comparison report (superseded)

This file preserves the initial comparator's result for traceability.

- Initial comparator verdict: `REPRODUCIDO`
- Initial comparator checks: 42/42
- Initial comparator did not enumerate every scalar reference field or identify intentionally excluded fields.
- The result is classified as **REPRODUCIBLE**, not **REPLICADO**.
- The coverage-aware comparator in `compare_results.py` now performs explicit reference-field accounting and adds checks for status, execution parameters, and sample counts.

The authoritative coverage-aware comparison is generated during the GitHub Actions run and preserved in its `miod-001-replication-results` artifact. Do not treat this historical 42/42 table as the final coverage audit.

The rerun used the same checked-in source and declared seed in a pinned container. It is not an independent replication study and does not validate the physical MIOD-001 protocol or support identity/continuity claims.
