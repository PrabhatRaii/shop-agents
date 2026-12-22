from google import genai


def review_agent():
    client = genai.Client()
    reviews = [
        "Sound quality is amazing",
        "Battery drains fast",
        "Great sound and premium look",
        "Battery backup is poor",
    ]
    prompt = "Briefly list likes and dislikes:\n" + "\n".join(reviews)
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite", contents=prompt
    )
    return response.text