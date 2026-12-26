# Low-level-language-AI

# Python AI Assistant & Calculator

## About the Project
This is an interactive, voice-enabled Artificial Intelligence program built using **Python**. The core logic relies on `if`, `elif`, and `else` conditional statements along with `while` loops to understand user commands and provide accurate responses. It also uses Python's `win32com` library to give the AI a voice so it can speak back to the user.

## Features
* **Voice Output:** Uses the `win32com` library to speak responses out loud.
* **Smart Information System:** Provides relevant answers based on pre-programmed information in response to user queries.
* **Built-in Calculator:** Simply typing `"Calculator"` activates the calculator mode, allowing you to perform basic mathematical operations.
* **Easily Expandable:** You can easily add more knowledge and custom commands by adding new `elif` blocks to the code.
* **Simple Exit Controls:** Type `"Stop"` to exit the calculator mode, and `"Bye"` to completely shut down the AI assistant.

## How to Run
1. Make sure **Python** is installed on your Windows system.
2. To enable the AI's voice feature, install the `pywin32` package (which provides the `win32com` library) by running this command in your terminal or command prompt:
   ```bash
   pip install pywin32
