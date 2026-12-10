#!/usr/bin/env python3
"""Compare the current structured synthetic output with the legacy pilot summary."""
import argparse
import json
from pathlib import Path

RATE_TOLERANCE = 0.005
COUNT_TOLERANCE = 0
THRESHOLD_TOLERANCE = 1e-12

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reference", required=True)
    parser.add_argument("--actual", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    ref = json.loads(Path(args.reference).read_text(encoding="utf-8"))
    act = json.loads(Path(args.actual).read_text(encoding="utf-8"))
    checks = []

    def check(label, expected, observed, tolerance, kind):
        if expected is None or observed is None:
            passed = expected is observed
            delta = "n/a"
        else:
            delta = abs(float(expected) - float(observed))
            passed = delta <= tolerance
        checks.append((label, expected, observed, delta, passed, kind))

    # Calibration thresholds: compare each indicator and scenario.
    for scenario, indicators in ref["thresholds"].items():
        for indicator, expected in indicators.items():
            observed = act.get("thresholds", {}).get(scenario, {}).get(indicator)
            check(f"thresholds.{scenario}.{indicator}", expected, observed,
                  THRESHOLD_TOLERANCE, "absolute threshold")

    # Exact transformation controls, pooled over C0/C1/C2.
    for indicator, expected in (("pearson", ref["cases"]["C0_C1_C2"]["pearson_detections"]),
                                ("dcor", ref["cases"]["C0_C1_C2"]["dcor_detections"])):
        observed = sum(act["results"][case][indicator]["detections"]
                       for case in ("C0_replica", "C1_shift", "C2_positive_scale"))
        check(f"C0_C1_C2.{indicator}_detections", expected, observed,
              COUNT_TOLERANCE, "count")

    null_ref = ref["cases"]["Cnull"]
    null_act = act["results"]["Cnull_independent_same_DGP"]
    for indicator, name in (("pearson", "pearson_false_positives"), ("dcor", "dcor_false_positives")):
        check(f"Cnull.{name}", null_ref[name], null_act[indicator]["FP"],
              COUNT_TOLERANCE, "count")
        check(f"Cnull.{indicator}.FPR", null_ref["FPR"], null_act[indicator]["FPR"],
              RATE_TOLERANCE, "rate")

    for level, expected in ref["cases"]["C3_noise_detection_rates"].items():
        case = f"C3_noise_{float(level):.2f}"
        for indicator in ("pearson", "dcor"):
            observed = act["results"][case][indicator]["detection_rate"]
            check(f"{case}.{indicator}.detection_rate", expected, observed,
                  RATE_TOLERANCE, "rate")

    for case_ref, case_act in (("C4_detection_rates", "C4_linear_to_quadratic"),
                               ("C5_detection_rates", "C5_dependence_to_independence"),
                               ("C6_detection_rates", "C6_quadratic_to_quartic")):
        for indicator, expected in ref["cases"][case_ref].items():
            observed = act["results"][case_act][indicator]["detection_rate"]
            check(f"{case_ref}.{indicator}", expected, observed,
                  RATE_TOLERANCE, "rate")

    for indicator, metrics in ref["classifier_metrics"].items():
        observed = act["global_confusion_metrics"][indicator]
        for metric in ("TP", "FN", "FP", "TN"):
            check(f"classifier_metrics.{indicator}.{metric}", metrics[metric],
                  observed[metric], COUNT_TOLERANCE, "count")
        for metric in ("FPR", "FNR", "FDR"):
            check(f"classifier_metrics.{indicator}.{metric}", metrics[metric],
                  observed[metric], RATE_TOLERANCE, "rate")

    failed = [c for c in checks if not c[4]]
    passed = len(checks) - len(failed)
    verdict = "REPRODUCIDO" if not failed else ("NO REPRODUCIDO" if not passed else "PARCIAL")
    lines = [
        "# Field-by-field replication comparison", "",
        f"**Verdict:** `{verdict}`",
        f"**Checks passed:** {passed}/{len(checks)}",
        f"**Rate tolerance:** ±{RATE_TOLERANCE:.3f} absolute (±0.5 percentage points).",
        f"**Count tolerance:** exact integer equality.",
        f"**Threshold tolerance:** absolute difference ≤ {THRESHOLD_TOLERANCE:g}.", "",
        "| Field | Reference | Replication | Difference | Result | Type |",
        "|---|---:|---:|---:|---|---|"
    ]
    for label, expected, observed, delta, ok, kind in checks:
        fmt = lambda v: "null" if v is None else (f"{v:.12g}" if isinstance(v, (int, float)) else str(v))
        lines.append(f"| `{label}` | {fmt(expected)} | {fmt(observed)} | {fmt(delta)} | {'PASS' if ok else 'FAIL'} | {kind} |")
    lines += ["", "Missing values are failures, not silently skipped.",
              "A successful synthetic replication does not validate the physical water protocol or support identity/continuity claims."]
    Path(args.output).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{verdict}: {passed}/{len(checks)} checks passed")
    raise SystemExit(0 if verdict == "REPRODUCIDO" else 1)

if __name__ == "__main__":
    main()
