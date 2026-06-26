import os
from groq import Groq
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Check if API key exists
if not api_key:
    print("Error: GROQ_API_KEY not found in .env file")
    exit()

client = Groq(api_key=api_key)

def generate_copy(prompt, temperature=0.7, top_p=0.9):
        # Send prompt to Groq and get response
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        top_p=top_p,
        max_tokens=1000,
    )
        # Extract and return the text
    return response.choices[0].message.content