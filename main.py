import os, argparse
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt

def parse_cmd_agrs() -> "Namespace":
    parser = argparse.ArgumentParser(description="ai_agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    return parser.parse_args()

def generate_content(client: OpenAI, messages: list) -> "ChatCompletion":
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        temperature=0
    )
    usage = response.usage
    if not usage:
        raise RuntimeError("Error: failed API request")

    return response

def main() -> None:
    args = parse_cmd_agrs()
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

    response = generate_content(client, messages)

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
        print("Response:")
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()

