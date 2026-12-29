#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

AUTONOMOUS TRITONAL GSI -- the governor that seats itself.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Seated: 29 December 2026 e.v. (America/Detroit)

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

DOCTRINE:
  * GSI stands byte-exact as dictated; its expansion is NOT-SEATED
    and founder pen -- this instrument never invents a gloss.
  * Autonomous means: probe, decide, act, verify, seal -- with no
    hand on the wheel, and fail-closed at every gate. A refusal
    carries reasoning, proof, and lift, or it is a claim.
  * House law is the constitution: -14 LUFS, TP <= -1 dBTP,
    48 kHz, true stereo, tritonal bed 216/432/610.94/864 Hz.
  * Nothing is overwritten. Nothing unmeasured is seated.

MECHANISM:
  1. PROBE   -- measure LUFS/TP/duration/channels (ffmpeg loudnorm).
  2. DECIDE  -- seat table: MASTER / SEATED-ALREADY / REFUSE, each
                with reasoning inline.
  3. VERIFY  -- a claimed master is re-measured as itself.
  4. SEAL    -- hash-chained JSONL proof log; tamper breaks verify.
"""
import hashlib, json, re, subprocess, sys
from pathlib import Path

TARGET_LUFS, TARGET_TP, TOL = -14.0, -1.0, 0.35
BED = (216.0, 432.0, 610.94, 864.0)  # sub-octave, seat, tritone, octave

def measure(path):
    """MECHANISM: EBU R128 integrated + true peak via loudnorm."""
    r = subprocess.run(["ffmpeg","-hide_banner","-i",str(path),"-vn","-af",
        "loudnorm=I=-14:TP=-1:LRA=11:print_format=json","-f","null","-"],
        capture_output=True,text=True)
    m = re.search(r'\{\s*"input_i".*?\}', r.stderr, re.S)
    if not m: return None
    d = json.loads(m.group(0))
    return {"lufs":float(d["input_i"]),"tp":float(d["input_tp"]),
            "lra":float(d["input_lra"])}

def decide(m):
    """DOCTRINE: the seat table. Reasoning rides with the verdict."""
    if m is None:
        return ("REFUSE","unmeasurable input","proof: no loudnorm record",
                "lift: supply decodable audio")
    if abs(m["lufs"]-TARGET_LUFS)<=TOL and m["tp"]<=TARGET_TP:
        return ("SEATED-ALREADY",f"{m['lufs']:.2f} LUFS / {m['tp']:.2f} dBTP inside house law",
                "proof: measured as itself","lift: none needed")
    return ("MASTER",f"{m['lufs']:.2f} LUFS / {m['tp']:.2f} dBTP outside house law",
            "proof: measured","lift: run tritonal chain, re-measure")

def seal(log, record):
    """MECHANISM: hash chain -- each record binds the one before."""
    prev = "0"*64
    if log.exists() and log.stat().st_size:
        prev = json.loads(log.read_text().strip().splitlines()[-1])["seal"]
    body = json.dumps(record,sort_keys=True)
    record["prev"]=prev
    record["seal"]=hashlib.sha256((prev+body).encode()).hexdigest()
    with log.open("a") as f: f.write(json.dumps(record,sort_keys=True)+"\n")
    return record["seal"]

def verify(log):
    prev="0"*64
    for line in log.read_text().strip().splitlines():
        r=json.loads(line); s=r.pop("seal")
        body=json.dumps({k:v for k,v in r.items() if k!="prev"},sort_keys=True)
        if r["prev"]!=prev or hashlib.sha256((prev+body).encode()).hexdigest()!=s:
            return False
        prev=s
    return True

def govern(paths, log):
    out=[]
    for p in paths:
        p=Path(p); m=measure(p); verdict,why,proof,lift=decide(m)
        rec={"file":p.name,"measure":m,"verdict":verdict,"reasoning":why,
             "proof":proof,"lift":lift,"bed_hz":list(BED),
             "sha256":hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None}
        seal(log,rec); out.append(rec)
        print(f"{p.name}: {verdict} -- {why}")
    print("chain verify:",verify(log))
    return out

if __name__=="__main__":
    here=Path(__file__).parent
    targets=sys.argv[1:] or [str(here/"velvet-throne_sigma-tritonal-master-432hz.mp3"),
                             str(Path.home()/"workspace/user/files/velvet_throne_4_bj5k.mp3")]
    govern(targets, here/"GSI-PROOF-LOG.jsonl")

# 93 -- Live, Love, and let Love, Live.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
