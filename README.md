# Calculator AI Agent

A lightweight, CLI-based agentic code editor built in Python—inspired by tools like Claude Code and Cursor's Agent Mode. Built as part of the [Boot.dev](https://www.boot.dev) **Build an AI Agent in Python** course.

This agent connects to free LLM models on **OpenRouter** via the official **OpenAI Python SDK**. Using function calling and an iterative feedback loop, it can inspect a codebase, edit files, execute Python scripts, and autonomously find and fix bugs.

## Features

* **File Inspection:** Reads directory contents and file source code to understand project context.
* **Code Editing:** Writes and modifies files directly to apply fixes or implement changes.
* **Code Execution:** Runs Python scripts and captures output/errors to verify behavior.
* **Agentic Feedback Loop:** Continuously evaluates tool outputs and iterates until the task is complete (or a maximum iteration limit is reached).
* **Powered by OpenRouter:** Works with free-tier models out of the box using the OpenAI-compatible API.

## Tech Stack

* **Language:** Python 3.10+
* **Package Manager:** [uv](https://docs.astral.sh/uv/)
* **Dependencies:**
  * `openai==2.44.0` (Official OpenAI Python SDK)
  * `python-dotenv==1.1.0` (Environment variable management)
* **Provider:** [OpenRouter](https://openrouter.ai/) (compatible with OpenAI SDK)

## Getting Started

### Prerequisites

* **Python 3.10+:**
  * **macOS (Homebrew):** `brew install python@3.12`
  * **Ubuntu/Debian:** `sudo apt update && sudo apt install python3 python3-venv`
  * **All platforms:** Download the latest installer from [python.org](https://www.python.org/downloads/)
  * *(Or let `uv` install and manage Python for you automatically with `uv python install 3.12`.)*
* **[uv](https://docs.astral.sh/uv/) project/package manager:**
  * **macOS / Linux:**
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
  * **Homebrew (macOS/Linux):**
    ```bash
    brew install uv
    ```
  * **Windows (PowerShell):**
    ```powershell
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```
  * Verify installation with `uv --version`.
* **Unix-like shell** (e.g., `zsh` or `bash`)
* **An [OpenRouter API key](https://openrouter.ai/):**
  > *Note:* OpenRouter's free tier allows roughly 50 requests/day (enough to run and test the agent). Adding a one-time \$10 credit increases this to roughly 1,000 requests/day.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Rangek78/calculator-ai-agent.git
   cd calculator-ai-agent
   ```

2. **Create and activate a virtual environment:**
   ```bash
   uv venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   uv sync
   ```

4. **Configure environment variables:**
   Create a `.env` file in the project root (or export the variable in your shell):
   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   ```

## Usage

Run the agent using `uv` with a prompt describing the task or bug you want it to solve:

```bash
uv run main.py "What does 2 + 10 / 50 result in on this calculator?"
```

```bash
uv run main.py "Find and fix the bug in the calculator app"
```

### How It Works

1. The user provides a natural-language prompt.
2. The agent sends the prompt and available tool definitions to the LLM via OpenRouter.
3. The LLM decides which tool(s) to call (e.g., list files, read a file, run Python, write a file).
4. The agent executes the requested tool locally and feeds the result back to the LLM.
5. This loop repeats until the LLM determines the problem is solved and returns a final response.

## Disclaimer

This is a **toy/educational project** built for learning how LLM agents, function calling, and feedback loops work under the hood. Because it can read, write, and execute code locally, avoid running it against sensitive directories or untrusted repositories without sandboxing.

## Acknowledgements

* Built following the [Boot.dev](https://www.boot.dev) *Build an AI Agent in Python* course.
