# MS-70CDR+ Control

A lightweight Web MIDI control page for the Zoom MS-70CDR+ (MS Plus series).

## Features
- Switch patches with the arrows or from an overview grid of all 50 patches (tap the patch name).
- Turn effects on and off, and adjust every parameter with sliders.
- **Bypass** turns off all active effects of the chain and restores exactly those effects afterwards.
- Reorder effects by dragging an effect at its ⠿ grip, or with the ◀ ▶ buttons.
- Build chains: change, add (up to 6) or remove effects via the ⋯ menu or "+ Add effect", rename the patch, or start a new chain (☰).
- The effect shown on the pedal's display is highlighted; tapping an effect shows it on the pedal.
- **Store** writes the current chain into any patch slot; the slot grid shows what is stored there now.
- Library (☰): save patches on the device, back up all patches from the pedal, write saved patches to any slot, export as `.zptc` file or as text, import files (Files app, including Google Drive/iCloud) or pasted text. `.zptc` files are compatible with sym.bios.is.

**Page:** https://tt1972.github.io/MS-CDR70plus_Control/

## Usage
1. Connect the MS-70CDR+ via USB.
2. Open the page in a browser with Web MIDI and SysEx support: Chrome or Edge on desktop. On iPad/iPhone, Safari does not support Web MIDI, so use the "Web MIDI Browser" app and enable SysEx in its settings.
3. Tap "Verbinden" (Connect).

The page only controls a pedal attached to the device it runs on. Changes go to the pedal's edit buffer; whether they are stored permanently depends on the pedal's auto-save setting.

Other MS Plus models may connect, but effect and parameter names come from the MS-70CDR+ effect table and will be wrong for them.

## Structure
- `index.html`: the ready-to-use page (effect table embedded).
- `zoompatch.js`: zoom-explorer's `ZoomPatch` class, bundled with esbuild from `src/zoompatch-entry.ts` (`esbuild zoompatch-entry.ts --bundle --format=iife --target=es2020`). Used to add and remove effects and rename patches.
- `src/template.html` + `src/mkmap.py`: source. Run `python3 src/mkmap.py zoom-effect-mappings-ms70cdrp.json map.json`, then replace `__FXMAP__` in the template with the contents of `map.json`.

## Credits
The SysEx protocol and the effect table are based on [zoom-explorer](https://github.com/thammer/zoom-explorer) by Thomas Hammer (MIT License, see `THIRD_PARTY_LICENSE_zoom-explorer.txt`).
