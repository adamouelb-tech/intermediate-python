
# 55, 5, 10, 15, 15 — every dollar's spoken for.
# Intermediate level project about managing money. We increase the difficulty!!!!!!

import math

def main():
    # Get user income and tax info
    gross_income = get_number("Enter your monthly gross income: ", minimum=0)
    currency = input("What's your currency? ").strip().lower()
    taxes_percent = get_number(
        "How much taxes does your country charge you? (%) ",
        minimum=0,
        maximum=100
    )

    # Calculate net income after taxes
    # :,.2f makes the code show 2 decimal digits
    net_income = taxes(taxes_percent, gross_income)
    print(f"\nYour net income is {net_income:,.2f}{currency}")
    print("-" * 50)

    # Calculate and print the 55/5/10/15/15 budget
    spending_guide = money(net_income)

    for category, amount in spending_guide.items():
        # This line makes a good looking table perfectly measured
        print(f"{category:<34} | {amount:>8,.2f}{currency}")

    print("-" * 50)

    # 1. Emergency fund goal (3 months of essentials)
    essentials = spending_guide["Essentials (Roof, food, ride)"]
    monthly_savings = spending_guide["Short-Term Savings (To save)"]

    ef_goal, ef_months = emergency_fund(
        essentials,
        monthly_savings,
        months=3
    )

    print(f"\nEmergency Fund (3 months goal): {ef_goal:,.2f}{currency}")
    print(f"Months to reach it with your 15% savings: {ef_months} months")

    # 2. Time to pay off all debt
    total_debt = get_number(
        f"\nHow much total debt do you have? ({currency}) ",
        minimum=0
    )

    if total_debt > 0:
        monthly_debt = spending_guide["Debt Payoff (Whatever you owe)"]

        years_months = debt_free_time(total_debt, monthly_debt)

        if years_months is None:
            print(
                "You have debt, but your monthly debt budget is 0. "
                "With no money assigned to debt, you will never pay it off."
            )
        else:
            years, rem_months = years_months
            print(
                f"Time to be debt-free with your 10% payoff: "
                f"{years} years and {rem_months} months"
            )
    else:
        print(
            "You are debt-free! Consider moving that 10% "
            "to Long-Term Investing."
        )


# Ask for a valid number
def get_number(prompt, minimum=None, maximum=None):
    while True:
        try:
            number = float(input(prompt))

            if minimum is not None and number < minimum:
                print(f"Please enter a number greater than or equal to {minimum}.")
            elif maximum is not None and number > maximum:
                print(f"Please enter a number less than or equal to {maximum}.")
            else:
                return number

        except ValueError:
            print("Invalid input: please enter a numeric value.")


# Subtract taxes from gross income
def taxes(taxes_pct, gs_income):
    tax = taxes_pct / 100
    return gs_income - (gs_income * tax)


# Split net income into the 5 money buckets
def money(nt_income):
    percentages = {
        "Essentials (Roof, food, ride)": 0.55,
        "Fun (Guilt-free spending)": 0.05,
        "Debt Payoff (Whatever you owe)": 0.10,
        "Short-Term Savings (To save)": 0.15,
        "Long-Term Investing (To grow)": 0.15,
    }

    return {
        category: round(nt_income * pct, 2)
        for category, pct in percentages.items()
    }


# Calculate 3-month emergency fund and months needed
def emergency_fund(essentials, monthly_savings, months=3):
    goal = round(essentials * months, 2)

    if monthly_savings <= 0:
        return goal, 0

    # math.ceil rounds up to the nearest whole number
    months_needed = math.ceil(goal / monthly_savings)
    return goal, months_needed


# Calculate years and months to become debt-free
def debt_free_time(total_debt, monthly_debt_budget):
    if monthly_debt_budget <= 0:
        return None

    # math.ceil rounds up to the nearest whole number
    total_months = math.ceil(total_debt / monthly_debt_budget)

    years = total_months // 12
    remaining_months = total_months % 12

    return years, remaining_months


if __name__ == "__main__":
    main()
