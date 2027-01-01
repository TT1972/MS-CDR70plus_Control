# Music theory trainer

A small practice app for short evening sessions, in German or English. It plays a few notes or names a chord, you answer on a MIDI keyboard or on the keys on the screen.

**Page:** https://tt1972.github.io/MS-CDR70plus_Control/theory/ (on iPad: open in the [MIDIWeb Browser](https://apps.apple.com/app/midiweb-browser/id6757226617) app)

## Exercises
The names below are the German ones.

- **5 Minuten:** a scale to warm up, then melodies, intervals and triads in turn, and one broken chord after about five minutes. An exercise is never cut off. The clock stops while the app is in the background or nobody plays for a minute. The app picks what is due. After a solved exercise it goes on by itself after a few seconds, but never while you hold keys or something is playing. “Weiter” goes on at once.
- **Tonleitern:** play the scale of the chosen key over one octave, up and back down, in any octave. Finger numbers (1 is the thumb) stand above the staff and on the keys already found, for the right or the left hand. Below the staff you see where whole and half steps follow. After a wrong note the app says “higher” or “lower”. It also says when the thumb passes under or the middle finger crosses over. MIDI cannot tell which finger was used, so the app does not check it. Fingering sources: [University of Evansville](https://faculty.evansville.edu/gu2/Scales.htm), [Wheaton College](https://www.wheaton.edu/media/migrated-images-amp-files/media/files/academics/faculty/horn-dp/DPH-FINGERINGS-FOR-SCALES.pdf).
- **Melodien finden:** play a short melody by ear. After a wrong note the app only says “higher” or “lower”, it never shows the right key. The octave counts: the keys on the screen are the keys you play. The right note in another octave gets a hint, but is not a mistake. Up to level 3 the first note is given and its key marked “Start”, from level 4 on you find it from the tonic. Notes appear on the staff as you find them. Six levels, from two notes in steps to five notes with leaps. Three good melodies in a row (at most one wrong note each) lead to the next level, three misses in a row back to the previous one.
- **Terz und Quinte:** find the third or the fifth above a given note of the scale. After solving, numbers on the keys count the semitones, and the app names the size (major, minor, perfect, diminished). It starts with thirds on steps 1, 4 and 5.
- **Dreiklänge:** build the triad on a step of the scale, first note by note, then all three together in root position, in any octave. It starts with steps 1, 4 and 5 and adds another one for each triad that sits.
- **Bach:** hold a triad and the app breaks it up like the first bar of the Prelude in C major (Well-Tempered Clavier I).

Keys: C major and G minor (natural). Some melodies are openings of works in the public domain, the others are made up by the app.

## Sound
The piano sound is calculated in the browser. With “Ton kommt vom” set to the synth, the exercises go out as MIDI notes on channel 1, and the synth is expected to sound its own keys.

## Details
- One file, `index.html`, plus fonts. No server, no tracking. Progress is kept in the browser (`localStorage`, `theory.v1`).
- All MIDI inputs are used except ports of Zoom devices and DAW control ports.
- **Sprache / Language** on the start page switches texts and note names (German H and B are English B and B♭). The first start follows the language of the browser. In the code, every text is a pair: `tr("deutsch", "english")`.
- `VERSION` is the number of the last pull request that changed the app.
- Text font: Instrument Sans. Music symbols: outlines from Bravura, embedded in the page. Both under the SIL Open Font License, see `fonts/`.
