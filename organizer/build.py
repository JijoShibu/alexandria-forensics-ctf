#!/usr/bin/env python3
"""Build the easy edition in Kali. Python 3.10+, dosfstools and mtools.
Only writes a NEW output directory; never accesses a physical device.
"""
import argparse
import array
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import wave
import zlib
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from primitives import tcp_frame, FONT

ROOT = Path(__file__).resolve().parents[1]
SLUGS = ['01_silent_packets', '02_the_lost_note', '03_the_radio_message']
FLAGS = ['FLAG{SILENT_PACKETS_SPEAK}', 'FLAG{THE_NOTE_WAS_DELETED}', 'FLAG{WEST_GATE_0317}']
MORSE = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789',
    '.- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- .--. --.- .-. ... - ..- ...- .-- -..- -.-- --.. ----- .---- ..--- ...-- ....- ..... -.... --... ---.. ----.'.split()))
NOTE = 'ALEXANDRIA FIELD NOTE\n\nThe west gate was used at 03:17.\nThe last relay message was not an accident.\n\n' + FLAGS[1] + '\n'


def command(args, **kwargs):
    p = subprocess.run([str(x) for x in args], capture_output=True, check=True, **kwargs)
    return p.stdout


def make_pcap(path):
    packets = []
    conversations = [('/health', b'Sensor online.\n'),
                     ('/last_message.txt', b'Relay message: ' + FLAGS[0].encode() + b'\n')]
    for index, (uri, body) in enumerate(conversations):
        client, server, port = '10.77.0.23', '10.77.0.5', 41000 + index
        c, s = 1000 + index * 1000, 9000 + index * 1000
        request = f'GET {uri} HTTP/1.1\r\nHost: alexandria.test\r\nConnection: close\r\n\r\n'.encode()
        response = f'HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {len(body)}\r\nConnection: close\r\n\r\n'.encode() + body
        def emit(reverse, seq, ack, flags, payload=b''):
            frame = tcp_frame(server if reverse else client, client if reverse else server,
                              80 if reverse else port, port if reverse else 80,
                              seq, ack, flags, payload, 100 + len(packets))
            packets.append((1791515800 + index * 10, len(packets) % 11 * 20000, frame))
        emit(False, c, 0, 2)
        emit(True, s, c + 1, 18)
        c += 1
        s += 1
        emit(False, c, s, 16)
        emit(False, c, s, 24, request)
        c += len(request)
        emit(True, s, c, 16)
        emit(True, s, c, 24, response)  # Complete response in one segment; no artificial split.
        s += len(response)
        emit(False, c, s, 16)
        emit(True, s, c, 17)
        s += 1
        emit(False, c, s, 16)
        emit(False, c, s, 17)
        c += 1
        emit(True, s, c, 16)
    with path.open('wb') as f:
        f.write(struct.pack('<IHHIIII', 0xa1b2c3d4, 2, 4, 0, 0, 65535, 1))
        for sec, usec, frame in packets:
            f.write(struct.pack('<IIII', sec, usec, len(frame), len(frame)) + frame)
    return len(packets)


def make_disk(path, private):
    note = private / 'last_note.txt'
    note.write_text(NOTE, encoding='ascii', newline='\n')
    os.utime(note, (1791515820, 1791515820))
    with path.open('xb') as f:
        f.truncate(16 * 1024 * 1024)
    env = dict(os.environ, TZ='UTC')
    command(['mkfs.fat', '--invariant', '-F', '16', '-n', 'ALEXANDRIA', path], env=env)
    command(['mcopy', '-m', '-i', path, note, '::/last_note.txt'], env=env)
    before = command(['mdir', '-i', path, '::/'], env=env).decode()
    assert 'last_note' in before
    command(['mdel', '-i', path, '::/last_note.txt'], env=env)
    after = command(['mdir', '-i', path, '::/'], env=env).decode()
    assert 'last_note' not in after
    (private / 'disk-create-delete.txt').write_text('BEFORE DELETION\n' + before + '\nAFTER DELETION\n' + after, encoding='utf-8', newline='\n')


def make_audio(path):
    rate, unit, frequency = 16000, 0.16, 600
    samples = array.array('h')
    def silence(seconds):
        samples.extend([0] * round(rate * seconds))
    def tone(seconds):
        count, ramp = round(rate * seconds), round(rate * 0.005)
        for i in range(count):
            envelope = min(1.0, i / ramp, (count - 1 - i) / ramp)
            samples.append(round(13000 * envelope * math.sin(2 * math.pi * frequency * i / rate)))
    silence(1)
    words = 'WEST GATE 0317'.split()
    for wi, word in enumerate(words):
        for ci, char in enumerate(word):
            pattern = MORSE[char]
            for si, symbol in enumerate(pattern):
                tone(unit * (1 if symbol == '.' else 3))
                if si < len(pattern) - 1:
                    silence(unit)
            if ci < len(word) - 1:
                silence(0.8)  # Extra letter spacing for a first-time listener.
        if wi < len(words) - 1:
            silence(1.6)
    silence(1)
    if sys.byteorder != 'little':
        samples.byteswap()
    with wave.open(str(path), 'wb') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(rate)
        f.writeframes(samples.tobytes())
    return len(samples) / rate


