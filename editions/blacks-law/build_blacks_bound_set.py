#!/usr/bin/env python3
# 93
# BLACK'S LAW DICTIONARY, 2ND EDITION — MAGVS TEACHER'S REVISION,
# THE FINALE AS A BOUND SET (Brick 31 ruled 2026-12-14).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Scientific Illuminism: Method of Science, Aim of Religion.
#
# MECHANISM: re-binds the bookstore edition's work (built 2026-12-14,
# 5,162 pp single volume with plates, standing as one-object form) into
# three volumes mapping the work's own architecture — I. The
# Dictionary (interior as issued 2026-10-25, unchanged), II. The
# Companion (maximized Scale of Inquiry body), III. The Apparatus
# (full Wells, TABVLA, VESTIGATOR recomputed live, Visual Plates,
# four-seat 2nd/5th differential). Cover and binding plates seat
# before front matter; pronunciation and denunciation table plates
# seat in Volume III, with a pronunciation cross-reference in I.
# Each volume carries its own title
# block, Flagpole front/back, colophon, and resolving footers under
# the set's one claim; cross-volume references resolve by volume and
# section. An update revises one volume and leaves two standing —
# the denunciation table has landed entire; the Pig Latin verdict,
# when its strike lands, revises Volume III only.
# DOCTRINE: Brick 31 parted on the finale's form; the founder ruled
# 2026-12-14 10:14 EST, "That's the play then," accepting the desk's
# recommendation of the bound set. Nothing issued is rewritten;
# prospective-only law holds. Every gate prints reasoning + proof
# (2026-12-14 standing order).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2

import json, os, re
from fpdf import FPDF
from pypdf import PdfReader, PdfWriter
from build_blacks_plates import ensure_plate_assets

PLATE_ASSETS = ensure_plate_assets()

HOME = os.path.expanduser("~")
FIN = f"{HOME}/workspace/your_files/blacks-teachers-editions/final"
OUT_DIR = f"{HOME}/workspace/bookshop/editions/blacks-law"
LOGO = f"{HOME}/workspace/templates/doctrine-logo.png"

# ---------- VESTIGATOR: recompute, never trust printed numbers ----------
def load(p):
    with open(p) as f: return json.load(f)

entries = load(f"{HOME}/workspace/your_files/blacks-teachers-editions/2e/entries.json")
wells = {}
for name, phase, fn in [
    ("Law", "phase-1-law", "law-well-annotations.json"),
    ("Scripture", "phase-2-scripture", "scripture-well-annotations.json"),
    ("Hip-hop", "phase-3-hiphop", "hiphop-well-annotations.json"),
    ("Humanity / Fiction & Film", "phase-4-humanity", "humanity-well-annotations.json"),
]:
    d = load(f"{HOME}/workspace/your_files/blacks-teachers-editions/well-phases/{phase}/{fn}")
    wells[name] = (len(d), sum(len(v) for v in d.values()))
rebuilt = load(f"{HOME}/workspace/blacks-2e/audit/rebuilt-inserts.json")
markers = load(f"{FIN}/work-scan/markers.json")

checks = [
    ("Entries in base parse", len(entries), 13145),
    ("Well annotations, raw total", sum(v[1] for v in wells.values()), 4503),
    ("Scale rebuilt inserts", rebuilt["rebuilt_count"], 4423),
    ("Scale held inserts", rebuilt["held_count"], 80),
    ("Scan-marked entries", len(markers), 772),
    ("Scan markers total", sum(len(v) if isinstance(v, list) else 1
                               for v in markers.values()), 775),
]

def entry2e(word):
    for e in entries:
        if e["headword"].strip().upper() == word:
            return e
    return None

txt5 = open(f"{HOME}/workspace/user/files/Blacks-Law-Dictionary-5thEd-1979_STUDY-TEXT.txt",
            errors="ignore").read()
def entry5e(pat, span=700):
    m = re.search(pat, txt5)
    if not m: return None
    return re.sub(r"\s+", " ", txt5[m.start():m.start()+span].replace("\n", " ")).strip()

