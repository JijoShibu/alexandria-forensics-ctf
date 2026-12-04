# Creating SILENT PACKETS

**Spoilers for organizers.** Objective: let a first-time learner open a PCAP, apply one supplied filter, follow one clearly named conversation, and read the answer.

## Build

1. Prepare Kali with Python 3 and TShark as described in the package's main creator guide.
2. Open `organizer/build.py` and find `make_pcap()`.
3. Retain two plaintext HTTP exchanges: `/health` with “Sensor online”, then `/last_message.txt` with the required relay receipt.
4. Keep each HTTP response in a single data segment. Preserve valid handshakes, sequence numbers, Content-Length fields and checksums. The helper `primitives.py` performs header/checksum work.
5. Run from the easy-package root:

```bash
python3 organizer/build.py --out release-next
python3 organizer/verify.py release-next
```

The output is under `release-next/forensics_challenges/01_silent_packets/`. The build is offline and sends no packets over the network.

## Acceptance criteria

- Exactly two ordinary HTTP requests; the relevant path is named in the player instructions.
- The full receipt is visible without decrypting, decoding or combining fragments.
- The PCAP opens in standard Wireshark and can be read using Follow HTTP or Follow TCP.
- Flag: `FLAG{SILENT_PACKETS_SPEAK}`; value 50; difficulty Very Easy.
- Player ZIP contains only the brief, PCAP and checksum list.

## Fresh-player test

Give a new student only the player ZIP and a prepared Wireshark installation. Ask them to follow the numbered brief without showing the solution. Observe whether they can find the filter bar, identify the message request and read the receipt. Record any extra instructions you had to give; incorporate those into the brief. No fixed time limit is imposed, and a real novice playtest must be recorded separately from automated checks.

Reset by extracting a fresh ZIP into a new folder. No VM/server state needs resetting. Rebuild to a new output directory after edits; never replace an approved artifact without updating its hashes.
