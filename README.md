# waveshareEpaper

### multi purpose script for waveshare 2.7 inch black/white
short write up on https://peter-shaw.de/en/2019/07/diy-e-paper-display-with-raspberry-pi-zero-waveshare-e-paper-hat/


## implemented functions:
- pi temperature
- data from thingspeak channel
- calendar entries (see calendar.txt)
- date and time :)

## python scripts: 

- waveshare_uhr2.py: handles the main functions
- buttons.py: handles the 4 display buttons (switch wifi power outlets on/off)


## cronjob looks like this:
<code>crontab -e</code><br>
<code>
# ==============================================================
# User-Crontab (pi) - Pi "waveshare"
# Hinweis: button.py und wlan_watchdog.sh stehen in der ROOT-Crontab
#          (sudo crontab -e)
# Format: Minute Stunde Tag Monat Wochentag Befehl  (1-5 = Mo-Fr)
# ==============================================================

# --------------------------------------------------------------
# E-Paper: Uhr-Anzeige (waveshare_uhr3.py, jede Minute im Fenster)
# --------------------------------------------------------------
# Morgens, täglich 07:00-08:59
* 7-8 * * * python3 /home/pi/script/waveshareEpaper/script/waveshare_uhr3.py > /dev/null 2>&1

# Mittags, nur Mo-Fr 12:40-13:20
40-59 12 * * 1-5 python3 /home/pi/script/waveshareEpaper/script/waveshare_uhr3.py > /dev/null 2>&1
0-20 13 * * 1-5 python3 /home/pi/script/waveshareEpaper/script/waveshare_uhr3.py > /dev/null 2>&1

# Abends, täglich 17:00-21:59
* 17-21 * * * python3 /home/pi/script/waveshareEpaper/script/waveshare_uhr3.py > /dev/null 2>&1

# --------------------------------------------------------------
# E-Paper: Display löschen (clean.py, schützt das Panel vor Dauer-Anzeige)
# --------------------------------------------------------------
# Täglich 09:00 (nach dem Morgenfenster)
0 9 * * * python3 /home/pi/script/waveshareEpaper/script/clean.py > /home/pi/clean.log 2>&1

# Mo-Fr 13:21 (nach dem Mittagsfenster)
21 13 * * 1-5 python3 /home/pi/script/waveshareEpaper/script/clean.py > /home/pi/clean.log 2>&1

# Täglich 22:00 (nach dem Abendfenster)
0 22 * * * python3 /home/pi/script/waveshareEpaper/script/clean.py > /home/pi/clean.log 2>&1

# --------------------------------------------------------------
# Monitoring: Werte an ThingSpeak senden (alle 5 Minuten)
# --------------------------------------------------------------
*/5 * * * * /home/pi/thingspeak_stats.sh > /dev/null 2>&1
</code>

