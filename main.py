from utils.speech_tools import transcribe_audio, speak_text
from dotenv import load_dotenv
from openai import OpenAI  # ✅ Add this import
import os

# Load API settings
load_dotenv()

# Initialize LM Studio-compatible client
client = OpenAI(
    base_url=os.getenv("OPENAI_API_BASE"),
    api_key=os.getenv("OPENAI_API_KEY")
)

# Step 1: Get user speech input
user_input = transcribe_audio()
print("You said:", user_input)

# Step 2: Send to LM Studio API
response = client.chat.completions.create(
    model="gpt-3.5-turbo",  # or your LM model like "mistral" or "llama3"
    messages=[
        {"role": "user", "content": user_input}
    ]
)

# Step 3: Parse reply
reply = response.choices[0].message.content
print("Assistant:", reply)

# Step 4: Speak it back
speak_text(reply)
