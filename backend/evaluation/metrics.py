
"""
Evaluation metrics for DPDP Shield.

Calculates aggregate and per-entity precision,
recall, F1-score and sample-level false positive rate.
"""


def calculate_precision(tp: int, fp: int) -> float:
    denominator = tp + fp

    if denominator == 0:
        return 0.0

    return tp / denominator


def calculate_recall(tp: int, fn: int) -> float:
    denominator = tp + fn

    if denominator == 0:
        return 0.0

    return tp / denominator


def calculate_f1_score(precision: float, recall: float) -> float:
    denominator = precision + recall

    if denominator == 0:
        return 0.0

    return 2 * precision * recall / denominator


def calculate_false_positive_rate(evaluation_result: dict) -> float:
    """
    Calculate sample-level false positive rate.

    A negative sample is a sample with no ground-truth PII.
    A false-positive sample is a negative sample where
    the detector incorrectly identifies at least one entity.
    """

    negative_samples = [
        sample
        for sample in evaluation_result["sample_results"]
        if not sample["ground_truth"]
    ]

    total_negative_samples = len(negative_samples)

    if total_negative_samples == 0:
        return 0.0

    false_positive_samples = sum(
        1
        for sample in negative_samples
        if sample["false_positives"] > 0
    )

    return false_positive_samples / total_negative_samples


def calculate_metrics(evaluation_result: dict) -> dict:
    """Calculate aggregate evaluation metrics."""

    tp = evaluation_result["true_positives"]
    fp = evaluation_result["false_positives"]
    fn = evaluation_result["false_negatives"]

    precision = calculate_precision(tp, fp)
    recall = calculate_recall(tp, fn)
    f1_score = calculate_f1_score(precision, recall)
    fpr = calculate_false_positive_rate(evaluation_result)

    return {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1_score, 4),
        "false_positive_rate": round(fpr, 4),
        "true_positives": tp,
        "false_positives": fp,
        "false_negatives": fn,
    }


def calculate_per_entity_metrics(evaluation_result: dict) -> dict:
    """Calculate precision, recall and F1 for each entity type."""

    entity_results = {}

    for entity_type, counts in evaluation_result["entity_counts"].items():

        tp = counts["true_positives"]
        fp = counts["false_positives"]
        fn = counts["false_negatives"]

        precision = calculate_precision(tp, fp)
        recall = calculate_recall(tp, fn)
        f1_score = calculate_f1_score(precision, recall)

        entity_results[entity_type] = {
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1_score": round(f1_score, 4),
            "true_positives": tp,
            "false_positives": fp,
            "false_negatives": fn,
        }

    return entity_results
