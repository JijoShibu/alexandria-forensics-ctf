# THE RADIO MESSAGE

**Digital Forensics — Recovered Audio / Morse Code | Very Easy | 50 points**

A handheld radio was recovered near Alexandria. Its final recording consists of short and long beeps. Translate the message to find the survivors' location clue.

**Files:** `evidence/radio_0317.wav` and `evidence/morse_reference.png`.
**Tools:** any normal audio player and image viewer. Audacity is optional.

1. Extract the ZIP. Open `morse_reference.png`; keep the chart visible.
2. Play `radio_0317.wav` at a comfortable volume. Replay it as often as you need.
3. Write a **dot (`.`)** for a short beep and a **dash (`-`)** for a long beep.
4. A short gap separates beeps inside a character. A clearly longer pause ends a character; the longest pause separates words.
5. Match each dot/dash group to a letter or digit on the chart. The last group of the message is four digits: keep a leading zero if you decode one.
6. Write the complete decoded message in uppercase. Replace spaces with underscores, then wrap it in `FLAG{...}`. For example, the unrelated message `NORTH ROAD 1200` would become `FLAG{NORTH_ROAD_1200}`.
7. Submit your resulting flag.

There is one Morse layer only. No audio cleaning, encryption or website is needed. If listening is difficult, optionally open the WAV in Audacity and zoom in: short and long tone blocks show the same information visually. Ask the instructor for help with playback controls. Three free hints are available; there is no time limit or prerequisite challenge.
