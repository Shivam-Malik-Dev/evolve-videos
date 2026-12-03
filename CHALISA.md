# Series: हनुमान चालीसा — सरल अर्थ (Instagram, every morning 07:00 IST)

Reference episode (owner-approved style): specs/chalisa_d01.json  → day 1 = both opening dohas.
Our own look: night sky + saffron glow, "verse" card (label दोहा/चौपाई N), "meaning" word cards, "bigtext" cards, Pixabay Hanuman
illustrations by id. Never copy other channels' hooks, captions, art or wording — inspiration only.

## Plan (2 lines per day)
- दिन 1: opening dohas 1–2 ✅ (2026-11-28)
- दिन 2: चौपाई 1–2 ✅ (2026-11-29)
- दिन 3: चौपाई 3–4 ✅ (2026-11-30)
- दिन 4: चौपाई 5–6 ✅ (2026-12-01)
- दिन 5: चौपाई 7–8 ✅ (2026-12-02)
- दिन 6: चौपाई 9–10 ✅ (2026-12-03)
- दिन 2: चौपाई 1–2 · दिन 3: 3–4 · दिन 4: 5–6 · … · दिन N: चौपाई (2N−3)–(2N−2) · दिन 21: चौपाई 39–40
- दिन 22: closing doha + series wrap-up ("कल से नई series: श्रीमद्भगवद्गीता")
After दिन 22 → the very next morning start the Gita series automatically (owner approved) — follow GITA.md.

## Progress (update after each post)
last_day_posted: 6   (दिन 6 scheduled 2026-12-03 07:00 IST)
first_automatic_date: 2026-11-29   — if today (IST) is before this date, make nothing: just message the owner "दिन 1 already scheduled" and stop.

## Voice engine (owner-approved 2026-11-27): Indic Parler-TTS, speaker Aman
Setup (in addition to RUNBOOK §1): `pip install --break-system-packages -q torch "protobuf>=5.26" git+https://github.com/huggingface/parler-tts.git`
and export HF_TOKEN (given in the task prompt). First run downloads ~3.7 GB. Rendering ≈ 20 min for a 95 s reel: run
make_reel.py with nohup in the background and poll. If Parler fails (install/token/timeout), fall back to the Edge voice by
removing "engine"/"speaker" from the spec, and tell the owner.

## Reel cover (owner request 2026-11-28) — same artwork every day, only the day changes
Add to every spec: "cover": {"kind": "series", "bg": "id:8598225", "title": "हनुमान चालीसा", "day": "दिन NN", "sub": "चौपाई X–Y • सरल अर्थ"}
Buffer free plan: firstComment is NOT available (400 "requires a paid plan") — omit it.
make_reel.py appends the cover as the last 0.6 s and prints "cover_offset_ms" → use it as the Buffer thumbnailOffset.

Story scenes (e.g. Hanuman leaping to Lanka, Ram–Sita, Sanjeevani mountain) should use ai: prompts per VISUALS.md; keep the series cover artwork fixed.

## Episode recipe (75–100 s)
Spec must include: "engine": "parler", "speaker": "Aman", "music": "devotional_bg.mp3", "music_volume": 0.9, "bells": true (temple bells at start + before each verse card). Voice expression is automatic per sentence — write with ?, !, ... and short punchy lines where emotion should change.

