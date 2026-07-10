# functions/write_file.py

import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        wkng_dir_abs_path=os.path.abspath(working_directory)
        abs_file_path = os.path.join(wkng_dir_abs_path, file_path)
        abs_file_path = os.path.normpath(abs_file_path)

        file_path_valid = os.path.commonpath([wkng_dir_abs_path, abs_file_path])==wkng_dir_abs_path

        if not file_path_valid:
            raise RuntimeError(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        elif os.path.isdir(abs_file_path):
            raise RuntimeError(f'Error: Cannot write to "{file_path}" as it is a directory')
        else:
            abs_file_path_dirs = os.path.dirnames(abs_file_path)
            os.makedirs(abs_file_path_dirs, exist_ok=True)

            with open(abs_file_path, "w") as file:
                file.write(content)

            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as exception:
        return f"Error: {exception}"
