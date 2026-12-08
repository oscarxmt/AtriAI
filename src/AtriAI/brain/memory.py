import os
import json
from pathlib import Path

# Get the localappdata folder and folder for atri :)
LOCALAPPDATA = os.getenv("LOCALAPPDATA") or Path.home() / "AppData" / "Local"
ATRI_LOCALAPPDATA_PATH = Path(LOCALAPPDATA) / "AtriAI"

# anddd the memory file for atri
JSON_MEMORY_PATH = ATRI_LOCALAPPDATA_PATH / "memory.json"


class AtriMemory:
    def __init__(self):
        self.memory_file = JSON_MEMORY_PATH

        # Create the folder if it doesn't exist
        self.memory_file.parent.mkdir(parents=True, exist_ok=True)
        self.memories = self.load()

    # Add a new memory :3
    def add_memory(self, memory):
        memory = memory.strip()

        # making sure we dont add empty memories or copies!
        if not memory or memory in self.memories:
            return

        self.memories.append(memory)
        self.save()

    # Get all stored memories
    def get_memories(self):
        return self.memories

    # Remove a specific memory
    def remove_memory(self, memory):
        if memory in self.memories:
            self.memories.remove(memory)
            self.save()

    # Save memories to json file in 
    def save(self):
        with open(self.memory_file, "w", encoding="utf-8") as file:
            json.dump(self.memories, file, indent=4, ensure_ascii=False)

    # Load existing memories
    def load(self):
        if not self.memory_file.exists():
            return []

        try:
            with open(self.memory_file, "r", encoding="utf-8") as file:
                data = json.load(file)

            return data if isinstance(data, list) else []

        except (json.JSONDecodeError, OSError) as error:
            print(f"[Memory] Could not load memories: {error}")
            return []