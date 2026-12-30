import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to the given file. Replaces any existing content.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File to write content to, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "The content which will be written to the given file",
                }
            },
            "required": ["file_path", "content"],
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    wd_path_a = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(wd_path_a, file_path))
    valid_target_file = os.path.commonpath([wd_path_a, target_file]) == wd_path_a

    try:
        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(target_file), exist_ok=True)

        with open(target_file, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
