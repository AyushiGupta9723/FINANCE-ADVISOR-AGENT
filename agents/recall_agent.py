def recall_agent(state):
    age = state.get("age")
    income = state.get("income")
    expense = state.get("expense")
    goal = state.get("goal")

    parts = []

    if age:
        parts.append(f"your age is {age}")
    if income:
        parts.append(f"your monthly income is ₹{income}")
    if expense:
        parts.append(f"your monthly expense is ₹{expense}")
    if goal:
        parts.append(f"your goal is {goal}")

    if not parts:
        state["response"] = (
            "You haven’t shared any financial details yet."
        )
    else:
        state["response"] = (
            "Here’s what you’ve shared so far: "
            + ", ".join(parts) + "."
        )

    return state
