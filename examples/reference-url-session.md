# Example: creator pastes a reference URL

Creator: "Make me a video like this one, but about the Suez Canal: <YouTube URL>"

1. Mode B detected. Interview asks only what is missing: audience, length, voice route.
2. `reference_teardown.py "<URL>" --out suez/reference --max-minutes 10`
   Measured (real run on a Johnny Harris video, first 3 min): 18 hard cuts/min, median shot 0.96 s,
   first change at 3.0 s, 159 words/min, −16.6 LUFS, dark, mid saturation, warm browns.
3. Contact sheet viewed: relief maps, documentary footage, on-screen measurements, handwritten labels.
4. `style_picker.py --teardown suez/reference/teardown.json --topic "suez canal shipping"`
   → 1. johnny-harris-style (topic: canal, shipping, route; looks like reference)
     2. visual-capitalist-data-style (trade numbers as inserts)  3. kings-and-generals-war-map-style
5. Verdict to the creator:
   "This is a Johnny-Harris-style map documentary: fast cuts (18/min), 159 words a minute, maps that dive
   from globe to street level. Closest style: `johnny-harris-style`, with `visual-capitalist-data-style`
   for trade-volume charts. Keep: hook in 3 s, map dives, measured distances. Make yours: palette, type,
   music, script; no reused footage. Use johnny-harris-style?"
6. Creator: "yes". Gate recorded. Progress card:
   `Step 1 of 12 · Topic · using topic-discovery · next: research (deep-topic-research)`
   (topic is already given, so step 1 is approved immediately and research starts).
