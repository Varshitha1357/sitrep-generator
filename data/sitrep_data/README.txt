TASK: Multi-Agent Defence SITREP Generator
==========================================
Issued by: Intants Pvt. Ltd.


--- BACKGROUND ---

After a security incident near FOB Kestrel (01 June 2026, 0300–0430 hrs), four separate reports have been filed by different units. Each report was written independently — they contain overlapping information, contradictions, missing data, and noise. A commander needs a single clean Situation Report (SITREP) to make an operational decision.

Your job: build a multi-agent AI system that reads all four sources and produces that SITREP.

--- INPUT FILES ---

You are given 4 files:

1. radio_intercept.txt       — Partial radio intercepts with translation notes (messy, some garbled)
2. drone_observation_log.txt — UAV observation log (structured but has missing GPS data and conflicts)
3. soldier_field_report.txt  — Verbal field report from a soldier at Checkpoint DELTA (informal, emotional, estimated timestamps)
4. weather_report.txt        — Meteorological report for the sector (explains some anomalies in other reports)

--- WHAT TO BUILD ---

Build a multi-agent pipeline with the following agents:

Agent 1 – Radio Intercept Analyst
  Reads radio_intercept.txt. Extracts: key entities, movement indicators, timeline, threat signals. Flags gaps and uncertainties.

Agent 2 – Aerial Observation Analyst
  Reads drone_observation_log.txt. Extracts: observed individuals, vehicles, UAV activity, grid references, confidence levels. Flags where GPS or sensor data is unreliable.

Agent 3 – Ground Report Analyst
  Reads soldier_field_report.txt. Extracts: timeline of events, observations, communication failures, soldier decisions. Normalises estimated timestamps into a best-guess timeline.

Agent 4 – Environmental Context Agent
  Reads weather_report.txt. Provides context to the other agents — which observations may be degraded due to weather, which anomalies (radio outage, poor visibility) may have a weather explanation vs a tactical one.

Agent 5 – SITREP Orchestrator
  Takes outputs from Agents 1–4. Synthesizes into a structured SITREP containing:
    - Incident Summary (what happened, when, where)
    - Threat Assessment (nature, composition, intent)
    - Contradiction Log (what conflicts across sources, why)
    - Confidence Score per key fact (High / Medium / Low)
    - Recommended Immediate Actions

--- DELIVERABLES ---

1. Working multi-agent system (LangGraph or equivalent)
2. Final SITREP output for the given data
3. UI to run the pipeline and display the SITREP (You can be creative here)
4. README explaining your agent architecture and any design decisions

--- NOTES ---

- Do not add information that is not in the source files
- The weather report is not just background — it should actively influence how other agents interpret their data
- There is no single "correct" SITREP — we are evaluating your reasoning, not a fixed answer
- You may use any LLM API (OpenAI, Anthropic, Gemini, etc.)

Good luck.
