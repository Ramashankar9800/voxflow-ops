# VoxFlow Ops 🎙️
**Voice-Driven Agentic Workflow Automation Powered by Google Gemini**

VoxFlow Ops is a hands-free enterprise voice agent that converts single natural spoken instructions into verified, multi-step workflows across Google Workspace, Jira, and Slack.

## Architecture & Key Features
- **Bidirectional Live Voice & Barge-In:** Low-latency voice interaction powered by Gemini Multimodal Live API.
- **Multi-Step Agentic Planner:** Breaks one spoken command into ordered tool calls using Gemini 2.5 Flash/Pro.
- **Confidence-Gated Autonomy:** Auto-executes safe read actions while requiring voice/UI confirmation for external writes.
- **Audit Trail:** Logs executed steps with rollback metadata.

## Repository Structure
- `Backend/` — Python FastAPI orchestrator, guardrail policy engine, and enterprise tool connectors.
- `frontend/` — Live Voice Console UI with Web Speech capture, barge-in, and real-time execution cards.

## Quick Start
1. Copy `.env.example` to `.env` and set `GEMINI_API_KEY`.
2. Install dependencies: `pip install -r Backend/requirements.txt`
3. Start server: `uvicorn main:app --reload` (inside `Backend/`)
4. Open `frontend/index.html` in Chrome.