1. hook (own curiosity question about the day's lines, never a generic one) + "हनुमान चालीसा • दिन N" hook_text
2. "आज के दो चौपाई" → verse card for each line pair (mood verse, slow recitation)
3. meaning cards for difficult words; a relatable everyday example; one surprising detail/story behind the line (Ramayan reference)
4. shock/twist line → lesson for life ("Evolve" angle: inner change)
5. CTA: next day's lines + one curiosity question, follow, comment "जय बजरंगबली" / one-word answer question
Hanuman image ids that look good: 8598225, 8727643, 8797246, 8783406, 8743529, 8743534, 8743528 (+ search "img:hanuman" for new ones; look before using).
Caption: "🚩 हनुमान चालीसा | दिन N | <question>" + 2-line summary + comment ask + #HanumanChalisa #Hanuman #JaiShriRam #Bajrangbali #EvolveUnfiltered

## Text (Gita Press version — cross-check spelling with a reliable source before each episode)
दोहा 1: श्रीगुरु चरन सरोज रज, निज मनु मुकुरु सुधारि। बरनउँ रघुबर बिमल जसु, जो दायकु फल चारि॥
दोहा 2: बुद्धिहीन तनु जानिके, सुमिरौं पवन-कुमार। बल बुद्धि बिद्या देहु मोहिं, हरहु कलेस बिकार॥
1 जय हनुमान ज्ञान गुन सागर। जय कपीस तिहुँ लोक उजागर॥
2 राम दूत अतुलित बल धामा। अंजनि-पुत्र पवनसुत नामा॥
3 महाबीर बिक्रम बजरंगी। कुमति निवार सुमति के संगी॥
4 कंचन बरन बिराज सुबेसा। कानन कुंडल कुंचित केसा॥
5 हाथ बज्र औ ध्वजा बिराजै। काँधे मूँज जनेऊ साजै॥
6 संकर सुवन केसरीनंदन। तेज प्रताप महा जग बंदन॥
7 बिद्यावान गुनी अति चातुर। राम काज करिबे को आतुर॥
8 प्रभु चरित्र सुनिबे को रसिया। राम लखन सीता मन बसिया॥
9 सूक्ष्म रूप धरि सियहिं दिखावा। बिकट रूप धरि लंक जरावा॥
10 भीम रूप धरि असुर सँहारे। रामचंद्र के काज सँवारे॥
11 लाय सजीवन लखन जियाये। श्रीरघुबीर हरषि उर लाये॥
12 रघुपति कीन्ही बहुत बड़ाई। तुम मम प्रिय भरतहि सम भाई॥
13 सहस बदन तुम्हरो जस गावैं। अस कहि श्रीपति कंठ लगावैं॥
14 सनकादिक ब्रह्मादि मुनीसा। नारद सारद सहित अहीसा॥
15 जम कुबेर दिगपाल जहाँ ते। कबि कोबिद कहि सके कहाँ ते॥
16 तुम उपकार सुग्रीवहिं कीन्हा। राम मिलाय राज पद दीन्हा॥
17 तुम्हरो मंत्र बिभीषन माना। लंकेस्वर भए सब जग जाना॥
18 जुग सहस्र जोजन पर भानू। लील्यो ताहि मधुर फल जानू॥
19 प्रभु मुद्रिका मेलि मुख माहीं। जलधि लाँघि गये अचरज नाहीं॥
20 दुर्गम काज जगत के जेते। सुगम अनुग्रह तुम्हरे तेते॥
21 राम दुआरे तुम रखवारे। होत न आज्ञा बिनु पैसारे॥
22 सब सुख लहै तुम्हारी सरना। तुम रच्छक काहू को डर ना॥
23 आपन तेज सम्हारो आपै। तीनों लोक हाँक तें काँपै॥
24 भूत पिसाच निकट नहिं आवै। महाबीर जब नाम सुनावै॥
25 नासै रोग हरै सब पीरा। जपत निरंतर हनुमत बीरा॥
26 संकट तें हनुमान छुड़ावै। मन क्रम बचन ध्यान जो लावै॥
27 सब पर राम तपस्वी राजा। तिन के काज सकल तुम साजा॥
28 और मनोरथ जो कोई लावै। सोइ अमित जीवन फल पावै॥
29 चारों जुग परताप तुम्हारा। है परसिद्ध जगत उजियारा॥
30 साधु संत के तुम रखवारे। असुर निकंदन राम दुलारे॥
31 अष्ट सिद्धि नौ निधि के दाता। अस बर दीन जानकी माता॥
32 राम रसायन तुम्हरे पासा। सदा रहो रघुपति के दासा॥
33 तुम्हरे भजन राम को पावै। जनम जनम के दुख बिसरावै॥
34 अंत काल रघुबर पुर जाई। जहाँ जन्म हरि-भक्त कहाई॥
35 और देवता चित्त न धरई। हनुमत सेइ सर्ब सुख करई॥
36 संकट कटै मिटै सब पीरा। जो सुमिरै हनुमत बलबीरा॥
37 जै जै जै हनुमान गोसाईं। कृपा करहु गुरुदेव की नाईं॥
38 जो सत बार पाठ कर कोई। छूटहि बंदि महा सुख होई॥
39 जो यह पढ़ै हनुमान चालीसा। होय सिद्धि साखी गौरीसा॥
40 तुलसीदास सदा हरि चेरा। कीजै नाथ हृदय महँ डेरा॥
दोहा (अंत): पवनतनय संकट हरन, मंगल मूरति रूप। राम लखन सीता सहित, हृदय बसहु सुर भूप॥
