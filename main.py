import os, argparse, sys
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

def parse_cmd_agrs() -> "Namespace":
    parser = argparse.ArgumentParser(description="ai_agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    return parser.parse_args()

def generate_content(client: OpenAI, messages: list) -> "ChatCompletion":
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        temperature=0,
        tools=available_functions
    )
    usage = response.usage
    if not usage:
        raise RuntimeError("Error: failed API request")

    return response

def main() -> None:
    args = parse_cmd_agrs()
    is_verbose: bool = args.verbose
    messages: list[dict[str, str]] = [
        { "role": "system", "content": system_prompt },
        { "role": "user", "content": args.user_prompt },
    ]

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("Error: Unable to find api_key")
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    for i in range(20):
        response = generate_content(client, messages)

        if is_verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
            print("Response:")
        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, verbose=is_verbose)
                if not result_message["content"]:
                    raise RuntimeError("Error: \"content\" is empty")
                if is_verbose:
                    print(f"-> {result_message["content"]}")
                messages.append(result_message)
            if i == 19:
                sys.exit(1)
        else:
            print()
            print(message.content)
            break

if __name__ == "__main__":
    main()

