# Stage 2: Credit One Bank Information RAG Agent

A Retrieval-Augmented Generation (RAG) **Bank Information Agent** built with Google's open-source **Agent Development Kit (ADK)**, scaffolded and managed via `agents-cli`, styled with custom **Credit One Bank branding**, and configured for deployment to **Vertex AI Agent Runtime** (Agent Engine).

---

## 🏗️ Architecture & Key Components

| File | Purpose |
| --- | --- |
| [`bank_knowledge.json`](file:///Users/mlad/git/adk-progressive-agent-course/.worktrees/stage-2/bank_knowledge.json) | High-fidelity banking RAG knowledge base covering 5 core topics |
| [`app/tools.py`](file:///Users/mlad/git/adk-progressive-agent-course/.worktrees/stage-2/app/tools.py) | Custom RAG search tool `search_bank_knowledge(query, topic)` |
| [`app/agent.py`](file:///Users/mlad/git/adk-progressive-agent-course/.worktrees/stage-2/app/agent.py) | ADK `LlmAgent` using `gemini-3.6-flash` and `App(name="app", root_agent=root_agent)` |
| [`app/app.py`](file:///Users/mlad/git/adk-progressive-agent-course/.worktrees/stage-2/app/app.py) | Streamlit chat UI with Credit One Bank branding, async event loop safety, & starter questions |
| [`agents-cli-manifest.yaml`](file:///Users/mlad/git/adk-progressive-agent-course/.worktrees/stage-2/agents-cli-manifest.yaml) | Manifest configuring project name, `app` directory, and `agent_runtime` deployment target |
| [`requirements.txt`](file:///Users/mlad/git/adk-progressive-agent-course/.worktrees/stage-2/requirements.txt) | Python dependencies (`google-adk`, `streamlit`, `google-genai`) |

---

## 📚 RAG Knowledge Base Topics (`bank_knowledge.json`)

The structured JSON knowledge base categorizes banking items into five primary topics:
1. **`credit_cards`**: Credit One Bank Platinum Visa, Wander Card, rewards, and eligibility.
2. **`checking_savings`**: High-Yield Savings Account (HYSA) rates, Premium Checking benefits, and fee schedules.
3. **`loans_mortgages`**: Auto Refinance Loans and Unsecured Personal Loans.
4. **`transfers_payments`**: Online Bill Pay, ACH transfers, and Domestic Wire Transfer fees and deadlines.
5. **`security_faqs`**: Reporting lost/stolen cards, Fraud Protection hotline, and Zero Fraud Liability policies.

---

## 🚀 Local Development & Verification Workflows

### 1. Quick CLI Smoke Testing (`agents-cli run`)
Test the RAG agent directly from your terminal:
```bash
agents-cli run "What credit cards do you offer and what are their benefits?"
```

### 2. Streamlit UI Verification
Run the customer-facing Streamlit web app with Credit One Bank styling and clickable starter questions:
```bash
streamlit run app/app.py
```

### 3. Trace Inspection & Prompt Tuning (`adk web`)
Launch the ADK web inspector to trace LLM tool invocations, examine `search_bank_knowledge` inputs/outputs, and debug prompts:
```bash
adk web
```

---

## ☁️ Deployment to Vertex AI Agent Runtime

This project is configured for deployment to **Vertex AI Agent Runtime** in `us-east1`. To deploy:

```bash
agents-cli deploy --deployment-target agent_runtime
```
*(Ensure `GOOGLE_CLOUD_PROJECT` is set in your environment prior to deployment.)*
