
import time
import statistics
from unittest.mock import patch

from src.analysis.batch_processor import run_batch_audit


REPEATS = 5
BATCH_SIZES = [100, 500, 1000]


def generate_conversations(count):
    conversations = []

    for i in range(count):
        conversations.append({
            "conversation_id": f"BENCH_{count}_{i:04d}",
            "messages": [
                {
                    "speaker": "customer",
                    "text": "Hello, I need help with my account."
                },
                {
                    "speaker": "agent",
                    "text": "Certainly. I can help you with your account."
                }
            ]
        })

    return conversations


def benchmark_batch(count):
    conversations = generate_conversations(count)
    timings = []

    print(f"\nTesting {count} conversations ({REPEATS} runs)")

    with patch(
        "src.analysis.audit_pipeline.save_audit_report"
    ):
        for run in range(REPEATS):
            start = time.perf_counter()

            report = run_batch_audit(conversations)

            elapsed = time.perf_counter() - start
            timings.append(elapsed)

            summary = report["summary"]

            print(
                f"Run {run + 1}: {elapsed:.6f}s | "
                f"Successful: {summary['successful']} | "
                f"Failed: {summary['failed']}"
            )

    median_time = statistics.median(timings)
    average_time = statistics.mean(timings)
    throughput = count / median_time

    return {
        "count": count,
        "median": median_time,
        "average": average_time,
        "throughput": throughput
    }


if __name__ == "__main__":

    print("=" * 65)
    print("VOICEGUARD AI - REPEATABILITY BENCHMARK")
    print("=" * 65)

    results = []

    for size in BATCH_SIZES:
        results.append(benchmark_batch(size))

    print("\n" + "=" * 65)
    print("FINAL MEDIAN PERFORMANCE RESULTS")
    print("=" * 65)

    print(
        f"{'Batch':<12}"
        f"{'Median (s)':<18}"
        f"{'Average (s)':<18}"
        f"{'Conv/sec':<15}"
    )

    for result in results:
        print(
            f"{result['count']:<12}"
            f"{result['median']:<18.6f}"
            f"{result['average']:<18.6f}"
            f"{result['throughput']:<15.2f}"
        )
