import subprocess

def execute_powershell(command: str) -> str:
    """Executes a PowerShell command and returns the output."""
    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", command],
            capture_output=True,
            text=True,
            shell=True
        )
        output = result.stdout.strip()
        errors = result.stderr.strip()
        
        if errors and not output:
             return f"Error: {errors}"
        elif errors:
             return f"Output:\n{output}\nErrors:\n{errors}"
        
        return output if output else "Command executed successfully (no output)."
    except Exception as e:
        return f"Execution exception: {str(e)}"

def execute_cmd(command: str) -> str:
    """Executes a CMD command and returns the output."""
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            shell=True
        )
        output = result.stdout.strip()
        errors = result.stderr.strip()
        
        if errors and not output:
             return f"Error: {errors}"
        elif errors:
             return f"Output:\n{output}\nErrors:\n{errors}"
        
        return output if output else "Command executed successfully (no output)."
    except Exception as e:
        return f"Execution exception: {str(e)}"
