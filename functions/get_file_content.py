import os
from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": f"Reads the text of a file. Files longer than {MAX_CHARS} characters will be truncated.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File to read content from, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
        wd_path_a = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(wd_path_a, file_path))
        valid_target_file = os.path.commonpath([wd_path_a, target_file]) == wd_path_a

        result = []
        result.append(f"Result for {file_path}:")

        try:
            if not valid_target_file:
                result.append(f'    Error: Cannot read "{file_path}" as it is outside the permitted working directory')
                return "\n".join(result)
            if not os.path.isfile(target_file):
                result.append(f'    Error: File not found or is not a regular file: "{file_path}"')
                return "\n".join(result)

            with open(target_file, "r") as f:
                content = f.read(MAX_CHARS)
                if f.read(1):
                    content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            result.append(content)
            return "\n".join(result)
        except Exception as e:
            result.append(f"    Error: {e}")
            return "\n".join(result)
