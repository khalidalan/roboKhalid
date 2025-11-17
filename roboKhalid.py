from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

# ضع التوكن بتاع البوت هنا - استبدل هذا بالتوكين الحقيقي
TOKEN = "8548946999:AAHg_2_B_E-Al5BbWHGsM2JU3lnvUjXoBec"

# الأسئلة والأجوبة
FAQ_DATA = {
    "python_install": {
        "question": "مشكلة تثبيت بايثون",
        "answer": """الحل موجود في الفيديوهين دول:
طريقة التثبيت الصحيحة:
https://t.me/c/2956274950/17/4739
لو الأولى ما نفعت:
https://t.me/c/2956274950/17/9065"""
    },
    "library_install": {
        "question": "مكتبة بايثون لا تعمل",
        "answer": """جرّب الحلول الموجودة في الفيديوهين دول:
تثبيت بايثون بشكل صحيح:
https://t.me/c/2956274950/17/4739
الحل البديل لو الأول ما اشتغل:
https://t.me/c/2956274950/17/9065"""
    },
    "beginner": {
        "question": "ابدأ ازاي",
        "answer": """ذاكر بترتيب الجدول.
ده جدول الدفعة الخامسة اللي ماشيين عليه بكل المواعيد:
https://docs.google.com/spreadsheets/d/1BbfwqSnXOJWrNbC6nrgN2zCO6103VlE0uYurWbzOeXo/edit?gid=0#gid=0
وده فيديو يشرح المنصة وطريقة التعامل معها:
https://youtu.be/ygAh-yRzZwE
وده ملف فيه منهج الدبلومة كامل وتفاصيل الكورسات:
https://drive.google.com/file/d/1S2hM-LF1kEcZtwvnEREHSqDrIK92EUC8/view?usp=sharing"""
    },
    "lessons_not_showing": {
        "question": "مشكلة ظهور الدروس",
        "answer": """الحل هنا:
https://almdrasa.com/helpdesk/%D9%85%D8%B4%D8%A7%D9%83%D9%84-%D9%81%D9%8A-%D8%B8%D9%87%D9%88%D8%B1-%D8%A7%D9%84%D8%AF%D8%B1%D9%88%D8%B3/"""
    },
    "meetings": {
        "question": "الاجتماعات امتى؟",
        "answer": """كل التفاصيل هنا:
https://t.me/c/2956274950/3/2389"""
    },
    "how_to_study": {
        "question": "مش عارف اذاكر ازاي",
        "answer": """نصيحة مهندس احمد :

لو الفيديو سريع قلّل السرعة (0.75 أو 0.5).

اقرأ الملخص بعد كل درس واكتب ملخص بإيدك.

جرّب الكود بنفسك.

راجع مع شات جي بي تي اللي اتعلمته.

ادخل الامتحان بعد كل درس.

لو الفيديو فيه كود، ما تكتبش ورايا… افهم الأول وبعدين جرّب بنفسك.

حاول تحل بدون AI، ولو مش فاهم ارجع اسأل.

لو عندك مشكلة، اسأل هنا والمشرفين هيبعتولك فيديوهات إضافية.

لو لسه مش فاهم، ادخل اجتماع… وهتتفهم 10 مرات لحد ما تستوعب.

في أطفال 11 سنة خلصوا الدبلومة وبقوا يشرفوا على أهاليهم فيها.

أول دورة سريعة شوية، لكن بعدها السرعة بتقل.

لو عندك 3 ساعات يوميًا وبتعرف تستخدم الكمبيوتر… هتنجح بإذن الله.

لو دفعت قسط وجربت ولقيت الموضوع مش مناسب، تقدر توقف الأقساط وتنسحب بدون التزام.

اتعلم عن نفسك أكبر قدر خلال الرحلة… وربنا يوفقكم جميعًا."""
    },
    "replit_interface": {
        "question": "واجهة ريبليت اتغيرت؟",
        "answer": """فيديو شرح الواجهة الجديدة:
https://t.me/c/2956274950/17/2755"""
    },
    "upload_challenges": {
        "question": "ارفع التحديات ازاي؟",
        "answer": """فيديو شرح رفع التسليم:
https://t.me/c/2956274950/17/4321"""
    },
    "cmd_problem": {
        "question": "عندي مشكلة في الـ CMD",
        "answer": """الحل هنا:
https://t.me/c/2956274950/17/8534"""
    },
    "exclusion_time": {
        "question": "الإقصاء امتى ؟",
        "answer": """لما يتم الإعلان عنه هتلاقيه في Topic مسار أسس البرمجة و Open Discussion في رسالة مثبتة."""
    },
    "what_is_exclusion": {
        "question": "يعني ايه إقصاء؟",
        "answer": """لو ما سلّمتش المشاريع المطلوبة قبل الموعد المحدد:
بيتم إقصاؤك من الجوائز والأوائل… لكن تقدر تكمل دراسة المواد عادي."""
    },
    "payment_problem": {
        "question": "مش عارف ادفع القسط",
        "answer": """تواصل مع الدعم (8 ص إلى 4 م):

رقم واتساب:
01000240033

الإيميل:
support@almdrasa.com"""
    },
    "content_disappeared": {
        "question": "المحتوى مش في حسابي",
        "answer": """ده بيحصل تلقائي لو ما دفعتش القسط.
لو دفعت ولسّه المحتوى مش ظاهر:

اتواصل مع الدعم:

واتساب:
01000240033

الإيميل:
support@almdrasa.com"""
    },
    "schedule": {
        "question": "فين الجدول ؟",
        "answer": """https://docs.google.com/spreadsheets/d/1BbfwqSnXOJWrNbC6nrgN2zCO6103VlE0uYurWbzOeXo/edit?gid=0#gid=0

جدولكم يا شباب 👆🏻👆🏻👆🏻"""
    }
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """عرض القائمة الرئيسية للأسئلة الشائعة"""
    keyboard = []

    # إنشاء أزرار من الأسئلة (زرين في كل صف)
    questions_list = list(FAQ_DATA.items())
    for i in range(0, len(questions_list), 2):
        row = []
        for j in range(i, min(i + 2, len(questions_list))):
            key, data = questions_list[j]
            row.append(InlineKeyboardButton(
                data["question"], 
                callback_data=key
            ))
        keyboard.append(row)

    reply_markup = InlineKeyboardMarkup(keyboard)

    welcome_text = """🎓 أهلاً بك في بوت الأسئلة الشائعة!

اختر السؤال اللي محتاج تعرف إجابته من القائمة:"""

    if update.message:
        await update.message.reply_text(welcome_text, reply_markup=reply_markup)
    else:
        await update.callback_query.message.reply_text(welcome_text, reply_markup=reply_markup)

async def handle_text_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """التعامل مع الرسائل النصية من المستخدم"""
    keyboard = [
        [InlineKeyboardButton("📋 عرض الأسئلة الشائعة", callback_data="back_to_menu")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    message_text = """عذراً، لم أتمكن من فهم سؤالك أو طلبك 🤖

🔹 استخدم قائمة الأسئلة الشائعة للحصول على الحل مباشرة.
🔹 إذا لم تجد سؤالك ضمن القائمة يمكنك أن تسأل المشرفين في الجروب"""

    await update.message.reply_text(message_text, reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """التعامل مع ضغط الأزرار"""
    query = update.callback_query
    await query.answer()

    # الحصول على البيانات المرتبطة بالزر
    faq_key = query.data

    if faq_key == "back_to_menu":
        # الرجوع للقائمة الرئيسية
        keyboard = []
        questions_list = list(FAQ_DATA.items())
        for i in range(0, len(questions_list), 2):
            row = []
            for j in range(i, min(i + 2, len(questions_list))):
                key, data = questions_list[j]
                row.append(InlineKeyboardButton(
                    data["question"], 
                    callback_data=key
                ))
            keyboard.append(row)

        reply_markup = InlineKeyboardMarkup(keyboard)
        welcome_text = """🎓 أهلاً بك في بوت الأسئلة الشائعة!

اختر السؤال اللي محتاج تعرف إجابته من القائمة:"""

        await query.edit_message_text(welcome_text, reply_markup=reply_markup)
        return

    if faq_key in FAQ_DATA:
        # عرض الإجابة مع زر الرجوع
        answer = FAQ_DATA[faq_key]["answer"]

        keyboard = [
            [InlineKeyboardButton("🔙 رجوع للقائمة", callback_data="back_to_menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await query.edit_message_text(
            text=answer,
            reply_markup=reply_markup,
            disable_web_page_preview=True
        )

def main():
    """تشغيل البوت"""
    # إنشاء التطبيق
    application = Application.builder().token(TOKEN).build()

    # إضافة معالجات الأوامر
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))

    # إضافة معالج للرسائل النصية (يجب أن يكون الأخير)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text_message))

    # تشغيل البوت
    print("✅ البوت شغال الآن...")
    application.run_polling()

if __name__ == '__main__':
    main()