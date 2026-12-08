import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

PROJECTS = [
    "1 - قانون مور وطاقة الخوادم",
    "2 - الحوسبة الطرفية والمدن الذكية",
    "3 - التسلسل الهرمي AI, ML, DL, GenAI",
    "4 - المراجعة البشرية وهلوسة AI",
    "5 - تنوع البيانات والتحيز",
    "6 - التشفير والمصادقة HTTPS/TLS",
    "7 - الصلاحيات الأقل وحماية الملفات",
    "8 - عزل الجهاز المصاب",
    "9 - الهيكلية ثلاثية الطبقات",
    "10 - تصميم تجربة المستخدم UX/UI"
]
IDEAS_P1 = [
    "فكرة 1: تطور المعالجات",
    "فكرة 2: التحديات الفيزيائية",
    "فكرة 3: نمو الطلب على الخدمات",
    "فكرة 4: مقارنة خوادم 2010 والحديثة",
    "فكرة 5: دور GPU/TPU"
]
FILES = {"فكرة 1: تطور المعالجات": "files/p1_i1.txt"}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["برمجة"], ["تاريخ"], ["عربي"], ["انجليزي"]]
    await update.message.reply_text("🔥 اهلا بيك\nاختار المادة:", reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True))

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == "برمجة":
        keyboard = [[p] for p in PROJECTS]
        await update.message.reply_text("اختار المشروع الرئيسي:", reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True))
    elif text == "1 - قانون مور وطاقة الخوادم":
        keyboard = [[i] for i in IDEAS_P1]
        await update.message.reply_text("اختار الفكرة الفرعية:", reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True))
    elif text in IDEAS_P1:
        if text in FILES and os.path.exists(FILES[text]):
            await update.message.reply_text("ثانية واحدة، بجهزلك الملف... ⏳")
            with open(FILES[text], "rb") as f:
                await update.message.reply_document(document=f, filename="p1_i1.txt", caption="ده بحثك يا بطل، بالتوفيق ❤️")
        else:
            await update.message.reply_text(f"لسه بنجهز {text}")
    elif text in PROJECTS:
        await update.message.reply_text("لسه بنجهز المشروع ده، خلصنا المشروع 1 الأول")
    else:
        await update.message.reply_text("دوس /start واختار من القايمة")

def main():
    token = os.environ.get("TOKEN")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("البوت شغال...")
    app.run_polling()
if __name__ == "__main__":
    main()
