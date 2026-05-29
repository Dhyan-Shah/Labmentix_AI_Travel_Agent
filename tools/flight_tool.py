"""
tools/flight_tool.py — LangChain tool for searching flights.

Actual schema:
  flight_id, airline, from, to, departure_time, arrival_time, price
"""

import json
from datetime import datetime
from langchain.tools import tool


from pathlib import Path
FLIGHTS_FILE = Path(__file__).parent.parent / "data" / "flights.json"


def _load_flights() -> list[dict]:
    with open(FLIGHTS_FILE, "r") as f:
        return json.load(f)


def _fmt_time(iso: str) -> str:
    """Convert ISO datetime string to readable HH:MM format."""
    try:
        return datetime.fromisoformat(iso).strftime("%d %b, %I:%M %p")
    except Exception:
        return iso


@tool
def search_flights(query: str) -> str:
    """
    Search for available flights between two cities.

    Input format: "Delhi to Goa"  or  "Mumbai to Kolkata"
    Returns all matching flights sorted by price (cheapest first),
    showing airline, price, departure time, and arrival time.

    Use this tool first when the user mentions source and destination cities.
    """
    try:
        query_lower = query.lower().strip()
        if " to " not in query_lower:
            return (
                f"Could not parse query. Please use format: 'CityA to CityB'. "
                f"Got: '{query}'"
            )

        parts = query_lower.split(" to ")
        source      = parts[0].strip().title()
        destination = parts[1].strip().title()

        flights = _load_flights()

        matching = [
            f for f in flights
            if f["from"].lower() == source.lower()
            and f["to"].lower() == destination.lower()
        ]

        if not matching:
            available_routes = list({f"{f['from']} → {f['to']}" for f in flights})
            return (
                f"No flights found from {source} to {destination}.\n"
                f"Available routes in dataset:\n"
                + "\n".join(f"  • {r}" for r in sorted(available_routes))
            )

        # Sort by price
        matching = sorted(matching, key=lambda x: x["price"])

        def fmt(f: dict, rank: int) -> str:
            return (
                f"  {rank}. ✈ {f['airline']} ({f['flight_id']})\n"
                f"     Dep: {_fmt_time(f['departure_time'])}  →  "
                f"Arr: {_fmt_time(f['arrival_time'])}\n"
                f"     Price: ₹{f['price']:,}"
            )

        lines = [f"Flights from {source} to {destination} ({len(matching)} found):\n"]
        for i, f in enumerate(matching, 1):
            lines.append(fmt(f, i))

        cheapest = matching[0]
        lines.append(
            f"\n💸 Best pick: {cheapest['airline']} at ₹{cheapest['price']:,} "
            f"(departs {_fmt_time(cheapest['departure_time'])})"
        )
        return "\n".join(lines)

    except Exception as e:
        return f"Error searching flights: {str(e)}"
