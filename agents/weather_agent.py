from agents.config import llm

def weather_agent(text):

    prompt = f"""
    You are a weather intelligence analyst.

    Analyze the weather report.

    Extract:
    - visibility
    - rain
    - wind
    - operational impact

    Weather Report:
    {text}

    Give a concise intelligence summary.
    """

    result = llm.invoke(prompt)

    return result.content