import json, os

FILE = "feedback.json"

def save_feedback(key):
    data = {"like": 0, "dislike": 0}
    if os.path.exists(FILE):
        data = json.load(open(FILE))
    data[key] += 1
    json.dump(data, open(FILE, "w"), indent=4)
