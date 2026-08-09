import telebot
from telebot import apihelper

BOT_TOKEN = "8561778598:AAGliPkTEzpWaVDVOS0HKhDs79z16Lkk5HQ"

# Раскомментируйте и заполните, если Telegram заблокирован в вашей стране
# apihelper.proxy = {'https': 'socks5://логин:пароль@ip:порт'}

apihelper.proxy = {
    'https': 'socks5://5.230.201.154:1080'
}

bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(commands=['start'])
def cmd_start(message):
    text = (
        "⚡ <b>UPTIME CHECKER</b> ⚡\n"
        "\n"
        "🌐 Инструмент для проверки доступности сайтов.\n"
        "\n"
        "📋 Доступные команды:\n"
        "• /start — главное меню\n"
        "• /help — туториал по использованию\n"
    )
    bot.send_message(message.chat.id, text, parse_mode="HTML")


@bot.message_handler(commands=['help'])
def cmd_help(message):
    # Часть 1: Установка и описание
    part1 = (
        "📖 <b>Туториал по Uptime Checker</b>\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "\n"
        "📌 <b>Что делает скрипт?</b>\n"
        "Проверяет, работает ли сайт и как быстро он отвечает.\n"
        "\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "\n"
        "📁 <b>Шаг 1 — Установка</b>\n"
        "Убедитесь, что установлен Python 3.\n"
        "Затем установите библиотеку requests:\n"
        "\n"
        "<code>pip install requests</code>\n"
        "\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "\n"
        "📝 <b>Шаг 2 — Создайте файл</b>\n"
        "Создайте файл <code>check.py</code> и вставьте в него код ниже 👇"
    )

    # Часть 2: Код скрипта
    part2 = (
        "<code>"
        "import requests\n"
        "\n"
        "def check_site(url):\n"
        "    if not url.startswith('http'):\n"
        "        url = 'http://' + url\n"
        "    try:\n"
        "        headers = {'User-Agent': 'Mozilla/5.0'}\n"
        "        response = requests.get(\n"
        "            url,\n"
        "            timeout=10,\n"
        "            allow_redirects=True,\n"
        "            headers=headers\n"
        "        )\n"
        "        if response.status_code &lt; 400:\n"
        "            elapsed = response.elapsed.total_seconds()\n"
        "            return True, elapsed\n"
        "        else:\n"
        "            return False, None\n"
        "    except requests.exceptions.RequestException:\n"
        "        return False, None\n"
        "\n"
        "\n"
        "# Список сайтов для проверки\n"
        "urls = [\n"
        '    "https://www.google.com",\n'
        '    "https://github.com",\n'
        '    "https://не-существующий-сайт.com"\n'
        "]\n"
        "\n"
        "for site in urls:\n"
        "    is_up, elapsed = check_site(site)\n"
        "    if is_up:\n"
        "        print(f'[OK]   {site}')\n"
        "        print(f'       Ответ за {elapsed:.3f} сек')\n"
        "    else:\n"
        "        print(f'[FAIL] {site} — недоступен')\n"
        "</code>"
    )

    # Часть 3: Запуск и советы
    part3 = (
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "\n"
        "🚀 <b>Шаг 3 — Запуск</b>\n"
        "Откройте терминал в папке с файлом и выполните:\n"
        "\n"
        "<code>python check.py</code>\n"
        "\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "\n"
        "📊 <b>Пример вывода:</b>\n"
        "<code>"
        "[OK]   https://google.com\n"
        "       Ответ за 0.187 сек\n"
        "[OK]   https://github.com\n"
        "       Ответ за 0.312 сек\n"
        "[FAIL] https://не-существующий-сайт.com — недоступен"
        "</code>\n"
        "\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "\n"
        "💡 <b>Советы:</b>\n"
        "• Добавляйте любые сайты в список <code>urls</code>\n"
        "• Скрипт сам добавит <code>http://</code>, если вы его не указали\n"
        "• Таймаут 10 сек можно изменить в строке <code>timeout=10</code>\n"
        "• Код <b>&lt; 400</b> = сайт работает (200 OK, 301 редирект и т.д.)\n"
        "• Код <b>≥ 400</b> = проблема (404 не найден, 500 ошибка сервера)\n"
    )

    # Отправляем три сообщения, чтобы не превысить лимит Telegram (4096 символов)
    bot.send_message(message.chat.id, part1, parse_mode="HTML")
    bot.send_message(message.chat.id, part2, parse_mode="HTML")
    bot.send_message(message.chat.id, part3, parse_mode="HTML")


# Обработка неизвестных команд
@bot.message_handler(func=lambda message: True)
def unknown_message(message):
    text = (
        "❓ Неизвестная команда.\n"
        "\n"
        "Используйте:\n"
        "• /start — главное меню\n"
        "• /help — туториал"
    )
    bot.send_message(message.chat.id, text)


print("✅ Бот запущен и ожидает сообщений...")
bot.infinity_polling()
