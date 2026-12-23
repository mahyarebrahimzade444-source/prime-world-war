
import json
import time
import urllib.request
import urllib.error

import os
TOKEN = os.environ.get("BOT_TOKEN")
API = "https://botapi.rubika.ir/v3/" + TOKEN + "/"

def request(method, data):
    url = API + method
    body = json.dumps(data).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=40) as response:
        return json.loads(response.read().decode("utf-8"))

def send(chat_id, message):
    return request("sendMessage", {
        "chat_id": chat_id,
        "text": message
    })

def main():
    print("PRIME WORLD WAR 1.3 STARTED")
    offset = None

    while True:
        try:
            data = {}
            if offset:
                data["offset_id"] = offset

            result = request("getUpdates", data)

            if result.get("status") != "OK":
                print("API ERROR:", result)
                time.sleep(5)
                continue

            updates = result.get("data", {}).get("updates", [])

            for update in updates:
                if update.get("type") != "NewMessage":
                    continue

                chat_id = update.get("chat_id")
                message = update.get("new_message", {})
                text = message.get("text", "").strip()

                if text == "/start":
                    send(chat_id,
                         "👑 به PRIME WORLD WAR 1.3 خوش آمدی!\n"
                         "ربات با موفقیت فعال شد.\n"
                         "سازنده: جناب آقای DARK\n"
                         "آیدی سازنده: @DARK2026PL")

                elif text:
                    send(chat_id, "پیامت رسید داش! ❤️")

            offset = result.get("data", {}).get("next_offset_id", offset)

        except Exception as error:
            print("ERROR:", error)
            time.sleep(5)

if __name__ == "__main__":
    main()
