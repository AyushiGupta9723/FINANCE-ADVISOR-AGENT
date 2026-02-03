from agents.calculator import run_calculator
from agents.rag_agent import run_rag


def run_calculation_and_explanation(state):
    state = run_calculator(state)
    calculation_result = state["response"]

    state = run_rag(state)
    explanation = state["response"]

    state["response"] = (
        f"{calculation_result}\n\n"
        f"📌 Explanation:\n{explanation}"
    )

    return state
