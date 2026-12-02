# Abfallkalender Wollerau – Abo-Seite

Diese Seite hilft Einwohnerinnen und Einwohnern der Gemeinde Wollerau, die öffentlichen Abfallkalender mit einem Klick in ihren persönlichen Kalender (Apple, Google, Outlook u. a.) zu übernehmen. Die Kalender werden danach automatisch aktualisiert.

Die Seite besteht aus einer einzigen Datei: `index.html`.

## Wo wird die Seite verwendet?

Die Seite wird von der Gemeindewebsite aus verlinkt:

| Sprache | Seite der Gemeinde |
|---|---|
| Deutsch | https://www.wollerau.ch/recycling-und-entsorgung |
| Englisch | https://www.wollerau.ch/recycling-and-waste |

Der Link «Für Apple, Outlook & andere» in der Kalendertabelle führt jeweils auf diese Seite. Zusätzlich kann der Link ohne Kalenderkürzel (siehe unten) für den QR-Code im gedruckten Entsorgungs- und Recyclingkalender verwendet werden.

## Adressen der Abo-Seite

Basisadresse (GitHub Pages):

```
https://wollerau.github.io/abfallkalender/
```

| Kalender | Link |
|---|---|
| Übersicht aller Kalender (für den QR-Code) | `…/abfallkalender/` |
| 🗑️ Kehricht | `[…/abfallkalender/?k=kehricht](https://wollerau.github.io/abfallkalender/?k=kehricht)` |
| 🪴 Grüngut | `[…/abfallkalender/?k=gruengut](https://wollerau.github.io/abfallkalender/?k=gruengut)` |
| 📦 Karton | `[…/abfallkalender/?k=karton](https://wollerau.github.io/abfallkalender/?k=karton)` |
| 📰 Altpapier | `[…/abfallkalender/?k=altpapier](https://wollerau.github.io/abfallkalender/?k=altpapier)` |
| 🪵 Häckselservice | `[…/abfallkalender/?k=haeckseln](https://wollerau.github.io/abfallkalender/?k=haeckseln)` |

## Was die Seite macht

Pro Kalender zeigt sie drei Möglichkeiten:

1. **Apple Kalender:** öffnet auf iPhone, iPad und Mac direkt das Abo (`webcal://`).
2. **Google Kalender:** öffnet das Abo in Google Kalender.
3. **Andere Programme (Outlook, Thunderbird usw.):** zeigt den ICS-Link zum Kopieren.

## Hinweise

- Abonnierte Kalender werden von Apple, Google und Outlook mit Verzögerung aktualisiert (einige Stunden bis zu einem Tag). Änderungen sind also nicht sofort sichtbar.
- Die Kalender-IDs sind öffentlich (sie stehen in jedem Abo-Link). Im öffentlichen Repository entsteht dadurch kein Risiko.

## Kontakt

Gemeinde Wollerau, Abteilung Infrastruktur
Hauptstrasse 15, 8832 Wollerau
Telefon 043 888 12 10 · infrastruktur@wollerau.ch · www.wollerau.ch
