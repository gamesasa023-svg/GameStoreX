from games_manager import load_db, save_db
from config import COMMISSION_PERCENT, ADMIN_IDS

def register_payment(game_idx, user_id):
    db = load_db()
    game = db["games"][game_idx]
    if game.get("price", 0) > 0:
        # احتساب نسبة المشرف
        commission = COMMISSION_PERCENT / 100 * game["price"]
        game.setdefault("pending_payment", {})[user_id] = commission
        save_db(db)
        return commission
    return 0

def confirm_payment(game_idx, user_id):
    db = load_db()
    game = db["games"][game_idx]
    if game.get("pending_payment") and user_id in game["pending_payment"]:
        game["downloads"] = game.get("downloads", 0) + 1
        del game["pending_payment"][user_id]
        save_db(db)
        return True
    return False