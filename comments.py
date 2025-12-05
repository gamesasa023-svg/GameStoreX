from games_manager import load_db, save_db

def add_comment(game_idx, comment):
    db = load_db()
    db["games"][game_idx]["comments"].append(comment)
    save_db(db)

def add_rating(game_idx, rating):
    db = load_db()
    db["games"][game_idx]["ratings"].append(rating)
    save_db(db)