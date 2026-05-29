"""
app.py — Streamlit UI — Clean Light Theme
"""

import sys
from io import StringIO
import streamlit as st

st.set_page_config(
    page_title="Voyager AI · Travel Planner",
    page_icon="🌏",
    layout="wide",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Inter:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }

/* ── Base: clean white ── */
html, body,
[data-testid="stAppViewContainer"],
[data-testid="stApp"] {
    background-color: #f9f7f4 !important;
    color: #1a1a2e !important;
    font-family: 'Inter', sans-serif !important;
}

/* ── Hide chrome ── */
#MainMenu, footer, header,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
.stDeployButton { display: none !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background-color: #ffffff !important;
    border-right: 1px solid #ede8e0 !important;
}
[data-testid="stSidebar"] > div:first-child { padding: 0 !important; }

/* ── Main block ── */
.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}

/* ── Chat messages ── */
[data-testid="stChatMessage"] {
    background: transparent !important;
    border: none !important;
    max-width: 760px;
    margin: 0 auto;
    padding: 4px 0 !important;
}

/* ── Chat input ── */
[data-testid="stBottom"],
[data-testid="stBottom"] > div {
    background-color: #f9f7f4 !important;
    border-top: 1px solid #ede8e0 !important;
    padding: 14px 0 18px !important;
}
[data-testid="stChatInput"] {
    background-color: #ffffff !important;
    border: 1.5px solid #d4c9b8 !important;
    border-radius: 14px !important;
    max-width: 760px !important;
    margin: 0 auto !important;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06) !important;
}
[data-testid="stChatInput"]:focus-within {
    border-color: #b5893a !important;
    box-shadow: 0 0 0 3px rgba(181,137,58,0.1) !important;
}
[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: #1a1a2e !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #b0a898 !important;
}
[data-testid="stChatInput"] button {
    background: #b5893a !important;
    border-radius: 8px !important;
    color: #ffffff !important;
}

/* ── Buttons ── */
.stButton > button {
    background: #ffffff !important;
    border: 1.5px solid #d4c9b8 !important;
    color: #b5893a !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 12px !important;
    padding: 8px 16px !important;
    transition: all 0.2s !important;
    width: 100% !important;
}
.stButton > button:hover {
    border-color: #b5893a !important;
    background: #fdf8f0 !important;
}

/* ── Status box ── */
[data-testid="stStatus"] {
    background: #ffffff !important;
    border: 1px solid #ede8e0 !important;
    border-radius: 10px !important;
    max-width: 760px !important;
    margin: 0 auto !important;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04) !important;
}

