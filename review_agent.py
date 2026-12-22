from google import genai

client = genai.Client()  # reads your key from the terminal

reviews = [
    "Sound quality is amazing",
    "Battery drains fast",
    "Great sound and premium look",
    "Battery backup is poor",
]

prompt = "You analyse customer reviews. Briefly list likes and dislikes:\n"
prompt = prompt + "\n".join(reviews)

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=prompt,
)

print(response.text)