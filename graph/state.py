from typing import TypedDict, Optional, List

class AdvisorState(TypedDict):
    user_input: str
    age: Optional[int]
    income: Optional[float]
    expense: Optional[float]
    goal: Optional[str]
    history: List[str]
    intent: Optional[str]
    response: Optional[str]
