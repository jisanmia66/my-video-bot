import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# রেন্ডার পোর্টের সমস্যা সমাধানের জন্য
class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is Running Perfectly!")

def run_dummy_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(('0.0.0.0', port), SimpleHandler)
    server.serve_forever()

# আপনার তথ্য
TOKEN = '8775617363:AAHRI-Mjze7F41vxs32Bj_2lXU5ym_b37Ro' 
CHANNEL_ID = -1003861152442 

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.args:
        msg_id = context.args[0]
        try:
            await context.bot.copy_message(
                chat_id=update.effective_chat.id,
                from_chat_id=CHANNEL_ID,
                message_id=int(msg_id)
            )
        except:
            await update.message.reply_text("ভিডিওটি পাওয়া যায়নি।")
    else:
        await update.message.reply_text("ভিডিও দেখতে লিঙ্কে ক্লিক করুন।")

if __name__ == '__main__':
    threading.Thread(target=run_dummy_server, daemon=True).start()
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()
