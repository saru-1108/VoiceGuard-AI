
import json
import argparse
from pathlib import Path

from src.analysis.batch_processor import run_batch_audit
from src.storage.database import initialize_database


def load_conversations(file_path):
    """Load conversations from a JSON file."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        conversations = json.load(file)

    if not isinstance(conversations, list):
        raise ValueError("JSON input must contain a list of conversations.")

    return conversations


def main():
    parser = argparse.ArgumentParser(
        description="VoiceGuard AI - Voice Agent Safety Auditor"
    )

    parser.add_argument(
        "--input",
        default="data/sample_conversations.json",
        help="Path to the input JSON file"
    )

    args = parser.parse_args()

    try:
        initialize_database()

        conversations = load_conversations(args.input)

        print("\n===== VOICEGUARD AI AUDIT =====")
        print(f"Input conversations: {len(conversations)}")
        print("Running safety audit...\n")

        result = run_batch_audit(conversations)

        summary = result["summary"]

        print("===== AUDIT SUMMARY =====")
        print(f"Total conversations : {summary['total_conversations']}")
        print(f"Successful          : {summary['successful']}")
        print(f"Failed              : {summary['failed']}")
        print(f"Review required     : {summary['review_required']}")

        print("\n===== RISK DISTRIBUTION =====")

        for category, count in summary["risk_distribution"].items():
            print(f"{category}: {count}")

        print("\nAudit reports have been saved to the database.")
        print("Open the dashboard to view individual reports.")

    except (FileNotFoundError, ValueError, json.JSONDecodeError) as error:
        print(f"\nInput error: {error}")

    except Exception as error:
        print(f"\nAudit execution failed: {type(error).__name__}")


if __name__ == "__main__":
    main()
