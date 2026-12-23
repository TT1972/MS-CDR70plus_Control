# MIDI Sketchpad

A small touch MIDI recorder for sketching ideas on an iPad with an Arturia MiniFreak and a Zoom MS-70CDR+, and finishing them in Bitwig Studio.

**Page:** https://tt1972.github.io/MS-CDR70plus_Control/sketchpad/ (on iPad: open in the MIDIWeb Browser app)

## How it works
- Several MIDI tracks, one synth. The **selected** track plays on the MiniFreak. All other tracks play with a simple built-in guide sound, so you hear the parts together. Once a track has an audio recording, that recording plays instead of the guide sound.
- Each track stores a MiniFreak preset number and an MS-70CDR+ patch number. Selecting the track recalls both. Without a patch, all pedal effects are switched off and come back exactly as they were when you select a track with a patch. To prevent that, tick “Leave the pedal as it is” in the track's Sound sheet.
- **●** records after a one bar count-in. With Loop on, every pass adds to the track. The velocity you play is recorded for each note. Pitch bend, controllers and aftertouch are recorded too.
- Tap the “Bars” button next to Loop to set the loop length and start, or drag in the ruler. Tap the ruler to move the start position.
- Tap the tempo to let the MiniFreak follow the app (MIDI clock, also while stopped), or to take over the MiniFreak's tempo.
- Settings > Stop at the end of the bar: playback and recording finish the current bar. Tap twice to stop at once.
- “MS-70 ›” opens the pedal app, “DAW” brings you back. Playback stops, the project is saved, the undo history is lost.
- The small arrow at the bottom right reloads the page, for example to get a new version. The project is kept, the undo history is lost.

## Piano roll
| Tool | One finger |
|---|---|
| Edit | Drag empty space to scroll, tap or drag a note, drag its right end to resize (after selecting it), double tap to add |
| Draw | Tap to add, drag to set the length, tap a note to delete it |
| Select | Drag a frame, tap notes to add or remove them |

Two fingers always scroll and zoom. Scroll past bar 1 to see an empty dark bar “−1”, which makes the first notes easier to grab. It cannot hold notes. |◀ hides it again. Quantize, transpose, duplicate and velocity act on the selection. Quantize acts on the whole track if nothing is selected.

## Notes and chords
The bottom bar names the notes you play and the chord they form, for example “Am7  A2 C3 E3 G3”. During playback it shows the selected track, as long as you do not play yourself. Octaves follow Arturia's convention (middle C is C3), B is the German H. A slash marks a different lowest note: “C/E”. Several names can be right for the same notes, the lowest note decides then. Without a known chord, only the notes are shown.

## Audio
Tap **Audio** on a track, then “Record this track”. The app recalls the preset and patch, plays the track on the MiniFreak and records the audio input (chosen automatically if its name contains AMS, Zoom or USB) until the sound has faded out, at most 6 seconds after the end.
- Zoom AMS-44: LOOPBACK off, mode MUSIC.
- An orange button marks a recording that no longer fits: notes, sound number or tempo have changed. At another tempo the guide sound plays instead. “Record all missing or outdated” updates every track in one go. Changes to a sound itself, under the same preset number, are not detected.
- The input delay is corrected. The default of 64 ms was measured on one iPad with an AMS-44. “Measure” determines it for your setup. Select a short, percussive sound without effects first.
- Recordings are raised to the same peak level automatically. At the bottom, **Mixer** sets the volume of every recording, also during playback (up to +18 dB, peaks are rounded off softly). The Bitwig export carries the volume over, up to +6 dB.
- Stay in the app while recording.
- Recordings are kept in this browser only. They are part of the DAWproject export, not of the project file.

## Export
- **DAWproject**: tracks, notes, controllers, tempo, and the audio recordings as extra tracks (WAV). Bitwig Studio 5.0.9 or later opens it.
- **MIDI file**: for any other DAW.
- **Project file**: backup. Projects are otherwise kept only in the browser on this device.

## Notes
- Auto Save must be off on the pedal. Otherwise it may store a patch with its effects switched off.
- Store your sound on the MiniFreak and the pedal first. Only the numbers are kept here.
- On the MiniFreak, Utility > MIDI > Program Change must be on.
- If the click sounds late against the synth, use Settings > Calibrate.
