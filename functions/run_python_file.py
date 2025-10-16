import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):

    abs_dir_path = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_dir_path):
        return f"Error: Cannot execute \"{file_path}\" as it is outside the permitted working directory"

    if not os.path.exists(abs_file_path):
        return f"Error: File \"{file_path}\" not found."

    if not abs_file_path.endswith(".py"):
        return f"Error: \"{file_path}\" is not a Python file."

    try:
        command = ["uv", "run", abs_file_path] + args
        process = subprocess.run(command, timeout=30, capture_output=True, cwd=abs_dir_path, text=True)
        output = f"STDOUT: {process.stdout}\nSTDERR: {process.stderr}"

        if process.stdout.strip() == "" and process.stderr.strip() == "":
            return "No output produced."
    
        if process.returncode != 0:
            output += f"\nProcess exited with code {process.returncode}"

        return output.strip()

    except Exception as e:
        return f"Error: executing Python file: {e}"
