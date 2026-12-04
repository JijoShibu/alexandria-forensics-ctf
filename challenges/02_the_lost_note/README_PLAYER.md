# THE LOST NOTE

**Digital Forensics — Disk Image Basics | Easy | 75 points**

A USB drive was found in an abandoned Alexandria office. Someone deleted a text note before leaving. Recover that note from the supplied image.

**File:** `alexandria_usb.dd`.
**Tool:** modern Autopsy desktop application on **Windows**. Your instructor should install it before the workshop. Kali's older browser-based Autopsy has different menus.

1. Extract the ZIP. Keep the `.dd` file on your computer; do not write it to a USB drive.
2. Start Autopsy and choose **New Case**. Name it `Alexandria USB` and select a new folder for the case. Choose a single-user case if asked. Optional case-number/examiner fields can be left empty.
3. In **Add Data Source**, keep **Generate new host name based on data source name** if a Select Host page appears, then click Next. Select **Disk Image or VM File**.
4. Browse to `alexandria_usb.dd`. Leave sector-size detection at its default. Choose UTC for the image timezone if offered.
5. Keep the normal ingest modules. If **Cyber Triage Malware Scanner** is listed and your lab has no licence, uncheck that optional module. Finish adding the image and wait for the file listing. If an optional module reports a startup error, dismiss it and finish the wizard; the deleted-file listing can still be used.
6. In the left tree, expand **File Views → Deleted Files** and select **All**, if that child appears. Alternatively, expand the image under **Data Sources** and browse its root folder.
7. Look for the deleted file `last_note.txt`. A tool may show its first character as an underscore after FAT deletion; if so, inspect `_ast_note.txt`.
8. Click the file and use the lower **Text** or **Strings** preview to read it. To save a copy, right-click it and choose **Extract File(s)**, select a separate folder, then open the recovered `.txt` in Notepad.
9. Submit the complete `FLAG{...}` value written in the note, preserving its capitalization.

The image contains one small deleted note. No partition calculations, carving commands, passwords or scripts are needed. The full disk image must be added as a data source; choosing “Logical Files” is not the intended route. The file and story are fictional. Three free hints are available, and this challenge has no time limit or prerequisites.
