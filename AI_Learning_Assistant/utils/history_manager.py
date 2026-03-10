import json, os

FILE = "learning_history.json"

def save_history(data):
    history = []
    if os.path.exists(FILE):
        history = json.load(open(FILE))
    history.append(data)
    json.dump(history[-10:], open(FILE, "w"), indent=4)

def get_history():
    if os.path.exists(FILE):
        return json.load(open(FILE))
    return []
