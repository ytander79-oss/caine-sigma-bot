import random
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from telegram.request import HTTPXRequest

BOT_TOKEN = ""
PROXY_URL = "socks5://72.49.49.11:31034"

WORDS = [
    "пиздюк", "хуесос", "еблан", "пидор", "нахуйник",
    "хуйло", "пиздострадалец", "трухан", "пиздобрал", "хуеплёт",
    "пиздострадал", "хулиган", "пиздюлей", "ебобо", "хуйстан",
    "пиздоголовый", "хуйняк", "пиздолиз", "хуесосик", "пиздострой",
    "пиздозад", "хуйнюк", "пиздопизд", "хуйворон", "пиздоплюй",
    "хуйлоид", "пиздюха", "хуйняшник", "пиздояв", "хуймудак",
    "пиздопрыг", "хуйзнайка", "пиздожмот", "хуйскряга", "пиздохитрец",
    "хуепроход", "пиздошалун", "хуйсорвиголова", "пиздогорлопан", "хуйкрикун",
    "пиздобол", "хуйтрындец", "пиздобрюха", "хуйворчун", "пиздобубен",
    "хуйнудило", "пиздомямля", "хуйтюха", "пиздонедоумок", "хуйтормоз",
    "пиздовитающий", "хуйрассеян", "пиздопутан", "хуйголовотяп", "пиздорастеряш",
    "хуйгоре-мастер", "пиздокривой", "хуйнезадача", "пиздонепутёвый", "хуйбедолага",
    "пиздогоремыка", "хуйнесчастник", "пиздонеудачник", "хуйпромах", "пиздомазила",
    "хуйпромазила", "пиздолентяй", "хуйлежебока", "пиздосоня", "хуйзасоня",
    "пиздобайбак", "хуйсибарит", "бездарь"
]

PREFIXES = [
    "конкретный", "натуральный", "чистейший", "редкостный", "отборный",
    "первостатейный", "закоренелый", "записной", "патентованный", "отъявленный"
]

SUFFIXES = [
    "каких мало", "каких свет не видывал", "из всех что я встречал",
    "высшей пробы", "без преувеличения", "это точно", "и этим всё сказано",
    "и ничего с этим не поделать"
]

chat_state = {}

def get_insult():
    length = random.randint(2, 5)
    chosen = random.sample(WORDS, min(length, len(WORDS)))

    parts = ["Ты"]

    if random.random() > 0.5:
        parts.append(random.choice(PREFIXES))

    parts.extend(chosen[:3])

    if len(chosen) > 3:
        parts.append("и")
        parts.extend(chosen[3:])

    if random.random() > 0.6:
        parts.append(random.choice(SUFFIXES))

    parts.append("!")
    return " ".join(parts)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id

    if update.effective_chat.type not in ["group", "supergroup"]:
        return

    if chat_id not in chat_state:
        chat_state[chat_id] = {
            "count": 0,
            "threshold": random.randint(3, 10)
        }

    state = chat_state[chat_id]
    state["count"] += 1

    if state["count"] >= state["threshold"]:
        insult = get_insult()
        await update.message.reply_text(insult)
        state["count"] = 0
        state["threshold"] = random.randint(3, 10)

def main():
    request = HTTPXRequest(
        proxy=PROXY_URL,
        httpx_kwargs={"verify": False}
    )

    app = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .request(request)
        .get_updates_request(request)
        .build()
    )

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Бот запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()
