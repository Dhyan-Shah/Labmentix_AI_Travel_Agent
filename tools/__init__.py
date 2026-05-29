"""
tools/__init__.py — Exports all LangChain tools for the travel agent.
Import this in agent/travel_agent.py to get all tools in one list.
"""

from tools.flight_tool  import search_flights
from tools.hotel_tool   import recommend_hotels
from tools.places_tool  import discover_places
from tools.weather_tool import get_weather
from tools.budget_tool  import estimate_budget

ALL_TOOLS = [
    search_flights,
    recommend_hotels,
    discover_places,
    get_weather,
    estimate_budget,
]
