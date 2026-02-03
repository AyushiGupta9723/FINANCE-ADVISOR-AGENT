from tools.investment_calculator import calculate_investment

def run_calculator(state):
    age = state.get("age")
    income = state.get("income")
    expense = state.get("expense")
    goal = state.get("goal")

    if not all([age, income, expense, goal]):
        state["response"] = (
            "To calculate your investment, I need your age, monthly income, "
            "monthly expense, and investment goal."
        )
        return state

    result = calculate_investment(age, income, expense, goal)

    if isinstance(result, str):
        state["response"] = result
    else:
        state["response"] = (
            f"Based on your details:\n"
            f"- Monthly surplus: ₹{result['monthly_surplus']:.2f}\n"
            f"- Recommended investment: ₹{result['recommended_investment']:.2f}\n"
            f"- Goal: {result['goal']}"
        )

    return state
