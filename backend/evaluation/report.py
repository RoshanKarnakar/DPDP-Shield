
import json
from datetime import datetime, timezone
from pathlib import Path

from evaluation.evaluator import evaluate_dataset
from evaluation.metrics import (
    calculate_metrics,
    calculate_per_entity_metrics,
)


def generate_benchmark_report() -> dict:
    """Generate a complete PII evaluation report."""

    evaluation_result = evaluate_dataset()

    overall_metrics = calculate_metrics(evaluation_result)
    per_entity_metrics = calculate_per_entity_metrics(
        evaluation_result
    )

    report = {
        "project": "DPDP Shield",
        "report_type": "PII Detection Benchmark",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "dataset_summary": {
            "total_samples": evaluation_result["total_samples"],
            "total_ground_truth_entities": evaluation_result[
                "total_ground_truth"
            ],
            "total_predictions": evaluation_result[
                "total_predictions"
            ],
        },
        "overall_metrics": overall_metrics,
        "per_entity_metrics": per_entity_metrics,
        "sample_results": evaluation_result["sample_results"],
    }

    return report


def save_benchmark_report() -> Path:
    """Save the benchmark report as a JSON file."""

    report = generate_benchmark_report()

    output_directory = Path("evaluation/reports")
    output_directory.mkdir(parents=True, exist_ok=True)

    output_file = output_directory / "pii_benchmark_report.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return output_file
