from os import path
import subprocess

# import sys
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    wd_abs = path.abspath(working_directory)

    target_file = path.normpath(path.join(wd_abs, file_path))

    if path.commonpath([target_file, wd_abs]) != wd_abs:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_file]
    out = []

    if args is not None:
        command.extend(args)

    try:
        proc = subprocess.run(
            command, text=True, timeout=30, capture_output=True, cwd=working_directory
        )
        if not proc.returncode == 0:
            out.append(f"Process exited with code {proc.returncode}")
        if proc.stdout or proc.stderr:
            if proc.stdout:
                out.append(f"STDOUT: {proc.stdout}")
            if proc.stderr:
                out.append(f"STDERR: {proc.stderr}")
        else:
            out.append("No output produced")
    except Exception as error:
        return f"Error: executing Python file: {error}"

    return "\n".join(out)


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file relative to the working directory, with optional command-line arguments, and captures its output and errors",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of command-line arguments to pass to the Python file (default is no arguments)",
            ),
        },
    ),
)
