from os import path, scandir
from google.genai import types


def get_files_info(working_directory, directory="."):
    wd_abs = path.abspath(working_directory)

    target_dir = path.normpath(path.join(wd_abs, directory))

    if path.commonpath([target_dir, wd_abs]) != wd_abs:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'

    try:
        out = []

        if directory == ".":
            out.append("Result for current directory:")
        else:
            out.append(f"Result for {directory} directory:")

        with scandir(target_dir) as it:
            for item in it:
                out.append(
                    f"- {item.name}: file_size={item.stat().st_size} bytes, is_dir={item.is_dir()}"
                )
    except Exception as error:
        return f"Error: {error}"
    return "\n".join(out)


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
