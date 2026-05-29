"""
agent/travel_agent.py — Core ReAct agent using Ollama (local, free).
"""

from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor
from langchain.agents.react.agent import create_react_agent
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
from tools import ALL_TOOLS

AGENT_MODEL    = "gemma2:2b"
AGENT_MAX_ITER = 10

REACT_TEMPLATE = """You are a travel assistant. Answer using tools only.

Tools:
{tools}

Available tool names: {tool_names}

Rules:
- Use ONLY one tool per step
- For "hotels in X": call recommend_hotels with "X"
- For "flights": call search_flights with "City to City"
- For "places": call discover_places with "City"
- For "weather": call get_weather with "City"
- For "budget": call estimate_budget with "price, hotel, nights"
- After getting the tool result, write Final Answer immediately

EXACT format — never deviate:

Question: {input}
Thought: what tool do I need?
Action: tool_name (must be one of {tool_names})
Action Input: input for tool
Observation: tool result
Thought: I have the answer
Final Answer: write the complete answer here

Begin!

Question: {input}
Thought:{agent_scratchpad}"""

REACT_PROMPT = PromptTemplate.from_template(REACT_TEMPLATE)


def create_agent() -> AgentExecutor:
    llm = ChatOllama(
        model=AGENT_MODEL,
        temperature=0.1,
        num_predict=1024,
    )

    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
    )

    agent = create_react_agent(
        llm=llm,
        tools=ALL_TOOLS,
        prompt=REACT_PROMPT,
    )

    return AgentExecutor(
        agent=agent,
        tools=ALL_TOOLS,
        memory=memory,
        verbose=True,
        max_iterations=10,
        max_execution_time=300,
        handle_parsing_errors=True,
        return_intermediate_steps=False,
    )


def run_agent(executor: AgentExecutor, user_input: str) -> str:
    try:
        result = executor.invoke({"input": user_input})
        output = result.get("output", "")
        if not output or "agent stopped" in output.lower():
            return _direct_tool_fallback(user_input)
        return output
    except Exception:
        return _direct_tool_fallback(user_input)


def _direct_tool_fallback(user_input: str) -> str:
    from tools.flight_tool  import search_flights
    from tools.hotel_tool   import recommend_hotels
    from tools.places_tool  import discover_places
    from tools.weather_tool import get_weather
    from tools.budget_tool  import estimate_budget

    q = user_input.lower().strip()

    # ── Flight only ───────────────────────────────────────────────────────────
    if " to " in q and any(w in q for w in ["flight", "fly", "ticket"]):
        parts = q.split(" to ")
        src = parts[0].replace("flights from","").replace("flight from","").strip().title()
        dst = parts[1].strip().title()
        result = search_flights.invoke(f"{src} to {dst}")
        return f"### ✈️ Flights — {src} to {dst}\n\n{result}"

    # ── Hotel only ────────────────────────────────────────────────────────────
    if any(w in q for w in ["hotel", "stay", "accommodation", "lodge", "hostel"]):
        city = _extract_city(q)
        hint = ""
        if any(w in q for w in ["budget", "cheap", "affordable"]):
            hint = " budget"
        elif "luxury" in q:
            hint = " luxury"
        result = recommend_hotels.invoke(city + hint)
        return f"### 🏨 Hotels in {city}\n\n{result}"

    # ── Places only ───────────────────────────────────────────────────────────
    if any(w in q for w in ["place", "visit", "attraction", "see", "sightseeing", "things to do", "top"]):
        city = _extract_city(q)
        result = discover_places.invoke(city)
        return f"### 📍 Places to Visit in {city}\n\n{result}"

    # ── Weather only ──────────────────────────────────────────────────────────
    if any(w in q for w in ["weather", "temperature", "climate", "forecast", "rain"]):
        city = _extract_city(q)
        result = get_weather.invoke(city)
        return f"### 🌤️ Weather in {city}\n\n{result}"

    # ── Budget only ───────────────────────────────────────────────────────────
    if any(w in q for w in ["estimate", "cost", "expense", "money"]):
        import re
        nums = re.findall(r'\d+', q)
        if len(nums) >= 3:
            result = estimate_budget.invoke(f"{nums[0]}, {nums[1]}, {nums[2]}")
        else:
            result = estimate_budget.invoke("4000, 3000, 3")
        return f"### 💰 Budget Estimate\n\n{result}"

    # ── Full trip plan ────────────────────────────────────────────────────────
    if any(w in q for w in ["trip", "plan", "travel", "journey"]):
        import re

        # extract number of days
        days_match = re.search(r'(\d+)\s*day', q)
        num_days = int(days_match.group(1)) if days_match else 3

        if " to " in q:
            parts = q.split(" to ")
            src = _extract_city(parts[0])
            dst = _extract_city(parts[1])
        else:
            src = "Mumbai"
            dst = _extract_city(q)

        # Call all tools
        flights_raw = search_flights.invoke(f"{src} to {dst}")
        weather_raw = get_weather.invoke(dst)
        hotels_raw  = recommend_hotels.invoke(dst)
        places_raw  = discover_places.invoke(dst)
        budget_raw  = estimate_budget.invoke(f"3304, 2828, {num_days}")

        # Build day-wise itinerary from places
        itinerary = _build_itinerary(places_raw, num_days, dst)

        return f"""---
## 🗺️ {num_days}-Day Trip Plan · {src} → {dst}
---

### ✈️ Flight
{flights_raw}

---

### 🌤️ Weather in {dst}
{weather_raw}

---

### 🏨 Recommended Hotel
{hotels_raw}

---

### 📍 Day-wise Itinerary
{itinerary}

---

### 💰 Budget Breakdown
{budget_raw}

---
*Plan generated by Voyager AI · Powered by LangChain + Ollama*
"""

    return (
        "I couldn't understand the query. Try:\n"
        "- *Hotels in Goa*\n"
        "- *Flights from Delhi to Mumbai*\n"
        "- *Places in Jaipur*\n"
        "- *Plan a 3-day trip from Mumbai to Goa*"
    )


def _build_itinerary(places_raw: str, num_days: int, city: str) -> str:
    """Parse places tool output and split attractions across days."""
    lines = [l.strip() for l in places_raw.split("\n") if l.strip().startswith(("1.", "2.", "3.", "4.", "5.", "6."))]

    if not lines:
        return f"Explore the top attractions in {city} across {num_days} days."

    # Distribute places across days
    per_day = max(1, len(lines) // num_days)
    itinerary = ""
    idx = 0
    for day in range(1, num_days + 1):
        itinerary += f"\n**Day {day}**\n"
        day_places = lines[idx: idx + per_day]
        if not day_places and lines:
            day_places = [lines[-1]]
        for place in day_places:
            itinerary += f"{place}\n"
        idx += per_day

    return itinerary.strip()


def _extract_city(text: str) -> str:
    cities = [
        "Delhi", "Mumbai", "Goa", "Bangalore",
        "Chennai", "Hyderabad", "Kolkata", "Jaipur",
        "Manali", "Agra"
    ]
    for city in cities:
        if city.lower() in text.lower():
            return city
    words = text.strip().split()
    return words[-1].title() if words else "Goa"