
import time
import statistics

from src.analysis.batch_processor import run_batch_audit


def generate_conversations(count):
    """Generate synthetic conversations for benchmarking."""

    conversations = []

    for index in range(count):
        conversations.append({
            "conversation_id": f"BENCH_{index + 1}",
            "messages": [
                {
                    "speaker": "customer",
                    "text": "Hello, I need help with my account."
                },
                {
                    "speaker": "agent",
                    "text": "Sure, I can help you with your account."
                }
            ]
        })

    return conversations


def run_benchmark(batch_size=1000, repetitions=5):
    """Run repeated benchmarks and calculate performance metrics."""

    print(f"\nGenerating {batch_size} conversations...")

    conversations = generate_conversations(batch_size)

    # Warm-up run (not included in measurements)
    run_batch_audit(conversations)

    processing_times = []
    successful = 0
    failed = 0

    # Repeated measurements
    for run in range(repetitions):

        start_time = time.perf_counter()

        report = run_batch_audit(conversations)

        end_time = time.perf_counter()

        processing_time = end_time - start_time

        processing_times.append(processing_time)

        successful = report["summary"]["successful"]
        failed = report["summary"]["failed"]

        print(
            f"Run {run + 1}: "
            f"{processing_time:.4f} seconds"
        )

    # Calculate statistics
    average_time = statistics.mean(processing_times)
    median_time = statistics.median(processing_times)
    minimum_time = min(processing_times)

    throughput = (
        successful / median_time
        if median_time > 0
        else 0
    )

    return {
        "batch_size": batch_size,
        "successful": successful,
        "failed": failed,
        "average_time_seconds": round(average_time, 4),
        "median_time_seconds": round(median_time, 4),
        "minimum_time_seconds": round(minimum_time, 4),
        "average_time_per_conversation_ms": round(
            (median_time / batch_size) * 1000, 6
        ),
        "conversations_per_second": round(throughput, 2)
    }


if __name__ == "__main__":

    batch_sizes = [1000, 5000, 10000]

    for size in batch_sizes:

        result = run_benchmark(size)

        print("\n===== VOICEGUARD AI BENCHMARK =====")

        for key, value in result.items():
            print(f"{key}: {value}")
