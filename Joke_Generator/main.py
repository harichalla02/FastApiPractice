from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            # "content": "Generate a short funny programming joke."
            "content": "Give me top 10 imdb Telugu movies of all time in the neat format 1. movie name like this along with rating."
        }
    ]
)

print(response.choices[0].message.content)
print("Total tokens:", response.usage.total_tokens)
# print("GROQ_API_KEY exists:", bool(os.getenv("GROQ_API_KEY")))
# print("OPENAI_API_KEY exists:", bool(os.getenv("OPENAI_API_KEY")))