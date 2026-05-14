import json
import os
import sys
import time
import urllib.parse
import urllib.request


TOKEN = os.getenv("BOT_TOKEN", "8658240850:AAGj4gDgMlvqqzJxW2oNh5q7VlXnyXbCkMI").strip()
WEBAPP_URL = os.getenv("WEBAPP_URL", "").strip()
API = f"https://api.telegram.org/bot{TOKEN}"


def api(method, payload=None):
    data = json.dumps(payload or {}).encode("utf-8")
    req = urllib.request.Request(
        f"{API}/{method}",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=35) as response:
        body = response.read().decode("utf-8")
    result = json.loads(body)
    if not result.get("ok"):
        raise RuntimeError(result)
    return result["result"]


def send_home(chat_id, first_name="do'stim"):
    keyboard = {
        "inline_keyboard": [
            [
                {
                    "text": "KinoNova Mini App ochish",
                    "web_app": {"url": WEBAPP_URL},
                }
            ],
            [
                {"text": "Qidirish", "callback_data": "search"},
                {"text": "Trending", "callback_data": "trending"},
            ],
        ]
    }
    text = (
        f"Salom, {first_name}! KinoNova tayyor.\n\n"
        "Mini App ichida kino kartalari, qidiruv, filterlar, HTML5 player, "
        "sevimlilar va continue watching ishlaydi."
    )
    api(
        "sendMessage",
        {
            "chat_id": chat_id,
            "text": text,
            "reply_markup": keyboard,
        },
    )


def answer_callback(callback_query):
    query_id = callback_query["id"]
    data = callback_query.get("data", "")
    if data == "search":
        text = "Qidiruv Mini App ichida real-time ishlaydi. Tugmani bosib ilovani oching."
    elif data == "trending":
        text = "Trending bo'limi Mini App bosh sahifasida tayyor."
    else:
        text = "KinoNova Mini Appni oching."
    api("answerCallbackQuery", {"callback_query_id": query_id, "text": text, "show_alert": False})


def handle_update(update):
    if "message" in update:
        message = update["message"]
        chat_id = message["chat"]["id"]
        user = message.get("from", {})
        text = message.get("text", "")
        if text.startswith("/start") or text.startswith("/app"):
            send_home(chat_id, user.get("first_name", "do'stim"))
        else:
            api(
                "sendMessage",
                {
                    "chat_id": chat_id,
                    "text": "Kino ko'rish uchun /app yuboring.",
                },
            )
    elif "callback_query" in update:
        answer_callback(update["callback_query"])


def main():
    if not TOKEN:
        print("BOT_TOKEN environment variable kerak.", file=sys.stderr)
        sys.exit(1)
    if not WEBAPP_URL.startswith("https://"):
        print("WEBAPP_URL public https manzil bo'lishi kerak.", file=sys.stderr)
        sys.exit(1)

    offset = 0
    print("KinoNova bot started.")
    while True:
        try:
            params = urllib.parse.urlencode({"timeout": 30, "offset": offset}).encode("utf-8")
            req = urllib.request.Request(f"{API}/getUpdates", data=params, method="POST")
            with urllib.request.urlopen(req, timeout=40) as response:
                updates = json.loads(response.read().decode("utf-8"))["result"]
            for update in updates:
                offset = update["update_id"] + 1
                handle_update(update)
        except KeyboardInterrupt:
            print("Stopped.")
            break
        except Exception as exc:
            print(f"Error: {exc}", file=sys.stderr)
            time.sleep(3)


if __name__ == "__main__":
    main()
