import asyncio
from pathlib import Path
import sys

# Ensure project root is in sys.path and remove script directory so 'app.py' does not shadow the 'app' package
_script_dir = str(Path(__file__).resolve().parent)
_project_root = str(Path(__file__).resolve().parent.parent)
if _script_dir in sys.path:
    sys.path.remove(_script_dir)
if _project_root not in sys.path:
    sys.path.insert(0, _project_root)

import streamlit as st
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from app.agent import root_agent

# Page configuration
st.set_page_config(
    page_title="Credit One Bank — Virtual Assistant",
    page_icon="🏦",
    layout="wide",
)

# Custom Credit One Brand Styling & CSS
CUSTOM_CSS = """
<style>
    /* Brand Palette: Navy (#002A54), Sky Blue (#0091DA), Off-White (#F8F9FA), Slate Gray (#4A5568), Deep Navy Text (#0B192C) */
    .stApp {
        background-color: #F8F9FA !important;
        color: #0B192C !important;
    }
    /* Ensure high contrast and readability for all markdown text, titles, and lists */
    div[data-testid="stMarkdownContainer"] p,
    div[data-testid="stMarkdownContainer"] li,
    div[data-testid="stMarkdownContainer"] span,
    div[data-testid="stMarkdownContainer"] h1,
    div[data-testid="stMarkdownContainer"] h2,
    div[data-testid="stMarkdownContainer"] h3,
    div[data-testid="stMarkdownContainer"] h4 {
        color: #0B192C !important;
    }
    /* High contrast styling for Chat Message Containers */
    div[data-testid="stChatMessage"] {
        background-color: #FFFFFF !important;
        color: #0B192C !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 10px !important;
        padding: 16px !important;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.04) !important;
        margin-bottom: 12px !important;
    }
    div[data-testid="stChatMessage"] * {
        color: #0B192C !important;
    }
    /* High contrast styling for Chat Input box and Textarea */
    div[data-testid="stChatInput"],
    div[data-testid="stChatInput"] textarea,
    div[data-testid="stChatInputContainer"],
    div[data-testid="stChatInputContainer"] textarea {
        background-color: #FFFFFF !important;
        color: #0B192C !important;
        border: 2px solid #0091DA !important;
        border-radius: 8px !important;
        font-size: 15px !important;
    }
    div[data-testid="stChatInput"] textarea::placeholder,
    div[data-testid="stChatInputContainer"] textarea::placeholder {
        color: #64748B !important;
        opacity: 1 !important;
    }
    /* Header styling */
    .credit-one-header {
        background-color: #002A54;
        color: #F8F9FA;
        padding: 16px 24px;
        border-radius: 8px;
        margin-bottom: 20px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .credit-one-title {
        font-size: 24px;
        font-weight: 700;
        color: #FFFFFF !important;
        margin: 0;
    }
    .credit-one-subtitle {
        font-size: 14px;
        color: #0091DA !important;
        margin: 0;
        font-weight: 500;
    }
    /* Style Streamlit buttons with Sky Blue accent */
    div.stButton > button {
        background-color: #0091DA !important;
        color: white !important;
        border: none;
        border-radius: 6px;
        font-weight: 600;
        padding: 8px 16px;
    }
    div.stButton > button:hover {
        background-color: #002A54 !important;
        color: white !important;
    }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Inline SVG Logo Banner
LOGO_SVG = """
<div class="credit-one-header">
    <div style="display: flex; align-items: center; gap: 14px;">
        <svg width="40" height="40" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect width="40" height="40" rx="8" fill="#0091DA"/>
            <path d="M12 28V12L28 28V12" stroke="white" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
        <div>
            <div class="credit-one-title">Credit One Bank</div>
            <div class="credit-one-subtitle">Virtual Banking Assistant (RAG Grounded)</div>
        </div>
    </div>
    <div style="font-size: 12px; color: #E2E8F0;">Stage 2 RAG Agent</div>
</div>
"""
st.markdown(LOGO_SVG, unsafe_allow_html=True)

def run_async_task(coro):
    """Safely runs an async coroutine within Streamlit's event loop environment."""
    try:
        loop = asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

    if loop.is_running():
        new_loop = asyncio.new_event_loop()
        try:
            return new_loop.run_until_complete(coro)
        finally:
            new_loop.close()
    else:
        return loop.run_until_complete(coro)

# Initialize Session and Runner in session_state
if "runner" not in st.session_state:
    session_service = InMemorySessionService()
    user_id = "streamlit_user"
    session_id = "credit_one_session_1"
    run_async_task(
        session_service.create_session(
            app_name="app", user_id=user_id, session_id=session_id
        )
    )
    runner = Runner(
        agent=root_agent, app_name="app", session_service=session_service
    )
    st.session_state.session_service = session_service
    st.session_state.runner = runner
    st.session_state.user_id = user_id
    st.session_state.session_id = session_id
    st.session_state.messages = []

async def _get_agent_response_async(prompt_text: str) -> str:
    runner = st.session_state.runner
    user_id = st.session_state.user_id
    session_id = st.session_state.session_id

    new_message = types.Content(
        role="user", parts=[types.Part.from_text(text=prompt_text)]
    )

    response_text = ""
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=new_message,
    ):
        if event.is_final_response():
            if hasattr(event, "content") and event.content and hasattr(event.content, "parts"):
                for part in event.content.parts:
                    if hasattr(part, "text") and part.text:
                        response_text += part.text
    return response_text

def query_agent(prompt_text: str) -> str:
    response = run_async_task(_get_agent_response_async(prompt_text))
    return response or "I apologize, but I was unable to retrieve a response at this time. Please contact Credit One Bank Customer Support."

# Clickable Starter / Example Questions
st.markdown("### Ask a Question or Select an Example Below")

starter_cols = st.columns(4)
starter_questions = [
    "What credit cards do you offer?",
    "What is the APY on your savings account?",
    "How do I report a lost or stolen card?",
    "What are your wire transfer fees?",
]

selected_starter = None
for idx, q in enumerate(starter_questions):
    with starter_cols[idx]:
        if st.button(q, key=f"starter_{idx}", use_container_width=True):
            selected_starter = q

# Display previous chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Process user input (either via chat box or starter button)
user_input = st.chat_input("Ask Credit One Bank Virtual Assistant...") or selected_starter

if user_input:
    # Append and render user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate and render assistant response
    with st.chat_message("assistant"):
        with st.spinner("Searching Credit One Bank knowledge base..."):
            reply = query_agent(user_input)
            st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
