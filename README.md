# MS-70CDR+ Control

Schlanke Web-MIDI-Steuerseite für das Zoom MS-70CDR+ (MS-Plus-Serie): Patchwechsel, Effekte an/aus, alle Parameter per Schieberegler.

**Seite:** https://tt1972.github.io/MS-CDR70plus_Control/

Auf dem iPad in der App „Web MIDI Browser“ öffnen (SysEx in den Einstellungen aktivieren), Pedal per USB anschließen, „Verbinden“ tippen.

## Aufbau
- `index.html`: fertige Seite (Effekttabelle eingebettet).
- `src/template.html` + `src/mkmap.py`: Quelle. `python3 src/mkmap.py zoom-effect-mappings-ms70cdrp.json map.json`, dann `__FXMAP__` im Template durch den Inhalt von `map.json` ersetzen.

## Herkunft
SysEx-Protokoll und Effekttabelle stammen aus [zoom-explorer](https://github.com/thammer/zoom-explorer) von Thomas Hammer (MIT-Lizenz, siehe `THIRD_PARTY_LICENSE_zoom-explorer.txt`).
