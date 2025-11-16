from telebot import TeleBot
import config
from extensions import CurrencyConverter, APIException

bot = TeleBot(config.TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_help(message):
    text = (
        "Чтобы узнать курс, отправьте сообщение в формате:\n"
        "<имя валюты> <имя валюты, в которую перевести> <количество>\n\n"
        "Пример: евро доллар 10\n\n"
        "Доступные валюты: доллар, евро, рубль"
    )
    bot.reply_to(message, text)

@bot.message_handler(commands=['values'])
def send_values(message):
    currencies = ', '.join(CurrencyConverter.currencies.keys())
    text = f"Доступные валюты:\n{currencies}"
    bot.reply_to(message, text)

@bot.message_handler(content_types=['text'])
def convert(message):
    # Игнорируем команды (начинаются с /)
    if message.text.startswith('/'):
        return

    try:
        parts = message.text.split()
        if len(parts) != 3:
            raise APIException("Неверный формат. Нужно 3 слова: <валюта1> <валюта2> <количество>")

        base, quote, amount = parts
        base = base.lower()
        quote = quote.lower()

        result = CurrencyConverter.get_price(base, quote, amount)
        reply = f"{amount} {base} = {result:.4f} {quote}"
        bot.send_message(message.chat.id, reply)

    except APIException as e:
        bot.reply_to(message, f"Ошибка пользователя:\n{e}")
    except Exception as e:
        bot.reply_to(message, f"Неизвестная ошибка:\n{e}")

if __name__ == '__main__':
    bot.polling(none_stop=True)

    #файл config содержит только ТОКЕН, который не безопасно выкладывать на GIT