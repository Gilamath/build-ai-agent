#call_function.py

import json
from collections.abc import Callable

# if a function and its schema aren't on this list, the agent won't be able to call it
from functions.get_files_info import get_files_info_schema, get_files_info
from functions.get_file_content import get_file_content_schema, get_file_content
from functions.run_python_file import run_python_file_schema, run_python_file
from functions.write_file import write_file_schema, write_file

available_functions = [
    get_files_info_schema,
    get_file_content_schema,
    run_python_file_schema,
    write_file_schema
]

def call_function(tool_call, verbose: bool = False) -> dict:
    func_name = tool_call.function.name
    func_args = json.loads(tool_call.function.arguments or "{}")

    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")

    # a dictionary of all imported functions, with their names as keys and the functions themselves as values
    func_map: dict[str, Callable[..., str]] = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

