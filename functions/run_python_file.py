import os
import subprocess

from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: File "{file_path}" not found.'
    if not file_path[-3:] == ".py":
        return f'Error: "{file_path}" is not a Python file.'
    try:
        sp = subprocess.run(
            ["python", full_path] + args,
            timeout=30,
            capture_output=True,
        )
        str_builder = f"STDOUT: {sp.stdout}\nSTDERR: {sp.stderr}"
        if sp.returncode != 0:
            str_builder = f"{str_builder}\nProcess exited with code {sp.returncode}"
        if len(sp.stdout) == 0 and len(sp.stderr) == 0:
            return "No output produced"
        return str_builder

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a python file with optional arguments given.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to the python file, relative to the working directory.",
            ),
        },
    ),
)
