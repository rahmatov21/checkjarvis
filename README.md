# Jarvis AI Terminal Assistant

A localized, terminal-based AI assistant built in Python. Jarvis leverages OpenAI's LLMs to translate natural language commands into Windows CMD and PowerShell commands, acting as an autonomous terminal administrator.

## Features
- **Administrator Privileges**: Automatically requests elevation upon startup.
- **Natural Language Translation**: "Delete my temp files" -> `Remove-Item $env:TEMP\*...`
- **Contextual Awareness**: Feeds command outputs back to the AI.
- **Continuous Loop**: Keeps running until you tell it to shut down.

## Setup Requirements

1. **Python 3.8+**
2. **OpenAI API Key**

## Installation

1. Navigate to the project directory:
   ```bash
   cd path\to\jarvisagain
   ```
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file in the root directory (or run the app and it will prompt you) and add your OpenAI API Key:
   ```
   OPENAI_API_KEY=your_key_here
   ```

## Usage

Run the main script:
```bash
python src\main.py
```

1. Accept the UAC prompt to allow Administrator privileges.
2. A new terminal window will open with Jarvis ready to assist.
3. Start typing your commands!

### Example Commands:
- "Open calculator"
- "List all files in my Downloads folder"
- "What is the current system time?"
- "Turn off the wifi" (if supported by your network adapters)
- "Create a text file on my desktop saying Hello World"

*Disclaimer: This tool possesses full administrative access to your system. Please use with caution as it can delete vital system files if instructed to.*
