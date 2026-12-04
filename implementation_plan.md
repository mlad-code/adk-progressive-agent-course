# Wayfinder Plan: Credit One Bank Information RAG Agent (Stage 2)

A Retrieval-Augmented Generation (RAG) **Bank Information Agent** using Google's open-source Agent Development Kit (ADK) scaffolded via `agents-cli`, styled with Credit One Bank branding, and configured for deployment to **Agent Runtime** (Vertex AI Agent Engine).

---

## Wayfinder Map

### Destination
A deployable, high-fidelity Credit One Bank RAG AI Agent application using Google ADK (`app/agent.py`), Streamlit UI (`app/app.py`), `bank_knowledge.json` data store, `adk web` tracing support, and Vertex AI Agent Runtime deployment via `agents-cli`.

### Notes & Standing Preferences
- **Skills**: `google-agents-cli-workflow`, `google-agents-cli-adk-code`, `google-agents-cli-deploy`, `building-data-apps`
- **Brand Palette**:
  - `credit_one_navy`: `#002A54`
  - `credit_one_sky_blue`: `#0091DA`
  - `credit_one_off_white`: `#F8F9FA`
  - `credit_one_slate_gray`: `#4A5568`
- **CLI Workflows**:
  - `adk web` (or `agents-cli run`) for LLM trace inspection, prompt tuning, and tool debugging.
  - `streamlit run app/app.py` for customer-facing UI verification.
  - `agents-cli deploy --deployment-target agent_runtime` for production deployment.

---

### Decisions So Far
- **Domain Pivot** — Pivoted from coffee barista example to Bank Information Agent.
- **Unpinned Dependencies** — Use latest versions of `google-adk` and `streamlit`.
- **Credit One Branding** — Applied Credit One Navy, Sky Blue, Off-White, Slate Gray, and logo.
- **Deployment Target** — Target Vertex AI Agent Runtime via `agents-cli deploy`.
- **Dual Local Workflow** — Dual support for `adk web` tracing and Streamlit UI verification.

---

### Decision Tickets

#### [Ticket 1] Knowledge Base Schema & Tool Interface
- **Question**: How should `bank_knowledge.json` be structured so `search_bank_knowledge()` retrieves relevant excerpts without token bloat?
- **Decision**: Group entries into 5 core topics (`credit_cards`, `checking_savings`, `loans_mortgages`, `transfers_payments`, `security_faqs`) with `item_id`, `title`, `details`, `eligibility`, `rates`, and `tags`.

#### [Ticket 2] Tool & Agent Architecture
- **Question**: How should tool logic and agent initialization be organized under `app/` for `agents-cli` compatibility?
- **Decision**: Create `app/tools.py` for `search_bank_knowledge(query, topic)` and `app/agent.py` for `LlmAgent` and `App(name="bank_info_app", root_agent=bank_agent)`.

#### [Ticket 3] Streamlit Async Event Loop Safety
- **Question**: How do we prevent asyncio event-loop conflicts when Streamlit runs `runner.run_debug()`?
- **Decision**: Implement an event loop manager in `app/app.py` using `asyncio.new_event_loop()` to safely handle async execution during Streamlit rerenders.

#### [Ticket 4] Credit One UI Styling & Header Logo
- **Question**: How should Credit One branding and logo be integrated into Streamlit?
- **Decision**: Inject custom CSS styling for primary navy containers, sky blue buttons, off-white background, and embed an inline SVG vector logo banner.

#### [Ticket 5] `agents-cli` Manifest & Agent Runtime Configuration
- **Question**: What files are required for `adk web` and `agents-cli deploy` to auto-detect the agent?
- **Decision**: Provide `agents-cli-manifest.yaml` pointing to `app/agent.py:app` and document `agents-cli deploy --deployment-target agent_runtime` in `README.md`.

---

### Proposed Files & Components

| File | Purpose |
| --- | --- |
| `bank_knowledge.json` | RAG knowledge base dataset for banking Q&A |
| `app/tools.py` | Custom function tool `search_bank_knowledge` |
| `app/agent.py` | ADK `LlmAgent` definition and `App` initialization |
| `app/app.py` | Streamlit UI with Credit One branding & chat runner |
| `agents-cli-manifest.yaml` | Project manifest for `agents-cli` and `adk web` |
| `requirements.txt` | Unpinned latest dependencies (`google-adk`, `streamlit`) |
| `README.md` | Guide for `adk web`, `streamlit`, and Agent Runtime deploy |

---

### Fog of War (Not Yet Specified)
- Swapping local JSON dataset for a live Vertex AI Search index or Firestore Vector DB.
- Live user authentication & account balance API integration.

### Out of Scope
- Transactional money movement (e.g. executing wire transfers or paying bills).
