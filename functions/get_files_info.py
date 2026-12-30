import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        wd_path_a = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(wd_path_a, directory))
        valid_target_dir = os.path.commonpath([wd_path_a, target_dir]) == wd_path_a

        result = []
        if target_dir == wd_path_a:
            result.append(f"Result for current directory:")
        else:
            result.append(f"Result for {directory} directory:")

        if not valid_target_dir:
            result.append(f'    Error: Cannot list "{directory}" as it is outside the permitted working directory')
            return "\n".join(result)
        if not os.path.isdir(target_dir):
            result.append(f'    Error: "{directory}" is not a directory')
            return "\n".join(result)

        for fi_name in os.listdir(target_dir):
            f_path = target_dir + "/" + fi_name
            try:
                fi_dir = os.path.isdir(f_path)
            except:
                return f"    Error: failed to identify directory - {fi_name}"
            try:
                fi_size = os.path.getsize(f_path)
            except Exception as e:
                return f"    Error: failed getting filesize for {fi_name} {e}"
            result.append(f"  - {fi_name}: file_size={fi_size} bytes, is_dir={fi_dir}")

        return "\n".join(result)

    except:
        result.append(f'    Error: Failed getting file information')
        return "\n".join(result)
