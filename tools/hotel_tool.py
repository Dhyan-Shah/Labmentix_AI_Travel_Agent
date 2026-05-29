"""
tools/hotel_tool.py — LangChain tool for recommending hotels.

Actual schema:
  hotel_id, name, city, stars, price_per_night, amenities
"""

import json
from langchain.tools import tool
from pathlib import Path
HOTELS_FILE = Path(__file__).parent.parent / "data" / "hotels.json"

def _load_hotels() -> list[dict]:
    with open(HOTELS_FILE, "r") as f:
        return json.load(f)


@tool
def recommend_hotels(query: str) -> str:
    """
    Find and recommend hotels in a given city.

    Input format: "Goa"  or  "Mumbai budget"  or  "Delhi luxury"
    Budget tiers:
      budget    → price_per_night < 3000
      mid-range → price_per_night 3000–6000
      luxury    → price_per_night > 6000

    Returns top hotel options with name, stars, price per night,
    and available amenities.

    Use this after finding flights to suggest accommodation.
    """
    try:
        parts  = query.strip().split()
        city   = parts[0].title()

        budget_filter = None
        q_lower = query.lower()
        if "budget" in q_lower:
            budget_filter = "budget"
        elif "luxury" in q_lower:
            budget_filter = "luxury"
        elif "mid" in q_lower:
            budget_filter = "mid-range"

        hotels = _load_hotels()

        matching = [h for h in hotels if h["city"].lower() == city.lower()]
        if not matching:
            available = sorted({h["city"] for h in hotels})
            return (
                f"No hotels found in {city}.\n"
                f"Available cities: {', '.join(available)}"
            )

        # Apply budget filter
        if budget_filter == "budget":
            filtered = [h for h in matching if h["price_per_night"] < 3000]
            label = "Budget (<₹3,000/night)"
        elif budget_filter == "luxury":
            filtered = [h for h in matching if h["price_per_night"] > 6000]
            label = "Luxury (>₹6,000/night)"
        elif budget_filter == "mid-range":
            filtered = [h for h in matching if 3000 <= h["price_per_night"] <= 6000]
            label = "Mid-range (₹3,000–6,000/night)"
        else:
            filtered = matching
            label = "All price ranges"

        # Fallback if filter yields nothing
        if not filtered:
            filtered = matching
            label += " (no exact match — showing all)"

        # Sort: highest stars first, then lowest price
        filtered = sorted(filtered, key=lambda x: (-x["stars"], x["price_per_night"]))
        top3 = filtered[:3]

        def fmt(h: dict, rank: int) -> str:
            amenities = ", ".join(h["amenities"])
            return (
                f"  {rank}. 🏨 {h['name']} ({h['hotel_id']})\n"
                f"     {'⭐' * h['stars']} ({h['stars']} stars) | "
                f"₹{h['price_per_night']:,}/night\n"
                f"     Amenities: {amenities}"
            )

        lines = [f"Hotels in {city} — {label} ({len(filtered)} found):\n"]
        for i, h in enumerate(top3, 1):
            lines.append(fmt(h, i))

        lines.append(
            f"\n✅ Recommended: {top3[0]['name']} — "
            f"₹{top3[0]['price_per_night']:,}/night, {top3[0]['stars']}⭐"
        )
        return "\n".join(lines)

    except Exception as e:
        return f"Error finding hotels: {str(e)}"
