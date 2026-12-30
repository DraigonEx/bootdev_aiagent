import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs the given python file with an optional list of arguments.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "list[string]",
                    "description": "A list of argument strings which modify or inform the python file when run",
                }
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        wd_path_a = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(wd_path_a, file_path))
        valid_target_file = os.path.commonpath([wd_path_a, target_file]) == wd_path_a

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        absolute_file_path = os.path.abspath(target_file)
        command = ["python", absolute_file_path]
        if args != None:
            command.extend(args)

        pr = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output_string = ""
        if pr.returncode != 0:
            output_string += f"Process exited with code {pr.returncode}\n"
        if pr.stdout == None and pr.stderr == None:
            output_string += "No output produced\n"
        else:
            output_string += f"STDOUT: {pr.stdout}\n"
            output_string += f"STDERR: {pr.stderr}"
        return output_string

    except Exception as e:
        return f'Error: executing Python file: {e}'
