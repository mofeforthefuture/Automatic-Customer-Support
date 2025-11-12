from openai import OpenAI


def moderate_input(text):
    client = OpenAI()
    result = client.moderations.create(
        model="omni-moderation-latest", input=text)
    flagged = result.results[0].flagged
    if flagged:
        return {"error": "Input violates policy", "confidence": 0, "actions": ["Reject query"]}
    return None
