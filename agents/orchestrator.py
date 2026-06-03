from agents.config import llm

def orchestrator(radio, drone, soldier, weather):

    prompt = f"""
    You are a senior military intelligence officer.

    Your job is to combine intelligence from four sources.

    RADIO REPORT:
    {radio}

    DRONE REPORT:
    {drone}

    SOLDIER REPORT:
    {soldier}

    WEATHER REPORT:
    {weather}

    Tasks:
    1. Resolve contradictions.
    2. Fill missing information where possible.
    3. Assess threat level (LOW, MEDIUM, HIGH).
    4. Recommend actions.

    Generate:

    ## Executive Summary

    ## Threat Assessment

    ## Recommended Actions

    ## Confidence Level
    """

    result = llm.invoke(prompt)

    return result.content