from agents.config import llm

def drone_agent(text):

    prompt = f"""
    You are a drone intelligence analyst.

    Analyze the drone observation log.

    Extract:
    - troop count
    - vehicles
    - coordinates
    - suspicious activities

    Drone Log:
    {text}

    Give a concise intelligence summary.
    """

    result = llm.invoke(prompt)

    return result.content