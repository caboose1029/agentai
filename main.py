import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from system_prompt import system_prompt
from call_function import call_function, available_functions
from config import MAX_ITERS


def generate_content(client, messages, verbose):

    model = "gemini-2.0-flash-001"

    response = client.models.generate_content(
        model=model,
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
        ),
    )

    if verbose:
        print("Prompt tokens: ", response.usage_metadata.prompt_token_count)
        print("Response tokens: ", response.usage_metadata.candidates_token_count)

    if response.candidates:
        for candidate in response.candidates:
            function_call_content = candidate.content
            messages.append(function_call_content)

    if not response.function_calls:
        return response.text

    function_responses = []

    for function_call_part in response.function_calls:
        function_call_result = call_function(function_call_part, verbose)

        if not function_call_result.parts or not function_call_result.parts[0].function_response:
            raise Exception("Empty function call result")

        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
        function_responses.append(function_call_result.parts[0])

    if not function_responses:
        raise Exception("No function responses generated, exiting...")

    messages.append(types.Content(role="tool", parts=function_responses))


def main():

    load_dotenv()

    verbose = "--verbose" in sys.argv
    args = [arg for arg in sys.argv[1:] if not arg.startswith("--")]

    if not args:
        print("AgentAI Code Assistant")
        print("Usage: python3 main.py <user_prompt> [options]")
        print("Example: python3 main.py \"How to be less bad at code?\"")
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    prompt = " ".join(args)

    if verbose:
        print(f"User Prompt: {prompt}\n")

    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]

    iters = 0

    while True:

        iters += 1

        if iters > MAX_ITERS:

            print("Maximum number of iterations reached: {MAX_ITERS}")
            sys.exit(1)

        try:

            final_response = generate_content(client, messages, verbose)

            if final_response:

                print("Response:")
                print(final_response)

                break

        except Exception as e:

            print(f"Error: {e}")



if __name__ == "__main__":
    main()
