import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
from sys import exit

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("API Not found")

parser = argparse.ArgumentParser(description="Simple AI coding agent written in Python")
parser.add_argument("user_prompt", type=str, help="Add a user prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

client = genai.Client(api_key=api_key)

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for i in range(20):
    try:
        res = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt, tools=[available_functions]
            ),
        )
    except Exception as error:
        raise RuntimeError(f"Error: {error}")

    if not res.usage_metadata:
        raise RuntimeError("No usage metadata received. Something went wrong.")

    if not res.candidates:
        raise RuntimeError("No candidates received. Something went wrong.")

    for candidate in res.candidates:
        if candidate.content is not None:
            messages.append(candidate.content)

    if args.verbose:
        print(
            f"User prompt: {args.user_prompt}\nPrompt tokens: {res.usage_metadata.prompt_token_count}\nResponse tokens: {res.usage_metadata.candidates_token_count}\n"
        )

    if res.function_calls:
        function_responses = []
        for function_call in res.function_calls:
            func_out = call_function(function_call=function_call, verbose=args.verbose)
            if not func_out.parts:
                raise Exception
            if not func_out.parts[0].function_response and not isinstance(
                func_out.parts[0].function_response, types.FunctionResponse
            ):
                raise Exception
            if not func_out.parts[0].function_response.response:
                raise Exception

            function_responses.extend(func_out.parts)
            print(f"-> {func_out.parts[0].function_response.response}")
        messages.append(types.Content(role="user", parts=function_responses))
    else:
        print(f"Response: {res.text}")
        break
else:
    print("Maximum iterations reached. Error 1")
    exit(1)
