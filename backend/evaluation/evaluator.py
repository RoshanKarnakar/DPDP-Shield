
"""
PII evaluation engine.

Compares predictions against ground truth using exact
entity type and character-boundary matching.
"""

from collections import defaultdict

from app.pii.detector import detect_pii
from evaluation.dataset import EVALUATION_DATASET


def evaluate_sample(sample: dict) -> dict:
    """Evaluate PII detection for one sample."""

    text = sample["text"]
    ground_truth = sample["entities"]
    predictions = detect_pii(text)

    matched_ground_truth = set()
    matched_predictions = set()

    true_positives = 0

    for pred_index, prediction in enumerate(predictions):

        for truth_index, truth in enumerate(ground_truth):

            if truth_index in matched_ground_truth:
                continue

            exact_match = (
                prediction["entity_type"] == truth["entity_type"]
                and prediction["start"] == truth["start"]
                and prediction["end"] == truth["end"]
            )

            if exact_match:
                true_positives += 1
                matched_ground_truth.add(truth_index)
                matched_predictions.add(pred_index)
                break

    false_positives = len(predictions) - true_positives
    false_negatives = len(ground_truth) - true_positives

    return {
        "sample_id": sample["sample_id"],
        "true_positives": true_positives,
        "false_positives": false_positives,
        "false_negatives": false_negatives,
        "predictions": predictions,
        "ground_truth": ground_truth,
    }


def evaluate_dataset() -> dict:
    """Evaluate complete dataset and calculate per-entity counts."""

    results = []

    total_tp = 0
    total_fp = 0
    total_fn = 0

    entity_counts = defaultdict(
        lambda: {
            "true_positives": 0,
            "false_positives": 0,
            "false_negatives": 0,
        }
    )

    for sample in EVALUATION_DATASET:

        result = evaluate_sample(sample)
        results.append(result)

        total_tp += result["true_positives"]
        total_fp += result["false_positives"]
        total_fn += result["false_negatives"]

        # Count true positives by entity type.
        for prediction in result["predictions"]:

            entity_type = prediction["entity_type"]

            matched = any(
                prediction["entity_type"] == truth["entity_type"]
                and prediction["start"] == truth["start"]
                and prediction["end"] == truth["end"]
                for truth in result["ground_truth"]
            )

            if matched:
                entity_counts[entity_type]["true_positives"] += 1
            else:
                entity_counts[entity_type]["false_positives"] += 1

        # Count false negatives by ground-truth entity type.
        for truth in result["ground_truth"]:

            matched = any(
                prediction["entity_type"] == truth["entity_type"]
                and prediction["start"] == truth["start"]
                and prediction["end"] == truth["end"]
                for prediction in result["predictions"]
            )

            if not matched:
                entity_counts[truth["entity_type"]]["false_negatives"] += 1

    return {
        "total_samples": len(EVALUATION_DATASET),
        "total_ground_truth": total_tp + total_fn,
        "total_predictions": total_tp + total_fp,
        "true_positives": total_tp,
        "false_positives": total_fp,
        "false_negatives": total_fn,
        "entity_counts": dict(entity_counts),
        "sample_results": results,
    }
