from telegram import ReplyKeyboardMarkup

def main_menu():
    return ReplyKeyboardMarkup([
        ["🎮 عرض الألعاب", "➕ نشر لعبة"],
        ["💳 الدفع للمشرف"]
    ], resize_keyboard=True)

def game_menu(is_owner=False, price=0, idx=0, total=1):
    buttons = [["⭐ تقييم", "💬 تعليق"]]
    if is_owner:
        buttons.append(["✏️ تعديل", "🗑️ حذف"])
    if price > 0:
        buttons.append(["💳 شراء اللعبة"])
    else:
        buttons.append(["⬇ تحميل اللعبة"])
    nav = []
    if idx > 0: nav.append("⬅️ السابق")
    if idx < total - 1: nav.append("➡️ التالي")
    if nav: buttons.append(nav)
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)

def payment_methods():
    return ReplyKeyboardMarkup([
        ["💰 Payeer", "🪙 Binance"],
        ["💵 Perfect Money", "📱 Vodafone Cash"],
        ["🌐 PayPal", ["⬅️ رجوع"]]
    ], resize_keyboard=True)

def confirm_payment():
    return ReplyKeyboardMarkup([
        ["✔️ تأكيد الدفع", "❌ رفض الدفع"]
    ], resize_keyboard=True)