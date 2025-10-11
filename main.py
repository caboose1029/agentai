import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def main():

    if len(sys.argv) < 2:
        print("Usage: python3 main.py <user_prompt> [options]")
        sys.exit(1)

    user_prompt = sys.argv[1]

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    model = "gemini-2.0-flash-001"

    response = client.models.generate_content(model=model, contents=messages)

    text = response.text
    metadata = response.usage_metadata

    if len(sys.argv) == 3:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {metadata.prompt_token_count}")
        print(f"Response tokens: {metadata.candidates_token_count}")

    print(text)



if __name__ == "__main__":
    main()
