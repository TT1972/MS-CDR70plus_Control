# MIDI Sketchpad

A small touch recorder for MIDI and audio: sketch ideas on an iPad with an Arturia MiniFreak and a Zoom MS-70CDR+, and finish them in Bitwig Studio.

**Page:** https://tt1972.github.io/MS-CDR70plus_Control/sketchpad/ (on iPad: open in the [MIDIWeb Browser](https://apps.apple.com/app/midiweb-browser/id6757226617) app)

## Setup
1. Connect the MiniFreak and the MS-70CDR+ to the iPad via USB, for example through a docking station. For audio recording, also connect a USB audio interface such as the Zoom AMS-44.
2. MiniFreak: Utility > MIDI > Program Change on. For a common tempo, set Utility > Sync > Clock Source to USB or Auto.
3. MS-70CDR+: Auto Save off. Otherwise it may store a patch with its effects switched off.
4. AMS-44: LOOPBACK off, mode MUSIC, Direct Monitor on. Without Direct Monitor you do not hear the MiniFreak.
5. Open the page and allow MIDI access. The two dots at the top show whether the MiniFreak and the MS-70CDR+ are connected.
6. If the click sounds late against the synth, use Settings > Calibrate.

## How it works
Several MIDI tracks, one synth. The **selected** track plays on the MiniFreak. All other tracks play their audio recording or, without one, a simple built-in guide sound.

A typical way to work:
1. Record a track with **●** and tidy it up in the piano roll.
2. Store its sound on the MiniFreak and the pedal, and enter both numbers under **Sound**.
3. Record it as audio with **Audio**.
4. Add the next track. You now hear the first one with its real sound.
5. Export everything to Bitwig.

## Tracks and sounds
- **M** mutes, **S** plays only this track. “+ Track” adds one.
- **Order:** hold a track in the list until it lifts, then drag it to its new place. This works in both views.
- **Delete:** tap “Sound”, then “Delete track”. Undo brings it back.
- **Sound** holds the name, the MiniFreak preset number, the MS-70CDR+ patch number and the guide sound. Selecting the track recalls preset and patch. Only the numbers are kept here, so store the sounds on the devices first. “Use current” takes the number the synth last reported. It only does so when its preset changes, so after opening the app, go to another preset and back once.
- Without a patch number, all pedal effects are switched off and come back exactly as they were when you select a track with a patch. To prevent that, tick “Leave the pedal as it is”.

## Recording and playback
- **●** records after a one bar count-in. With Loop on, every pass adds to the track. Velocity, pitch bend, controllers and aftertouch are recorded too.
- Tap the “Bars” button next to Loop to set the loop length and start, or use the loop slider below the bar numbers: drag a grip to move the start or the end, drag between the grips to move the whole loop. The grips snap to bars, or to beats when zoomed in. Hold a grip at the right edge to scroll on; past the end the project gets longer. Dragging across the bar numbers draws a new loop. Tap the ruler to move the start position. **|◀** goes back to the start.
- Tap the tempo to change tempo, length and beats per bar.
- **Stop** keeps the position, ▶ goes on from there. A note that is sounding at that point is played again. |◀ goes back to the start. After a recording, the position goes back to where the recording began.
- **Others** next to “Mixer” shows or hides the notes of the other tracks in the piano roll.
- Settings > Stop at the end of the bar: playback and recording finish the current bar. Tap twice to stop at once.

### Capture: keep what you just played
The app remembers the last 1000 notes played without recording, with their controllers. **Capture** inserts the end of them into the selected track. If that track already has notes, a new track with the same sound is made.
- A strip then shows how much was inserted. **◀ Earlier** adds what came before, up to everything remembered, **Less** takes it away again. **Keep** finishes, **Discard** removes it. Editing the notes also keeps them.
- **While a loop plays**, one pass of it is inserted, in time with the loop. In the Loops view, the longest loop of the other tracks counts. Without a loop, notes land where you played them.
- **While stopped**, the last phrase is inserted from bar 1, at most 8 bars. A pause of 2 seconds separates phrases. Its beats fit the grid only if you played at the tempo set in the app, so let the click run if you want a tight grid.
- **Long last notes:** after free playing, the loop is made longer by whole bars until they fit. An overlap of up to half a beat is cut instead. In time with a running loop, its length stays and the notes end with it.
- The memory is emptied when you reload or leave the page.

### Tempo sync with the MiniFreak
Both are in the tempo sheet:
- **MiniFreak follows this tempo** sends MIDI clock all the time, also while stopped.
- **Use the MiniFreak's tempo** takes over the tempo of the synth. On the MiniFreak, Utility > Sync > Clock Send must be on, and its arpeggiator or sequencer must be running.

## Piano roll
| Tool | One finger |
|---|---|
| Edit | Drag empty space to scroll, tap or drag a note, drag its right end to resize (after selecting it), double tap to add |
| Draw | Tap to add, drag to set the length, tap a note to delete it |
| Select | Drag a frame, tap notes to add or remove them |

