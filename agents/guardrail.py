def reject_query(state):
    state["response"] = (
        "I’m designed to assist only with finance and investment-related queries. "
        "Please ask something related to financial planning or investments."
    )
    return state
