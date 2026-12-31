"""
Lädt die öffentlichen Google-Kalender der Abfallsammlungen und speichert
die Termine als daten/termine.json. Wird täglich von GitHub Actions ausgeführt
(siehe .github/workflows/abfallkalender.yml).

Neue Kalender: unten in KALENDER ergänzen (Schlüssel wie in index.html).
"""

import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import icalendar
import recurring_ical_events

KALENDER = {
    "kehricht":  "4b98c002208ae2f63f3f91bcd320c3c59850bfedfe00b33530f2586152cc8bff",
    "gruengut":  "29483cf80f9d175c6cb5b27d7cbfc15c938c1f9c22d723922d15daa57de2cc0f",
    "karton":    "52876410981688517d19603d011824fe827896b862ff41b8a3814de9001e42d4",
    "altpapier": "50f27f84dddb9b7cff55af6d8b0d12a35b9c3e1e947475728a177d847cdee96f",
    "haeckseln": "30c6d4f6b9c3909df96bda901af37e3dbef9fc9292c43d56bad64253f6f70b3f",
}

ZONE = ZoneInfo("Europe/Zurich")
HEUTE = datetime.now(ZONE).date()
VON = HEUTE - timedelta(days=62)      # etwas Vergangenheit für den Monatskalender
BIS = HEUTE + timedelta(days=430)     # gut ein Jahr voraus
ZIEL = os.path.join(os.path.dirname(__file__), "..", "daten", "termine.json")


def ics_url(cal_id):
    return ("https://calendar.google.com/calendar/ical/"
            + cal_id + "%40group.calendar.google.com/public/basic.ics")


def als_datum(wert):
    """DTSTART/DTEND in ein Kalenderdatum (Schweizer Zeit) umwandeln."""
    if isinstance(wert, datetime):
        if wert.tzinfo is None:
            wert = wert.replace(tzinfo=timezone.utc)
        return wert.astimezone(ZONE).date()
    return wert


def herunterladen(url, versuche=3):
    """ICS-Datei holen – mit Browser-Kennung und bis zu drei Versuchen."""
    anfrage = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (compatible; Abfallkalender-Wollerau/1.0; +https://github.com/wollerau/abfallkalender)",
        "Accept": "text/calendar,*/*",
    })
    letzter_fehler = None
    for versuch in range(1, versuche + 1):
        try:
            with urllib.request.urlopen(anfrage, timeout=30) as antwort:
                return antwort.read()
        except urllib.error.HTTPError as e:
            letzter_fehler = f"HTTP {e.code} {e.reason}"
            if e.code in (403, 404):
                break  # Kalender nicht öffentlich oder ID falsch – nochmals versuchen bringt nichts
        except Exception as e:
            letzter_fehler = f"{type(e).__name__}: {e}"
        time.sleep(3 * versuch)
    raise RuntimeError(letzter_fehler)


def lade(schluessel, cal_id):
    daten = herunterladen(ics_url(cal_id))
    if b"BEGIN:VCALENDAR" not in daten[:2000]:
        raise RuntimeError("Antwort ist keine Kalender-Datei (Anfang: %r)" % daten[:120])
    kalender = icalendar.Calendar.from_ical(daten)
    termine = []
    for ereignis in recurring_ical_events.of(kalender).between(VON, BIS):
        start = als_datum(ereignis.get("DTSTART").dt)
        ende = ereignis.get("DTEND")
        ende = als_datum(ende.dt) if ende else start
        titel = str(ereignis.get("SUMMARY", "")).strip()
        # Ganztägige Termine über mehrere Tage: jeden Tag einzeln eintragen
        tage = max(1, (ende - start).days) if not isinstance(ereignis.get("DTSTART").dt, datetime) else 1
        for i in range(tage):
            tag = start + timedelta(days=i)
            if VON <= tag <= BIS:
                termine.append({"datum": tag.isoformat(), "k": schluessel, "titel": titel})
    return termine


def main():
    alle, fehler = [], []
    for schluessel, cal_id in KALENDER.items():
        try:
            termine = lade(schluessel, cal_id)
            print(f"{schluessel}: {len(termine)} Termine")
            alle.extend(termine)
        except Exception as e:  # ein Kalender darf ausfallen, die anderen laufen weiter
            print(f"FEHLER {schluessel}: {e}", flush=True)
            fehler.append(schluessel)

    if len(fehler) == len(KALENDER):
        # Nichts veröffentlichen – die bisherige Version der Website bleibt online
        sys.exit("Kein Kalender konnte geladen werden.")

    eindeutig = {(t["datum"], t["k"]): t for t in alle}
    termine = sorted(eindeutig.values(), key=lambda t: (t["datum"], t["k"]))
    os.makedirs(os.path.dirname(ZIEL), exist_ok=True)
    with open(ZIEL, "w", encoding="utf-8") as f:
        json.dump({
            "stand": datetime.now(ZONE).isoformat(timespec="minutes"),
            "fehlend": fehler,
            "termine": termine,
        }, f, ensure_ascii=False, separators=(",", ":"))
    print(f"{len(termine)} Termine gespeichert.")


if __name__ == "__main__":
    main()
