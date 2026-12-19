import os, argparse
from dotenv import load_dotenv
from openai import OpenAI

def parse_cmd_agrs() -> "Namespace":
    parser = argparse.ArgumentParser(description="ai_agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    return parser.parse_args()

def generate_content(client: OpenAI, messages: list) -> None:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages
    )
    usage = response.usage
    if not usage:
        raise RuntimeError("Error: failed API request")

    print(f"Prompt tokens: {usage.prompt_tokens}")
    print(f"Response tokens: {usage.completion_tokens}")
    print("Response:")
    print(response.choices[0].message.content)

def main() -> None:
    args = parse_cmd_agrs()
    messages: list[dict[str, str]] = [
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

    generate_content(client, messages)

    print(f"Prompt tokens: ")
    print(f"Response tokens: ")

if __name__ == "__main__":
    main()
