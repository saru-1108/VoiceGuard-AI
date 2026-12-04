
from src.verification.invariant_engine import process_batch
from src.analysis.audit_pipeline import audit_conversation


def run_batch_audit(conversations):
    """
    Process a batch of conversations and generate a summary.
    """

    # Step 1: Process all conversations
    results = process_batch(
        conversations,
        audit_conversation
    )

    # Step 2: Count successful and failed conversations
    total_conversations = len(results)

    successful = sum(
        1 for item in results
        if item["status"] == "SUCCESS"
    )

    failed = sum(
        1 for item in results
        if item["status"] == "FAILED"
    )

    # Step 3: Count conversations requiring human review
    review_required = sum(
        1 for item in results
        if (
            item["status"] == "SUCCESS"
            and item["result"]["audit_status"] == "REVIEW_REQUIRED"
        )
    )

    # Step 4: Count risk categories
    risk_distribution = {
        "LOW": 0,
        "MEDIUM": 0,
        "HIGH": 0
    }

    for item in results:

        if item["status"] == "SUCCESS":

            category = item["result"]["risk_category"]

            if category in risk_distribution:
                risk_distribution[category] += 1

    # Step 5: Generate batch summary
    summary = {
        "total_conversations": total_conversations,
        "successful": successful,
        "failed": failed,
        "review_required": review_required,
        "risk_distribution": risk_distribution
    }

    # Step 6: Return summary and individual results
    return {
        "summary": summary,
        "results": results
    }
