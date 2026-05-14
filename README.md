# KinoNova Telegram Mini App

Bitta faylli streaming mini app va uni Telegram'da ochib beradigan bot.

## Fayllar

- `index.html` - HTML, CSS va vanilla JavaScript bitta faylda. Qidiruv, filter, favorites, continue watching va HTML5 player ishlaydi.
- `bot.py` - tashqi Python paketlarsiz Telegram bot. `/start` yoki `/app` yuborilganda WebApp tugmasini chiqaradi.

## Ishga tushirish

1. `index.html` faylini public `https://` hostingga joylang.
   Telegram WebApp tugmasi local `file://` yoki oddiy `http://` manzilni qabul qilmaydi.

2. Bot token va mini app URL ni environment variable qilib bering:

```powershell
$env:BOT_TOKEN="123456:ABC..."
$env:WEBAPP_URL="https://your-domain.example/index.html"
python bot.py
```

3. Telegram'da botga `/start` yoki `/app` yuboring.

## Local ko'rish

```powershell
python -m http.server 8080
```

Keyin brauzerda `http://localhost:8080/index.html` oching. Telegram ichida ishlatish uchun baribir public `https://` URL kerak.
