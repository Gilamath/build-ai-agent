import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

# takes an OpenAI object and a list of messages, returns a response from OpenRouter
def generate_content(client, messages):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )

    if response.usage is None:
        raise RuntimeError("Failed API request")
    return response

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
    args = parser.parse_args()

    # populate chat history with a starting message entered by user via stdin
    chat=[
        {
            "role": "user",
            "content": args.cli_user_prompt
        }
    ]

    print("- - - - - - - - - - - - - - - -")
    response = generate_content(client, chat)
    print("- - - - - - - -")
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")
    print("- - - - - - - -")
    print("Response:")
    print(response.choices[0].message.content)
    print("- - - - - - - - - - - - - - - -")

if __name__ == "__main__":
    main()
