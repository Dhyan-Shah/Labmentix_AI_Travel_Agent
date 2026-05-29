# ✈️ Agentic AI Travel Planning Assistant

An intelligent travel planning chatbot built with **LangChain + Ollama + Streamlit**.
It uses a **ReAct Agent** that autonomously reasons and calls tools to plan complete
trips — flights, hotels, places, weather, and budget — all in one conversation.

---

## 🖥️ Demo

> *"Plan a 3-day trip from Mumbai to Goa"*

The agent will automatically:
1. ✈️ Search for flights (Mumbai to Goa)
2. 🌤️ Fetch live weather at destination
3. 🏨 Recommend hotels
4. 📍 Discover top places to visit
5. 💰 Calculate total trip budget

---

## 🗂️ Project Structure

    travel_agent/
    ├── agent/
    │   ├── __init__.py
    │   └── travel_agent.py      ← ReAct AgentExecutor + direct fallback
    ├── data/
    │   ├── flights.json          ← Flight routes dataset (30 flights)
    │   ├── hotels.json           ← Hotels dataset (40 hotels)
    │   └── places.json           ← Tourist places dataset (40 places)
    ├── tools/
    │   ├── __init__.py           ← Exports ALL_TOOLS list
    │   ├── flight_tool.py        ← search_flights tool
    │   ├── hotel_tool.py         ← recommend_hotels tool
    │   ├── places_tool.py        ← discover_places tool
    │   ├── weather_tool.py       ← get_weather tool (Open-Meteo API)
    │   └── budget_tool.py        ← estimate_budget tool
    ├── app.py                    ← Streamlit chat UI (light theme)
    ├── requirements.txt
    └── README.md

---

## ⚙️ Tech Stack

| Component        | Technology                           |
|------------------|--------------------------------------|
| LLM              | Ollama (gemma2:2b) — runs locally    |
| Agent Framework  | LangChain ReAct Agent                |
| UI               | Streamlit (custom light theme)       |
| Weather API      | Open-Meteo (free, no key needed)     |
| Data             | JSON datasets (flights/hotels/places)|
| Language         | Python 3.11                          |

---

## 🚀 Setup and Run

### 1. Go to project folder
    cd "Mini Project/2"

### 2. Install dependencies
    pip install -r requirements.txt

### 3. Install Ollama
Download from https://ollama.com and install it.

### 4. Pull the model
    ollama pull gemma2:2b

### 5. Start Ollama (keep this terminal open)
    ollama serve

### 6. Run the app (open a new terminal)
    streamlit run app.py

### 7. Open in browser
    http://localhost:8501

---

## 🛠️ Tools and How They Work

| Tool               | Input Format              | Purpose                        |
|--------------------|---------------------------|--------------------------------|
| search_flights     | "Delhi to Goa"            | Find flights between cities    |
| recommend_hotels   | "Goa" or "Goa budget"     | Find hotels by city and budget |
| discover_places    | "Goa" or "Goa beach"      | Top tourist attractions        |
| get_weather        | "Goa"                     | 3-day forecast via Open-Meteo  |
| estimate_budget    | "3304, 2828, 3"           | Full trip cost breakdown       |

---

## 🧠 How the ReAct Agent Works

    User Query
        |
        v
    [ Thought ]  ← Agent reasons about what to do next
        |
        v
    [ Action ]   ← Agent picks the right tool
        |
        v
    [ Observation ] ← Tool returns result
        |
        v
    (repeat until enough information is collected)
        |
        v
    [ Final Answer ] ← Complete formatted travel plan

    If agent times out or fails:
        |
        v
    [ Direct Fallback ] ← Tools called directly by keyword matching
                          No LLM needed — always returns a result

---

## 💬 Example Queries

- Plan a 3-day trip from Mumbai to Goa
- Find flights from Delhi to Kolkata
- Budget hotels in Jaipur
- Top places to visit in Manali
- Weather in Chennai
- Estimate budget: 4800, 3200, 4

---

## 🏙️ Supported Cities

Delhi · Mumbai · Goa · Bangalore · Chennai · Hyderabad · Kolkata · Jaipur

---

## 📦 Requirements

    langchain==0.2.16
    langchain-core==0.2.38
    langchain-community==0.2.16
    langchain-ollama>=0.1.0
    streamlit>=1.35.0
    requests>=2.31.0
    python-dotenv>=1.0.0

---

## 🔑 Key Concepts Demonstrated

- ReAct Agent        ← Reason and Act loop for autonomous decision making
- LangChain Tools    ← Custom tools using @tool decorator
- Prompt Engineering ← Structured ReAct prompt template for small LLMs
- Direct Fallback    ← Keyword-based tool routing when LLM fails
- API Integration    ← Live weather data from Open-Meteo (no key needed)
- Memory             ← ConversationBufferMemory for multi-turn chat
- Local LLM          ← Ollama runs AI completely offline, no API costs
- Custom UI          ← Streamlit with warm light theme and gold accents

---

## 👨‍💻 Author
Dhyan_Shah
Task 2 — Agentic AI-Based Travel Planning Assistant Using LangChain
Internship Project | Labmentix