# SILENT PACKETS — solving walkthrough

**Organizer / post-attempt material. Contains the answer.**

## What this teaches

A PCAP stores network packets. Wireshark's display filter narrows what you see, and **Follow Stream** displays the conversation as readable application data. No manual reassembly is needed.

## Step by step

1. Extract the student ZIP. Open `alexandria_0317.pcap` in Wireshark using **File → Open**.
2. Type `http` in the display-filter bar and press Enter. The two requests are `/health` and `/last_message.txt`.
3. Choose `/last_message.txt`. It is the obvious match for the relay-message objective; `/health` is the only benign exchange.
4. Right-click and select **Follow → HTTP Stream**, or **Follow → TCP Stream**.
5. In the response body, read:

```text
Relay message: FLAG{SILENT_PACKETS_SPEAK}
```

6. Submit exactly:

```text
FLAG{SILENT_PACKETS_SPEAK}
```

The response and complete flag occupy one TCP data segment. The old deliberate flag split was removed. There are 22 packets in two complete conversations; the message is TCP stream 1 in this release. Students do not need to discover or enter that index.

## If something goes wrong

- **No packets:** clear the filter and confirm the correct file is open; use `http`, not `https`.
- **Only “Sensor online”:** you followed the health check. Return to `/last_message.txt`.
- **Follow HTTP is unavailable:** use Follow TCP Stream.
- **Flag rejected:** copy only `FLAG{...}`, without `Relay message:` or surrounding spaces.

An instructor can optionally confirm the same result in Kali:

```bash
tshark -r alexandria_0317.pcap -q -z follow,tcp,ascii,1
```

This terminal method is for verification, not a student requirement. A correct flag earns 50 points. Alternative valid methods are acceptable. The capture proves that the message was transmitted; it does not prove where every survivor went.