def make_chart(path):
    width, height = 1080, 880
    pixels = bytearray(bytes((248, 248, 242)) * width * height)
    def text(x0, y0, value, scale=4):
        for n, char in enumerate(value):
            for y, line in enumerate(FONT[char].split('/')):
                for x, bit in enumerate(line):
                    if bit == '1':
                        for dy in range(scale):
                            a = ((y0+y*scale+dy)*width+x0+n*6*scale+x*scale)*3
                            pixels[a:a+3*scale] = bytes((25, 43, 39))*scale
    text(40, 28, 'MORSE CODE / LETTERS AND DIGITS')
    for i, (char, code) in enumerate(MORSE.items()):
        text(55 + (i // 12) * 350, 100 + (i % 12) * 52, char + '  ' + code)
    text(40, 750, 'DOT: SHORT BEEP / DASH: LONG BEEP', 3)
    text(40, 794, 'PAUSE: LETTER / LONG PAUSE: WORD', 3)
    def chunk(kind, body):
        return struct.pack('!I', len(body)) + kind + body + struct.pack('!I', zlib.crc32(kind + body) & 0xffffffff)
    raw = b''.join(b'\0'+pixels[y*width*3:(y+1)*width*3] for y in range(height))
    path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('!IIBBBBB',width,height,8,2,0,0,0)) + chunk(b'IDAT',zlib.compress(raw,9)) + chunk(b'IEND',b''))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', required=True, type=Path)
    args = ap.parse_args()
    for tool in ['mkfs.fat', 'mcopy', 'mdel', 'mdir']:
        if not shutil.which(tool):
            ap.error('Missing ' + tool + '. In Kali: sudo apt install dosfstools mtools')
    out = args.out.resolve()
    if out.exists():
        ap.error('Choose a NEW output directory; existing evidence is never overwritten.')
    out.mkdir(parents=True)
    private = out/'organizer-private'
    private.mkdir()
    challenges = out/'forensics_challenges'
    source_docs = ('README_PLAYER.md', 'HINTS.md', 'SOLUTION.md', 'CREATOR_GUIDE.md')
    for slug in SLUGS:
        source = ROOT / 'challenges' / slug
        destination = challenges / slug
        destination.mkdir(parents=True)
        for name in source_docs:
            shutil.copyfile(source / name, destination / name)
    packets = make_pcap(challenges/SLUGS[0]/'alexandria_0317.pcap')
    make_disk(challenges/SLUGS[1]/'alexandria_usb.dd', private)
    audio = challenges/SLUGS[2]/'evidence'
    audio.mkdir()
    duration = make_audio(audio/'radio_0317.wav')
    make_chart(audio/'morse_reference.png')
    downloads = out/'player-downloads'
    downloads.mkdir()
    allowlists = [ ['README_PLAYER.md', 'alexandria_0317.pcap'],
                  ['README_PLAYER.md', 'alexandria_usb.dd'],
                  ['README_PLAYER.md', 'evidence/radio_0317.wav', 'evidence/morse_reference.png'] ]
    for slug, allowed in zip(SLUGS, allowlists):
        folder = challenges/slug
        sums = '\n'.join(hashlib.sha256((folder/name).read_bytes()).hexdigest()+'  '+name for name in allowed)+'\n'
        (folder/'SHA256SUMS.txt').write_text(sums,encoding='ascii',newline='\n')
        with ZipFile(downloads/(slug+'.zip'),'w') as z:
            for name in allowed+['SHA256SUMS.txt']:
                info=ZipInfo(slug+'/'+name, date_time=(2026,10,9,0,0,0))
                info.create_system=3
                info.compress_type=ZIP_DEFLATED
                info.external_attr=0o100644<<16
                z.writestr(info,(folder/name).read_bytes())
    manifest={'edition':'easy-2026-10-09','flags':dict(zip(SLUGS,FLAGS)),
              'points':dict(zip(SLUGS,[50,75,50])),'pcap_packets':packets,
              'disk_size':16777216,'audio_seconds':duration,'decoded_audio':'WEST GATE 0317',
              'sha256':{p.relative_to(out).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in sorted(out.rglob('*'),key=lambda p:p.as_posix()) if p.is_file()}}
    (private/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(f'Created {out}\nPCAP: {packets} packets; FAT16: 16 MiB; audio: {duration:.2f} s')


if __name__ == '__main__':
    main()
