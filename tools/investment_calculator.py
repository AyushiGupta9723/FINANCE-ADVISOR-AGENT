def calculate_investment(age, income, expense, goal):
    surplus = income - expense
    if surplus <= 0:
        return "You currently have no investable surplus."

    if age < 30:
        invest_pct = 0.40
    elif age < 45:
        invest_pct = 0.30
    else:
        invest_pct = 0.20

    invest_amount = surplus * invest_pct

    return {
        "monthly_surplus": surplus,
        "recommended_investment": invest_amount,
        "goal": goal
    }
