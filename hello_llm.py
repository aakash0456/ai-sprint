import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-120b"

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a friendly coding tutor. Answer in 2 sentences."},
        {"role": "user", "content": "What is a hash map, and why are lookups O(1)?"},
    ],
)

print(response.choices[0].message.content)