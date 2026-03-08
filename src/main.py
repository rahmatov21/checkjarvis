import os
import sys
import ctypes

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def run_as_admin():
    """Relaunches the current script with admin privileges."""
    script = os.path.abspath(sys.argv[0])
    params = ' '.join([f'"{script}"'] + sys.argv[1:])
    try:
        # ShowWindow = 1 (SW_SHOWNORMAL)
        res = ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, params, None, 1)
        if res <= 32:
            print(f"Failed to elevate privileges. Error code: {res}")
            sys.exit(1)
        sys.exit(0)
    except Exception as e:
        print(f"Elevation failed: {e}")
        sys.exit(1)

def main():
    if not is_admin():
        print("Requesting Administrator privileges for full system access...")
        run_as_admin()
        return

    # If we are here, we have admin rights
    os.system("title Jarvis AI Assistant (Administrator)")
    
    # Add src to the path so we can import core modules correctly
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    try:
        from core.jarvis import run_jarvis
    except ImportError as e:
        print(f"Failed to load Jarvis core modules: {e}")
        sys.exit(1)
        
    run_jarvis()

if __name__ == "__main__":
    main()
