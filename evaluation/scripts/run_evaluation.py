#!/usr/bin/env python3
"""Master evaluation runner for the AI Policy & Compliance Assistant.

Runs all configured evaluations and produces a consolidated report.

Usage:
    python evaluation/scripts/run_evaluation.py [--dataset PATH] [--output-dir PATH]
"""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "backend" / "src"))


def load_dataset(path: str) -> list[dict]:
    """Load the evaluation dataset."""
    with open(path) as f:
        return json.load(f)


def evaluate_retrieval_quality(results: list[dict]) -> dict:
    """Evaluate retrieval quality metrics."""
    correct_source = 0
    total = 0

    for result in results:
        if not result.get("expected_source"):
            continue
        total += 1
        citations = result.get("response", {}).get("citations", [])
        source_files = [c.get("source_file", "") for c in citations]
        if any(result["expected_source"] in sf for sf in source_files):
            correct_source += 1

    return {
        "source_accuracy": correct_source / total if total > 0 else 0,
        "total_evaluated": total,
        "correct_source": correct_source,
    }


def evaluate_keyword_coverage(results: list[dict]) -> dict:
    """Evaluate whether expected keywords appear in responses."""
    covered = 0
    total = 0

    for result in results:
        keywords = result.get("expected_answer_keywords", [])
        answer = result.get("response", {}).get("answer", "").lower()
        if not keywords:
            continue
        total += 1
        matched = sum(1 for kw in keywords if kw.lower() in answer)
        if matched >= len(keywords) / 2:  # At least half the keywords match
            covered += 1

    return {
        "keyword_coverage": covered / total if total > 0 else 0,
        "total_evaluated": total,
        "covered": covered,
    }


def evaluate_agent_routing(results: list[dict]) -> dict:
    """Evaluate agent routing accuracy."""
    correct = 0
    total = 0

    for result in results:
        expected = result.get("expected_agent")
        actual = result.get("response", {}).get("agent_name")
        if not expected:
            continue
        total += 1
        if expected == actual:
            correct += 1

    return {
        "routing_accuracy": correct / total if total > 0 else 0,
        "total_evaluated": total,
        "correct_routes": correct,
    }


def generate_report(
    dataset: list[dict],
    results: list[dict],
    output_dir: str,
) -> None:
    """Generate evaluation report as JSON and Markdown."""
    retrieval = evaluate_retrieval_quality(results)
    keyword = evaluate_keyword_coverage(results)
    routing = evaluate_agent_routing(results)

    report = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "dataset_size": len(dataset),
        "results_count": len(results),
        "metrics": {
            "retrieval_quality": retrieval,
            "keyword_coverage": keyword,
            "agent_routing": routing,
        },
    }

    # Write JSON report
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    json_path = output_path / "evaluation_report.json"
    with open(json_path, "w") as f:
        json.dump(report, f, indent=2)

    # Write Markdown report
    md_path = output_path / "evaluation_report.md"
    with open(md_path, "w") as f:
        f.write("# Evaluation Report\n\n")
        f.write(f"**Date**: {report['timestamp']}\n")
        f.write(f"**Dataset Size**: {report['dataset_size']}\n\n")
        f.write("## Metrics\n\n")
        f.write("| Metric | Score | Details |\n")
        f.write("|--------|-------|---------|\n")
        f.write(
            f"| Source Accuracy | {retrieval['source_accuracy']:.2%} "
            f"| {retrieval['correct_source']}/{retrieval['total_evaluated']} |\n"
        )
        f.write(
            f"| Keyword Coverage | {keyword['keyword_coverage']:.2%} "
            f"| {keyword['covered']}/{keyword['total_evaluated']} |\n"
        )
        f.write(
            f"| Agent Routing | {routing['routing_accuracy']:.2%} "
            f"| {routing['correct_routes']}/{routing['total_evaluated']} |\n"
        )

    print(f"Reports written to {output_path}")
    print(f"  JSON: {json_path}")
    print(f"  Markdown: {md_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run evaluation suite")
    parser.add_argument(
        "--dataset",
        default="evaluation/datasets/test_queries.json",
        help="Path to test dataset",
    )
    parser.add_argument(
        "--output-dir",
        default="evaluation/results",
        help="Output directory for reports",
    )
    args = parser.parse_args()

    dataset = load_dataset(args.dataset)
    print(f"Loaded {len(dataset)} test queries")
    print("Note: Full evaluation requires running queries against the live system.")
    print("This script provides the evaluation framework and report generation.")

    # Placeholder: in production, this would call the assistant API for each query
    # and collect results. For now, generate the report structure.
    generate_report(dataset=dataset, results=[], output_dir=args.output_dir)


if __name__ == "__main__":
    main()
