from os import path, makedirs
from google.genai import types


def write_file(working_directory, file_path, content):
    wd_abs = path.abspath(working_directory)

    target_file = path.normpath(path.join(wd_abs, file_path))

    if path.commonpath([target_file, wd_abs]) != wd_abs:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        makedirs(path.dirname(target_file), exist_ok=True)
        with open(target_file, "w") as f:
            f.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as error:
        return f"Error: {error}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes specified content to a file at a given path relative to the working directory, creating any necessary directories, and ensuring the target path is valid and not a directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
    ),
)