- Two fingers always scroll and zoom.
- On a computer, the mouse wheel scrolls up and down, with Shift sideways. **Ctrl + wheel** (⌘ on a Mac, or a pinch on the trackpad) zooms the time at the pointer, **Alt + wheel** the height of the notes, as does Ctrl + wheel over the keys.
- Scroll past bar 1 to see an empty dark bar “−1”, which makes the first notes easier to grab. It cannot hold notes. |◀ hides it again.
- **◀** and **▶** next to Oct + move the selected notes by one grid step, or by a 1/64 note when the grid is off.
- Quantize, transpose, duplicate and velocity act on the selection. Quantize acts on the whole track if nothing is selected.

## Notes and chords
The bottom bar names the notes you play and the chord they form, for example “Am7  A2 C3 E3 G3”. During playback it shows the selected track, as long as you do not play yourself.
- Octaves follow Arturia's convention (middle C is C3). B is the German H.
- A slash marks a different lowest note: “C/E”.
- Several names can be right for the same notes, the lowest note decides then. Without a known chord, only the notes are shown.

## Audio
Tap **Audio** on a track, then “Record this track”. The app recalls the preset and patch, plays the track on the MiniFreak and records the audio input until the sound has faded out, at most 6 seconds after the end. The input is chosen automatically if its name contains AMS, Zoom or USB. Stay in the app while recording.
- **Inputs 3 and 4:** next to the audio input, choose the pair, or leave it at “Louder pair”. After a recording, the sheet shows how many channels arrived and which were used. If the browser delivers only two channels, inputs 3 and 4 of the AMS-44 are missing in MUSIC mode. Then set it to STREAMING, which sends a mix of all inputs. With Stereo Link on, input 3 is left and input 4 right. The four channel mode has not been tested on an iPad yet.
- **Input delay:** it is corrected automatically. The default of 64 ms was measured on one iPad with an AMS-44. “Measure” determines it for your setup. Select a short, percussive sound without effects first.
- **Outdated recordings:** the Audio button turns orange when notes, sound number or tempo have changed. At another tempo the guide sound plays instead. “Record all missing or outdated” updates every track in one go. Changes to a sound itself, under the same preset number, are not detected.
- **Level:** recordings are raised to the same peak level automatically.
- **Save WAV** in the audio menu saves the recording of the track as a 24 bit WAV file: with its tail, at the level it came in, so that recordings with and without a patch can be compared. Track volume is not applied. In the Loops view, every version with audio has its own button. The preset and patch are in the file name while the recording is up to date.

### Mixer
**Mixer** at the bottom shows one vertical fader per track. It sets the volume of every track that is not played by the MiniFreak, also during playback. Recordings go from −30 to +18 dB (peaks are rounded off softly), guide sounds up to +3.5 dB. Double tap a fader for 0 dB. **M** and **S** below each fader are the same mute and solo as in the track list. “Use audio” lets you hear the recording of the selected track as well. **Playback** on the right sets all recordings and guide sounds together, so that they match the synth you play live. It changes neither the synth, nor the click, nor any export, and is kept on this device for all projects.

## Loops view
**Loops** at the bottom opens a second view of the same project, in which every track has its own loop length, for example bass 1 bar, chords 4 bars, lead 3 bars. A new track repeats its loop from bar 1 without end. To arrange, move and shorten these blocks, see below. The sketch view, its loop and its recordings stay as they are; the notes are shared.
- **Loop length:** tap − and +, in whole bars. A longer loop shows the notes that follow in the track, if there are any.
- **Time line:** the menu at the bottom sets how many bars are shown. Swipe a track sideways to see later bars. During playback the page turns by itself. Tap the bar numbers to start from there.
- **Edit** opens the track in the piano roll with all tools. The loop slider and the “Bars” button there set only this track's loop, also its start and in beats. “‹ Loops” goes back.
- **●** in the overview opens the selected track and records into its loop.
- **Make audio** records exactly this loop from the MiniFreak and the pedal. The tail rings on into the next pass. The notes stay, so you can change them and tap **Renew audio** (orange) afterwards. “Make all audio” does it for every track that needs it.
- In the overview, loops with audio play their audio and are drawn as a waveform. The selected track plays on the MiniFreak while it has no audio, and always while it is open for editing. All others use the guide sound.
- If you change the length, start or tempo, the audio no longer fits and the notes play instead. Changing it back makes the audio usable again.
- “‹ Sketch” returns to the sketch view. The app reopens in the view you used last.

