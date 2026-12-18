from google import genai

# Automatically reads GEMINI_API_KEY from your environment
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="Explain how an API works in two sentences."
)

print(response.text)
