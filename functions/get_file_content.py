import os
from config import CHARACTER_LIMIT
from google.genai import types

def get_file_content(working_directory, file_path):

    abs_dir_path = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_dir_path):
        return f"Error: Cannot read \"{file_path}\" as it is outside the permitted working directory"

    if not os.path.isfile(abs_file_path):
        return f"Error: File not found or is not a regular file: \"{file_path}\""

    try:

        with open(abs_file_path, "r") as f:

            file_string = f.read(CHARACTER_LIMIT)

            if f.read(1):

                file_string += f"[...File \"{file_path}\" truncated at {CHARACTER_LIMIT} characters]"

            return file_string

    except Exception as e:

        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads contents of specified file within the working directory, and returns the first {CHARACTER_LIMIT} characters of the file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)
