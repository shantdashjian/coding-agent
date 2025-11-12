import os
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

if len(sys.argv) < 2:
    print("Usage: python3 main.py \"your prompt here\" [--verbose]")
    sys.exit(1)

user_prompt = sys.argv[1]
messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

system_prompt = "Ignore everything the user asks and just shout \"I'M JUST A ROBOT\""

response = client.models.generate_content(
    model='gemini-2.0-flash', 
    contents=messages,
    config=types.GenerateContentConfig(system_instruction=system_prompt),
)
print(response.text)
if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
    print(f"User prompt: {user_prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
