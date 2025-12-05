import os
from telegram import Update, InputMediaPhoto, InputMediaVideo
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from config import BOT_TOKEN, ADMIN_IDS
from keyboards import main_menu, game_menu
from games_manager import get_games, add_game, edit_game, delete_game
from comments import add_comment, add_rating
from payments import register_payment, confirm_payment

# ---------------- START ----------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎮 مرحبًا بك في GameStoreX!",
        reply_markup=main_menu()
    )

# ---------------- SHOW GAMES ----------------
async def show_games(update: Update, context: ContextTypes.DEFAULT_TYPE):
    games = get_games()
    if not games:
        return await update.message.reply_text("❌ لا يوجد ألعاب حتى الآن!")
    context.user_data["idx"] = 0
    await send_game(update, context)

async def send_game(update, context):
    games = get_games()
    idx = context.user_data.get("idx",0)
    game = games[idx]

    caption = f"🎮 الاسم: {game['name']}\n🎯 النوع: {game['category']}\n💻 المنصة: {game['platform']}\n⭐ التقييم: {sum(game['ratings'])/len(game['ratings']) if game['ratings'] else 0:.1f}\n💰 السعر: {'مجاني' if game['price']==0 else str(game['price'])+'$'}\n📥 التحميلات: {game.get('downloads',0)}\n💬 التعليقات: {len(game['comments'])}\n🔗 رابط إضافي: {game.get('link','لا يوجد')}"

    media_group = []
    for i, img in enumerate(game.get("images",[])):
        if i==0:
            media_group.append(InputMediaPhoto(media=img, caption=caption))
        else:
            media_group.append(InputMediaPhoto(media=img))
    if game.get("video"):
        media_group.append(InputMediaVideo(media=game["video"]))

    if media_group:
        await update.message.reply_media_group(media_group)
    else:
        await update.message.reply_text(caption)

    await update.message.reply_text("⬇ التفاعل ⬇",
                                    reply_markup=game_menu(is_owner=(update.message.from_user.id in ADMIN_IDS),
                                                          price=game.get("price",0),
                                                          idx=idx,
                                                          total=len(games)))

# ---------------- HANDLER TEXT ----------------
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    user_id = update.message.from_user.id
    games = get_games()
    idx = context.user_data.get("idx",0)
    game = games[idx] if games else None

    if text == "🎮 عرض الألعاب":
        return await show_games(update, context)

    if text == "⬅️ السابق" and idx>0:
        context.user_data["idx"] -= 1
        return await send_game(update, context)

    if text == "➡️ التالي" and idx<len(games)-1:
        context.user_data["idx"] +=1
        return await send_game(update, context)

    if text == "💬 تعليق" and game:
        context.user_data["comment_idx"] = idx
        return await update.message.reply_text("💬 اكتب تعليقك:")

    if "comment_idx" in context.user_data:
        add_comment(context.user_data.pop("comment_idx"), text)
        return await update.message.reply_text("✅ تم حفظ تعليقك!")

    if text == "⭐ تقييم" and game:
        context.user_data["rate_idx"] = idx
        return await update.message.reply_text("⭐ اكتب تقييم من 1 إلى 5:")

    if "rate_idx" in context.user_data:
        try:
            rating = int(text)
            if 1<=rating<=5:
                add_rating(context.user_data.pop("rate_idx"), rating)
                return await update.message.reply_text("✅ تم حفظ تقييمك!")
            else:
                return await update.message.reply_text("❌ اكتب رقم من 1 إلى 5 فقط.")
        except:
            return await update.message.reply_text("❌ اكتب رقم من 1 إلى 5 فقط.")

# ---------------- RUN ----------------
def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT | filters.PHOTO | filters.Document.ALL, handle_text))
    app.run_polling()

if __name__=="__main__":
    main()