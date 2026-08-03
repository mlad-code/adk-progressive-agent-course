import os
from pathlib import Path

# Load .env file if present
try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent.parent / ".env")
    load_dotenv(Path(__file__).parent / ".env")
except ImportError:
    pass

# Default to Vertex AI (using ADC / gcloud credentials) if no API key is explicitly provided
if not os.environ.get("GEMINI_API_KEY") and not os.environ.get("GOOGLE_API_KEY"):
    os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "True")
    os.environ.setdefault("GOOGLE_CLOUD_PROJECT", "mlad-argo")
    os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "global")

from google.adk.agents import Agent
from google.adk.apps import App
from app.tools import search_bank_knowledge

BANK_AGENT_INSTRUCTION = """You are the Credit One Bank Virtual Assistant, a knowledgeable and courteous customer information agent.

Your primary responsibilities:
1. Always use the `search_bank_knowledge` tool to answer questions about Credit One Bank products, including credit cards, checking and savings accounts, loans, online transfers, and security policies.
2. Strictly ground your responses in the retrieved knowledge base data. Never invent APY rates, APR ranges, annual fees, eligibility criteria, or terms.
3. If a user asks about something not found in the knowledge base results, politely state that you do not have that information and recommend contacting Credit One Bank Customer Support.
4. Provide clear, concise, and structured answers formatted in Markdown.
5. Do not execute transactional money movements; your role is strictly informational and advisory."""

root_agent = Agent(
    name="bank_info_agent",
    model="gemini-3.6-flash",
    instruction=BANK_AGENT_INSTRUCTION,
    description="Credit One Bank Information RAG Agent providing answers on credit cards, accounts, loans, transfers, and FAQs.",
    tools=[search_bank_knowledge],
)

# Note: App name must match the package directory name ("app") for agents-cli compatibility
app = App(name="app", root_agent=root_agent)
