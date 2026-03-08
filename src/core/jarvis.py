import os
import sys
import time
from colorama import init, Fore, Style
from dotenv import load_dotenv

from .llm_agent import JarvisAgent
from .system_tools import execute_powershell, execute_cmd

def print_jarvis(text: str):
    print(f"\n{Fore.CYAN}{Style.BRIGHT}Jarvis:{Style.RESET_ALL} {text}")

def print_system(text: str):
    print(f"{Fore.YELLOW}[System]:{Style.RESET_ALL}\n{text}")

def print_error(text: str):
    print(f"\n{Fore.RED}[Error]:{Style.RESET_ALL} {text}")

def print_thought(text: str):
    """Prints the internal thought process of Jarvis in a dim tone."""
    print(f"{Style.DIM}Thought: {text}{Style.RESET_ALL}")

def run_jarvis():
    init(autoreset=True)
    load_dotenv()
    
    print(f"\n{Fore.CYAN}{Style.BRIGHT}========================================{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{Style.BRIGHT}         JARVIS TERMINAL INTERFACE      {Style.RESET_ALL}")
    print(f"{Fore.CYAN}{Style.BRIGHT}========================================{Style.RESET_ALL}\n")

    # Check if API key exists
    if not os.getenv("OPENAI_API_KEY"):
        print_error("OPENAI_API_KEY not found in environment.")
        print_system("Please provide your OpenAI API Key to initialize the core systems.")
        
        key = input(f"{Fore.GREEN}Enter API Key:{Style.RESET_ALL} ").strip()
        if key:
            env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), ".env")
            with open(env_path, "w") as f:
                f.write(f"OPENAI_API_KEY={key}\n")
            os.environ["OPENAI_API_KEY"] = key
            print_jarvis("API Key saved to .env file.")
        else:
            print_error("Initialization failed. No API key provided.")
            sys.exit(1)
            
    print_jarvis("Initializing cognitive systems...")
    time.sleep(1)
    
    try:
        agent = JarvisAgent()
    except Exception as e:
        print_error(f"Failed to initialize AI core: {e}")
        return

    print_jarvis("Systems online. All protocols operational. I am ready for your instructions, sir.\n")
    
    while True:
        try:
            user_input = input(f"\n{Fore.GREEN}{Style.BRIGHT}You:{Style.RESET_ALL} ").strip()
            if not user_input:
                continue
                
            if user_input.lower() in ["exit", "quit", "shutdown"]:
                print_jarvis("Powering down systems. Goodbye, sir.")
                break

            # Process user input with AI
            response_json = agent.process_input(user_input)
            
            # Autonomous execution loop
            while True:
                thought = response_json.get("thought", "")
                if thought:
                    print_thought(thought)
                    
                action = response_json.get("action", {})
                action_type = action.get("type", "reply")
                
                if action_type == "reply":
                    message = action.get("message", "...")
                    print_jarvis(message)
                    break # Task complete, exit autonomous loop and wait for user input
                    
                elif action_type == "powershell":
                    cmd = action.get("command", "")
                    print_system(f"Executing Powershell:\n{cmd}")
                    result = execute_powershell(cmd)
                    print_system(f"Execution Result:\n{result}")
                    
                    agent.add_system_feedback(result)
                    response_json = agent.process_input()
                    
                elif action_type == "cmd":
                    cmd = action.get("command", "")
                    print_system(f"Executing CMD:\n{cmd}")
                    result = execute_cmd(cmd)
                    print_system(f"Execution Result:\n{result}")
                    
                    agent.add_system_feedback(result)
                    response_json = agent.process_input()
                    
                else:
                    print_error(f"Unknown action type from AI: {action_type}")
                    break
                
        except KeyboardInterrupt:
            print()
            print_jarvis("Keyboard interrupt detected. Powering down, sir.")
            break
        except Exception as e:
            print_error(f"Unexpected error in main loop: {e}")

if __name__ == "__main__":
    run_jarvis()
