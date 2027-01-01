# MS-70CDR+ Control

A lightweight Web MIDI control page for the Zoom MS-70CDR+ (MS Plus series), made for use on an iPad.

**Page:** https://tt1972.github.io/MS-CDR70plus_Control/
**Manual:** [MANUAL.md](MANUAL.md)

**MIDI Sketchpad:** https://tt1972.github.io/MS-CDR70plus_Control/sketchpad/ ([guide](sketchpad/README.md)), a second app in this repository. It records MIDI and audio sketches with a synth and the pedal.

**Music theory trainer (German and English):** https://tt1972.github.io/MS-CDR70plus_Control/theory/ ([guide](theory/README.md)), a third app. Scales, circle of fifths, ear training and triads with any MIDI keyboard. It does not use the pedal.

> **Warning – use at your own risk.** This is an unofficial hobby project, not made or supported by Zoom. It writes data to the pedal via SysEx. Before you try it, back up all your patches (☰ → **Back up all patches from pedal**) and keep a copy outside the browser (☰ → **Save library file…**). The software is provided "as is", without warranty of any kind. The authors accept no liability for lost patches or damage to the pedal or any other device.

## Features
- Switch patches with the arrows or from an overview grid of all patches (tap the patch name).
- Turn effects on and off, and adjust every parameter with sliders.
- **Solo** (S) on each effect: hear only this effect, tap again to restore the previous on/off states.
- Detail view per effect (tap its name): wide sliders with −/+ step buttons, ON/OFF, Solo and Change effect.
- **Bypass** turns off all active effects of the chain and restores exactly those effects afterwards.
- Reorder effects by dragging an effect at its ⠿ grip, or with the ◀ ▶ buttons.
- Build chains: change, add (up to 6) or remove effects via the ⋯ menu or "+ Add effect", rename the patch, or start a new chain.
- The effect shown on the pedal's display is highlighted; tapping an effect shows it on the pedal.
- Try before you store: every change, and every library patch opened with **Try on pedal**, plays live on the pedal but is only written to a patch slot when you tap **Store** or **Write** in the library (with Auto Save off on the pedal).
- **Store** writes the current chain into any patch slot; the slot grid shows what is stored there now.
- Library (☰): keep patches on the device, back up all patches from the pedal, restore a whole backup or single patches, save `.zptc` and library files through the share sheet (e.g. to Files or Google Drive), import patch files or pasted text and try them on the pedal or write them to any slot. `.zptc` files are compatible with sym.bios.is.
- MIDI controller mapping: assign knobs and buttons of a MIDI controller (e.g. Midi Fighter Twister) to sliders and ON/OFF with MIDI Learn, optionally with value feedback for LED rings.
- **Favorites:** mark up to 8 parameters per patch with ☆ in the detail view and play them as big vertical faders (Fav. button).
- **Performance mode** (Live): setlists of patches (repeats allowed, plus "Dry" entries that switch all effects off), big previous/next buttons, next-patch preview, screen stays on; up to 8 big vertical faders chosen per setlist entry, with a switch to the full view; switch by Program Change from any MIDI device (each PC = next, or PC number = position) or by a mapped controller button/key.
- **DAW** button: switches to the MIDI Sketchpad and back.
- Copyable MIDI log and a session trace for troubleshooting.

## Quick start
1. Connect the MS-70CDR+ via USB.
2. Open the page in a browser with Web MIDI and SysEx support: Chrome or Edge on desktop. On iPad/iPhone, Safari does not support Web MIDI; use the [MIDIWeb Browser](https://apps.apple.com/app/midiweb-browser/id6757226617) app and tap **Allow** when it asks for MIDI access.
3. The page connects automatically (tap **Connect** if it does not).
4. Recommended: turn **Auto Save off** on the pedal. Otherwise the pedal stores every change in the current slot by itself.

The page only controls a pedal attached to the device it runs on. Other MS Plus models may connect, but effect and parameter names come from the MS-70CDR+ effect table and will be wrong for them.

## Known limitations
- The older "Web MIDI Browser" app is not recommended: it is no longer maintained and crashes when it goes to the background.
- The pedal does not accept a patch without any effect, so a chain always keeps at least one effect.
- Tested with one MS-70CDR+ (firmware 1.20).

## Structure
- `index.html`: the ready-to-use page (effect table embedded).
- `zoompatch.js`: zoom-explorer's `ZoomPatch` class, bundled with esbuild from `src/zoompatch-entry.ts` (`esbuild zoompatch-entry.ts --bundle --format=iife --target=es2020`). Used to add and remove effects and rename patches.
- `sketchpad/`: separate app, a touch recorder with piano roll, audio recording per track, mixer, tempo sync, chord display and Bitwig export. See [sketchpad/README.md](sketchpad/README.md).
- `theory/`: separate app (German and English), scales, ear training and triads with a MIDI keyboard. See [theory/README.md](theory/README.md).
- `daw-test/index.html`: standalone test page (German) that measures MIDI timing and audio recording in the browser. Independent of the pedal control page.
- `src/template.html` + `src/mkmap.py`: source. Run `python3 src/mkmap.py zoom-effect-mappings-ms70cdrp.json map.json`, then replace `__FXMAP__` in the template with the contents of `map.json`.

## Credits
The SysEx protocol, the effect table and the patch code are based on [zoom-explorer](https://github.com/thammer/zoom-explorer) by Thomas Hammer (MIT License, see `THIRD_PARTY_LICENSE_zoom-explorer.txt`).

## License
MIT License, see [LICENSE](LICENSE). The MP3 encoder in `sketchpad/lamejs/` is a separate library under the LGPL, see its [README](sketchpad/lamejs/README.md). The fonts in `theory/` are under the SIL Open Font License, see `theory/fonts/`. Provided "as is", without warranty of any kind.
