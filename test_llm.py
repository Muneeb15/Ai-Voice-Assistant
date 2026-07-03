import os
from dotenv import load_dotenv
from google import genai

# Load the API key from .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Send a test message
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Say hello in one short sentence and tell me you're working correctly."
)

print(response.text)
