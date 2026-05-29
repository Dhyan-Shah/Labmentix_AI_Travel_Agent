"""
tools/budget_tool.py — LangChain tool for estimating total trip budget.

Calculates: flight cost + (hotel/night × nights) + food + local transport + misc
"""

from langchain.tools import tool


@tool
def estimate_budget(query: str) -> str:
    """
    Estimate the total cost of a trip based on flight price, hotel price per night,
    and number of nights.

    Input format (comma-separated values):
      "flight_price, hotel_price_per_night, num_nights"
    Example: "4800, 3200, 4"

    Returns a full budget breakdown including flights, accommodation,
    food, local transport, and miscellaneous expenses.

    Use this tool after searching flights and hotels to give the user
    a complete trip cost estimate.
    """
    try:
        parts = [p.strip() for p in query.split(",")]
        if len(parts) < 3:
            return (
                "Please provide 3 comma-separated values:\n"
                "  flight_price, hotel_price_per_night, num_nights\n"
                "Example: '4800, 3200, 4'"
            )

        flight_price = float(parts[0])
        hotel_ppn    = float(parts[1])
        num_nights   = int(parts[2])

        # Cost calculations
        hotel_total     = hotel_ppn * num_nights
        food_per_day    = 800    # ₹800/day average (Indian destinations)
        food_total      = food_per_day * (num_nights + 1)
        transport_total = 500 * num_nights   # local autos / cabs per day
        misc_total      = 1000               # entry fees, souvenirs, etc.
        grand_total     = (
            flight_price + hotel_total + food_total
            + transport_total + misc_total
        )

        result = (
            f"💰 Trip Budget Estimate\n"
            f"{'─' * 38}\n"
            f"  ✈  Flight (one-way):     ₹{flight_price:>8,.0f}\n"
            f"  🏨 Hotel ({num_nights} nights):    ₹{hotel_total:>8,.0f}\n"
            f"     (₹{hotel_ppn:,.0f}/night × {num_nights} nights)\n"
            f"  🍽  Food & dining:        ₹{food_total:>8,.0f}\n"
            f"     (₹{food_per_day}/day × {num_nights+1} days)\n"
            f"  🚕 Local transport:      ₹{transport_total:>8,.0f}\n"
            f"  🎟  Misc (entry/shopping):₹{misc_total:>8,.0f}\n"
            f"{'─' * 38}\n"
            f"  💵 TOTAL ESTIMATE:       ₹{grand_total:>8,.0f}\n"
            f"{'─' * 38}\n"
            f"\n📌 Note: Flight cost shown is one-way.\n"
            f"   For a round trip, add ₹{flight_price:,.0f} more → "
            f"Total ₹{grand_total + flight_price:,.0f}"
        )
        return result

    except ValueError:
        return (
            "Invalid input. Provide numbers like: '4800, 3200, 4'\n"
            "  (flight price, hotel price per night, number of nights)"
        )
    except Exception as e:
        return f"Error estimating budget: {str(e)}"
