import requests

BOT_TOKEN = "8563546413:AAGqo1gGWnT3VCvfeK_Pcb8jNAoeFgfjZaI"
CHAT_ID = "6426971041"

def send_telegram_alert(image_path, message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"

    with open(image_path, "rb") as img:
        response = requests.post(
            url,
            data={
                "chat_id": CHAT_ID,
                "caption": message
            },
            files={
                "photo": img
            }
        )

    if response.status_code != 200:
        print("❌ Error enviando alerta Telegram:", response.text)
    else:
        print("✅ Alerta Telegram enviada")