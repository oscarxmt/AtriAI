# ya gotta run it with venv
# sun we gotta add this to the readme file


# adding venv to the actual file
# python -m venv .venv

# run it venv: .venv\Scripts\Activate.ps1

# pip install -r requirements.txt

# install the actual project (basically just this nosense we writing here OWWW MY HEAD HURT)

# pip install -e .

# with in venv do this to run.  python src/AtriAI/main.py


# also for your api key made a .env file in the root of the project and add this line to it.  API_KEY=your_api_key_here

import sys
from dotenv import load_dotenv
#load_dotenv()  Load environment variables from .env file im too scared too keep this uncommeted
from AtriAI.avatar.window import AtriWindow
import subprocess
import os


from AtriAI.config import LLAMA_SERVER_PATH, LLAMA_SERVER_PORT, AI_MODEL_PATH

# Confirmed it works yet :3
def run_llama_server():
    if os.path.exists(LLAMA_SERVER_PATH):
        subprocess.run(f"cmd /C start /B {LLAMA_SERVER_PATH} -m {AI_MODEL_PATH} --host 127.0.0.1 --port {LLAMA_SERVER_PORT}", shell=True) # command for running llama server :3
    else:
        print("[!] Llama server executable not found. Please check the LLAMA_SERVER_PATH in config.py. If you dont have it you can download it from here: https://github.com/ggml-org/llama.cpp/releases")
        print("[+] EXITING PROGRAM :3")
        sys.exit()

if __name__ == "__main__":
    run_llama_server()
    AtriWindow().run()