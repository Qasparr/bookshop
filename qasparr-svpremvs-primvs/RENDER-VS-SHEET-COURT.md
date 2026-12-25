# LA DAME VOLÉE — DETROIT 91
## Render-vs-Sheet Court — Gemini render sung words vs written sheet

**Render:** `~/workspace/user/media_library/video/5d/5dae8db4e6be4fd933529e5a387acc810747700f6a9cdb58e61c3402d0dbaddb.mp4` (182.13s video / 182.10s AAC stereo / 180.0s mov_text subtitle stream)
**Sheet:** `LA-DAME-VOLEE-DETROIT-91-LYRICS.md` (93 bars) · **English:** `LA-DAME-VOLEE-ENGLISH-TRANSLATION.md`
**Court date:** 2026-12-25 · **Method:** local only, no third-party/cloud transcription.

---

## Verdict first (counts)

| Seat | Count | Bars |
|---|---:|---|
| ANCHOR / ANCHOR-PARTIAL — key sung words recognizably heard by local whisper | 5 | 1, 2, 5, 16 (partial), 17 |
| CONSISTENT-BLUR — phonetic shape in seat, words not separable | 12 | 3, 4, 6, 7, 8, 9, 12, 13, 14, 15, 18, 19 |
| STRUCTURE-CONSISTENT — audio event matches sheet staging, words unseated | 3 | 59, 92, 93 |
| NOT-SEATED — sung words unproven either way | 73 | all remaining bars |
| **Total** | **93** | |

**Input-subtitle differences from sheet (proven, byte-level):** 1 dropped bar (**59**), 2 truncated bars (**85, 86**), 1 bar split into 3 slots (**92**), speaker labels dropped on every chorus/tag-team bar, and punctuation-only changes (trailing “—” removed, curly apostrophes straightened, “Nguvu za pamoja !” → “Nguvu za pamoja!”) on 44 further bars. Every other input line is word-identical to the sheet.

**The honest headline:** the local model proves the render *is* singing the sheet's opening (bars 1–19 phonetically, anchors at 1/2/5/16/17) and proves the *input* truncations/drops above. It does **not** prove per-bar sung words for bars 20–93. Anyone claiming a full sung transcript from this render with the house tools is inventing. The lift is a larger local model (small/medium/large) or Johnathan's ear verdict seat-by-seat — see §V.

## I. Apparatus and proof it ran

- Binary found: `~/workspace/resonance/tools/whisper.cpp/build/bin/whisper-cli`; model found: `~/workspace/resonance/tools/whisper.cpp/models/ggml-base.bin` (142 MB, multilingual **base** — the only real model on disk; the `for-tests-*` files are test stubs). No small/medium/large model exists in `~/workspace` (searched `ggml-*.bin`).
- Audio extracted with ffmpeg: 16 kHz mono WAV; second pass vocal-enhanced (center pan, 120 Hz high-pass, 7 kHz low-pass, dynaudnorm). Mean volume −14.9 dB, max −0.6 dB.
- Passes run: full-file auto (detected **fr, p=0.852**), full-file en, full-file fr — all returned only `[Musique]`/`[MUSIC]` segments: at default thresholds whisper-base classifies the sung orchestral render as music, not speech.
- Chunked passes (15–20s windows, fr/en, `-sns` suppress-non-speech) returned empty for most windows until entropy/logprob rejection was relaxed (`-et 5.0 -lpt -5.0`), which unlocked bars 1–19 and gibberish/loops elsewhere (e.g. chorus window: “Et nous l'aillons” ×4; verse-2 windows: empty / “C'est ça !” / “...”; verse-3 windows: hallucination loops). Those failures are printed in the table as NOT-SEATED, not smoothed over.
- Subtitle stream extracted to SRT: 95 cues. Cue 1 = music 0–10.3s. Each later cue is a rolling 3-line window; the newest (bottom) line is the entering bar. **Subs are the input lyrics, not a transcript** — used here only as (a) proof of what was fed to Gemini and (b) a timing grid. Entry times in the table are sub-cue starts, ±1 slot against true sung onset.

## II. Timing / structure court (audio vs sheet staging)

Slot = time between entering sub lines. Sheet claims 93 BPM throughout; the render's input grid does not hold one tempo:

