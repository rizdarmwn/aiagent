import os

from config import CHAR_LIMIT


def get_file_content(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(full_path, "r") as f:
            file_content_string = f.read(CHAR_LIMIT)
            if len(file_content_string) >= CHAR_LIMIT:
                file_content_string = f'{file_content_string}[...File "{file_path}" truncated at {CHAR_LIMIT} characters]'
            return file_content_string
    except Exception as e:
        return f"Error: {e}"
