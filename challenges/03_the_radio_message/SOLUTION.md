# THE RADIO MESSAGE — solving walkthrough

**Organizer / post-attempt material. Contains the answer.**

## Listen and group the signal

1. Open the reference PNG beside the audio player.
2. Play the WAV once to hear its rhythm. Short tones are dots; tones three times longer are dashes.
3. Replay and write one dot/dash group per character. The recording uses extra space between characters and words to help beginners.
4. Match the groups to the chart:

| Group | Character |
|---|---|
| `.--` | W |
| `.` | E |
| `...` | S |
| `-` | T |
| long word pause | space |
| `--.` | G |
| `.-` | A |
| `-` | T |
| `.` | E |
| long word pause | space |
| `-----` | 0 |
| `...--` | 3 |
| `.----` | 1 |
| `--...` | 7 |

The entire pattern is:

```text
.-- . ... - / --. .- - . / ----- ...-- .---- --...
```

It decodes to **WEST GATE 0317**. The leading zero is part of the message. The updated brief's illustrative combined pattern accidentally omitted this zero; this recording includes it.

## Format and submit

Replace spaces with underscores and add the wrapper specified in the player brief:

```text
FLAG{WEST_GATE_0317}
```

A correct flag earns 50 points. Morse translation is the only required transformation; there is no second cipher.

## Optional visual method

Open Audacity, choose **File → Open**, and select the WAV. Zoom in on a few seconds. Tone blocks of approximately 0.16 seconds are dots; blocks of approximately 0.48 seconds are dashes. Use the same chart to translate. You do not need spectral filtering, noise removal or an audio plugin. Play short selected sections repeatedly if useful.

## Troubleshooting

- **Joined two characters:** the longer silence ends a character. Replay that section.
- **Confused zero with O:** zero is five dashes; O is three dashes.
- **Only decoded 317:** replay the first character of the numeric word and retain all four digits.
- **No sound:** check the player volume/output, or use Audacity's waveform view.
- **Flag rejected:** use uppercase, two underscores between the three words/groups, and braces; do not include spaces.
