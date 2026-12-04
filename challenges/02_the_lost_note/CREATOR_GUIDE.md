# Creating THE LOST NOTE

**Spoilers for organizers.** This replaces the previous PNG carving exercise. Use a real, simple FAT16 filesystem image containing exactly one deleted text note. FAT16 at 16 MiB is smaller than the brief's illustrative 64 MiB FAT32 build and teaches the same intended GUI recovery skill.

## Recommended reproducible build

In Kali, install `dosfstools` and `mtools` once. Then use the package generator:

```bash
sudo apt install dosfstools mtools
python3 organizer/build.py --out release-next
python3 organizer/verify.py release-next
```

`make_disk()` creates a regular 16 MiB file, formats that file, copies in the note with `mcopy`, then removes the note with `mdel`. The `-i` option always names the disposable image. It never mounts a filesystem, writes `/dev/sdX`, or modifies a real USB drive. Root privileges are unnecessary for the build after the tools are installed.

## Manual construction for learning

Use a new empty working directory in Kali. These commands operate only on `alexandria_usb.dd` in that directory:

```bash
mkdir ~/alexandria-note-build-01
cd ~/alexandria-note-build-01
truncate -s 16M alexandria_usb.dd
mkfs.fat -F 16 -n ALEXANDRIA alexandria_usb.dd
cat > last_note.txt <<'EOF'
ALEXANDRIA FIELD NOTE

The west gate was used at 03:17.
The last relay message was not an accident.

FLAG{THE_NOTE_WAS_DELETED}
EOF
mcopy -i alexandria_usb.dd last_note.txt ::/last_note.txt
mdir -i alexandria_usb.dd ::/
mdel -i alexandria_usb.dd ::/last_note.txt
mdir -i alexandria_usb.dd ::/
```

Before deletion, the listing includes the note. After deletion, it does not. The host-side `last_note.txt` still exists as an organizer reference; do not distribute it. Do not write more files into the image after deletion. Do not expect the manual build's hashes to match the packaged version: format and file timestamps can differ.

## Verify before release

1. Open the `.dd` in modern Windows Autopsy using the player instructions.
2. Confirm that the note is marked deleted, its content is intact, and the exact flag is readable and extractable.
3. Confirm there is one deleted file and no unrelated personal information.
4. The private generator log records active listings before and after deletion. The automated verifier additionally checks filesystem metadata and recovers the data using Sleuth Kit. Those commands are organizer-only; they are not part of the beginner solve.
5. Upload only the player ZIP. Do not upload the entire handoff directory containing this guide, the solution, or the reference note.

## Fresh-player test and reset

With Autopsy already installed, let a first-time student create a case and follow the numbered brief using only the player ZIP. A pass means they find the deleted note, preview or extract it, and submit the flag without command-line assistance. Record any confusing menu names. Do not equate automated recovery with a human novice playtest.

Reset by creating a new case and reusing an untouched copy of the image. Rebuilding uses a new release directory. Difficulty Easy; value 75; flag `FLAG{THE_NOTE_WAS_DELETED}`.