| Section | Bars | Slot | Implied BPM if slot = 1 bar of 4/4 |
|---|---|---:|---:|
| Intro (music only) | — | 10.300s total | — |
| Verse 1 | 1–26 | 1.288s | 186.3 (half-bar feel at 93) |
| Chorus 1 | 27–34 | 1.288s, then 2.575s | 93.2 from bar 28 |
| Verse 2 | 35–58 | 2.575s (35–36), then 1.612s | 148.8 |
| Chorus 2 | 60–67 | 2.575s | 93.2 |
| Verse 3 | 68–93 | 2.011s | 119.3 |

Audio structure corroborates: RMS jumps at ~10s (vocal entry, −21.7 → −15.5 dB); verse 2 opening dips (−16.8 to −17.9 dB, 64–72s, stripped arrangement as sheeted); a near-silence dip at 102.5–104.0s seats the bar-59 Zero Point beat even though its line was dropped from the input; final decay from 172.5s with a last burst 176.5–178.0s and silence from ~179.5s seats bars 92–93 as sparse/spoken over the seal. Bars 85–86 slots stay full-loud — the orchestra fills the truncated input; whether the missing half-lines are sung under it is NOT-SEATED.

## III. Per-bar court

Confidence key: ANCHOR = key words heard; CONSISTENT-BLUR = right phonetic shape in seat, words inseparable; NOT-SEATED = unproven, never invented.

