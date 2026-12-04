# THE LOST NOTE — solving walkthrough

**Organizer / post-attempt material. Contains the answer.**

## The idea

Deleting a FAT file removes its active directory reference and releases its clusters for reuse; it does not necessarily overwrite its content immediately. This image was created, populated with one note, and then had that note deleted. Nothing was written afterward to overwrite the released data.

## Step by step in modern Windows Autopsy

1. Extract the student ZIP to a local folder.
2. Open Autopsy and choose **New Case**. Enter `Alexandria USB`, choose a base directory for case output, and use a single-user case. Continue past optional case details.
3. In Add Data Source, accept **Generate new host name based on data source name** on the Select Host page if shown. Then choose **Disk Image or VM File**. Browse to `alexandria_usb.dd` and use UTC if asked for the timezone. It is a filesystem image beginning at byte zero; no partition offset needs to be supplied.
4. Keep the normal ingest choices. If **Cyber Triage Malware Scanner** is enabled without a licence, deselect that optional module. Complete the wizard. If it reports a licence/startup error, dismiss it and finish the wizard: the filesystem listing is already available, and this challenge does not require that module.
5. Expand **File Views → Deleted Files → All**, or browse the image root under **Data Sources**. Find the single deleted text note. FAT deletion may cause some tools to render a missing first letter as `_ast_note.txt`; the retained long filename can be shown as `last_note.txt`.
6. Select the note. Read it in the lower **Text** preview; use **Strings** if necessary. To recover it as a separate file, right-click → **Extract File(s)**, choose a recovery folder, then open the extracted note in Notepad.
7. Read:

```text
ALEXANDRIA FIELD NOTE

The west gate was used at 03:17.
The last relay message was not an accident.

FLAG{THE_NOTE_WAS_DELETED}
```

8. Submit:

```text
FLAG{THE_NOTE_WAS_DELETED}
```

There is no second encoding layer or hidden image. The visible flag is the answer. A correct submission earns 75 points.

## Troubleshooting

| Problem | Resolution |
|---|---|
| `.dd` will not open in Windows Explorer | Start Autopsy and add it as a disk image |
| Autopsy has a browser page and no described wizard | That is the older Kali application; use modern Windows Autopsy |
| Cannot see Deleted Files | Wait for ingest, expand File Views, or browse the image root under Data Sources |
| Text preview appears blank | Select the file row, then Text or Strings; extract it and inspect in Notepad |
| Note name begins with `_` | FAT deletes a directory marker; inspect the otherwise matching filename |

The note is a survivor's recorded claim. It supports the shared story but is not independent proof of who used the gate. Discuss that distinction after students recover it.
