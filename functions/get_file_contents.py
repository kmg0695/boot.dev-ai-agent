from os import path
from config import MAX_CHARS
from google.genai import types


def get_file_contents(working_directory, file_path):

    wd_abs = path.abspath(working_directory)

    target_file = path.normpath(path.join(wd_abs, file_path))

    if path.commonpath([target_file, wd_abs]) != wd_abs:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(target_file, "r") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
    except Exception as error:
        return f"Error: {error}"

    return content


schema_get_file_contents = types.FunctionDeclaration(
    name="get_file_contents",
    description="Reads the contents of a specified file relative to the working directory, with a maximum character limit to prevent excessive output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)
