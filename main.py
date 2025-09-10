import logging
import os

from dotenv import load_dotenv
from telegram.ext import CommandHandler, Filters, MessageHandler, Updater

zodiacs_predictions = {
    "овен": "Сегодня день для решительных действий! Вас ждёт успех.",
    "телец": "Проведите день спокойно, подумайте о будущем. Хороший день для планирования.",
    "близнецы": "Будьте осторожны с новыми знакомыми, не все они искренни.",
    "рак": "Сегодня удачный день для улучшения отношений с близкими.",
    "лев": "Постарайтесь избежать конфликтов на работе, они могут затянуться.",
    "дева": "Сегодня удачный день для финансовых вложений и покупок.",
    "весы": "Возможно, вам придется принять важное решение, доверьтесь интуиции.",
    "скорпион": "Не бойтесь рисковать сегодня, это принесет свои плоды.",
    "стрелец": "Сегодня отличный день для путешествий и новых впечатлений.",
    "козерог": "Уделите внимание здоровью, не перегружайте себя на работе.",
    "водолей": "Вы найдете решение проблемы, которая давно вас беспокоит.",
    "рыбы": "Сегодня вас ждет приятный сюрприз от близкого человека.",
}


def start(update, context):
    context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="Привет! Я могу предсказать твою судьбу по знаку зодиака. Напиши свой знак!",
    )


def zodiac_prediction(update, context):
    text = update.message.text.lower()
    context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=f"Твое предсказание для зз {text}: {zodiacs_predictions.get(text)}",
    )


def incomprehensible_zodiac(update, context):
    context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=f"Я не понимаю этот знак, Пожалуйста, введи правильный зз)",
    )


def handle_message(update, context):
    text = update.message.text.lower()
    if text in zodiacs_predictions.keys():
        zodiac_prediction(update, context)
    else:
        incomprehensible_zodiac(update, context)


def main():
    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=logging.INFO,
    )

    load_dotenv()
    token = os.getenv("TOKEN")
    updater = Updater(token=token, use_context=True)
    dispatcher = updater.dispatcher

    start_handler = CommandHandler("start", start)
    message_handler = MessageHandler(Filters.text, handle_message)

    dispatcher.add_handler(start_handler)
    dispatcher.add_handler(message_handler)

    updater.start_polling()


if __name__ == "__main__":
    main()