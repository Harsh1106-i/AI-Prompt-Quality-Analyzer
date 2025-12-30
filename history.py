import json
from datetime import datetime

FILE_NAME = "prompt_history.json"

def save_history(prompt, score, improved):
    try:
        with open(FILE_NAME, "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append({
        "prompt": prompt,
        "score": score,
        "improved_prompt": improved,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

def view_history():
    try:
        with open(FILE_NAME, "r") as f:
            data = json.load(f)
            if not data:
                print("\nNo history found.")
                return
            for item in data:
                print(f"\nTime: {item['time']}")
                print(f"Prompt: {item['prompt']}")
                print(f"Score: {item['score']}")
    except:
        print("\nNo history file found.")
