from typing import TypedDict, Optional
"""Optional
Means the value can be:
actual value (str)
OR None
Example:
intent: Optional[str]
Means:
intent = "claim_check"
OR
intent = None
"""

class HealthState(TypedDict):
    query: str
    intent: Optional[str]
    retrieved_text: Optional[str]
    eligibility: Optional[str]
    final_answer: Optional[str]