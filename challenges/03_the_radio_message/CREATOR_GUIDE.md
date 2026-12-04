# Creating THE RADIO MESSAGE

**Spoilers for organizers.** This replaces the previous five-log correlation exercise. The player listens to one clean message and uses a supplied chart. No terminal is needed to solve it.

## Build parameters

- Message: `WEST GATE 0317`, including the leading **0**.
- Format: uncompressed PCM WAV, mono, 16-bit, 16 kHz.
- Tone: 600 Hz; comfortable moderate digital amplitude, no clipping.
- Dot: 0.16 s; dash: 0.48 s; gap within a character: 0.16 s.
- Gap between characters: 0.8 s; gap between words: 1.6 s. These are intentionally extended teaching pauses, not standard-speed Morse spacing.
- One second of silence at each end and 5 ms tone ramps to soften clicks.
- Reference: all A–Z letters and all 0–9 digits; no highlighted answer characters or decoded message.

## Step by step

1. In `organizer/build.py`, review the `MORSE` mapping and `make_audio()`.
2. Convert each character to its dot/dash sequence. Generate a short sine-wave tone for each dot and a three-times-longer tone for each dash.
3. Insert gaps inside characters, between characters and between words. Do not replace zero with O or omit it.
4. Write the samples to `radio_0317.wav` using Python's standard `wave` module. Do not add speech, static, background music or a second hidden message.
5. `make_chart()` draws `morse_reference.png` using a local bitmap font. The chart is part of the student evidence.
6. Build and check a new release:

```bash
python3 organizer/build.py --out release-next
python3 organizer/verify.py release-next
```

## Acceptance criteria

The waveform must contain 12 characters grouped as 4 / 4 / 4, and decode to `WEST GATE 0317`. Check the waveform-derived decoding, not only the generator's input string. Open the chart and confirm all 36 characters fit and remain legible. Play the file on the actual classroom laptop speakers and headphones before class; automated sample checks cannot replace that listening test.

The organizer verifier decodes tone/gap durations directly from the WAV and checks for clipping. It does not change the audio. The exact flag is `FLAG{WEST_GATE_0317}`; difficulty Very Easy; value 50.

## Fresh-player test and reset

Give a novice only the player ZIP, an audio player and the chart. A pass means they can distinguish dots/dashes, separate characters, decode all four digits and apply the stated flag format without additional cipher knowledge. Permit unlimited replays and the optional Audacity view. Record whether pausing or larger character spacing would help.

Reset by replaying or extracting the original ZIP. Rebuild into a new release directory after any timing changes, then repeat the waveform and listening tests. Never claim a fresh-player or speaker/headphone test was completed unless someone actually performed it.