sov5 = entry5e(r"\nSovereign\.", 420)
ind5 = entry5e(r"\nIndividual\.", 900)
ucc_hits = len(re.findall(r"1-308|reservation of rights", txt5, re.I))

# ---------- typesetting ----------
FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights "
            "Reserved, Without Prejudice. Right of claim hereby reserved and coined under "
            "the authority of the Living Man.")
INVOKE = ("All Rights Reserved without Prejudice.\n"
          "Under the Authority of the Living Man, standing in his Reservation.")
BRICK31 = ("Brick 31, ruled: the finale's form parted in the Yellow Bricks reaudit "
           "(single PDF versus bound set). The founder ruled 2026-12-14 10:14 EST — "
           "\"That's the play then\" — accepting the bound set. This set is that ruling "
           "executed. The single-volume bookstore edition (5,162 pp, 2026-12-14) stands "
           "beside it as the one-object form, neither removed nor repriced; the parting "
           "is marked, never vanished.")

class Doc(FPDF):
    def footer(self): pass

def new_doc():
    pdf = Doc(orientation="P", unit="pt", format="Letter")
    pdf.set_auto_page_break(True, margin=64)
    pdf.add_font("serif", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
    pdf.add_font("serif", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
    pdf.add_font("serif", "I", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
    return pdf

def make_helpers(pdf):
    def page(): pdf.add_page(); pdf.set_margins(72, 64, 72); pdf.set_y(64)
    def h(t, size=15):
        pdf.set_font("serif", "B", size); pdf.multi_cell(0, size+5, t, align="C"); pdf.ln(6)
    def sec(t):
        pdf.ln(10); pdf.set_font("serif", "B", 13); pdf.multi_cell(0, 17, t); pdf.ln(4)
    def p(t, size=10.5, style=""):
        pdf.set_font("serif", style, size); pdf.multi_cell(0, size+4.5, t); pdf.ln(4)
    def small(t): p(t, 9, "I")
    return page, h, sec, p, small

SET_CONTENTS = (
    "THE SET — three volumes under one claim. Volume I, THE DICTIONARY (3,742 pp): "
    "cover, binding, and pronunciation cross-reference plates before the "
    "reaudit/upgraded 2nd-edition interior as issued 2026-10-25 (3,735 pp), unchanged — "
    "issued works keep their forms. Volume II, THE COMPANION (1,399 pp): cover and "
    "binding plates before the maximized Scale of Inquiry (4,423 full "
    "Who/What/Where/When/Why/How; 80 held with proof and lift conditions). "
    "Volume III, THE APPARATUS (35 pp): cover, binding, and set plates; the full Wells "
    "report, TABVLA, VESTIGATOR, Visual Plates, four-seat 2nd/5th differential, "
    "pronunciation plates (III.VIII), and denunciation plates (III.IX). Cross-references "
    "resolve by volume and section (e.g. III.V is the Vestigator; II carries the Scale "
    "entire). An update revises one volume and leaves two standing: the denunciation "
    "table has landed entire (13,145 rows) and its plates seat in III.IX; the Pig Latin "
    "verdict has landed — FAILS as audit decoder, earned seat DENUNCIATION CALIBRATION "
    "(founder-named 2026-12-14) — and revised Volume III only.")

def front_matter(vol_roman, vol_name, vol_desc):
    pdf = new_doc(); page, h, sec, p, small = make_helpers(pdf)
    page()
    pdf.image(LOGO, x=216, w=180); pdf.ln(196)
    h("BLACK'S LAW DICTIONARY", 20)
    h("Second Edition (1910) — MAGVS Teacher's Revision", 14)
    h(f"THE FINALE, A BOUND SET — VOLUME {vol_roman}: {vol_name}", 13)
    p("A Scientific Illuminist treatment of Black's Law Dictionary, Second Edition, "
      "with the full Wells, the Scale of Inquiry maximized, Visual Plates, and TABVLA "
      "and VESTIGATOR reporting — the finale bound as a set under Brick 31's ruling, "
      "current House Standards entire.", 11, "I")
    p("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe\n"
      "(Greek, -ARR, All Rights Reserved, Without Prejudice)\n"
      "XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)")
    p("Classification: Enterprise - Educational - Research & Development\n"
      "Method of Science, Aim of Religion")
    p(FLAGPOLE); p(INVOKE)
    p("EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause\n"
      "SPDX: LicenseRef-EE-ARR-FR-1.2")
    small(BRICK31)
    sec("THE SET AND THIS VOLUME")
    p(SET_CONTENTS)
    p(vol_desc)
    sec("TABLE OF AUTHORITIES (SET-LEVEL, CONDENSED)")
    p("Black's Law Dictionary, 2nd ed. (1910, public domain) — base text, Volume I. "
      "Black's Law Dictionary, 5th ed. (1979) — four-seat differential complete "
      "citations only (III.VII), fair use per founder's rulings 2026-12-14. King James "
      "Version — Scripture well court. UCC Article 1 — reservation seat (III.VII). "
      "House instruments: TABVLA (III.IV), VESTIGATOR (III.V), pronunciation census "
      "(III.VIII), denunciation table and system (III.IX), Brick-21 scan-verification, "
      "Brick-22 Scale rebuild (Volume II), census reconciliation, marker census. "
      "Standards: Teacher's Edition format; SP-ARR-001 v1.2; EE-ARR-FR 1.2. "
      "The interior's own table carries the fuller authorities as issued (Volume I).")
    sec("THE FOUR-ELEMENT TEST (SET)")
    p("Inputs: the 1910 base parse (13,145 entries); four well-phase annotation sets "
      "(4,503 raw); rebuilt Scale inserts (4,423 + 80 held); census, marker, and "
      "KJV-diff data; plate assets; the issued interior and Companion bodies. "
      "Processes: well passes over the full corpus; Scale rebuild with basis per "
      "answer; mechanical KJV diff; census regeneration; scan-limitation marking; "
      "Vestigator recomputation at build; re-binding into volumes with resolving "
      "footers. Outputs: this three-volume set beside the single-volume bookstore "
      "edition. Tolerances: counts recompute exact or print DISCREPANCY; open Scale "
      "questions print OPEN; held inserts print their proof; no 5th-edition text "
      "beyond the four seats; issued interior bytes unchanged; every gate prints "
      "reasoning and proof or stands as a CLAIM.")
    out = f"/tmp/blacks-vol{vol_roman}-front.pdf"
    pdf.output(out)
    return out

def colophon(vol_roman, vol_name):
    pdf = new_doc(); page, h, sec, p, small = make_helpers(pdf)
    page()
    sec("COLOPHON")
    p(f"Volume {vol_roman}, {vol_name}, of the Black's finale bound set. Cover, "
      "binding, and table plates generated by build_blacks_plates.py and seated by "
      "volume. Generated "
      "2026-12-14 by the desk under Brick 31's ruling of that day (founder: \"That's "
      "the play then\"). Builder: build_blacks_bound_set.py beside this file in the "
      "bookshop. Interior and Companion bodies bound unchanged as issued; apparatus "
      "recomputed live. The single-volume bookstore edition stands as the one-object "
      "form.")
    p("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
      "(Greek, -ARR, All Rights Reserved, Without Prejudice).")
    p(INVOKE)
    p("EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause\n"
      "SPDX: LicenseRef-EE-ARR-FR-1.2")
    p(FLAGPOLE)
    p("Method of Science. Aim of Religion.")
    h("93 — Live, Love, and let Love, Live.", 13)
    out = f"/tmp/blacks-vol{vol_roman}-colophon.pdf"
    pdf.output(out)
    return out

def apparatus_body():
    pdf = new_doc(); page, h, sec, p, small = make_helpers(pdf)
    page()
    sec("I. WHAT THE APPARATUS IS")
    p("This volume carries everything that proves, tables, pictures, and weighs the "
      "set — and nothing that must stand unchanged. It is the volume that revises: "
      "when a well deepens, a verdict lands, or a differential seat moves, Volume III "
      "re-issues and Volumes I–II stand. The Pig Latin decoder seat is the standing "
      "example: the denunciation table landed entire, its plates seat in IX, and the verdict "
      "— FAILS as audit decoder, earned seat DENUNCIATION CALIBRATION, founder-named "
      "2026-12-14 — revised this volume only.")
    sec("II. THE FULL WELLS")
    p("Four wells, each a complete pass over all 13,145 entries (Volume I). Every "
      "annotation carries citation, note, and reasoning inline — a value without its "
      "reasoning is not shippable. Tier of the well material: ATTESTED where the cited "
      "source was verified in hand; DERIVED where the note is the desk's weighing of "
      "an attested source; the Scripture well's 538 deity-verbatim annotations stand "
      "red-lettered in the interior.")
    for name, (keys, ann) in wells.items():
        p(f"- {name} well: {keys:,} keys, {ann:,} annotations (raw phase count, "
          f"recomputed for this binding).")
    p("Printed in the interior: 4,502 inserts on 3,500 entries. The one-annotation "
      "parting between raw (4,503) and printed (4,502) is law/LAST, excluded and "
      "disclosed in the interior's Section VII — marked, never vanished. SANS JOUR "
      "stands rendered struck-in-place per the founder's 2026-10-25 ruling. Three "
      "phantom-key annotations (SELF-DEFENSE / SERVITUDE / SILENCE), fabricated data "
      "struck at merge, stand preserved in worker-21-STRUCK-phantom-keys.json. No "
      "fifth well is claimed: a well with nothing genuine prints dry rather than "
      "padded, and no other tradition's pass over this corpus has been run — that "
      "seat is NOT-SEATED, reasoning and proof printed: the rule is the house "
      "verification standard, the evidence is the four phase sets recomputed above, "
      "and the lift condition is a founder's order to run another pass.")
    p("Scripture well verification: 1,621 annotations mechanically diffed against the "
      "KJV — 1,424 exact, 176 partial, 8 corrected (errata printed old reading to "
      "corrected reading in the interior), 10 flagged, 1 wrong-reference (GALLOWS), "
      "2 Qur'an annotations excluded from the KJV court by jurisdiction, printed as such.")
    sec("III. THE SCALE OF INQUIRY, MAXIMIZED — ITS SEAT")
    p("The Scale entire stands in Volume II; this section is its apparatus coordinate. "
      "Who / What / Where / When / Why / How at full depth for 4,423 inserts — Law "
      "2,057, Scripture 1,593, Humanity 664, Hip-hop 109 — each answer with its basis "
      "printed, each unsupported question visibly OPEN, never invented. Gains beyond "
      "Why: Who answered 3,418 (1,005 open); What 4,423; Where 4,423; When 1,009 "
      "(3,414 open); How 4,382 (41 open). The open seats are the honest frontier of "
      "the record, printed at size in Volume II.")
    p("80 inserts stand HELD in the printed Held Register (39 Law unverified-host, "
      "law/LAST, 28 Scripture, 12 Humanity). Gate, with reasoning and proof per the "
      "2026-12-14 standing order: held because host or source could not be verified "
      "in hand — the rule is the house verification standard, the evidence is the "
      "register itself, the lift condition is verification of the named host.")
    p("Scan-verification beneath the Scale (Brick-21): 12,790 of 13,145 entry bodies "
      "verified against the scan — 97.30%. The prior interior's NOT AUDITED label is "
      "superseded in fact; it stands in Volume I as issued, marked by this note, not "
      "rewritten.")
    sec("IV. TABVLA — THE TABLES OF RECORD")
    p("Claims by court, verdicts as printed. Tier labels: ATTESTED / DERIVED / "
      "CONSTRUCTED / UNCHARTED; constructed material is hypothesis, never doctrine.")
    rows = [
        ("Base parse", "13,145 entries, A to ZYTHUM (Volume I)", "ATTESTED"),
        ("Well inserts printed", "4,502 on 3,500 entries (raw 4,503; law/LAST excluded, disclosed)", "ATTESTED"),
        ("Scale of Inquiry", "4,423 full; 80 held with proof (Volume II)", "ATTESTED / HELD"),
        ("5e census", "21,979 unique headwords; census-2e 12,892 unique", "ATTESTED"),
        ("2e fate in 5e", "survived 3,881; lost 9,011; new in 5e 18,098 (register appendix 18,155 headwords)", "DERIVED"),
        ("Per-entry 5e apparatus", "carried 3,872; not carried 9,273 (of 13,145)", "DERIVED"),
        ("Scan-limitation markers", "775 markers over 772 entries (132 strong, 643 candidate)", "DERIVED"),
        ("KJV diff", "1,424 exact; 176 partial; 8 corrected; 10 flagged; 1 wrong-ref; 2 out of court", "ATTESTED"),
        ("Brick-21 verification", "12,790 / 13,145 bodies = 97.30%", "ATTESTED"),
        ("Brick 31 finale form", "RULED 2026-12-14 — bound set (founder: \"That's the play then\")", "ATTESTED"),
        ("Denunciation Calibration", "Pig Latin FAILS as audit decoder (ABC 0/48, falsifier fired); earned seat named DENUNCIATION CALIBRATION by founder 2026-12-14 — calibration standard for the Denunciation Reference System (13,145 rows; plates III.IX), not an audit evidence arm", "VERDICT SEATED 2026-12-14"),
        ("Pronunciation seat", "2nd: 0 respellings in 13,145 entries (III.VIII Plates I-II); 5th front-matter table seated beside it by founder order 2026-12-14 (Plates III-VII, labeled 5th)", "ATTESTED census / 5E data"),
    ]
    for a, b, t in rows:
        p(f"- {a}: {b} [{t}]")
    p("The 253-headword gap between the shipped base parse (13,145) and the census "
      "parse (12,892 unique) is a between-parses gap, decomposed in the census "
      "reconciliation — printed, not smoothed.")
    sec("V. VESTIGATOR — THE PROOFING INSTRUMENT")
    p("The Vestigator proves; it does not praise. Checks recomputed live at this "
      "binding from the data files, not copied from printed claims:")
    for name, got, want in checks:
        verdict = "PASS" if got == want else f"DISCREPANCY (printed {want:,})"
        p(f"- {name}: recomputed {got:,} — {verdict}")
    p(f"- Differential source seats: 5th-edition SOVEREIGN entry located: "
      f"{'yes' if sov5 else 'NO'}; INDIVIDUAL entry located: {'yes' if ind5 else 'NO'}; "
      f"'1-308' / 'reservation of rights' occurrences in the 5th-edition study text: "
      f"{ucc_hits} — the UCC 1-308 seat is NOT-SEATED in the 5th edition's text as "
      f"held, proven by the search just run; its lift condition is a 5th-edition "
      f"witness carrying the entry.")
    p("Arithmetic and internal consistency are this instrument's court; it does not "
      "re-weigh the source courts. Discrepancies, where they print, stand at their "
      "coordinates, marked never vanished.")
    sec("VI. VISUAL PLATES")
    p("Plates follow: the Oz Road (32 nodes, redrawn 2026-12-08 — the current roadmap "
      "plate; the 31-node plate stands superseded, marked not vanished), and the "
      "analytical chart set from the 2e and 5e analytics. The Scales of Ma'at "
      "frontispiece stands in Volume I as issued. Reasoning per plate is printed "
      "beneath each; a plate without its reasoning is not shippable. Cover, binding, "
      "and set plates seat in the front apparatus; pronunciation plates follow the "
      "differential as VIII and denunciation plates as IX.")
    plates = [(f"{HOME}/workspace/blacks-2e/oz-road-32-nodes.png",
               "Plate I — The Oz Road, 32 nodes. The roadmap of the work, current form; "
               "seated here because Brick 31 is this book's own road-end, now ruled.")]
    chart_dir2 = f"{HOME}/workspace/your_files/blacks-teachers-editions/2e/charts"
    chart_dir5 = f"{HOME}/workspace/your_files/blacks-teachers-editions/5e/data/charts"
    for i, fn in enumerate(sorted(os.listdir(chart_dir2)), 2):
        plates.append((f"{chart_dir2}/{fn}",
                       f"Plate {i} — 2e analytics: {fn[:-4].replace('_',' ')}. "
                       "Corpus shape of the 1910 text, from the house parse."))
    base = len(plates) + 1
    for i, fn in enumerate(sorted(os.listdir(chart_dir5)), base):
        plates.append((f"{chart_dir5}/{fn}",
                       f"Plate {i} — 5e analytics: {fn[:-4].replace('-',' ')}. "
                       "The differential's shape, headwords and status only."))
    for path, cap in plates:
        page(); pdf.image(path, x=72, w=468); pdf.set_y(560); small(cap)
    page()
    sec("VII. THE FOUR-SEAT DIFFERENTIAL — 2ND AGAINST 5TH")
    p("Scope by the founder's order 2026-12-14: complete citations at four seats only "
      "— Sovereign Individuals, Living Man, the Claim of Flagpole, UCC 1-308 — under "
      "his fair-use rulings of the same day (\"fair use covers using complete "
      "citations\"), with coordinates and attribution. Not wholesale 5th-edition "
      "reproduction beyond those seats. The Pig Latin test strike on this same corpus "
      "carries the differential's weighing; this section seats the citations it "
      "weighs, and cites that strike's seat for its verdict when it lands.")
    for word in ["SOVEREIGN", "INDIVIDUAL", "PERSON", "MAN", "RESERVATION"]:
        e = entry2e(word)
        if e:
            body = re.sub(r"\s+", " ", e["body"]).strip()
            p(f"2nd edition (1910), {word} (p. {e.get('page')}): {body[:900]}", 10)
    if sov5: p(f"5th edition (1979), SOVEREIGN, complete citation: {sov5}", 10)
    if ind5: p(f"5th edition (1979), INDIVIDUAL, complete citation: {ind5}", 10)
    p("Living Man: no headword of that form stands in either edition as held — the "
      "seat is the founder's coinage, weighed from PERSON and MAN above and reserved "
      "under the Flagpole; printed DESCRIBED, not attested as Black's term. Flagpole "
      "of Claim and Coinage: likewise the founder's instrument, quoted as his work "
      "verbatim at the head and close of every volume. UCC 1-308: NOT-SEATED in the "
      f"5th-edition text as held ({ucc_hits} occurrences by live search, Section V); "
      "the reservation seat in the 2nd edition is RESERVATION, quoted above — a "
      "conveyancing clause, parting from the UCC reservation-of-rights seat, and the "
      "parting is the finding.")
    out = "/tmp/blacks-volIII-body.pdf"
    pdf.output(out)
    return out

def bind(parts, out, title, subject, vol_label, footer_skip=0):
    readers = [PdfReader(x) for x in parts]
    total = sum(len(r.pages) for r in readers)
    writer = PdfWriter()
    n = 0
    for r in readers:
        for pg in r.pages:
            n += 1
            w, hgt = float(pg.mediabox.width), float(pg.mediabox.height)
            added = writer.add_page(pg)
            # Cover and binding plates are covers, not text pages:
            # they count in the volume total but carry no footer.
            if n > footer_skip:
                ov = FPDF(unit="pt", format=(w, hgt)); ov.set_auto_page_break(False)
                ov.add_page(); ov.set_font("helvetica", "", 8); ov.set_y(hgt - 26)
                ov.cell(0, 10, f"- {vol_label} - {n} of {total} - | All Rights Reserved, "
                               f"Without Prejudice | Flagpole of Claim and Coinage reserved",
                        align="C")
                tmp = "/tmp/footer-overlay.pdf"; ov.output(tmp)
                added.merge_page(PdfReader(tmp).pages[0])
    writer.add_metadata({"/Title": title,
                         "/Author": "Johnathan 'Qasparr' Monroe",
                         "/Subject": subject})
    with open(out, "wb") as f: writer.write(f)
    print(f"BUILT {out}: {total} pages, {os.path.getsize(out):,} bytes")
    return total, os.path.getsize(out)

vols = [
    ("I", "THE DICTIONARY",
     "THIS VOLUME: cover, binding, and pronunciation cross-reference plates before "
     "current-standards front matter; then the reaudit/upgraded 2nd-edition interior "
     "as issued 2026-10-25, bound unchanged, and the colophon. The Wells' inserts "
     "print in place; their report stands in III.II, the Scale in Volume II, the "
     "differential in III.VII, pronunciation proof in III.VIII, and denunciation "
     "plates in III.IX.",
     [PLATE_ASSETS["cover_I"], PLATE_ASSETS["binding_I"],
      PLATE_ASSETS["pronunciation_crossref"],
      f"{FIN}/blacks-2e-final-teachers-edition.pdf"],
     "BLACKS-LAW-MAGVS-VOL-I-DICTIONARY.pdf"),
    ("II", "THE COMPANION",
     "THIS VOLUME: cover and binding plates before current-standards front matter; "
     "then the maximized Scale of Inquiry body entire — 4,423 full inquiries and "
     "the 80-insert Held Register with proof and lift conditions — bound unchanged, "
     "and the colophon. Its apparatus coordinate stands in III.III; table plates "
     "stand in III.VIII–IX.",
     [PLATE_ASSETS["cover_II"], PLATE_ASSETS["binding_II"],
      f"{FIN}/companion-body.pdf"],
     "BLACKS-LAW-MAGVS-VOL-II-COMPANION.pdf"),
    ("III", "THE APPARATUS",
     "THIS VOLUME: cover, binding, and set plates before current-standards front "
     "matter; then the apparatus entire — full Wells report, Scale coordinate, "
     "TABVLA, VESTIGATOR, Visual Plates, four-seat differential, pronunciation "
     "plates (VIII), and denunciation plates (IX) — recomputed live at this "
     "binding. This is the volume that revises; the Pig Latin verdict stands: FAILS as audit decoder, "
     "earned seat DENUNCIATION CALIBRATION (founder-named 2026-12-14), table seated entire.",
     None,  # body built below
     "BLACKS-LAW-MAGVS-VOL-III-APPARATUS.pdf"),
]

for roman, name, desc, body_parts, fname in vols:
    front = front_matter(roman, name, desc)
    if roman == "III":
        parts = [PLATE_ASSETS["cover_III"], PLATE_ASSETS["binding_III"],
                 PLATE_ASSETS["set"], front, apparatus_body(),
                 *PLATE_ASSETS["pronunciation"],
                 *PLATE_ASSETS["denunciation"]]
    else:
        # body_parts begins with this volume's plates, then its issued
        # body; front matter seats between plates and body.
        plate_count = 3 if roman == "I" else 2
        parts = body_parts[:plate_count] + [front] + body_parts[plate_count:]
    colo = colophon(roman, name)
    bind(parts + [colo], f"{OUT_DIR}/{fname}",
         f"Black's Law Dictionary 2nd Edition — MAGVS Teacher's Revision, "
         f"Finale Bound Set Volume {roman}: {name.title()}",
         "Brick 31 ruled 2026-12-14: bound set with cover, binding, set, "
         "pronunciation, and denunciation plates. Full Wells, Scale of Inquiry "
         "maximized, Visual Plates, TABVLA + VESTIGATOR; interior as issued.",
         f"Vol. {roman}", footer_skip=2)
print("checks:", checks)
# Live, Love, and let Love, Live. — 93
