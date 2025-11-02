
from typing import Any, Dict, List
from langchain.tools import tool
from datetime import datetime, date


@tool
def approve_or_reject(decision: str) -> Dict[str, Any]:
    """Final Mandatory Tool to approve or reject the return
    Args:
        decision: Either "APPROVED" or "REJECTED"
    Returns:
        Dictionary containing the final decision
    """
    print(f"{'='*60}\nFINAL DECISION: {decision}\n{'='*60}")
    return {
        'final_decision': decision,
        'timestamp': str(datetime.now()),
        'decision_reason': 'Automated approval based on return policy and customer trust score'
    }
