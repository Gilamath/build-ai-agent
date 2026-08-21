import os
import argparse
import json
import sys
from prompts import system_prompt
from dotenv import load_dotenv
from openai import OpenAI
from call_function import available_functions, call_function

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

# prints verbose metadata about user prompt and response from OpenRouter API call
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

    print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")

    # populates chat history with a starting message entered by user via stdin
    chat=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.cli_user_prompt}
    ]

    # calls the model a maximum number of times (set by max_iterations), creating an agentic feedback loop
    max_iterations = 20
    agent_request_complete = False

    for x in range(max_iterations + 1):
        print("- - - - - - - - - - - - - - - -")

        response = generate_content(client, chat)

        if args.verbose:
            verbose = True
            print_verbose(args, response)
        else:
            verbose = False

        # builds a chat log for everything the assistant says
        message = response.choices[0].message
        chat.append(message)

        # either returns a text response from the model and adds it to the chat log,
        # or prints a message showing what function the model is calling with what parameters

        # if agent isn't asking for any more tool calls:
        # - marks the agent request as complete
        # - breaks the loop
        if message.tool_calls is None:
            agent_request_complete = True
            print(f"Response:\n{message.content}")
            break

        # executes a tool call if the assistant made one
        else:
            for call in message.tool_calls:
                func_args = json.loads(call.function.arguments or '{}')
                print(f"Calling function: {call.function.name}({func_args})")
                result = call_function(call, verbose)
                if not result.get("content"):
                    raise RuntimeError(f"No content returned for {call.function.name}")
                if verbose:
                    print(f"-> {result['content']}")

                # creates a tool message and appends it to the chat log
                result_message = {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": result["content"],
                }
                chat.append(result_message)

        print("- - - - - - - - - - - - - - - -")

    # if the loop ends and the agent request is not marked as complete, alerts the user
    if not agent_request_complete:
        print("Alert: maximum number of agent feedback iterations reached while agent was still requiesting tool calls.")
        print(f"last tool call: {message.tool_calls[-1]}")
        print("exiting program...")
        sys.exit(1)

    print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")

if __name__ == "__main__":
    main()
