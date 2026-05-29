"""
tools/places_tool.py — LangChain tool for discovering tourist attractions.

Actual schema:
  place_id, name, city, type, rating
"""

import json
from langchain.tools import tool
from pathlib import Path
PLACES_FILE = Path(__file__).parent.parent / "data" / "places.json"

def _load_places() -> list[dict]:
    with open(PLACES_FILE, "r") as f:
        return json.load(f)


@tool
def discover_places(query: str) -> str:
    """
    Discover top tourist attractions and points of interest in a city.

    Input format: "Goa"  or  "Jaipur fort"  or  "Mumbai beach"
    Optionally filter by type: fort, temple, museum, lake, park,
    beach, market, monument.

    Returns top attractions sorted by rating (highest first),
    with place name, type, and rating.

    Use this tool to build the sightseeing plan / day-wise itinerary.
    """
    try:
        parts     = query.strip().split()
        city      = parts[0].title()
        type_hint = parts[1].lower() if len(parts) > 1 else None

        places = _load_places()

        # Filter by city
        matching = [p for p in places if p["city"].lower() == city.lower()]
        if not matching:
            available = sorted({p["city"] for p in places})
            return (
                f"No places found in {city}.\n"
                f"Available cities: {', '.join(available)}"
            )

        # Optional type filter
        if type_hint:
            type_filtered = [
                p for p in matching if p["type"].lower() == type_hint
            ]
            if type_filtered:
                matching = type_filtered

        # Sort by rating (highest first)
        matching = sorted(matching, key=lambda x: x["rating"], reverse=True)
        top6 = matching[:6]

        # Build star visual for rating
        def stars(r: float) -> str:
            full  = int(r)
            frac  = "½" if r - full >= 0.5 else ""
            return "⭐" * full + frac

        def fmt(p: dict, rank: int) -> str:
            return (
                f"  {rank}. 📍 {p['name']} ({p['place_id']})\n"
                f"     Type: {p['type'].title()} | Rating: {p['rating']} {stars(p['rating'])}"
            )

        lines = [f"Top attractions in {city} ({len(matching)} found):\n"]
        for i, p in enumerate(top6, 1):
            lines.append(fmt(p, i))

        lines.append(
            f"\n🏆 Top pick: {top6[0]['name']} — rated {top6[0]['rating']}/5"
        )
        return "\n".join(lines)

    except Exception as e:
        return f"Error finding places: {str(e)}"
