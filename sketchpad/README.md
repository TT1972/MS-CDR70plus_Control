# MIDI Sketchpad

A small touch MIDI recorder for sketching ideas on an iPad with an Arturia MiniFreak and a Zoom MS-70CDR+, and finishing them in Bitwig Studio.

**Page:** https://tt1972.github.io/MS-CDR70plus_Control/sketchpad/ (on iPad: open in the MIDIWeb Browser app)

## How it works
- Several MIDI tracks, one synth. The **selected** track plays on the MiniFreak. All other tracks play with a simple built-in guide sound, so you hear the parts together.
- Each track stores a MiniFreak preset number and an MS-70CDR+ patch number. Selecting the track recalls both. Without a patch, all pedal effects are switched off and come back exactly as they were when you select a track with a patch. To prevent that, tick “Leave the pedal as it is” in the track's Sound sheet.
- **●** records after a one bar count-in. With Loop on, every pass adds to the track. The velocity you play is recorded for each note. Pitch bend, controllers and aftertouch are recorded too.
- Tap the “Bars” button next to Loop to set the loop length and start, or drag in the ruler. Tap the ruler to move the start position.
- Tap the tempo to let the MiniFreak follow the app (MIDI clock while playing), or to take over the MiniFreak's tempo.
- Settings > Stop at the end of the bar: playback and recording finish the current bar. Tap twice to stop at once.
- “MS-70 ›” opens the pedal app, “DAW” brings you back. Playback stops, the project is saved, the undo history is lost.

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
- Auto Save must be off on the pedal. Otherwise it may store a patch with its effects switched off.
- Store your sound on the MiniFreak and the pedal first. Only the numbers are kept here.
- On the MiniFreak, Utility > MIDI > Program Change must be on.
- If the click sounds late against the synth, use Settings > Calibrate.
- Audio recording is not included yet.
