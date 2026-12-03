#!/usr/bin/env python3

# start with entry in sudo crontab -e (needs sudo for restart button 3)
# @reboot sleep 20 && /usr/bin/python3 /home/pi/script/waveshareEpaper/script/button.py >> /home/pi/button.log 2>&1

import sys
import time
import subprocess
from datetime import datetime

import RPi.GPIO as GPIO

# GPIO-Pins der 4 Tasten
KEY1 = 5
KEY2 = 6
KEY3 = 13
KEY4 = 19

# Wie lange die Neustart-Taste gedrückt werden muss (Sekunden)
REBOOT_HOLD_TIME = 3

# Taste muss mindestens so lange stabil gedrückt sein, bevor sie zählt (Sekunden)
DEBOUNCE_TIME = 0.05

SCRIPT_DIR = "/home/pi/script/waveshareEpaper/script"


def log(msg):
    print(f"{datetime.now():%Y-%m-%d %H:%M:%S} {msg}", flush=True)


log("button.py gestartet")

GPIO.setmode(GPIO.BCM)
for key in (KEY1, KEY2, KEY3, KEY4):
    GPIO.setup(key, GPIO.IN, pull_up_down=GPIO.PUD_UP)


def pressed(pin):
    """True, wenn die Taste gedrückt ist und das Signal kurz stabil bleibt (Entprellung)."""
    if GPIO.input(pin) != 0:
        return False
    time.sleep(DEBOUNCE_TIME)
    return GPIO.input(pin) == 0


def refresh_display():
    subprocess.Popen(["python3", f"{SCRIPT_DIR}/waveshare_uhr3.py"])


def clean_display():
    subprocess.Popen(["python3", f"{SCRIPT_DIR}/clean.py"])


def held_long_enough(pin, seconds):
    """True, wenn die Taste 'seconds' Sekunden durchgehend gedrückt bleibt."""
    start = time.time()
    while GPIO.input(pin) == 0:
        if time.time() - start >= seconds:
            return True
        time.sleep(0.05)
    return False


def reboot_pi():
    log("Neustart wird ausgeführt (KEY3 lang gedrückt)")
    # Hier optional die 'Shutting down.'-Anzeige aufrufen, z. B. show_shutdown_message()
    GPIO.cleanup()
    subprocess.call(["sudo", "reboot"])
    sys.exit(0)  # Schleife nicht weiterlaufen lassen, sonst RuntimeError nach cleanup()


try:
    while True:

        if pressed(KEY1):
            log("KEY1: Display aktualisieren")
            refresh_display()
            time.sleep(0.5)

        if pressed(KEY2):
            log("KEY2: Display aktualisieren")
            refresh_display()
            time.sleep(0.5)

        # KEY3: Neustart nur bei langem Druck, sonst Display aktualisieren
        if pressed(KEY3):
            if held_long_enough(KEY3, REBOOT_HOLD_TIME):
                reboot_pi()
            else:
                log("KEY3 kurz: Display aktualisieren")
                refresh_display()
                time.sleep(0.5)

        if pressed(KEY4):
            log("KEY4: Display löschen")
            clean_display()
            time.sleep(7)

        time.sleep(0.1)

except KeyboardInterrupt:
    log("Beendet (Strg+C)")
finally:
    try:
        GPIO.cleanup()
    except Exception:
        pass
