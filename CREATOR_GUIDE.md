# Creator's guide — easy edition

Use this guide to reproduce the challenges from source or prepare the workshop. The individual challenge folders contain more detailed build explanations and complete solving walkthroughs.

## 1. Prepare the two environments

**Windows is the student GUI environment for deleted-note recovery**, for this edition. Modern Autopsy's desktop wizard differs from Kali's older Autopsy browser interface. Do not tell beginners to find modern Windows menus in the Kali version.

1. Install modern Windows Autopsy from the [official Autopsy site](https://www.autopsy.com/download/), if absent. Version 4.23.1 was already present on the host used for this package. Follow the installer, launch the program once, and ensure the student can create a local single-user case.
2. Install Wireshark from its [official download page](https://www.wireshark.org/download.html) on the student environment, or use the Kali installation. Opening an existing PCAP does not require live-capture privileges.
3. Ensure a normal WAV audio player and PNG image viewer work. Audacity from its [official download page](https://www.audacityteam.org/download/) is optional for waveform viewing.
4. Keep Kali in VirtualBox for creation and automated validation. It does not need to expose a network service for these challenges.

If the installed Autopsy includes **Cyber Triage Malware Scanner** without a licence, deselect that optional ingest module during the wizard. It is not required to list or recover this note. The verified tree in Autopsy 4.23.1 is **File Views → Deleted Files → All**.

Install creator tools in Kali:

```bash
sudo apt update
sudo apt install python3 dosfstools mtools sleuthkit tshark
```

Tool roles:

| Tool | Organizer purpose |
|---|---|
| Python 3.10+ | Generate PCAP, audio, chart, manifests and ZIPs |
| `mkfs.fat` from dosfstools | Format a regular image file as FAT16 |
| mtools (`mcopy`, `mdel`, `mdir`) | Copy/delete/list files inside the image without mounting it |
| Sleuth Kit (`fsstat`, `fls`, `icat`) | Independently verify filesystem type, deleted entry and recovered content |
| TShark | Verify HTTP readability and packet integrity |

No Python pip packages are required. Only installing system packages needs administrative rights; building the evidence runs as a normal Kali user. No student is required to use these command-line tools.

## 2. Transfer the source package

Download or clone this repository into Kali. If the source is already on Windows, you can also transfer it through a VirtualBox shared folder. The files that must stay together are:

```text
organizer/build.py
organizer/primitives.py
organizer/verify.py
challenges/01_silent_packets/*.md
challenges/02_the_lost_note/*.md
challenges/03_the_radio_message/*.md
```

For a VirtualBox shared folder, add the host directory in VM **Settings → Shared Folders**, choose a share name, and enable auto-mount. Guest Additions provide the shared-folder integration; see [Kali's guide](https://www.kali.org/docs/virtualization/install-virtualbox-guest-additions/). Copy into the Kali home directory before building so the build uses ordinary Linux paths. Do not share the organizer folder with students: it includes answers.

## 3. Build a new release

Open a terminal in the package root:

```bash
python3 organizer/build.py --out release-next
```

The script refuses to reuse an existing output directory. Use `release-next-2` if necessary rather than deleting a release you may need later.

The build performs these steps:

1. Copies the player, hint, solution and creator documents from each source folder under `challenges/` into the requested challenge structure.
2. Writes two short, valid plaintext HTTP conversations into a 22-packet PCAP.
3. Creates a 16 MiB ordinary file, formats it as FAT16, copies in `last_note.txt`, then deletes that file using mtools. The deleted content remains in the image.
4. Creates clean 600 Hz Morse tones for `WEST GATE 0317`, with extended teaching pauses, and generates an A–Z/0–9 chart.
5. Computes SHA-256 hashes and packages a separate player ZIP for each challenge using an explicit file allowlist.
6. Saves the original note, deletion log, exact flags and full manifest under `organizer-private`.

The disk path is a newly created regular file, not a USB device. The build does not mount images, format physical drives, capture host traffic, or send packets. The storyline is fictional.

## 4. Understand the release layout

```text
release-next/
  forensics_challenges/
    01_silent_packets/
      README_PLAYER.md
      HINTS.md
      SOLUTION.md
      CREATOR_GUIDE.md
      SHA256SUMS.txt
      alexandria_0317.pcap
    02_the_lost_note/
      README_PLAYER.md
      HINTS.md
      SOLUTION.md
      CREATOR_GUIDE.md
      SHA256SUMS.txt
      alexandria_usb.dd
    03_the_radio_message/
      README_PLAYER.md
      HINTS.md
      SOLUTION.md
      CREATOR_GUIDE.md
      SHA256SUMS.txt
      evidence/
        radio_0317.wav
        morse_reference.png
  player-downloads/          # These three ZIPs are safe to distribute
  organizer-private/         # Original note, build log, flags and manifest
```

This preserves the assignment's handoff structure and adds creator guides and checksums. The handoff challenge folders contain solutions; the separate player ZIPs deliberately do not.

## 5. Validate before release

```bash
python3 organizer/verify.py release-next --report qa-next
```

The verifier independently checks the generated artifacts using actual tools. It requires a new report directory and must finish with `"status": "PASS"`.

- **PCAP:** two expected request paths, whole flag in a single packet, readable stream, no malformed or bad-checksum packets in the checked filters.
- **Disk:** real FAT16 filesystem, exactly one deleted text note, no active listing for that note, recovered bytes matching the organizer original.
- **Audio:** decode the tone/gap durations directly from samples, verify the leading zero, format and duration, and check for clipping.
- **Packaging:** hashes match, ZIP contents match the explicit allowlists, no complete answer in player descriptions, no solutions in student ZIPs, each ZIP below 100 MB.

Then run the human-facing checks:

1. Open the PCAP in the classroom Wireshark and follow the numbered brief.
2. Open the `.dd` in modern Windows Autopsy. Confirm the deleted note is readable and can be extracted. Keep the original evidence unchanged; store case output elsewhere.
3. View the reference chart. Play the WAV on laptop speakers and on headphones. Confirm it is comfortable and easy to pause/replay. A sample-level test does not establish acoustic clarity on every device.
4. Give only the student ZIPs to someone who has not read the solutions. Record what they can do without extra explanation. Use the per-challenge fresh-player test procedures.

The shipped release's actual checks and limits are listed in [the validation report](organizer/VALIDATION.md). Do not mark pending listening or novice tests as passed without observing them.

## 6. Edit, regenerate and reset

Edit `challenges/<challenge>/README_PLAYER.md`, `HINTS.md`, `SOLUTION.md` or `CREATOR_GUIDE.md` to change guidance. Edit `organizer/build.py` to change evidence. Build a new release and verify it. Rebuilding copies the four source documents from each challenge folder, so editing a generated release alone is not a durable source change.

Retain the three flags and 50/75/50 scores specified in the revised brief unless the organizer explicitly changes that requirement. Keep the note/radio story consistent around the west gate. Do not reintroduce image carving, log correlation, encrypted traffic or additional ciphers.

Text and archive metadata are normalized where practical, and the format command uses an invariant option. Tool versions can still affect filesystem bytes; approve and retain each release's own manifest rather than promising that every future platform produces identical hashes.

Reset a student workspace by extracting the original ZIP to a new folder. For Autopsy, create a new case when a clean start is needed; do not modify the evidence image. Scores and hint purchases in CTFd are independent of local evidence and require separate event administration.

## 7. Classroom evaluation

A correct exact flag earns the configured points; the total is 175. All three hints are free by default. Students may use alternate valid methods, and no report or terminal command is required for scoring. Explanations about packets, deleted data and signal encoding belong in the ungraded debrief.

Use [the instructor guide](organizer/INSTRUCTOR_GUIDE.md) to configure CTFd and record fresh-player observations. No CTFd event is automatically modified by this package.
