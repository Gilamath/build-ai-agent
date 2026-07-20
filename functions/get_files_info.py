# functions/get_files_info.py

import os

get_files_info_schema = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Returns a string that lists files in a specified directory relative to the working directory, providing file size and directory status, giving errors if specified directory does not exist or is not in the working directory",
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

def get_files_info(working_directory:str, target_directory:str=".") -> str:
    try:
        # get absolute path of the working directory
        working_abs_path = os.path.abspath(working_directory)

        # join the relative path of the target_directory with the absolute path of our working directory
        target_abs_path = os.path.join(working_abs_path, target_directory)

        # normalize path for target directory and see if it falls within our working directory
        target_abs_path = os.path.normpath(target_abs_path)
        target_abs_path_is_valid = os.path.commonpath([working_abs_path, target_abs_path])==working_abs_path

        # create a string containing info about contents in target directory
        target_directory_name = target_directory
        if target_directory_name == '.':
            target_directory_name = 'current directory'

        files_info = f'Result for {target_directory_name}:'

        # check if target directory path is valid, and if so, print info for files within directory
        if not target_abs_path_is_valid:
            raise RuntimeError(f'\t Error: Cannot list "{target_directory}" as it is outside the permitted working directory')
        elif not os.path.isdir(target_abs_path):
            raise RuntimeError(f'\t Error: "{target_directory}" is not a directory')
        else:
            for file in os.listdir(target_abs_path):
                file_at_path = target_abs_path + '/' + file
                file_info = f"\t - {file}: file_size={os.path.getsize(file_at_path)} bytes, is_dir={os.path.isdir(file_at_path)}"
                files_info = '\n'.join([files_info, file_info])
            return files_info

    except Exception as error:
        print(f"Error: {error}")