### Arrange with blocks
A track is a row of blocks on the time line. A dashed line shows where the loop in a block starts again. Gaps are pauses.
- **Move:** hold a block until it lights up, then drag it. It snaps to beats, not to its loop length, and does not cover other blocks. At the edge the view scrolls on.
- **White grip:** sets how long the block plays. Longer than its loop, and the loop repeats. As long as its loop, and it plays once. A block without end has its grip at the right edge of the view.
- **Tap a block** for the rest: edit it, or add something behind it: the same again, a new version (a copy to change) or an empty version. With a block without end, “behind” means behind the repetition you tapped. The new block then repeats without end.
- **Fade in** and **Fade out** are set in the same menu, and drawn as a line in the block. The slider gives short fades most of its width, − and + change them by an eighth of a beat. Fades apply to audio and the guide sound, not to notes that play live on the MiniFreak. A block without end has no fade out.
- If there is no room behind a block, the following ones move back as far as needed. Moving or shortening a block never changes the others.
- **Tap a gap** to place a version there.
- **Repeat without end** is offered for the last block of a track. **Delete block** leaves a gap; the version is kept and can be placed again.
- Playback goes on after the last block until you stop it.

### Versions of a loop
A track can have versions A, B, … of its loop, each with its own notes, length and audio. They share the sound.
- The same version can be used in several blocks. Changing its notes changes all of them. To change only one, use **New version**.
- **Play here instead** exchanges the version of a block. **Delete version … everywhere** removes it with all its blocks.
- For an empty version, record with ● or use Capture, which also sets its length. Set the length later with the loop slider or the “Bars” button in the piano roll. A block that plays once follows its new length until the next block begins.
- With more than one version, the piano roll shows A, B, … at the bottom. There, the open version repeats all the time, so that you can work on it.
- “Make audio” records all versions that are used. If a block ends in the middle of its loop, its audio is faded out there.
- The sketch view only knows version A.
- Projects from before version 31 are taken over with the same order of versions.

## Other synths
This guide speaks of the MiniFreak, but any synth with USB MIDI can take its place. Choose it under Settings > **Synth**; its name then appears in the app.
- **Behringer MS-1 MKII**: its manual lists no Program Change, so the app cannot recall its sounds and hides the preset field. Record a track as audio before you change the sound. Set the same MIDI channel on the synth and in the app, and its clock source to USB or AUTO if it should follow the tempo.
- **Other synth**: enter the name, the number of presets (0 without Program Change) and how banks above 128 presets are selected: Program Change only, CC 0, CC 32, or both. The MIDI chart in the manual of the synth shows this. Presets are counted from 1.
- If the port is not found by its name, the app takes the first one that does not belong to a Zoom device. Check **Synth output** and **Keyboard input** in the settings.
- Preset numbers of a project are kept when you change the synth, but not sent if the new one has fewer presets.
- To add a template, copy an entry of `SYNTHS` in `index.html`. Only the MiniFreak has been tested with the real device.

## Projects and export
Tap the project name.
Files go to the share sheet on a tablet or phone, and to the download folder on a computer.
- **Export the song as audio**: mixes all tracks into one file, without playing them. Choose the first and last bar and WAV (24 bit) or MP3 (256 kbit/s), tap “Create file”, then “Save”. In the Loops view it follows the blocks, in the sketch view version A.
  - Volume, mute, solo and fades are as you hear them. The loudest point is set to −1 dB.
  - Only recorded audio contains the real sound. Tracks without fitting audio use the guide sound or are left out. Use “Make all audio” first; the sheet names the tracks that are missing or have changed.
  - “Let the last notes ring out” adds the tail after the last bar. Turn it off for a file of exactly this length, for example for a loop. Use WAV for that, as MP3 adds a short silence.
- **DAWproject**: tracks, notes, controllers, tempo, and the audio recordings as extra tracks (WAV) with their volume, up to +6 dB. Bitwig Studio 5.0.9 or later opens it.
- **MIDI file**: for any other DAW.
- From the Loops view, the DAWproject contains every block as a clip at its place, looped at the length of its version. Audio of repeated blocks is cut to exactly one pass, with its tail laid over the beginning; in a block that plays once, the tail rings on behind it. The MIDI file contains the repetitions written out. A block with fades is exported as one piece of audio with clip fades that can be changed. The note clips and the MIDI file have no fades. Both files end with the last block. With blocks without end they run until all of these loops start together again, usually at most 64 bars.
- **Project file**: backup, without audio. The recordings can be made again from the notes.

Projects and recordings are kept only in the browser on this device. They are lost if the browser app is deleted or its data is cleared.

## Good to know
- “MS-70 ›” opens the [pedal app](../MANUAL.md), “DAW” there brings you back. Playback goes on, so you can shape the pedal sound while the selected track plays on the MiniFreak, also if it has an audio recording. “Play” next to “DAW” starts and stops the Sketchpad. The pedal stays as you leave it there.
- The arrow at the bottom right reloads the page to get a new version. The number below is the version. GitHub Pages can take up to 10 minutes to deliver an update.
- Undo and redo work until you reload or leave the page.

## Tested so far
Recording, playback, clock sync, input delay measurement and reloading were used on an iPad with MIDIWeb Browser, a MiniFreak, an MS-70CDR+ and an AMS-44. The DAWproject file matches the official schema, but importing it into Bitwig has not been tested yet. The blocks and audio functions of the Loops view and Capture have only been tested with simulated devices.
