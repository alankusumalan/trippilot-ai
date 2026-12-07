# 🧭 TripPilot AI — Travel Planning Assistant (v0.1)

TripPilot AI helps users draft a personalized travel itinerary from their destination, trip date, duration, budget, party size, interests, and travel preferences.

## Features
- Custom trip brief with Streamlit form
- AI-generated day-by-day itineraries via Groq (`openai/gpt-oss-20b`)
- Budget allocation suggestions (estimated, **not live prices**)
- Session history, Markdown itinerary download, JSON backup
- Pure Python validation and unit tests

## Tech stack
Python, Streamlit, Groq API, GPT-OSS.

## Local setup
1. `python -m pip install -r requirements.txt`
2. Create `.streamlit/secrets.toml` locally (do **not** commit it):
   ```toml
   GROQ_API_KEY = "YOUR_GROQ_KEY"
   APP_PASSWORD = "YOUR_DEMO_PASSWORD"
   ```
3. `streamlit run streamlit_app.py`

## Test
`python -m unittest discover -s tests -v`

## Deploy
Upload the project contents to a GitHub repository named `trippilot-ai`. On Streamlit Community Cloud use `streamlit_app.py` as the entrypoint and configure `GROQ_API_KEY` and `APP_PASSWORD` in Advanced settings → Secrets.

## Limitations
This initial version does **not** use live weather, maps, transport schedules, business hours, ticket prices, booking availability or reservation systems. It creates a *draft* itinerary, not a verified itinerary. All suggested costs are estimates for planning. Session history is temporary; download JSON to back it up. Demo-password access is not production-grade authentication. Do not enter real sensitive personal/travel data.

## Roadmap
- v0.2: real weather via a forecast API
- v0.3: place search, geocoding and maps
- v0.4: tool-calling workflow (agentic planner)
- v0.5: itinerary quality evaluation and automated tests

**Developer:** Kusuma co — Aspiring AI Engineer.
