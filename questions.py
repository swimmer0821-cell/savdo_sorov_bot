# Тексты анкеты Savdo Daftar.
# Вопросы — на узбекском (агент читает их продавцу), служебные сообщения для владельца — на русском.

INTRO = (
    "📝 <b>Yangi so'rovnoma</b>\n\n"
    "Sotuvchiga ayting:\n"
    "<i>«Assalomu alaykum! Biz savdogarlar uchun Telegram-bot tayyorlayapmiz. "
    "2 daqiqa vaqtingizni olsam bo'ladimi?»</i>\n\n"
    "Do'kon nomini yozing:"
)
ASK_NAME = "Sotuvchining ismi:"
ASK_PHONE = "Sotuvchining telefon raqami (masalan: 90 123 45 67):"
BAD_PHONE = "⚠️ Raqam noto'g'ri. 9 ta raqam yozing, masalan: 90 123 45 67 — yoki «O'tkazib yuborish» tugmasini bosing."

Q1 = "1️⃣ Qarzlar, buyurtmalar va tovar qoldig'ini hozir qanday hisoblaysiz?"
Q1_OPTIONS = {"daftar": "📒 Daftarda", "excel": "📊 Excelda", "dastur": "💻 Dasturda"}
ASK_PROGRAM = "Qaysi dasturda? Nomini yozing:"

Q2 = (
    "2️⃣ Hisob-kitobda sizga eng ko'p nima qiyinchilik tug'diradi?\n"
    "<i>Bir nechtasini belgilash mumkin, keyin «Tayyor ✅» ni bosing.</i>"
)
Q2_OPTIONS = {
    "qarz_eslash": "Kim qancha qarzdorligini eslab qolish",
    "qarz_undirish": "Qarzni o'z vaqtida undirish",
    "tovar_tugashi": "Qaysi tovar tugaganini bilish",
    "buyurtma": "Buyurtmalarni yozish va adashtirmaslik",
    "foyda": "Kunlik savdo va foydani hisoblash",
    "boshqa": "Boshqa",
}
ASK_OTHER = "Boshqa qanday qiyinchilik? Qisqa yozing:"
Q2_EMPTY = "Kamida bittasini belgilang."

Q3 = "3️⃣ Qarzni unutib qo'ygan yoki yo'qotgan holatlar bo'lganmi?"
Q3_OPTIONS = {"tez": "Ha, tez-tez", "bazan": "Ba'zan", "yoq": "Yo'q"}

Q4 = "4️⃣ Telegramdan har kuni foydalanasizmi?"
Q4_OPTIONS = {"ha": "Ha", "yoq": "Yo'q"}

Q5 = (
    "5️⃣ Sotuvchiga o'qib bering:\n\n"
    "<i>«Tasavvur qiling: Telegramdagi bot\n"
    "– kim qancha qarzdorligini saqlaydi va qarzni o'zi eslatadi,\n"
    "– tovar tugashidan oldin xabar beradi,\n"
    "– kun oxirida savdo va foydani ko'rsatadi.\n"
    "Daftar kerak emas, hammasi telefoningizda.\n"
    "Sizga shunday bot kerakmi?»</i>"
)
Q5_OPTIONS = {"juda": "Ha, juda kerak", "balki": "Balki", "kerak_emas": "Kerak emas"}

Q6 = "6️⃣ Bunday bot uchun oyiga qancha to'lashga tayyorsiz?"
Q6_OPTIONS = {
    "bepul": "Faqat bepul bo'lsa",
    "50": "50 ming so'mgacha",
    "50_150": "50–150 ming so'm",
    "150": "150 ming so'mdan ko'p",
}

Q7 = "7️⃣ Botni 2 hafta bepul sinab ko'rasizmi?"
Q7_OPTIONS = {"ha": "Ha", "yoq": "Yo'q"}

THANKS_HINT = "Sotuvchiga ayting: <i>«Rahmat! Bot tayyor bo'lganda Telegramda yozamiz.»</i>"

# Короткие русские подписи для Excel и уведомлений владельцу
RU = {
    "q1": {"daftar": "Тетрадь", "excel": "Excel", "dastur": "Программа"},
    "q2": {
        "qarz_eslash": "Помнить, кто сколько должен",
        "qarz_undirish": "Вовремя забрать долг",
        "tovar_tugashi": "Знать, что закончилось",
        "buyurtma": "Записывать заказы",
        "foyda": "Считать выручку и прибыль",
        "boshqa": "Другое",
    },
    "q3": {"tez": "Часто", "bazan": "Иногда", "yoq": "Нет"},
    "q4": {"ha": "Да", "yoq": "Нет"},
    "q5": {"juda": "Да, очень нужен", "balki": "Возможно", "kerak_emas": "Не нужен"},
    "q6": {"bepul": "Только бесплатно", "50": "До 50 тыс.", "50_150": "50–150 тыс.", "150": "Больше 150 тыс."},
    "q7": {"ha": "Да", "yoq": "Нет"},
}
