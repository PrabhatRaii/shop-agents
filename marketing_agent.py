from google import genai


def marketing_agent(description, price_report):
    client = genai.Client()
    prompt = (
        "Write one email subject and one social post. Do not invent discounts "
        "or claim to be the cheapest if we are not.\n"
        "Use only the facts given below. Prices are in Indian rupees.\n"
        + description + "\n" + price_report
    )
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite", contents=prompt
    )
    return response.text