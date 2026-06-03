from agents.config import llm

def soldier_agent(text):

    prompt = f"""
    You are a military intelligence analyst.

    The following report may contain spelling mistakes,
    incomplete sentences, and noise.

    Clean the report and extract:

    - enemy observations
    - vehicle sightings
    - locations
    - important events

    Soldier Report:
    {text}

    Give a concise intelligence summary.
    """

    result = llm.invoke(prompt)

    return result.content