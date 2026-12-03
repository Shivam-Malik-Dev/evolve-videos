# Learnings from real performance data (updated every Sunday by the weekly review task)

Rules here override STYLE.md / YOUTUBE.md defaults. Keep each rule short with the evidence (video, metric, date).

## Owner feedback (manual)
- 2026-11-27: YouTube voice too slow → long videos rate +10%, Shorts +20%. Instagram reel voice (+18%) is approved as is.
- 2026-11-27: Owner approved Barbarik reel style (Instagram) and Harshad Mehta documentary style (YouTube).

- 2026-11-30 (run note): Buffer `firstComment` needs a paid plan (400 error) — pin the CTA comment manually; keep it spoken in the video.
- 2026-11-30 (run note): make_reel cover concat failed on SAR mismatch; fixed with setsar=1 before concat.

## Data-driven rules
_Review 2026-11-29 (only ~2.5 days of data, 4 reels + 3 YT posts — treat as provisional; re-check 2026-12-06)._
1. **Hook problem, not length problem:** every reel loses viewers at ~16 s no matter its length (avg watch 16.0 s Barbarik 67 s, 15.6 s Urmila 72 s, 16.1 s Chalisa-1 93 s, 15.5 s Chalisa-2 98 s → only 17–24% retention). Give the twist/payoff tease in the first 3 s and put a re-hook ("लेकिन असली बात…") at 12–15 s. Story reels: target 45–60 s, not 70 s+.
2. **Emotional Ramayan/Mahabharat sacrifice stories = reach:** Urmila 341 views / 310 reach, Barbarik 201 / 170 vs Chalisa-1 152 / 123. Keep the evening story reel on "untold sacrifice/hero" angles.
3. **Chalisa = loyalty, not reach:** Chalisa-1 has the best eng. rate (13.8% vs 4.8–7.1%) and most saves (3 of 5 total). Keep the 07:00 series for loyal followers; do not judge it on views.
4. **Caption-only CTAs don't work:** 0 comments on all 9 posts (IG + YT) despite caption asks. Add a SPOKEN one-word CTA inside the video at ~20–25 s (e.g. "कमेंट में सिर्फ़ 'जय श्री राम' लिखो") and pin it as first comment.
5. **0 follows from 727 IG views / 632 reach this week:** end every reel with a spoken series hook ("कल की कहानी इससे भी बड़ी है — फॉलो कर लो") so viewers have a reason to follow.
6. **Posting time:** 19:00 IST story reel (Urmila 341) out-performed the 14:47 one-off (Barbarik 201). Keep 19:00 for story reels. Not enough data to judge 07:00 Chalisa or YT 18:00/18:30 slots — no time change recommended yet.
- YouTube: too little data (Harshad long 17 views, teaser Short 23, Roopkund Short metrics not yet synced; YouTube Analytics returned no rows yet). No YT rule this week.

## Weekly log (for week-over-week comparison)
| Week ending | IG reels | IG views | IG reach | IG likes | shares | saves | follows | YT posts | YT views (Buffer) | YT subs gained |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-29 (launch, 27–29 Nov) | 4 | 725 | 632 | 36 | 4 | 5 | 0 | 3 sent | 40 | n/a (Analytics empty) |
- 2026-12-01 (run note): setsar=1 fix for the cover concat was missing from make_reel.py — now actually committed. Keyless Pollinations sometimes fails for minutes (falls back to random Pixabay video, e.g. a city bus) and renders deities/brides poorly or too revealing; for Krishna/warriors prefer the curated Pixabay ids (8674031, 9252299, 9252303, 9252305), keep ai: for scenes/objects, and always check the grid.
- 2026-12-02 (run note): AI images of Hanuman/Surya came out wrong (horse rider, child, bearded man) → use curated Pixabay Hanuman ids for the deity and ai: only for scenes without people (sun, chariot from afar, manuscript + diya). parler_engine now caches each sentence wav (+.key sidecar), so re-rendering after visual fixes takes ~2 min instead of 25 (delete only src_/seg_ files of changed blocks, not the whole /tmp/out_work).
- 2026-12-02 (run note): `ai:` prompts asking for a "map of India" give WRONG/foreign map outlines (legally sensitive in India) — never prompt AI for India maps; use the `india_map` viz (also good as a thumbnail bg). Chapter cards in make_doc had letter-spacing 1, which broke Devanagari shaping in libass — fixed (Spacing 0). `chart` viz draws a LINE — use `text` for category comparisons (e.g. votes for vs against); `→`/`✔` glyphs don't render in viz fonts.
- 2026-12-02 (run note, evening): Parler reel ran 82.6 s with ~218 words → keep story scripts ≤ ~195 words (≈75 s). Plain Pixabay 'storm clouds dark' video came out as an empty blue frame; repeated broll entries cycle when a block needs more shots than entries given — give one entry per ~3 s.
- 2026-12-03 (run note): india_map labels print the state's value — for highlight-only maps use "colors" + "label_names" without "values". A 146-word Parler Short ran 54.9 s; 118 words = 45.7 s → keep standalone Shorts ≤ ~120 words.
- 2026-12-03 (run note): keyless AI gave a horse-faced figure for 'princesses in a chariot' and a black egg for 'Shiva lingam on a peak' — avoid multi-person close-ups in chariots (use curated ids) and describe a lingam inside a cave temple with flowers + diya. For female leads on covers, prompt a silhouette 'seen from behind, saree with veil' to avoid revealing outfits.
