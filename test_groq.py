
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Get API credentials
api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

# Initialize Groq client
client = Groq(api_key=api_key)

# Send request to LLM
response = client.chat.completions.create(
    model=model,
    messages=[
        {
            "role": "system",
            "content": "You are a helpful banking knowledge assistant. Explain concepts in simple language."
        },
        {
            "role": "user",
            "content": "What is KYC in banking? Explain with a simple real-world example."
        }
    ]
)

# Print generated response
print("\n========== BANKING AI ASSISTANT ==========\n")
print(response.choices[0].message.content)
print("\n==========================================")
