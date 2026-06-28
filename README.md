# Secure Personal Travel Concierge

This is my Capstone Project for the Kaggle 5-Day AI Agents: Intensive Vibe Coding Course With Google.

## Track
Concierge Agents Track

## Features
This project demonstrates three key capabilities learned during the course:
1. **Agent Skills**: Uses a `SKILL.md` to dictate the agent's persona and memory management across the context window.
2. **Security & Human-in-the-Loop**: Intercepts and scrubs PII (credit card numbers) before they reach the LLM, and requires explicit terminal approval before executing high-risk "booking" actions.
3. **MCP Server**: Integrates a standalone Model Context Protocol server (`mcp_server.py`) to provide the agent with a weather-checking tool.

## How to Run
1. Install requirements: `pip install -r requirements.txt`
2. Set API Key: `set GEMINI_API_KEY=your_api_key_here`
3. Run agent: `python agent.py`
