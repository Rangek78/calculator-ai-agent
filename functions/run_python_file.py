import os, subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs python file given its path relative to the working directory. If the functions requires arguments, an optional `args` list of strings can be passed",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to python file to be executed, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "description": "List of arguments being passed to the python file being executed",
                    "items": "string"
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command: list[str] = ["python3", target_file]
        if args is not None:
            command.extend(args)

        process: subprocess.CompletedProcess = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output: list[str] = []
        if process.returncode != 0:
            output.append("Process exited with code {process.returncode}")
        if not (process.stderr or process.stdout):
            output.append("No output produced")
        else:
            output.append(f"STDOUT: {process.stdout if process.stdout else  "(empty)"}")
            output.append(f"STDERR: {process.stderr if process.stderr else "(empty)"}")

        return "\n".join(output)

    except Exception as e:
        return f"Error: {e}"


