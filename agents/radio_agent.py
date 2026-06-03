from agents.config import llm

def radio_agent(text):

    prompt = f"""
    You are a military intelligence analyst.

    Read the radio intercept.

    Extract:
    - enemy activity
    - locations
    - troop movement
    - important observations

    Radio Intercept:
    {text}

    Give a concise intelligence summary.
    """

    result = llm.invoke(prompt)

    return result.content