/* ── Spinner ── */
.stSpinner > div { border-top-color: #b5893a !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 3px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: #d4c9b8; border-radius: 2px; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:32px 24px 24px;border-bottom:1px solid #ede8e0;margin-bottom:8px;">
        <div style="font-size:10px;letter-spacing:3px;text-transform:uppercase;
                    color:#b5893a;margin-bottom:10px;font-weight:500;">✦ Voyager AI</div>
        <div style="font-family:'Playfair Display',serif;font-size:26px;
                    color:#1a1a2e;line-height:1.2;font-weight:600;">
            Intelligent<br/>Travel Planner
        </div>
        <div style="margin-top:10px;font-size:12px;color:#9e9488;line-height:1.6;">
            LangChain · Ollama · Open-Meteo
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="padding:20px 24px 4px;">
        <div style="font-size:10px;letter-spacing:2px;text-transform:uppercase;
                    color:#b0a898;margin-bottom:12px;">Try asking</div>
    </div>
    """, unsafe_allow_html=True)

    for ex in [
        "Plan a 3-day trip from Mumbai to Goa",
        "Flights from Delhi to Kolkata",
        "Budget hotels in Jaipur",
        "Top places in Manali",
        "Weather in Bangalore",
    ]:
        st.markdown(f"""
        <div style="padding:8px 24px;border-left:2px solid #ede8e0;margin:2px 0 2px 24px;
                    font-size:12px;color:#9e9488;font-style:italic;">
            {ex}
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="padding:20px 24px 8px;">
        <div style="font-size:10px;letter-spacing:2px;text-transform:uppercase;
                    color:#b0a898;margin-bottom:12px;">Cities</div>
    </div>
    """, unsafe_allow_html=True)

    pills = "".join([
        f'<span style="display:inline-block;padding:3px 10px;border:1px solid #ede8e0;'
        f'border-radius:20px;font-size:11px;color:#6b6456;margin:3px 2px;">{c}</span>'
        for c in ["Delhi","Mumbai","Goa","Bangalore","Chennai","Hyderabad","Kolkata","Jaipur"]
    ])
    st.markdown(f'<div style="padding:0 24px 20px;">{pills}</div>', unsafe_allow_html=True)

    st.markdown("<div style='height:1px;background:#ede8e0;margin:0 24px 20px;'></div>", unsafe_allow_html=True)

    if st.button("↺  Clear Conversation"):
        st.session_state.messages = []
        if "agent" in st.session_state:
            del st.session_state.agent
        st.rerun()

    st.markdown("""
    <div style="padding:20px 24px;margin-top:12px;">
        <div style="font-size:11px;color:#c4bdb4;line-height:2;">
            🦙 gemma2:2b via Ollama<br/>
            ⛓ LangChain ReAct Agent<br/>
            🌤 Open-Meteo Weather API
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── Main ──────────────────────────────────────────────────────────────────────
_, col_m, _ = st.columns([1, 3, 1])

with col_m:
    # Hero
    st.markdown("""
    <div style="text-align:center;padding:52px 0 32px;">
        <div style="font-size:10px;letter-spacing:4px;text-transform:uppercase;
                    color:#b5893a;margin-bottom:16px;font-weight:500;">
            ✦ AI Travel Intelligence
        </div>
        <div style="font-family:'Playfair Display',serif;font-size:46px;
                    color:#1a1a2e;line-height:1.1;font-weight:600;letter-spacing:-0.5px;">
            Plan Your <span style="font-style:italic;color:#b5893a;">Perfect</span> Journey
        </div>
        <div style="margin-top:14px;font-size:14px;color:#9e9488;letter-spacing:0.3px;font-weight:300;">
            Flights &nbsp;·&nbsp; Hotels &nbsp;·&nbsp; Places &nbsp;·&nbsp; Weather &nbsp;·&nbsp; Budget
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Stats bar
    st.markdown("""
    <div style="display:flex;justify-content:center;
                border:1px solid #ede8e0;border-radius:12px;
                overflow:hidden;margin-bottom:36px;
                background:#ffffff;box-shadow:0 2px 12px rgba(0,0,0,0.04);">
        <div style="flex:1;text-align:center;padding:18px 8px;border-right:1px solid #ede8e0;">
            <div style="font-family:'Playfair Display',serif;font-size:26px;color:#b5893a;font-weight:600;">30+</div>
            <div style="font-size:10px;letter-spacing:1.5px;text-transform:uppercase;color:#b0a898;margin-top:4px;">Flights</div>
        </div>
        <div style="flex:1;text-align:center;padding:18px 8px;border-right:1px solid #ede8e0;">
            <div style="font-family:'Playfair Display',serif;font-size:26px;color:#b5893a;font-weight:600;">40+</div>
            <div style="font-size:10px;letter-spacing:1.5px;text-transform:uppercase;color:#b0a898;margin-top:4px;">Hotels</div>
        </div>
        <div style="flex:1;text-align:center;padding:18px 8px;border-right:1px solid #ede8e0;">
            <div style="font-family:'Playfair Display',serif;font-size:26px;color:#b5893a;font-weight:600;">40+</div>
            <div style="font-size:10px;letter-spacing:1.5px;text-transform:uppercase;color:#b0a898;margin-top:4px;">Attractions</div>
        </div>
        <div style="flex:1;text-align:center;padding:18px 8px;border-right:1px solid #ede8e0;">
            <div style="font-family:'Playfair Display',serif;font-size:26px;color:#b5893a;font-weight:600;">8</div>
            <div style="font-size:10px;letter-spacing:1.5px;text-transform:uppercase;color:#b0a898;margin-top:4px;">Cities</div>
        </div>
        <div style="flex:1;text-align:center;padding:18px 8px;">
            <div style="font-family:'Playfair Display',serif;font-size:26px;color:#b5893a;font-weight:600;">5</div>
            <div style="font-size:10px;letter-spacing:1.5px;text-transform:uppercase;color:#b0a898;margin-top:4px;">AI Tools</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Session state
    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "agent" not in st.session_state:
        from agent.travel_agent import create_agent, run_agent
        with st.spinner("Initialising agent…"):
            st.session_state.agent = create_agent()

    from agent.travel_agent import run_agent

    # Welcome card
    if not st.session_state.messages:
        st.markdown("""
        <div style="background:#ffffff;border:1px solid #ede8e0;border-radius:14px;
                    padding:28px 32px;margin-bottom:24px;
                    box-shadow:0 2px 12px rgba(0,0,0,0.04);">
            <div style="font-family:'Playfair Display',serif;font-size:20px;
                        color:#1a1a2e;margin-bottom:10px;font-weight:600;">
                👋 Welcome, Traveller
            </div>
            <div style="font-size:13px;color:#9e9488;line-height:1.7;margin-bottom:18px;">
                Tell me where you want to go. I'll autonomously search flights, check weather,
                find hotels, discover attractions and estimate your full budget — all in one go.
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;">
                <span style="padding:6px 14px;border:1px solid #ede8e0;border-radius:20px;
                             font-size:12px;color:#b5893a;background:#fdf8f0;font-style:italic;">
                    ✈ Plan a 3-day trip Mumbai → Goa
                </span>
                <span style="padding:6px 14px;border:1px solid #ede8e0;border-radius:20px;
                             font-size:12px;color:#b5893a;background:#fdf8f0;font-style:italic;">
                    🏨 Hotels in Jaipur under budget
                </span>
                <span style="padding:6px 14px;border:1px solid #ede8e0;border-radius:20px;
                             font-size:12px;color:#b5893a;background:#fdf8f0;font-style:italic;">
                    📍 Top places in Manali
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    user_input = st.chat_input("Where would you like to travel?  ✦")

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.status("Planning your trip…", expanded=True) as status:
                st.write("Agent is reasoning and calling tools…")

                old_stdout = sys.stdout
                sys.stdout = buffer = StringIO()
                response = run_agent(st.session_state.agent, user_input)
                sys.stdout = old_stdout
                verbose_log = buffer.getvalue()

                if verbose_log:
                    for line in verbose_log.split("\n"):
                        line = line.strip()
                        if not line:
                            continue
                        if line.startswith("Action:"):
                            tool = line.replace("Action:", "").strip()
                            st.markdown(
                                f'<div style="display:flex;align-items:center;gap:8px;padding:4px 0;">'
                                f'<span style="background:#fdf8f0;border:1px solid #e8d9be;'
                                f'border-radius:5px;padding:2px 8px;font-size:11px;color:#b5893a;font-weight:500;">🛠 {tool}</span>'
                                f'<span style="font-size:12px;color:#b0a898;">called</span></div>',
                                unsafe_allow_html=True
                            )
                        elif line.startswith("Action Input:"):
                            val = line.replace("Action Input:", "").strip()
                            st.markdown(
                                f'<div style="padding:2px 0 2px 16px;font-size:12px;'
                                f'color:#b0a898;font-style:italic;">→ {val}</div>',
                                unsafe_allow_html=True
                            )
                        elif "Finished chain" in line:
                            st.markdown(
                                '<div style="font-size:12px;color:#22c55e;padding:4px 0;">✓ Complete</div>',
                                unsafe_allow_html=True
                            )

                status.update(label="✦ Your travel plan is ready", state="complete", expanded=False)

            st.markdown(response)

        st.session_state.messages.append({"role": "assistant", "content": response})