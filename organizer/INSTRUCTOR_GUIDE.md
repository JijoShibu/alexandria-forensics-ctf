# Instructor and CTFd guide — easy edition

**Spoilers: contains answers.** This is an individual, untimed beginner workshop. Install and open the required GUI tools before students begin so installation does not become part of the puzzle.

## Exact configuration

| Name | Category | Difficulty | Points | Static flag |
|---|---|---|---:|---|
| SILENT PACKETS | Digital Forensics — Network Capture | Very Easy | 50 | `FLAG{SILENT_PACKETS_SPEAK}` |
| THE LOST NOTE | Digital Forensics — Disk Image Basics | Easy | 75 | `FLAG{THE_NOTE_WAS_DELETED}` |
| THE RADIO MESSAGE | Digital Forensics — Recovered Audio / Morse Code | Very Easy | 50 | `FLAG{WEST_GATE_0317}` |

Maximum score: **175**. Use standard, fixed-value challenges and case-sensitive static flags. Leave challenge prerequisites empty. The original medium-edition names, points and flags for challenges 2 and 3 must not be reused for this edition.

## Publishing steps

1. Create or select a staging CTFd event for individual users.
2. Add three standard challenges with the table's settings.
3. Copy each generated `README_PLAYER.md` into its challenge description. These descriptions include the intended GUI steps but no actual answer.
4. Upload only the matching ZIP from the corresponding folder in [challenges](../challenges/).
5. Add the three hints from each challenge's `HINTS.md`, in order, with **0 cost**. Free hints suit the requested first-time audience.
6. Add the exact flag as a case-sensitive static flag. Do not use regex or dynamic scoring.
7. Download each ZIP as a test student. Confirm extraction, file opening, correct-flag acceptance and wrong/case-altered-flag rejection.
8. Keep the full handoff folders, solutions, generator and `organizer-private` folder away from player downloads. Publish when the tests and classroom preparation are complete.

No CTFd import file is claimed and no event has been modified. These are manual setup instructions. See [CTFd's challenge tutorial](https://docs.ctfd.io/tutorials/challenges/creating-challenges/), [static flags](https://docs.ctfd.io/docs/flags/static/) and [hints](https://docs.ctfd.io/docs/challenges/hints/).

## Fresh-player acceptance procedure

Use a learner who has not seen the brief's example answers or organizer files. Do not present automated checks as a fresh-player test.

| Challenge | Give the student | Observable pass | If they struggle |
|---|---|---|---|
| SILENT PACKETS | ZIP and openable Wireshark | Applies `http`, selects named message request, follows stream and submits receipt | Point to filter bar first, then offer next hint |
| THE LOST NOTE | ZIP and modern Windows Autopsy | Creates case, adds disk image, finds deleted note, previews/extracts it and submits | Help with case setup; do not require Sleuth Kit commands |
| THE RADIO MESSAGE | ZIP, audio player, image viewer | Uses chart, separates characters, retains zero and formats flag | Allow repeated sections and optional Audacity waveform view |

Record: test date, anonymous learner label, tool versions, completion outcome, hints used, unclear instruction, and proposed fix. Completion time may help improve pacing, but no time cutoff is imposed. Pass the edition for class only after all three intended paths are usable without undocumented steps.

## Teaching order and debrief

1. Explain opening an evidence copy with an appropriate tool. Hashing is optional instructor demonstration, not an extra novice hurdle.
2. Start with SILENT PACKETS: a supplied filter and one readable conversation.
3. Move to THE LOST NOTE: deleting a file is not necessarily overwriting its bytes.
4. Finish with THE RADIO MESSAGE: short/long tones carry a small alphabet that the chart makes explicit.
5. Share solutions after the attempts. Ask what each artifact actually establishes and what remains only a story claim.

Accept correct flags from alternate methods. Do not penalize a student for finding the note with a text search or using a Morse decoder under this exact-flag-only policy; discuss the intended GUI/listening route afterward. The simple fixed answers are not designed to resist every shortcut.

## Readiness checklist

- [ ] Student Windows machines have modern Autopsy installed and can create a local case.
- [ ] Wireshark opens the supplied PCAP without a live capture.
- [ ] The audio plays clearly on the classroom speakers and headphones.
- [ ] The PNG reference is legible; waveform viewing is available if needed.
- [ ] One real novice has attempted all three using only student materials.
- [ ] Staging CTFd download/submission/hint checks pass.
- [ ] Only the new edition is visible to the cohort; old challenge 2/3 files are not mixed in.
