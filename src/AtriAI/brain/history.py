# This will save the chats with the model 
import json
from pathlib import Path


class ConversationHistory:
    def __init__(self): # using local appdata to save history in a json file! :3
        self.history_file = (Path.home() / "AppData" / "Local" /"AtriAI" / "history.json")

        # Create the folder if it doesnt exist!
        self.history_file.parent.mkdir(parents=True, exist_ok=True)
        self.messages = self.load()

    # adding the message to the json file!
    def add_message(self, role, content):
        self.messages.append({
            "role": role,
            "content": content
        })
        self.save()
    # this can be used for the future stuff!!
    def get_messages(self):
        return self.messages


    # here we are actually writing the data to the files
    def save(self):
        with open(self.history_file, "w", encoding="utf-8") as file:
            json.dump(
                self.messages,
                file,
                indent=4,
                ensure_ascii=False
            )

    # here we can access the data from the file and load it into the program
    def load(self):
        if self.history_file.exists():
            with open(self.history_file, "r", encoding="utf-8") as file:
                return json.load(file)

        return []
    # and then thats it :3
    def clear(self):
        self.messages = []
        self.save()
