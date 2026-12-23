# MIDI Sketchpad

A small touch MIDI recorder for sketching ideas on an iPad with an Arturia MiniFreak and a Zoom MS-70CDR+, and finishing them in Bitwig Studio.

**Page:** https://tt1972.github.io/MS-CDR70plus_Control/sketchpad/ (on iPad: open in the MIDIWeb Browser app)

## How it works
- Several MIDI tracks, one synth. The **selected** track plays on the MiniFreak. All other tracks play with a simple built-in guide sound, so you hear the parts together.
- Each track stores a MiniFreak preset number and an MS-70CDR+ patch number. Selecting the track recalls both.
- **●** records after a one bar count-in. With Loop on, every pass adds to the track. Pitch bend, controllers and aftertouch are recorded too.
- Drag in the ruler to set the loop, tap it to move the start position.

## Piano roll
| Tool | One finger |
|---|---|
| Edit | Drag empty space to scroll, tap or drag a note, drag its right end to resize (after selecting it), double tap to add |
| Draw | Tap to add, drag to set the length, tap a note to delete it |
| Select | Drag a frame, tap notes to add or remove them |

Two fingers always scroll and zoom. Quantize, transpose, duplicate and velocity act on the selection. Quantize acts on the whole track if nothing is selected.

## Export
- **DAWproject**: tracks, notes, controllers, tempo. Bitwig Studio 5.0.9 or later opens it.
- **MIDI file**: for any other DAW.
- **Project file**: backup. Projects are otherwise kept only in the browser on this device.

## Notes
- Store your sound on the MiniFreak and the pedal first. Only the numbers are kept here.
- On the MiniFreak, Utility > MIDI > Program Change must be on.
- If the click sounds late against the synth, use Settings > Calibrate.
- Audio recording is not included yet.
