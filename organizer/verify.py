#!/usr/bin/env python3
"""Kali acceptance checks for the easy release. No player scripting required.
Usage: python3 organizer/verify.py release-easy-v1 --report qa-results
The report folder must be new. Uses tshark, fsstat, fls, icat, mdir.
"""
import argparse
import array
import hashlib
import json
import re
from pathlib import Path
import subprocess
import sys
import wave
from zipfile import ZipFile


def run(args):
    return subprocess.run([str(a) for a in args], check=True, capture_output=True).stdout


def decode_wave(path):
    with wave.open(str(path)) as w:
        assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, 16000)
        samples=array.array('h',w.readframes(w.getnframes()))
        if sys.byteorder!='little': samples.byteswap()
    assert max(abs(x) for x in samples)<32767
    # Estimate a 10 ms amplitude envelope from samples, not generator metadata.
    active=[sum(abs(x) for x in samples[i:i+160])/160>1000 for i in range(0,len(samples),160)]
    runs=[]
    for bit in active:
        if runs and runs[-1][0]==bit: runs[-1][1]+=1
        else: runs.append([bit,1])
    assert runs[0][0] is False and runs[-1][0] is False
    symbols=''
    for bit, n in runs[1:-1]:
        duration=n/100
        if bit:
            assert min(abs(duration-0.16),abs(duration-0.48))<0.03
            symbols += '.' if duration<0.32 else '-'
        elif duration>1.2: symbols+=' / '
        elif duration>0.4: symbols+=' '
    lookup={'.--':'W','.':'E','...':'S','-':'T','--.':'G','.-':'A',
            '-----':'0','...--':'3','.----':'1','--...':'7'}
    decoded=' '.join(''.join(lookup[s] for s in word.split()) for word in symbols.split(' / '))
    assert decoded=='WEST GATE 0317', (symbols,decoded)
    assert abs(len(samples)/16000-28.08)<0.01
    return {'seconds':len(samples)/16000,'morse_from_samples':symbols,'decoded':decoded,'peak':max(abs(x) for x in samples)}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('release',type=Path)
    ap.add_argument('--report',type=Path)
    args=ap.parse_args()
    root=args.release.resolve()
    report=args.report
    if report: report.mkdir(parents=True,exist_ok=False)
    manifest=json.loads((root/'organizer-private/manifest.json').read_text())
    for name,wanted in manifest['sha256'].items():
        assert hashlib.sha256((root/name).read_bytes()).hexdigest()==wanted, name
    base=root/'forensics_challenges'
    pcap=base/'01_silent_packets/alexandria_0317.pcap'
    req=run(['tshark','-r',pcap,'-Y','http.request','-T','fields','-e','tcp.stream','-e','http.request.uri']).decode()
    assert req.strip().splitlines()==['0\t/health','1\t/last_message.txt']
    stream=run(['tshark','-r',pcap,'-q','-z','follow,tcp,ascii,1']).decode()
    assert 'Relay message: FLAG{SILENT_PACKETS_SPEAK}' in stream
    flag_packets=run(['tshark','-r',pcap,'-Y','tcp contains "FLAG{"','-T','fields','-e','frame.number']).decode().splitlines()
    assert len(flag_packets)==1
    bad=run(['tshark','-r',pcap,'-o','tcp.check_checksum:TRUE','-o','ip.check_checksum:TRUE','-Y',
             '_ws.malformed || tcp.checksum.status == 0 || ip.checksum.status == 0 || tcp.analysis.lost_segment',
             '-T','fields','-e','frame.number'])
    assert not bad.strip()
    image=base/'02_the_lost_note/alexandria_usb.dd'
    assert image.stat().st_size==16777216
    fs=run(['fsstat',image]).decode()
    assert 'FAT16' in fs
    deleted=run(['fls','-r','-d',image]).decode()
    entries=[line for line in deleted.splitlines() if line.startswith('r/r')]
    assert len(entries)==1 and 'last_note.txt' in entries[0],deleted
    inode=re.search(r'\*\s+(\d+):',entries[0]).group(1)
    recovered=run(['icat','-r',image,inode])
    assert recovered==(root/'organizer-private/last_note.txt').read_bytes()
    assert b'FLAG{THE_NOTE_WAS_DELETED}' in recovered
    active=run(['mdir','-i',image,'::/']).decode()
    assert 'last_note' not in active
    audio=decode_wave(base/'03_the_radio_message/evidence/radio_0317.wav')
    allow={
        '01_silent_packets':{'README_PLAYER.md','alexandria_0317.pcap','SHA256SUMS.txt'},
        '02_the_lost_note':{'README_PLAYER.md','alexandria_usb.dd','SHA256SUMS.txt'},
        '03_the_radio_message':{'README_PLAYER.md','evidence/radio_0317.wav','evidence/morse_reference.png','SHA256SUMS.txt'}}
    for slug,names in allow.items():
        p=root/'player-downloads'/(slug+'.zip')
        with ZipFile(p) as z:
            assert set(z.namelist())=={slug+'/'+n for n in names}
            assert z.testzip() is None
            for n in names: assert z.read(slug+'/'+n)==(base/slug/n).read_bytes()
        assert p.stat().st_size<100_000_000
        brief=(base/slug/'README_PLAYER.md').read_text()
        assert all(flag not in brief for flag in manifest['flags'].values())
        for line in (base/slug/'SHA256SUMS.txt').read_text().splitlines():
            digest,name=line.split('  ',1)
            assert hashlib.sha256((base/slug/name).read_bytes()).hexdigest()==digest
    result={'status':'PASS','tshark_version':run(['tshark','--version']).decode().splitlines()[0],
            'http_requests':req.strip().splitlines(),'single_packet_flag':True,'disk_deleted_listing':deleted.strip(),
            'filesystem':'FAT16','recovered_note_matches_original':True,'audio':audio,
            'player_zip_allowlists_and_hashes':'PASS','manual_tests':'Record GUI, listening and novice tests separately.'}
    if report:
        for name,text in [('acceptance.json',json.dumps(result,indent=2)),('http-stream.txt',stream),('deleted-listing.txt',deleted),('filesystem.txt',fs)]:
            (report/name).write_text(text+'\n',encoding='utf-8',newline='\n')
        (report/'recovered-last_note.txt').write_bytes(recovered)
    print(json.dumps(result,indent=2))


if __name__=='__main__': main()
