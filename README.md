FusionNet Multimodal Agent
===========================

This project is a **multimodal, agentic LLM pipeline** that can analyze video using:

- Visual frames
- Audio (speech)
- Text transcripts / metadata

The system is structured as a set of cooperating agents:

- A **loader agent** that ingests video or pre-extracted data.
- A **transcription agent** (stub) that would talk to a speech-to-text model or API.
- A **vision agent** (stub) that would talk to a vision model or API.
- A **language agent** powered by an LLM to reason over combined evidence and produce final insights.

The initial version in this repo is intentionally lightweight but fully runnable, meant for extension during interviews and further learning.

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt

python src/main.py --demo
```

This will run a small, simulated multimodal analysis over dummy inputs and print structured JSON describing the scene.

## Project Structure

- `src/agents/base.py` – Base agent class and common utilities.
- `src/agents/loader_agent.py` – Loads / simulates multimodal inputs.
- `src/agents/vision_agent.py` – Stubbed vision analysis agent.
- `src/agents/audio_agent.py` – Stubbed audio analysis agent.
- `src/agents/nlp_agent.py` – LLM-style reasoning agent over fused context.
- `src/pipeline/fusion_controller.py` – Orchestrates the agents and merges their outputs.
- `src/main.py` – CLI entry point.

## Extending the Project

- Plug in real models or APIs (e.g., OpenAI, Hugging Face, custom CNN/RNN) inside the agent stubs.
- Replace dummy features with real frame embeddings and audio features.
- Add persistence (database or vector store) for historical video analyses.

This project is designed to demonstrate **agentic LLM patterns**, clear separation of concerns, and readiness for production-grade extensions.
