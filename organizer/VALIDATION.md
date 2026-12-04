# Easy edition — validation report

Date: **9 October 2026**. Release: `release-easy-v1`. Exact file hashes are provided in each challenge folder. A fresh build also records its hashes and flags in its generated manifest.

## Completed checks

| Check | Result |
|---|---|
| Build in Kali on VirtualBox | PASS. Generated all three artifacts from the supplied source |
| PCAP / TShark 4.6.6 | PASS. Two requests, `/health` and `/last_message.txt`; full flag appears in one packet and the followed stream |
| Network integrity | PASS. No malformed packets, bad IP/TCP checksums or lost segments reported by the checked TShark filters |
| Disk filesystem | PASS. Actual FAT16 filesystem in a 16,777,216-byte image |
| Deletion state | PASS. `mdir` no longer lists the note; Sleuth Kit lists one deleted file, `r/r * 5: last_note.txt` |
| Deleted data recovery | PASS. `icat -r` recovers bytes identical to the organizer's original note, including the exact flag |
| Audio format | PASS. Mono, 16-bit PCM, 16 kHz; duration 28.08 seconds |
| Audio content | PASS. Independent amplitude-envelope decoding gives `WEST GATE 0317`, including the leading zero |
| Audio digital level | PASS. Maximum absolute sample value 13,000 of 32,767; no clipping |
| Reference chart | PASS. Opened and visually inspected; A–Z and 0–9 all present and legible |
| Student packaging | PASS. Explicit ZIP allowlists, CRCs and SHA-256 checks pass; no full answer in student descriptions; no organizer solution in player ZIPs |
| Size limits | PASS. Every player ZIP is below 100 MB; the disk expands to 16 MiB |

The disk ZIP is small because most of the simple filesystem image is empty. This is normal; the extracted image still has its full 16 MiB size.

## Retained test evidence

- [Machine-readable acceptance report](qa-results/acceptance.json)
- [Readable HTTP stream](qa-results/http-stream.txt)
- [Deleted-file listing](qa-results/deleted-listing.txt)
- [Filesystem analysis](qa-results/filesystem.txt)
- [Recovered note](qa-results/recovered-last_note.txt)

All contain organizer information or spoilers and must remain outside student downloads.

## Autopsy GUI verification — PASS

Modern Windows **Autopsy 4.23.1** was used with the fresh single-user case **Alexandria Easy QA**.

The test added `alexandria_usb.dd` as **Disk Image or VM File**, opened **File Views → Deleted Files → All**, found exactly one deleted entry named `last_note.txt`, read the complete flag in Text preview, and used **Extract File(s)** to export it. The exported 128-byte note is byte-identical to the organizer original (SHA-256 `c352d80c16bd561397527bf69b56cdb6cddb966d174338b9af5215de91c5a0df`). A copy is retained as [the GUI-extracted note](qa-results/autopsy-extracted-last_note.txt).

The default ingest selection included **Cyber Triage Malware Scanner**, which could not start without a licence. Dismissing the error and finishing the wizard still provided the deleted-file listing and successful extraction. Player and creator instructions now explain that this optional module can be deselected when unlicensed. The solve requires no timestamp interpretation.

The test used a fresh local Autopsy case.

## Still requires a human classroom check

- Rehearse the Wireshark GUI path; TShark decoding is already verified.
- Listen on actual laptop speakers and headphones. Digital sample tests cannot establish acoustic clarity for every playback setup.
- Have a real first-time learner attempt each challenge using only the player ZIP and its numbered brief. The fresh-player procedures are provided, but no novice playtest is claimed.
- Run CTFd staging downloads, flags and hint checks before making the event public. No CTFd event was changed during this work.

## Re-run the automated checks

In Kali, from the easy-package root:

```bash
python3 organizer/build.py --out release-next
python3 organizer/verify.py release-next --report qa-next
```

Use new output names. The verifier checks the actual PCAP, deleted filesystem data, audio samples and ZIPs; it does not simply compare generator input strings.
