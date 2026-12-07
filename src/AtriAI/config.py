from pathlib import Path

#load in secrets.properties
SECRETS_FILE = Path(__file__).resolve().parents[2] / "secrets.properties"

def _load_secrets(path):
    values = {}
    if not path.is_file():
        return values
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith(("#", "!")) or "=" not in line:
            continue
        key, _, value = line.partition("=")
        values[key.strip()] = value.strip().strip('"')
    return values

_secrets = _load_secrets(SECRETS_FILE)

def _require(key):
    value = _secrets.get(key, "")
    if not value:
        raise RuntimeError(f"Missing '{key}' in {SECRETS_FILE}")
    return value


# Setting configurations for AtriAI
MAX_TOKENS = 1024
CONTEXT_WINDOW = 2048

# Setting App configurations
WINDOWED_MODE = True
EXECUTE_ON_STARTUP = False

# LLAMA Server Config
LLAMA_SERVER_PATH = _require("LLAMA_SERVER_PATH")
LLAMA_SERVER_PORT = 8080
AI_MODEL_PATH = _require("AI_MODEL_PATH")