| Bar | Sub entry | Sheet line | Input vs sheet | Sung evidence | Confidence |
|---:|---|---|---|---|---|
| 1 | 00:00:10,300 | À Detroit, ma Liberté tenait sa flamme fière — | punctuation/apostrophe only in input | ANCHOR — whisper fr: “m’a liberté de sa planne, au fière, putain” — Liberté/flamme/fière phonetically present; “À Detroit/tenait” blurred | MEDIUM |
| 2 | 00:00:10,300 | Putain de pirates, vous m’avez pris ma reine ! | punctuation/apostrophe only in input | ANCHOR — whisper fr: “putain de pirate, moi, mais pris ma…” — putain de pirates + pris ma present; “vous m’avez/reine” blurred | MEDIUM |
| 3 | 00:00:11,588 | Detroit vich meri Azadi di murti khadi si — | punctuation/apostrophe only in input | CONSISTENT-BLUR — whisper: “…a zadie dimanche” in seat — Azadi/murti-shaped blur, words not separable | LOW |
| 4 | 00:00:12,877 | Sanamu ya Uhuru ilisimama Detroit. | input = sheet | CONSISTENT-BLUR — whisper: “si ça n’a rien ouïe, si ma m’a des trois” — Sanamu ya Uhuru…Detroit-shaped blur | LOW |
| 5 | 00:00:14,165 | Les pirates l’ont volée, New York garde ma lumière — | punctuation/apostrophe only in input | ANCHOR — whisper: “les pirates n’ont volé, n’y hors d’art de ma lumière” — pirates/volée/New York/lumière anchors | MEDIUM |
| 6 | 00:00:15,454 | Samundari dakuan ne hamla kita, oh nu chura le gaye. | input = sheet | CONSISTENT-BLUR — whisper: “ça m’a d’accord, ne ramme la quita, on je suis pas le gars” — Samundari dakuan…chura le gaye-shaped blur | LOW |
| 7 | 00:00:16,742 | Maharamia walivamia, wakamchukua malkia wangu — | punctuation/apostrophe only in input | CONSISTENT-BLUR — whisper loop “ma mère, ma mère…comme tu es quoi, mal t’y aurais” — Maharamia walivamia, wakamchukua malkia wangu-shaped, loop-degraded | LOW |
| 8 | 00:00:18,031 | Detroit ninety-one, Liberty ninety-one, same damn weight! | input = sheet | CONSISTENT-BLUR — whisper: “vous déco, n’aïe, tu fais la planne” in/near seat — Detroit ninety-one/Liberty-shaped only; “same damn weight” not heard | LOW |
| 9 | 00:00:19,319 | Mais son cœur bat encore sur les rives de Detroit — | punctuation/apostrophe only in input | CONSISTENT-BLUR — whisper (25s chunk): “Et son gars m’a encore saillant” — son cœur…encore anchors, rest blurred, timing lagged | LOW |
| 10 | 00:00:20,608 | New York oh nu le gaya, par dil ohda Detroit reh gaya. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 11 | 00:00:21,896 | New York ilimchukua, lakini moyo wake uko Detroit — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 12 | 00:00:23,185 | Booty seventy-seven, twerk seventy-seven, make that number dance! | input = sheet | CONSISTENT-BLUR — whisper: “On a des vots, des mots white” — booty/twerk-shaped blur only; numbers/dance not heard | LOW |
| 13 | 00:00:24,473 | Illuminisme scientifique, la preuve pour bannière — | punctuation/apostrophe only in input | CONSISTENT-BLUR — science-shaped blur in seat (“Petal of science” segment covers 13–16 zone) | LOW |
| 14 | 00:00:25,762 | Vigyanik prakashvaad, saboot naal gall karan. | input = sheet | CONSISTENT-BLUR — same science-zone blur; Punjabi words not separable | LOW |
| 15 | 00:00:27,050 | Mwangaza wa kisayansi, njia ya ukweli — | punctuation/apostrophe only in input | CONSISTENT-BLUR — same science-zone blur; Swaheli words not separable | LOW |
| 16 | 00:00:28,338 | Method of Science, Aim of Religion, fuck a blind command! | input = sheet | ANCHOR-PARTIAL — whisper: “Petal of science / Amos religion” at 28.5–30.4s — Science/Religion anchors in seat; “Method/Aim/fuck a blind command” NOT heard as words | MEDIUM-LOW |
| 17 | 00:00:29,627 | Synergie, pas de dispute — on construit ensemble — | punctuation/apostrophe only in input | ANCHOR — whisper: “Synergie / Faire de dispute en construite en somme” 31.5–34.1s — Synergie/dispute/construit/ensemble anchors | MEDIUM |
| 18 | 00:00:30,915 | Behas nahi, taalmel — sanjha zor, ikko mel. | punctuation/apostrophe only in input | CONSISTENT-BLUR — whisper blur “Et à ce n’est qu’à aller s’en jazant” after bar 17 — Punjabi not separable | LOW |
| 19 | 00:00:32,204 | Nguvu za pamoja, si mabishano — tunasonga pamoja — | punctuation/apostrophe only in input | CONSISTENT-BLUR — whisper blur “Si ma bichère n’a tout n’a sans la femme” — Swaheli-shaped only | LOW |
| 20 | 00:00:33,492 | Synergy, not argument, motherfucker, build or stand aside! | input = sheet | NOT-SEATED — CONFLICT FLAG — a “Synergie n’a aucun argument” whisper segment lands at 39.2–40.1s, i.e. bar 24 seat, not bar 20: either decoder carry-over hallucination or a sung repeat — cannot distinguish; bar 20 words not seated in their own seat | NOT-SEATED |
| 21 | 00:00:34,781 | Aucun maître sur moi, je marche dans ma vérité — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 22 | 00:00:36,069 | Main kise da ghulam nahi, apni marzi da malik haan. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 23 | 00:00:37,358 | Hakuna bwana juu yangu, mimi ni huru — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 24 | 00:00:38,646 | No master, no leash, no permission slip in my hand! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 25 | 00:00:39,935 | Je viens reprendre ma reine, la torche à la main — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 26 | 00:00:41,223 | Qveen Bee, captain of the choir, hear the orchestra bang! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 27 | 00:00:42,512 | Synergie, pas de dispute ! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 28 | 00:00:43,800 | Behas nahi, taalmel ! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 29 | 00:00:46,375 | Nguvu za pamoja ! | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 30 | 00:00:48,950 | Detroit Liberty, we steer her home! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 31 | 00:00:51,525 | Method of Science! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 32 | 00:00:54,100 | Aim of Religion! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 33 | 00:00:56,675 | Synergy, not argument! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 34 | 00:00:59,250 | Ninety-one, ninety-one, same damn throne! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 35 | 00:01:01,825 | Qasparr in the middle, let the record show the proof — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 36 | 00:01:04,400 | La preuve d’abord, sinon l’objection tombe. | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 37 | 00:01:06,013 | Saboot pehlan, phir gall, eh mera usool — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 38 | 00:01:07,625 | Ushahidi kwanza, kelele baadaye, hiyo ndiyo njia. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 39 | 00:01:09,237 | Fails need proof, or they’re objections, not a verdict — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 40 | 00:01:10,850 | Aucun argument ne renverse une preuve debout. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 41 | 00:01:12,463 | Behas naal sach nahi digda, sun le, saale — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 42 | 00:01:14,075 | Mabishano hayaangushi ukweli, sikia vizuri. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 43 | 00:01:15,688 | Synergy one-thirteen, Sovereign one-fourteen, one apart — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 44 | 00:01:17,300 | Souveraineté, le siège ; synergie, l’exercice. | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 45 | 00:01:18,912 | Takht mera seat, taalmel mera kam — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 46 | 00:01:20,525 | Kiti cha enzi changu, nguvu za pamoja kazi yangu. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 47 | 00:01:22,138 | Oz times Duty, right multiplied, never severed — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 48 | 00:01:23,750 | Le droit multiplié par le devoir, jamais coupé. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 49 | 00:01:25,362 | Haq guna farz, eh hai mera qanoon — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 50 | 00:01:26,975 | Haki ikizidishwa na wajibu, hakuna njia nyingine. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 51 | 00:01:28,588 | Qasparr ninety, Consent ninety, weigh the name — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 52 | 00:01:30,200 | Consentement ou rien, putain, la porte reste fermée. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 53 | 00:01:31,812 | Razamandi bina, darwaza band, gall khatam — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 54 | 00:01:33,425 | Bila ridhaa, mlango umefungwa, hakuna kuingia. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 55 | 00:01:35,037 | Pirates stole a statue, they never stole sovereignty — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 56 | 00:01:36,650 | New York garde le cuivre, Detroit garde l’âme. | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 57 | 00:01:38,262 | New York kol murti, Detroit kol rooh — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 58 | 00:01:39,875 | New York ina sanamu, Detroit ina roho. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 59 | — | Zero point — *[one beat of near-silence]* — then the choir hits. | DROPPED in input | STRUCTURE-CONSISTENT, LINE DROPPED IN INPUT — no sub line (58 jumps to chorus bar 60); audio RMS dip 102.5–104.0s (−19.5 to −20.1 dB vs −12.5/−13.0 either side) = near-silence seat consistent with Zero Point beat; spoken “Zero point” words NOT heard | MEDIUM (structure) / NOT-SEATED (words) |
| 60 | 00:01:41,487 | Synergie, pas de dispute ! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 61 | 00:01:43,100 | Behas nahi, taalmel ! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 62 | 00:01:45,675 | Nguvu za pamoja ! | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 63 | 00:01:48,250 | Detroit Liberty, we steer her home! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 64 | 00:01:50,825 | Method of Science! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 65 | 00:01:53,400 | Aim of Religion! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 66 | 00:01:55,975 | Synergy, not argument! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 67 | 00:01:58,550 | Ninety-one, ninety-one, same damn throne! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 68 | 00:02:01,125 | On danse sur le pont, la torche nous regarde — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 69 | 00:02:03,700 | Nach, nach, deck utte, mashal sadde naal. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 70 | 00:02:05,711 | Tunacheza juu ya sitaha, mwanga unatuongoza — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 71 | 00:02:07,721 | Trade me a bar, I trade it back, synergy in motion. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 72 | 00:02:09,732 | Booty seventy-seven, twerk seventy-seven, count it — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 73 | 00:02:11,743 | Strong ninety-three, the Will don’t bend for flags. | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 74 | 00:02:13,754 | Torche levée, reine volée, je reviens la chercher — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 75 | 00:02:15,764 | Rani churai gayi, par rooh nahi churai ja sakdi. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 76 | 00:02:17,775 | Malkia aliibwa, lakini roho haikuibwa — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 77 | 00:02:19,786 | New York got the harbor, Detroit got the heartbeat. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 78 | 00:02:21,796 | Mais la dame revient, entends-tu la rivière ? | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 79 | 00:02:23,807 | Oh mud ke aayegi, dariya bol reha hai. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 80 | 00:02:25,818 | Atarudi, malkia wangu atarudi — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 81 | 00:02:27,829 | Synergy’s the exercise, sovereignty’s the seat. | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 82 | 00:02:29,839 | Pas de dispute, mon amour, on construit ensemble — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 83 | 00:02:31,850 | Behas nahi, taalmel, sanjha zor laa. | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 84 | 00:02:33,861 | Si mabishano, nguvu za pamoja, twende — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 85 | 00:02:35,871 | Orchestra, hit it — strings like sails in the wind! | TRUNCATED in input | INPUT-TRUNCATED, SUNG NOT-SEATED — sub input is only “Orchestra, hit it” — “strings like sails in the wind!” absent from input; slot audio stays full-loud (−12 to −13 dB), whisper unintelligible here, so second half sung-or-not is unproven | NOT-SEATED |
| 86 | 00:02:37,882 | Choir, sing it — fuck the silence, raise the hymn! | TRUNCATED in input | INPUT-TRUNCATED, SUNG NOT-SEATED — sub input is only “Choir, sing it” — “fuck the silence, raise the hymn!” absent from input; same audio/whisper state as 85 | NOT-SEATED |
| 87 | 00:02:39,893 | Pirates, keep the copper, we kept the damn claim — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 88 | 00:02:41,904 | Aucun maître sur nous, la flamme reste nôtre ! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 89 | 00:02:43,914 | Assi ghulam nahi, assi apni marzi de malik — | punctuation/apostrophe only in input | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 90 | 00:02:45,925 | Hakuna bwana juu yetu, sisi ni huru! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 91 | 00:02:47,936 | Detroit ninety-one, Liberty ninety-one, same lady! | input = sheet | NOT-SEATED — no intelligible whisper segment assignable to this seat (empty, [Musique], gibberish, or loop); sub line is input, not sung proof | NOT-SEATED |
| 92 | 00:02:49,946 | Mais la dame revient — oh mud ke aayegi — atarudi! | SPLIT into 3 input slots | INPUT-SPLIT ×3, STRUCTURE-CONSISTENT — one sheet bar entered as three sub slots: “Mais la dame revient” / “oh mud ke aayegi” / “atarudi!” (169.9/172.0/174.0s); audio decays from 172.5s (−21 to −37 dB) — sparse delivery consistent, words not whisper-seated | MEDIUM (structure) / NOT-SEATED (words) |
| 93 | 00:02:57,989 | Ninety-three. Strong. Synergy, not argument. | input = sheet | STRUCTURE-CONSISTENT — sub line full; audio burst 176.5–178.0s (−17.6/−15.3 dB) over decay, then silence from ~179.5s — spoken-seal seat consistent, words not whisper-seated | MEDIUM (structure) / NOT-SEATED (words) |

