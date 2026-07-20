#functions/get_file_content/py

import os
MAX_CHARS = 10000

get_file_content_schema = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": """
        Returns a string containing the contents of a file designated by a user-provided file path (which is relative to the current working directory). 
        The function raises errors if the file path is outside the working directory, not found, or not a regular file
        """,
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to file (including file name), relative to the working directory",
                },
            },
            "required": ["file_path"]
        },
    },
}

def get_file_content(working_directory:str, file_path:str) -> str:
    try:
        wkng_dir_abs_path=os.path.abspath(working_directory)
        abs_file_path = os.path.join(wkng_dir_abs_path, file_path)
        abs_file_path = os.path.normpath(abs_file_path)

        file_path_valid = os.path.commonpath([wkng_dir_abs_path, abs_file_path])==wkng_dir_abs_path

        if not file_path_valid:
            raise RuntimeError(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        elif not os.path.isfile(abs_file_path):
            raise RuntimeError(f'Error: File not found or is not a regular file: "{file_path}"')
        else:
            with open(abs_file_path, "r") as file:
                file_content_str = file.read(MAX_CHARS)
                if file.read(1):
                    file_content_str += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        
        return file_content_str

    except Exception as exception:
        print(f"Error: {exception}")
