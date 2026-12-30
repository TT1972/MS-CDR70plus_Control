# MS-70CDR+ Control – User Manual

MS-70CDR+ Control is a web page that controls a Zoom MS-70CDR+ effects pedal over USB MIDI. It runs in any browser with Web MIDI and SysEx support. On an iPad use the app **MIDIWeb Browser**.

Page: https://tt1972.github.io/MS-CDR70plus_Control/

> **Warning – use at your own risk.** This is an unofficial hobby project, not made or supported by Zoom. It writes data to the pedal via SysEx. Before you try it, back up all your patches (☰ → **Back up all patches from pedal**) and keep a copy outside the browser (☰ → **Save library file…**). The software is provided "as is", without warranty of any kind. The authors accept no liability for lost patches or damage to the pedal or any other device.

---

## 1. Setup

1. Connect the MS-70CDR+ to the iPad (or computer) via USB, directly or through a hub or docking station.
2. iPad: install **[MIDIWeb Browser](https://apps.apple.com/app/midiweb-browser/id6757226617)** from the App Store.
3. Open the page address in MIDIWeb Browser. On first use, the app asks for MIDI access: tap **Allow**. The page then connects to the pedal by itself. The dot at the top left turns turquoise when the pedal is connected. If it stays red, check the cable and tap **Connect**.
4. **Recommended:** switch **Auto Save off** in the pedal's settings. With Auto Save on, the pedal stores every change into the current patch slot after a few seconds, even without tapping Store. With Auto Save off, nothing is stored until you tap **Store**.
5. Optional: add the page as a favourite in MIDIWeb Browser.

**Note:** The older app "Web MIDI Browser" is not recommended. It is no longer maintained and crashes when it goes to the background.

---

## 2. The top bar

| Element | Function |
|---|---|
| ● | Connection status: turquoise = pedal connected, red = not connected |
| ◀ ▶ | Previous / next patch |
| Patch number and name | Tap to open the **patch overview** |
| *edited* | Shown when the current patch has changes that are not stored |
| **Bypass** | Turns all active effects off; tap again to turn exactly those effects back on |
| **Store** | Stores the current chain into a slot of your choice |
| **Learn** | Only shown when a MIDI controller is chosen: assign controller knobs to sliders (see chapter 8) |
| **Fav.** | Shows the favorites (★ in the detail view) of the current patch as big vertical faders. ◀ ▶ in its header switch patches; **Close** returns. Edits are not stored until you tap **Store**. |
| **Live** | Opens the **performance mode** with setlists (see chapter 9) |
| **DAW** | Opens the [MIDI Sketchpad](sketchpad/README.md), a recorder for MIDI and audio sketches. Bypass or solo is ended first. **MS-70 ›** there brings you back. Opened that way, the Sketchpad keeps playing, and **Play** next to **DAW** starts and stops it |
| ☰ | Opens the **library** and tools |

Below the bar, a status line shows progress and messages.

---

## 3. Playing and editing a patch

Each effect of the chain is shown as a card, in the order of the chain.

- **ON / OFF** turns the effect on or off.
- **S** (solo) turns all other effects off, so you hear only this effect. Tap **S** again to turn exactly the previously active effects back on. Tapping **S** on another effect moves the solo there. While solo is on, Store, moving and changing effects are blocked; Bypass or turning an effect on or off by hand ends solo.
- **Sliders** set the parameters. Names and values are shown as on the pedal (note values such as 1/4, 1/8T = triplet, 1/4. = dotted).
- **Turquoise frame:** the effect currently shown on the pedal's display. Tap a card (not a button) to show that effect on the pedal. Selecting an effect on the pedal moves the frame as well. When you switch patches, effect 1 is selected.
- Changes made on the pedal itself (knobs, switches) appear on the page automatically.
- Kick FLNG, Exciter and LoopRoll have their own **ON/OFF** parameter (LATCH/UnLATCH). With UnLATCH the pedal starts these effects switched off when the patch is loaded, so the page shows them as OFF too. Tap ON to switch them on.

### Detail view
Tap the **effect name** on a card (or ⋯ → **Details**) to open the detail view of that effect:
- Left: a coloured card with the effect name and category, **ON/OFF**, **Solo** and **Change effect…**.
- ☆ in front of a parameter marks it as a favorite (max. 8 per patch). **Fav.** in the top bar shows them as big faders. In setlists favorites are only a preselection: when you add this patch to a setlist, they become the entry's big faders (see chapter 9). Changing stars later does not change existing setlist entries.
- Right: wide sliders for finer adjustment, with **−** and **+** buttons that change the value by one step.
- ◀ ▶ at the top switch to the previous or next effect of the chain; **Close** returns to the cards.
- With a MIDI controller chosen (chapter 8), a **Learn** button appears at the top of the detail view as well. It works as in the card view: tap Learn, tap a slider or ON/OFF, turn or press a control; tap an assigned slider in Learn mode to **Unassign** it.

All changes go to the pedal's edit buffer first. They are kept only if you tap **Store** (or if Auto Save is on).

---

## 4. Building effect chains

### Reorder effects
- **Drag:** hold the ⠿ grip at the top left of a card and drag it onto another position. The target lights up orange; release to move the effect there.
- **Arrows:** ◀ ▶ on a card swap it with its neighbour.

### Change, add, remove
Tap **⋯** on a card:
- **Change effect** – choose another effect for this position.
- **Add effect after** – insert a new effect behind this one.
- **Remove** – delete the effect (not possible for the last remaining effect, since the pedal needs at least one).

**+ Add effect** at the end of the chain appends an effect. A chain can hold up to 6 effects. The effect picker is sorted by category: Dynamics, Filter, Modulation, SFX, Delay, Reverb.

### Rename a patch
☰ → *Current patch* → type a name (up to 28 characters) → **Rename**.

### Start a new chain
☰ → **Start a new chain** → choose the first effect. The current patch is replaced by a chain with just this effect and the name "New chain". Then add more effects and tap **Store**.

---

## 5. Storing

Tap **Store**:
- At the top you see what will be stored (name and chain).
- Below, you see what is **currently stored** in the selected slot. The current slot is preselected.
- Tap any slot in the grid to select it; its content is read from the pedal and shown.
- Tap **Store in slot N** and confirm. If you chose another slot, the pedal switches to that slot afterwards.

Turn Bypass off before storing, otherwise the patch would be stored with all effects off.

---

## 6. Patch overview

Tap the patch name in the top bar. All slots are shown with number and name; the current one is framed. Tap a slot to switch to it. Names are read from the pedal the first time the overview opens; **Refresh** reads them again.

If the current patch has unsaved changes, the page asks before switching.

---

## 7. Library (☰)

The library is an archive on the iPad, separate from the pedal. Nothing in the library changes the pedal unless you write it there.

### Current patch
- **Save to library** – keeps a copy of the current patch (an unchanged patch is not saved twice).
- **Save file…** – opens the share sheet; choose *Save to Files* to store a `.70cdrp.zptc` file, e.g. on the iPad or in Google Drive. On a computer, the file is downloaded as usual.
- **Copy as text** – copies the patch as text, e.g. to paste into a note.

### Saved patches
Tap a name to show its actions:
- **Try on pedal** – plays the patch right away without storing it. **Only with Auto Save off!** With Auto Save on, the pedal stores it in the current slot by itself. The page asks about this before trying (until you tap *Don't ask again*).
- **Store permanently in slot … Write** – stores it permanently into the chosen slot (its original slot is preselected). The slot choice applies only to this button; *Try on pedal* always plays the patch in the current slot without storing it.
- **Save file…** / **Delete**.

### Backups
- **Back up all patches from pedal** reads every slot and keeps them as one backup group.
- Open a backup group to see its patches. **Restore to pedal** writes every patch back to its original slot (after a confirmation). **Delete this backup** removes the group from the library.
- Make a fresh backup before restoring or experimenting.

### Export and import
- **Copy library as text** / **Save library file…** exports the whole library as one `.json` file. A `.zptc` file always holds exactly one patch, so a collection needs this container format.
- **Open file…** imports `.zptc` patch files (also from sym.bios.is) and library `.json` files from the Files app, including Google Drive or iCloud.
- Pasted text (patch or library) can be imported with **Import pasted text**.

The library is stored in the app's website data. It is lost if the browser app is deleted or its data is cleared, so keep a library file in Files or Google Drive.

---

## 8. MIDI controller (knobs for sliders)

You can control sliders and ON/OFF buttons with a hardware MIDI controller, e.g. a Midi Fighter Twister or the knobs of a synthesizer. The controller must be connected to the same iPad as the pedal (USB hub or docking station). It must send MIDI control change (CC) messages; everything else is ignored.

1. ☰ → **MIDI controller**: choose the controller in the list. A **Learn** button appears in the top bar.
2. Tap **Learn**. All sliders and ON/OFF buttons get a dashed frame.
3. Tap a slider (or an ON/OFF button), then turn the knob (or press the button) on the controller. The parameter name turns turquoise with a dot: it is assigned. Repeat for more sliders.
4. Tap **Done**.

Turning the knob now moves the slider and the pedal parameter over the slider's full range. A button value of 64 or more switches the effect on, below 64 off. Each control can be assigned to only one target; assigning it again moves it.

To remove an assignment, tap **Learn**, tap the assigned slider or ON/OFF button and then **Unassign** in the line below the top bar. You can also remove assignments in the list under ☰ → MIDI controller.

Options in ☰ → MIDI controller:
- **Knob follows the position in the chain** (default): a knob controls e.g. the first parameter of effect 2, whatever effect is there. **…the effect type**: a knob controls e.g. the delay time of any patch that contains this delay.
- **Send values back (LED rings)**: sends the current values to the controller, so the LED rings of a Midi Fighter Twister show them. Leave it off for synthesizers, which would change their sound.
- The list shows all assignments; **Remove** deletes one, **Clear all assignments** deletes all.

Changes by the controller are like changes on the screen: they are played on the pedal and only stored with **Store**.

## 9. Performance mode (setlists)

For playing live: step through a list of patches with big buttons or by MIDI.

**Setlists** – tap **Live** in the top bar.
1. Choose a setlist or create one with **New**; rename it with the name field and **Rename**.
2. Tap patches in the grid to append them. The same patch can appear several times. Reorder with ↑ ↓, remove with ✕. Patches already in the setlist are highlighted with ✓ (and a count if used more than once); a short message at the bottom confirms each added patch. The first cell **Dry – all effects off** adds a pause without effects: in the performance view it keeps the patch before it loaded and switches all its effects off (like **Bypass**, no patch change, no gap). The next entry switches them on again (same patch) or loads its own patch.
3. **Faders (n)** next to an entry opens the fader page for this entry: it lists the effects of the patch with all parameters. Tap up to 8 parameters (★); the order of tapping is the order on screen. **◀ Setlist** goes back. Each entry has its own choice, so the same patch can use different faders in different setlists or at different positions. Favorites from the detail view are preselected when a patch is added.
4. Optional: **Program Change from another device** – choose the input (e.g. your synthesizer), the channel and the mode:
   - *Every Program Change = next patch*: any Program Change goes one step forward.
   - *Program number = position in the setlist*: program 1 selects the first entry, program 2 the second, and so on.
   Program Changes from the pedal itself are ignored.
5. **Save setlists file…** / **Copy setlists as text** export all setlists; import them with ☰ → Open file… or pasted text.
6. Tap **Start ▶**.

**Performance view**
- Large **◀ ▶** buttons on both sides switch to the previous or next patch of the setlist. The centre shows the patch name, the position and the next patch, and compact effect cards.
- **Big faders:** the parameters chosen with **Faders (n)** for this setlist entry appear as large vertical faders side by side, each showing effect, parameter and value, with − / + buttons for single steps. Drag a fader up or down, or tap anywhere on it to jump. **Show all effects** (top right) switches to the compact cards of all effects; **Show faders** switches back. Each patch change starts with the faders. Entries without faders show the compact cards only. Setlists and faders are stored on this device and in the setlists file.
- Sliders and ON/OFF work as usual, but nothing is stored: switching on discards the changes without asking (keep Auto Save off on the pedal).
- With a MIDI controller chosen (chapter 8), **Learn** at the top lets you assign a button (CC) or key (note) to ◀ or ▶: tap Learn, tap the arrow, press the control.
- The screen stays on while the performance view is open (where the browser supports this).
- **Exit** returns to the normal view.

## 10. Troubleshooting

| Problem | What to do |
|---|---|
| Red dot, "No Zoom MS pedal found" | Check the USB connection, then tap **Connect** or reload the page. |
| Page does not react after switching apps | Reload the page or tap **Connect**. If that does not help, close the browser app completely and open it again. |
| A change does not arrive on the pedal | ☰ → **Copy MIDI log** and send the text to whoever maintains the page. |
| A patch was overwritten unexpectedly | Auto Save is probably on. Restore the patch from a backup (☰ → backup → patch → Write) and turn Auto Save off. |
| New version not visible | GitHub Pages caches the page for up to 10 minutes. Reload later. |

The **Session trace** (☰, bottom) records connects and app switches and survives crashes. **Copy trace** copies it for troubleshooting.

---

## 11. Credits

Protocol, effect table and patch handling are based on [zoom-explorer](https://github.com/thammer/zoom-explorer) by Thomas Hammer (MIT License).
