import json
import os

DB_FILE = "storage.json"

def load_db():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w") as f:
            json.dump({"games": [], "users": {}}, f)
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_game(game_data):
    db = load_db()
    db["games"].append(game_data)
    save_db(db)

def edit_game(idx, new_data):
    db = load_db()
    db["games"][idx] = new_data
    save_db(db)

def delete_game(idx):
    db = load_db()
    if idx < len(db["games"]):
        db["games"].pop(idx)
        save_db(db)

def get_games():
    db = load_db()
    return db["games"]