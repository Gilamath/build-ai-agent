# functions/run_python_file.py

import os
import subprocess

run_python_file_schema = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": """
        returns the result of the function specified by the file path (relative to the current working directory). 
        Raises an appropriate error if the file is outside the working directory, does not exist, is not a regular file, 
        or is not a Python file. The result might include a return code, stdout, and/or stderr. If the Python file does not
        produce any output in stdout or stderr when run, the function will output a string stating that the file did not 
        produce an output. If the file output includes a return code other than 0, the string returned by the function will 
        return that error code.
        """,
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "A directory path to file (including file name) relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "description": "A set of any arguments to be passed onto the program in the Python file"
                }
            },
            "required": ["file_path"]
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        wkng_dir_abs_path=os.path.abspath(working_directory)
        abs_file_path = os.path.join(wkng_dir_abs_path, file_path)
        abs_file_path = os.path.normpath(abs_file_path)

        file_path_valid = os.path.commonpath([wkng_dir_abs_path, abs_file_path])==wkng_dir_abs_path

        if not file_path_valid:
            raise RuntimeError(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        elif not os.path.isfile(abs_file_path):
            raise RuntimeError(f'Error: "{file_path}" does not exist or is not a regular file')
        elif file_path[-3:] != '.py':
            raise RuntimeError(f'Error: "{file_path}" is not a Python file')
        else:
            command = ['python3', abs_file_path]
            if args is not None:
                command.extend(args)

            output = subprocess.run(command, capture_output=True, cwd=wkng_dir_abs_path, timeout=30, text=True)

            process_result = ''
            output_produced = ''
            return_code_string = ''

            if output.returncode != 0:
                return_code_string = f'Process exited with code {output.returncode}\n'

            if output.stdout != '':
                output_produced += f'STDOUT: {output.stdout}\n'
            if output.stderr != '':
                output_produced += f'STDERR: {output.stderr}\n'
            if output_produced == '':
                output_produced += 'No output produced\n'

            process_result = return_code_string + output_produced
            return process_result

    except Exception as exception:
        return f"Error: executing Python file: {exception}"
