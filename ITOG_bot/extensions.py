#Файл содержит исключения и класс "CurrencyConverter" с методом "get_price()"
import requests
import json

#Исключения для ошибок при вводе пользователей бота
class APIException(Exception):
    pass

class CurrencyConverter:
    currencies = {
        'доллар': 'USD',
        'евро': 'EUR',
        'рубль': 'RUB'
    }

    @staticmethod
    def get_price(base: str, quote: str, amount: str):
        # Идентичность валют
        if base == quote:
            raise APIException(f'Невозможно перевести одинаковые валюты "{base}".')

        # Правильность написания валют
        if base not in CurrencyConverter.currencies:
            raise APIException(f'Неизвестная валюта "{base}".')
        if quote not in CurrencyConverter.currencies:
            raise APIException(f'Неизвестная валюта "{quote}".')

        # Верное количество валют
        try:
            amount = float(amount)
        except ValueError:
            raise APIException(f'Некорректное количество: "{amount}"')

        # Получение курса через API
        base_ticker = CurrencyConverter.currencies[base]
        quote_ticker = CurrencyConverter.currencies[quote]

        url = f'https://v6.exchangerate-api.com/v6/526f092b25be1cf71170bd5f/latest/{base_ticker}'

        response = requests.get(url)
        if response.status_code != 200:
            raise APIException('Не удалось получить данные курсов.')

        data = response.json()
        if 'error' in data:
            raise APIException(f'Ошибка API: {data["error"]}')

        if quote_ticker not in data.get('conversion_rates', {}):
            raise APIException(f'Не удалось найти курс для {base_ticker} → {quote_ticker}.')

        rate = data['conversion_rates'][quote_ticker]
        result = rate * amount
        return result