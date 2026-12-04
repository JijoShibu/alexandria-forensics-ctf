# SILENT PACKETS

**Digital Forensics — Network Capture | Very Easy | 50 points**

Alexandria went silent at 03:17. An old sensor kept a short network recording. Find the final relay message.

**File:** `alexandria_0317.pcap`.
**Tool:** Wireshark on Windows or Kali, installed before the workshop. No terminal commands are required.

1. Extract the challenge ZIP to a folder you can find again.
2. Open Wireshark. Choose **File → Open** and select `alexandria_0317.pcap`. Do not start a live capture.
3. Click the display-filter bar near the top. Type `http` and press Enter.
4. Look for the request whose Info column mentions **last_message.txt**.
5. Right-click that row and choose **Follow → HTTP Stream**. If unavailable, choose **Follow → TCP Stream**.
6. Read the response text. Copy the complete value beginning with `FLAG{` and ending with `}`.
7. Submit only that value, with its original capitalization and underscores.

This file is fictional training evidence. Work on a copy. You do not need passwords, IP calculations, command-line tools or an internet connection to solve it. `SHA256SUMS.txt` is an optional integrity check for your instructor; it is not a puzzle. Three free hints are available. There is no time limit and no prerequisite challenge.
