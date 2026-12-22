from google import genai


def seo_agent(review_summary):
    client = genai.Client()
    prompt = (
        "Write a short, honest, SEO-friendly description for BoomBox "
        "Wireless Speaker. Do not invent features. Reviews:\n" + review_summary
    )
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite", contents=prompt
    )
    return response.text
