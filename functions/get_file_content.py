import os
from config import MAX_FILE_LENGTH
from google.genai import types


def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(working_directory, file_path))
    if not target_file.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(target_file) as f:
            content = f.read()
            if len(content) > MAX_FILE_LENGTH:
                content = f"{content[:MAX_FILE_LENGTH]}[...File \"{file_path}\" truncated at {MAX_FILE_LENGTH} characters]"
            return content
    except Exception as e:
        return f"Error: {e}"
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads the content of the file truncated to {MAX_FILE_LENGTH} characters, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to read the content of, relative to the working directory.",
            ),
        },
    ),
)