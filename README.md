# MS-70CDR+ Control

A lightweight Web MIDI control page for the Zoom MS-70CDR+ (MS Plus series): switch patches, turn effects on and off, and adjust every parameter with sliders.

**Page:** https://tt1972.github.io/MS-CDR70plus_Control/

## Usage
1. Connect the MS-70CDR+ via USB.
2. Open the page in a browser with Web MIDI and SysEx support: Chrome or Edge on desktop. On iPad/iPhone, Safari does not support Web MIDI, so use the "Web MIDI Browser" app and enable SysEx in its settings.
3. Tap "Verbinden" (Connect).

The page only controls a pedal attached to the device it runs on. Changes go to the pedal's edit buffer; whether they are stored permanently depends on the pedal's auto-save setting.

Other MS Plus models may connect, but effect and parameter names come from the MS-70CDR+ effect table and will be wrong for them.

## Structure
- `index.html`: the ready-to-use page (effect table embedded).
- `src/template.html` + `src/mkmap.py`: source. Run `python3 src/mkmap.py zoom-effect-mappings-ms70cdrp.json map.json`, then replace `__FXMAP__` in the template with the contents of `map.json`.

## Credits
The SysEx protocol and the effect table are based on [zoom-explorer](https://github.com/thammer/zoom-explorer) by Thomas Hammer (MIT License, see `THIRD_PARTY_LICENSE_zoom-explorer.txt`).
