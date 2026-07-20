import os
import argparse
import json
from prompts import system_prompt
from dotenv import load_dotenv
from openai import OpenAI
from available_functions import available_functions

# takes an OpenAI object and a list of messages, returns a response from OpenRouter
def generate_content(client, messages):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions
    )

    if response.usage is None:
        raise RuntimeError("Failed API request")

    return response

# prints verbose metadata about user propmt and response from OpenRouter API call
def print_verbose(prompt_args, response):
    print("- - - - - - - -")
    print(f"User prompt: {prompt_args.cli_user_prompt}")
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")
    print("- - - - - - - -")

def main():
    # get the OpenRouter API key and create an OpenAI object that formats our API calls
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("No API key found")

    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key,)


    # build an argument parser to get a user prompt for the AI agent via the CLI
    parser = argparse.ArgumentParser(description="AI agent")
    parser.add_argument("cli_user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    print("- - - - - - - - - - - - - - - -")

    # populates chat history with a starting message entered by user via stdin
    chat=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.cli_user_prompt}
    ]

    response = generate_content(client, chat)

    if args.verbose:
        print_verbose(args, response)

    message = response.choices[0].message

    # either prints a text response from the model, or prints a message showing what function the model is calling with what parameters
    if message.tool_calls is None:
        print(f"Response:\n{message.content}")
    else:
        for call in message.tool_calls:
            func_args = json.loads(call.function.arguments or '{}')
            print(f"Calling function: {call.function.name}({func_args})")

    print("- - - - - - - - - - - - - - - -")

if __name__ == "__main__":
    main()
