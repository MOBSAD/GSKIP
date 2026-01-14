import time
import threading
from evdev import InputDevice, categorize, ecodes, UInput

# MUDE para o seu teclado correto
# Liste com: ls /dev/input/by-id/
KEYBOARD_PATH = "/dev/input/by-id/usb-USB_USB_Keyboard-event-kbd"

device = InputDevice(KEYBOARD_PATH)

ui = UInput()

running = False

def macro_loop():
    global running
    while True:
        if running:
            # Pressiona F
            ui.write(ecodes.EV_KEY, ecodes.KEY_F, 1)
            ui.write(ecodes.EV_KEY, ecodes.KEY_F, 0)

            # Pressiona SPACE
            ui.write(ecodes.EV_KEY, ecodes.KEY_SPACE, 1)
            ui.write(ecodes.EV_KEY, ecodes.KEY_SPACE, 0)

            ui.syn()
            time.sleep(0.05)  # velocidade (ajuste aqui)
        else:
            time.sleep(0.1)

threading.Thread(target=macro_loop, daemon=True).start()

print("Pressione P para ligar/desligar o macro")

for event in device.read_loop():
    if event.type == ecodes.EV_KEY:
        key = categorize(event)

        if key.keycode == "KEY_P" and key.keystate == key.key_down:
            running = not running
            print("MACRO ON" if running else "MACRO OFF")

