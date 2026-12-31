
from evaluation.evaluator import evaluate_dataset
from evaluation.metrics import (
    calculate_metrics,
    calculate_per_entity_metrics,
    calculate_false_positive_rate,
)


def test_evaluation_dataset_contains_26_samples():
    result = evaluate_dataset()

    assert result["total_samples"] == 26


def test_all_ground_truth_entities_are_detected():
    result = evaluate_dataset()

    assert result["true_positives"] == 17
    assert result["false_negatives"] == 0


def test_no_false_positives_in_current_dataset():
    result = evaluate_dataset()

    assert result["false_positives"] == 0


def test_overall_metrics():
    result = evaluate_dataset()
    metrics = calculate_metrics(result)

    assert metrics["precision"] == 1.0
    assert metrics["recall"] == 1.0
    assert metrics["f1_score"] == 1.0


def test_per_entity_metrics():
    result = evaluate_dataset()
    metrics = calculate_per_entity_metrics(result)

    assert len(metrics) == 7

    for entity_metrics in metrics.values():
        assert entity_metrics["precision"] == 1.0
        assert entity_metrics["recall"] == 1.0
        assert entity_metrics["f1_score"] == 1.0


def test_false_positive_rate_is_zero():
    result = evaluate_dataset()
    metrics = calculate_metrics(result)

    assert metrics["false_positive_rate"] == 0.0


def test_false_positive_rate_with_false_positive_sample():
    from evaluation.metrics import calculate_false_positive_rate

    evaluation_result = {
        "sample_results": [
            {
                "ground_truth": [],
                "false_positives": 1,
            },
            {
                "ground_truth": [],
                "false_positives": 0,
            },
            {
                "ground_truth": [
                    {"entity_type": "PHONE"}
                ],
                "false_positives": 0,
            },
        ]
    }

    fpr = calculate_false_positive_rate(evaluation_result)

    assert fpr == 0.5
