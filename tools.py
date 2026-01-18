def budget_calculator(days, budget):
    daily_budget = budget / days
    return f"Total Budget: ₹{budget}\nDuration: {days} days\nDaily Budget: ₹{daily_budget:.2f}"

def travel_search(destination):
    return (
        f"Top attractions in {destination} include historical places, "
        f"local markets, famous food spots, and cultural landmarks."
    )
