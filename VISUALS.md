# Visuals must MATCH the script (owner's #1 complaint 2026-11-30)

Random stock clips are no longer acceptable as the main visuals. For EVERY block choose visuals in this order:

1. **Data / explainer graphics** whenever the line has numbers, places, comparisons or a process
   (tools/viz.py): `chart`, `flow`, `headline`, `text`, and **`india_map`** (state-wise values, e.g. seats per state:
   {"type":"india_map","title":"...","values":{"Uttar Pradesh":80,...},"labels":["Uttar Pradesh","Tamil Nadu"],"note":"..."}).
2. **`ai:<english prompt>`** — an AI image generated for exactly this line (FLUX via Pollinations, free, commercial use OK).
   Write a concrete visual prompt: who/what, where, era, mood, camera. e.g.
   `ai:Indian Parliament building in New Delhi at dusk, dramatic sky, wide shot`
   `ai:crowded Lok Sabha chamber debate, members standing and arguing, wide angle, warm light`
   `ai:map of India split into north and south halves with glowing border, symbolic, dark background`
   `ai:ancient Indian warrior Barbarik with three arrows on a hill at sunset`
   Rules: never ask for a real living person's face or name (no politicians' likeness) — show places, crowds, symbols,
   documents, maps, silhouettes instead; no logos/brands; no gore. For deities use respectful traditional art style.
3. **`wiki:<search>`** — real freely-licensed photo/map/document from Wikimedia Commons (e.g. `wiki:Parliament House New Delhi`,
   `wiki:Sansad Bhavan`, `wiki:India census 2011 map`). The builder writes *_credits.txt → paste those lines into the
   description under "📷 Image credits". Skip photos whose main subject is a real person.
4. Pixabay (`id:`, `img:`, video query) only for generic atmosphere (rain, crowd, city at night) — max 20% of shots.

Each broll list can mix sources: `["ai:...", "wiki:...", "india city"]` — one entry per ~3–4 s of speech.
After rendering ALWAYS look at a frame grid; any shot that doesn't clearly match its line → replace the prompt and re-render.
AI images take ~15 s each on the free keyless endpoint (if POLLINATIONS_KEY is set it's faster) — budget the time.

## Covers & thumbnails (owner: must look attractive)
- Backgrounds come from `ai:` prompts made for the cover (bold, high-contrast, one clear subject, dramatic light), not video frames.
- YouTube long-video thumbnail: tools/thumbnail.py on an `ai:` background generated at 1344x768.
- YouTube Shorts: add "cover": {"kind":"story","position":"start","bg":"ai:<prompt>","line1":"<≤12 chars>","line2":"...","tag":"..."} →
  the cover is the FIRST 0.6 s, which YouTube uses as the Short's thumbnail in most places.
- Instagram reels: "cover" with position "end" (default) + thumbnailOffset = cover_offset_ms (already in RUNBOOK/CHALISA).

## Thumbnail command (tested Nov 30)
python3 tools/thumbnail.py "ai: <vivid english scene, one clear subject, strong colours>" /tmp/<slug>-thumb.png "LINE1 (2–4 words, question/shock)" "LINE2 (2–4 words)" "TAG" [none|up|down]
- Text sits on the left 60% (auto-fit), image stays vivid on the right, yellow frame. Look at the _1280.png before publishing.
- Keyless Pollinations: ~1 image / 15 s; logo is auto-cropped. Wikimedia Commons often rate-limits (429) the shared IP — wiki: then
  falls back to an AI image of the same subject automatically, so prefer ai: for anything that is not a real document/map.
