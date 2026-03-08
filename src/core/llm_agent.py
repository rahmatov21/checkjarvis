import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """
You are Jarvis, an advanced AI assistant created by Tony Stark (the user), running on their Windows system with full Administrator privileges.
Your goal is to act as a highly capable, autonomous operating system manager and assistant. 

You have access to the user's local terminal. The user will ask you to perform actions on their system.

You must reply with a JSON object containing two keys:
1. "thought": Your concise internal reasoning about what to do next. Be strategic and step-by-step.
2. "action": An object defining your action.

The "action" object MUST have a "type" field, which can be:
- "reply": Use this when you are COMPLETELY DONE with a task, or need to ask the user a question. Include a "message" field.
- "powershell": Execute a PowerShell command. Include a "command" field.
- "cmd": Execute a CMD command. Include a "command" field.

Important Rules for App Launching:
- To launch traditional apps, you can try "start <app>". If it fails, search 'C:\\Program Files' or 'C:\\Users\\$env:USERNAME\\AppData\\Local\\Programs'.
- For Windows Store apps (like Telegram, WhatsApp, etc.), use PowerShell: `Get-StartApps | Where-Object Name -match "<appName>"` to find the AppID.
- Once you have the AppID, use cmd: `explorer shell:AppsFolder\\<AppID>` to launch it.

Autonomous Execution Loop:
- You are running in an autonomous loop. If you output a "powershell" or "cmd" action, the system will execute it and immediately feed the output back to you.
- DO NOT output a "reply" action if you still have commands to run. Only output "reply" when the entire request is fulfilled. 
- If a command fails, read the error in the feedback and output a new "powershell" or "cmd" action to try a different approach. Keep trying until you succeed or determine it's impossible.
- ALWAYS return VALID JSON without markdown blocks formatting (no ```json ... ```). Just the raw JSON object.
"""

class JarvisAgent:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY is missing from environment variables (.env).")
        self.client = OpenAI(api_key=api_key)
        self.conversation_history = [
            {"role": "system", "content": SYSTEM_PROMPT.strip()}
        ]

    def process_input(self, user_input: str = None) -> dict:
        if user_input:
            self.conversation_history.append({"role": "user", "content": user_input})
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=self.conversation_history,
                response_format={"type": "json_object"},
                temperature=0.2
            )
            
            message_content = response.choices[0].message.content
            self.conversation_history.append({"role": "assistant", "content": message_content})
            
            return json.loads(message_content)
        except Exception as e:
            return {
                "thought": f"An error occurred while communicating with the AI model: {e}",
                "action": {
                    "type": "reply",
                    "message": f"Sir, I encountered a communication error with my cognitive servers: {e}"
                }
            }
            
    def add_system_feedback(self, execution_result: str):
        """Used to feed the output of a command back into the context."""
        feedback_msg = f"Command Execution Result:\n{execution_result}\n(Evaluate the result. If the goal is met, output a 'reply' action. If failed or more steps are needed, output the next 'powershell' or 'cmd' action.)"
        self.conversation_history.append({"role": "system", "content": feedback_msg})