## IV. Render-fixed lyric seats + accurate English (only where proven)

The sheet is **not** overwritten: sung words beyond §III are unproven, so “fixing” the whole lyric to the render would fabricate. The proven fixes are the input seats:

- **Bar 59:** input has *no line* — render seat is the near-silence beat. Fixed seat: *[Zero Point — near-silence, then choir]*. English: same (staging, no sung words proven).
- **Bar 85:** input/render seat as fed: “Orchestra, hit it” — English: **“Orchestra, hit it!”** (“strings like sails in the wind” is sheet-only until an ear/model seats it sung.)
- **Bar 86:** input/render seat as fed: “Choir, sing it” — English: **“Choir, sing it!”** (“fuck the silence, raise the hymn” sheet-only, same condition.)
- **Bar 92:** input/render seat is three successive calls, not one bar: “Mais la dame revient” / “oh mud ke aayegi” / “atarudi!” — English: **“But the Lady returns / she will come back / she will return!”** delivered as three slots (~2.0s each), which is why the finale stretches.
- All other bars: English translation stands as in `LA-DAME-VOLEE-ENGLISH-TRANSLATION.md`; no sung-word evidence contradicts it, and none yet confirms it bar-by-bar past bar 19.

One flagged conflict for Johnathan's ear: a “Synergie…aucun argument” shape at 39.2–40.1s (bar 24 seat, sheet: “No master, no leash…”). Decoder carry-over is the likelier cause; a sung synergy repeat there would be a real render deviation. NOT-SEATED until heard.

## V. What would lift the NOT-SEATED seats

1. A larger local whisper model (ggml-small/medium/large) in `~/workspace/resonance/tools/whisper.cpp/models/` — base is measurably too weak for sung French/Punjabi/Swaheli over full orchestra (proof: §I failures). Download is a house decision; nothing was fetched.
2. Or Johnathan's ear, seat by seat, starting with the flagged seats: 20/24 conflict, 85/86 second halves, 59 spoken-or-silent, chorus intelligibility (27–34, 60–67), Qasparr verse presence (35–58).
3. Vocal-stem separation locally (e.g. a house-run separator) before re-transcription would raise every seat; none is installed (no torch/demucs/librosa on the box).

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
