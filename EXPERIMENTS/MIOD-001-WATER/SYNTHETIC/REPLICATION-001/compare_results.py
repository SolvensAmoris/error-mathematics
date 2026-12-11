#!/usr/bin/env python3
"""Compare the synthetic rerun with the immutable legacy pilot summary."""
import argparse
import json
from pathlib import Path

RATE_TOLERANCE = 0.005
COUNT_TOLERANCE = 0
THRESHOLD_TOLERANCE = 1e-12
EXCLUDED_REFERENCE_FIELDS = {
    "interpretation": (
        "Narrative interpretation is not compared as a scalar. "
        "Its scientific scope must be reviewed textually."
    )
}

def flatten(value, prefix=""):
    """Return every scalar reference leaf as {dot.path: value}."""
    if isinstance(value, dict):
        result = {}
        for key, child in value.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            result.update(flatten(child, path))
        return result
    return {prefix: value}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reference", required=True)
    parser.add_argument("--actual", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    ref = json.loads(Path(args.reference).read_text(encoding="utf-8"))
    act = json.loads(Path(args.actual).read_text(encoding="utf-8"))
    checks = []
    mapped_reference_paths = set()

    def check(label, reference_path, expected, observed, tolerance, kind):
        if reference_path:
            mapped_reference_paths.add(reference_path)
        if kind == "exact text":
            delta = "n/a"
            passed = expected == observed
        elif expected is None or observed is None:
            passed = expected is observed
            delta = "n/a"
        else:
            delta = abs(float(expected) - float(observed))
            passed = delta <= tolerance
        checks.append({
            "label": label, "reference_path": reference_path,
            "expected": expected, "observed": observed, "delta": delta,
            "passed": passed, "kind": kind
        })

    # Status and execution parameters are part of the reference contract.
    check("status", "status", ref["status"], act.get("status"), 0, "exact text")
    for key in ("n", "evaluation_replicates", "calibration_replicates", "seed"):
        check(f"parameters.{key}", f"parameters.{key}",
              ref["parameters"][key], act.get("parameters", {}).get(key),
              COUNT_TOLERANCE, "parameter")

    # Calibration thresholds.
    for scenario, indicators in ref["thresholds"].items():
        for indicator, expected in indicators.items():
            path = f"thresholds.{scenario}.{indicator}"
            observed = act.get("thresholds", {}).get(scenario, {}).get(indicator)
            check(path, path, expected, observed, THRESHOLD_TOLERANCE,
                  "absolute threshold")

    # C0-C2 aggregate reference count is checked against each actual condition.
    for case in ("C0_replica", "C1_shift", "C2_positive_scale"):
        check(f"{case}.n", "cases.C0_C1_C2.n",
              ref["cases"]["C0_C1_C2"]["n"],
              act["results"][case]["n"], COUNT_TOLERANCE, "count")
    for indicator, expected in (
        ("pearson", ref["cases"]["C0_C1_C2"]["pearson_detections"]),
        ("dcor", ref["cases"]["C0_C1_C2"]["dcor_detections"]),
    ):
        observed = sum(act["results"][case][indicator]["detections"]
                       for case in ("C0_replica", "C1_shift", "C2_positive_scale"))
        path = f"cases.C0_C1_C2.{indicator}_detections"
        check(path, path, expected, observed, COUNT_TOLERANCE, "count")

    null_ref = ref["cases"]["Cnull"]
    null_act = act["results"]["Cnull_independent_same_DGP"]
    check("Cnull.n", "cases.Cnull.n", null_ref["n"], null_act["n"],
          COUNT_TOLERANCE, "count")
    for indicator, name in (
        ("pearson", "pearson_false_positives"),
        ("dcor", "dcor_false_positives"),
    ):
        path = f"cases.Cnull.{name}"
        check(path, path, null_ref[name], null_act[indicator]["FP"],
              COUNT_TOLERANCE, "count")
        check(f"Cnull.{indicator}.FPR", "cases.Cnull.FPR",
              null_ref["FPR"], null_act[indicator]["FPR"],
              RATE_TOLERANCE, "rate")

    for level, expected in ref["cases"]["C3_noise_detection_rates"].items():
        case = f"C3_noise_{float(level):.2f}"
        path = f"cases.C3_noise_detection_rates.{level}"
        for indicator in ("pearson", "dcor"):
            observed = act["results"][case][indicator]["detection_rate"]
            check(f"{case}.{indicator}.detection_rate", path, expected,
                  observed, RATE_TOLERANCE, "rate")

    for case_ref, case_act in (
        ("C4_detection_rates", "C4_linear_to_quadratic"),
        ("C5_detection_rates", "C5_dependence_to_independence"),
        ("C6_detection_rates", "C6_quadratic_to_quartic"),
    ):
        for indicator, expected in ref["cases"][case_ref].items():
            path = f"cases.{case_ref}.{indicator}"
            observed = act["results"][case_act][indicator]["detection_rate"]
            check(path, path, expected, observed, RATE_TOLERANCE, "rate")

    for indicator, metrics in ref["classifier_metrics"].items():
        observed = act["global_confusion_metrics"][indicator]
        for metric in ("TP", "FN", "FP", "TN"):
            path = f"classifier_metrics.{indicator}.{metric}"
            check(path, path, metrics[metric], observed[metric],
                  COUNT_TOLERANCE, "count")
        for metric in ("FPR", "FNR", "FDR"):
            path = f"classifier_metrics.{indicator}.{metric}"
            check(path, path, metrics[metric], observed[metric],
                  RATE_TOLERANCE, "rate")

    reference_leaves = flatten(ref)
    unmapped = sorted(set(reference_leaves) - mapped_reference_paths
                      - set(EXCLUDED_REFERENCE_FIELDS))
    unexpected_exclusions = sorted(set(EXCLUDED_REFERENCE_FIELDS)
                                    - set(reference_leaves))
    failed = [c for c in checks if not c["passed"]]
    passed = len(checks) - len(failed)
    coverage_complete = not unmapped and not unexpected_exclusions
    if not failed and coverage_complete:
        verdict = "REPRODUCIBLE"
    elif passed:
        verdict = "PARTIAL"
    else:
        verdict = "NOT REPRODUCIBLE"

    lines = [
        "# Reference comparison and coverage audit", "",
        f"**Verdict:** `{verdict}`",
        f"**Checks passed:** {passed}/{len(checks)}",
        f"**Reference scalar leaves:** {len(reference_leaves)}",
        f"**Mapped reference leaves:** {len(mapped_reference_paths)}",
        f"**Intentionally excluded leaves:** {len(EXCLUDED_REFERENCE_FIELDS)}",
        f"**Unmapped / unclassified leaves:** {len(unmapped)}",
        f"**Rate tolerance:** ±{RATE_TOLERANCE:.3f} absolute (±0.5 percentage points).",
        "**Count and parameter tolerance:** exact equality.",
        f"**Threshold tolerance:** absolute difference ≤ {THRESHOLD_TOLERANCE:g}.", "",
        "## Intentionally excluded reference fields", "",
    ]
    for path, reason in EXCLUDED_REFERENCE_FIELDS.items():
        lines.append(f"- `{path}`: {reason}")
    lines += ["", "## Unmapped / unclassified reference fields", ""]
    if unmapped:
        lines.extend(f"- `{path}`" for path in unmapped)
    else:
        lines.append("None.")
    if unexpected_exclusions:
        lines += ["", "## Exclusion rules not present in reference", ""]
        lines.extend(f"- `{path}`" for path in unexpected_exclusions)
    lines += [
        "", "## Field-by-field comparisons", "",
        "| Check | Reference field | Expected | Observed | Difference | Result | Type |",
        "|---|---|---:|---:|---:|---|---|"
    ]
    for item in checks:
        fmt = lambda v: "n/a" if v == "n/a" else (
            "null" if v is None else
            (f"{v:.12g}" if isinstance(v, (int, float)) else str(v))
        )
        lines.append(
            f"| `{item['label']}` | `{item['reference_path']}` | "
            f"{fmt(item['expected'])} | {fmt(item['observed'])} | "
            f"{fmt(item['delta'])} | {'PASS' if item['passed'] else 'FAIL'} | "
            f"{item['kind']} |"
        )
    lines += [
        "", "Repeated checks may map to one reference leaf when one aggregate value "
        "is compared against multiple observed conditions or indicators.",
        "A successful result establishes reproducibility of this artifact under "
        "the declared source, seed, environment, and tolerances. It does not "
        "establish independent replication, validate the physical water protocol, "
        "or support identity/continuity claims."
    ]
    Path(args.output).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{verdict}: {passed}/{len(checks)} checks; "
          f"{len(mapped_reference_paths)}/{len(reference_leaves)} reference leaves mapped")
    raise SystemExit(0 if verdict == "REPRODUCIBLE" else 1)

if __name__ == "__main__":
    main()
