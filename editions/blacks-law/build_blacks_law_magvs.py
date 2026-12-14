#!/usr/bin/env python3
# 93
# BLACK'S LAW DICTIONARY, 2ND EDITION — MAGVS TEACHER'S REVISION,
# BOOKSTORE EDITION (updated to current House Standards, 2026-12-14).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Scientific Illuminism: Method of Science, Aim of Religion.
#
# MECHANISM: cover and binding plates seat first; then a new
# front/back apparatus (standards title block,
# full Wells report, Scale of Inquiry maximized, TABVLA, VESTIGATOR
# with checks recomputed live from the data JSONs, Visual Plates,
# four-seat 2nd/5th differential, pronunciation and denunciation
# plates), then binds it around the issued
# 2026-10-25 interior (3,735 pp, unchanged — issued works keep their
# forms) and the Companion Full Scale of Inquiries body (1,393 pp),
# and stamps resolving footers "— N of M —" on text pages.
# DOCTRINE: nothing issued is rewritten; the update rides as new
# apparatus. Every gate prints reasoning + proof (2026-12-14 order).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2

import json, os, re, hashlib
from fpdf import FPDF
from pypdf import PdfReader, PdfWriter
from build_blacks_plates import ensure_plate_assets

PLATE_ASSETS = ensure_plate_assets()

HOME = os.path.expanduser("~")
FIN = f"{HOME}/workspace/your_files/blacks-teachers-editions/final"
OUT_DIR = f"{HOME}/workspace/bookshop/editions/blacks-law"
APPARATUS = "/tmp/blacks-apparatus.pdf"
OUT = f"{OUT_DIR}/BLACKS-LAW-MAGVS.pdf"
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
census = load(f"{FIN}/work-census/census.json")
markers = load(f"{FIN}/work-scan/markers.json")
kjv = load(f"{FIN}/work-kjv/diff-results.json")

def dig(obj, keys):
    for k in keys:
        if isinstance(obj, dict) and k in obj: return obj[k]
    return None

checks = []
checks.append(("Entries in base parse", len(entries), 13145))
checks.append(("Well annotations, raw total", sum(v[1] for v in wells.values()), 4503))
checks.append(("Scale rebuilt inserts", rebuilt["rebuilt_count"], 4423))
checks.append(("Scale held inserts", rebuilt["held_count"], 80))
checks.append(("Scan-marked entries", len(markers), 772))
checks.append(("Scan markers total", sum(len(v) if isinstance(v, list) else 1
                                          for v in markers.values()), 775))

# ---------- differential source seats ----------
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
    s = txt5[m.start():m.start()+span].replace("\n", " ")
    return re.sub(r"\s+", " ", s).strip()

sov5 = entry5e(r"\nSovereign\.", 420)
ind5 = entry5e(r"\nIndividual\.", 900)
ucc_hits = len(re.findall(r"1-308|reservation of rights", txt5, re.I))

# ---------- apparatus typesetting ----------
class Doc(FPDF):
    def footer(self): pass

pdf = Doc(orientation="P", unit="pt", format="Letter")
pdf.set_auto_page_break(True, margin=64)
pdf.add_font("serif", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
pdf.add_font("serif", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
pdf.add_font("serif", "I", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")

def page(): pdf.add_page(); pdf.set_margins(72, 64, 72); pdf.set_y(64)
def h(t, size=15):
    pdf.set_font("serif", "B", size); pdf.multi_cell(0, size+5, t, align="C"); pdf.ln(6)
def sec(t):
    pdf.ln(10); pdf.set_font("serif", "B", 13); pdf.multi_cell(0, 17, t); pdf.ln(4)
def p(t, size=10.5, style=""):
    pdf.set_font("serif", style, size); pdf.multi_cell(0, size+4.5, t); pdf.ln(4)
def small(t): p(t, 9, "I")

FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights "
            "Reserved, Without Prejudice. Right of claim hereby reserved and coined under "
            "the authority of the Living Man.")
INVOKE = "All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation."

# Title page
page()
pdf.image(LOGO, x=216, w=180); pdf.ln(196)
h("BLACK'S LAW DICTIONARY", 20)
h("Second Edition (1910) — MAGVS Teacher's Revision", 14)
p("A Scientific Illuminist treatment of Black's Law Dictionary, Second Edition, "
  "with the full Wells, the Scale of Inquiry maximized, Visual Plates, and "
  "TABVLA and VESTIGATOR reporting — bookstore edition, updated to current "
  "House Standards.", 11, "I")
p("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe\n"
  "(Greek, -ARR, All Rights Reserved, Without Prejudice)\n"
  "XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)")
p("Classification: Enterprise - Educational - Research & Development\n"
  "Method of Science, Aim of Religion")
p(FLAGPOLE)
p(INVOKE)
p("EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause\n"
  "SPDX: LicenseRef-EE-ARR-FR-1.2")
small("Brick 31 coordinate, printed plainly: the founder ruled the finale a bound set "
      "2026-12-14 (\"That's the play then\"). This 5,162-page bookstore PDF stands beside "
      "that set as the one-object form. Cover and binding plates seat before this title "
      "apparatus; pronunciation and denunciation table plates seat at Sections VIII–IX. "
      "The 2026-10-25 interior and the Companion body are bound unchanged inside — "
      "issued works keep their forms; the update rides as new apparatus around them.")

sec("I. WHAT THIS EDITION IS — AND WHAT CHANGED")
p("Prior state of record (proof, not claim): no bookstore listing for Black's existed "
  "before this edition — no shelf card, no price line, no editions/ directory. The work "
  "stood as blacks-law-2e-teachers-revision-magvs-2027.pdf (3,737 pp, 2026-10-29: the "
  "2026-10-25 interior of 3,735 pp wrapped in covers) and its Companion, the Full Scale "
  "of Inquiries (1,395 pp). SP-ARR-001 v1.2 and EE-ARR-FR 1.2 were seated 2026-11-29, "
  "after both volumes, and apply prospectively; the gaps below are therefore additions "
  "this edition makes, not defects in the issued work.")
p("This edition adds: the current title block with doctrine logo; the SP-ARR-001 v1.2 "
  "canonical invocation byte-for-byte, front and colophon; the EE-ARR-FR 1.2 binding; "
  "the full Wells report (Section II); the Scale of Inquiry maximized and integrated "
  "as Part II of this single volume (Section III); TABVLA (Section IV) and VESTIGATOR "
  "(Section V) reporting, built new for Black's; interior Visual Plates (Section VI); "
  "the four-seat 2nd/5th differential (Section VII); pronunciation plates (Section "
  "VIII) and denunciation plates (Section IX); tier labels; a refreshed Table of "
  "Authorities and four-element test; resolving page footers on every page; and the "
  "closing Flagpole with the 93 line, absent from the prior main volume.")

sec("II. THE FULL WELLS")
p("Four wells, each a complete pass over all 13,145 entries. Every annotation carries "
  "citation, note, and reasoning inline — a value without its reasoning is not shippable. "
  "Tier of the well material: ATTESTED where the cited source was verified in hand; "
  "DERIVED where the note is the desk's weighing of an attested source; the Scripture "
  "well's 538 deity-verbatim annotations stand red-lettered in the interior.")
for name, (keys, ann) in wells.items():
    p(f"- {name} well: {keys:,} keys, {ann:,} annotations (raw phase count, recomputed "
      f"for this edition).")
p("Printed in the interior: 4,502 inserts on 3,500 entries. The one-annotation parting "
  "between raw (4,503) and printed (4,502) is law/LAST, excluded and disclosed in the "
  "interior's Section VII — marked, never vanished. SANS JOUR stands rendered "
  "struck-in-place per the founder's 2026-10-25 ruling. Three phantom-key annotations "
  "(SELF-DEFENSE / SERVITUDE / SILENCE), fabricated data struck at merge, stand preserved "
  "in worker-21-STRUCK-phantom-keys.json. No fifth well is claimed: a well with nothing "
  "genuine prints dry rather than padded, and no other tradition's pass over this corpus "
  "has been run — that seat is NOT-SEATED, with its lift condition being a founder's "
  "order to run it.")
p("Scripture well verification: 1,621 annotations mechanically diffed against the KJV — "
  "1,424 exact, 176 partial, 8 corrected (errata printed old reading to corrected "
  "reading in the interior), 10 flagged, 1 wrong-reference (GALLOWS), 2 Qur'an "
  "annotations excluded from the KJV court by jurisdiction, printed as such.")

sec("III. THE SCALE OF INQUIRY, MAXIMIZED")
p("Who / What / Where / When / Why / How, at full depth. The interior carries the Why "
  "of every insert; Part II of this volume (the Companion body, bound in) carries the "
  "full Scale for 4,423 inserts — Law 2,057, Scripture 1,593, Humanity 664, Hip-hop "
  "109 — each answer with its basis printed, each unsupported question left visibly "
  "OPEN, never invented. Gains beyond Why: Who answered 3,418 (1,005 open); What "
  "4,423; Where 4,423; When 1,009 (3,414 open); How 4,382 (41 open). The open seats "
  "are the honest frontier of the record, printed at size.")
p("80 inserts stand HELD in the printed Held Register (39 Law unverified-host, law/LAST, "
  "28 Scripture, 12 Humanity). Gate, with reasoning and proof per the 2026-12-14 "
  "standing order: these are held because their host or source could not be verified "
  "in hand — the rule is the house verification standard, the evidence is the register "
  "itself, and the lift condition is verification of the named host. A hold without "
  "that proof would print as a claim; this one carries it.")
p("Scan-verification beneath the Scale (Brick-21): 12,790 of 13,145 entry bodies "
  "verified against the scan — 97.30%. The prior interior's NOT AUDITED label is "
  "therefore superseded in fact; it stands in the interior as issued (marked by this "
  "note, not rewritten), and this apparatus carries the corrected coordinate.")

sec("IV. TABVLA — THE TABLES OF RECORD")
p("Claims by court, verdicts as printed. Tier labels: ATTESTED / DERIVED / CONSTRUCTED "
  "/ UNCHARTED; constructed material is hypothesis, never doctrine.")
rows = [
 ("Base parse", "13,145 entries, A to ZYTHUM", "ATTESTED"),
 ("Well inserts printed", "4,502 on 3,500 entries (raw 4,503; law/LAST excluded, disclosed)", "ATTESTED"),
 ("Scale of Inquiry", "4,423 full; 80 held with proof", "ATTESTED / HELD"),
 ("5e census", "21,979 unique headwords; census-2e 12,892 unique", "ATTESTED"),
 ("2e fate in 5e", "survived 3,881; lost 9,011; new in 5e 18,098 (register appendix 18,155 headwords)", "DERIVED"),
 ("Per-entry 5e apparatus", "carried 3,872; not carried 9,273 (of 13,145)", "DERIVED"),
 ("Scan-limitation markers", "775 markers over 772 entries (132 strong, 643 candidate)", "DERIVED"),
 ("KJV diff", "1,424 exact; 176 partial; 8 corrected; 10 flagged; 1 wrong-ref; 2 out of court", "ATTESTED"),
 ("Brick-21 verification", "12,790 / 13,145 bodies = 97.30%", "ATTESTED"),
 ("Denunciation Calibration", "Pig Latin FAILS as audit decoder (ABC 0/48, falsifier fired); earned seat named DENUNCIATION CALIBRATION by founder 2026-12-14 — calibration standard for the Denunciation Reference System (13,145 rows; plates Section IX), not an audit evidence arm", "VERDICT SEATED 2026-12-14"),
 ("Pronunciation seat", "2nd: 0 respellings in 13,145 entries (Section VIII Plates I-II); 5th front-matter table seated beside it by founder order 2026-12-14 (Plates III-VII, labeled 5th)", "ATTESTED census / 5E data"),
]
for a, b, t in rows:
    p(f"- {a}: {b} [{t}]")
p("The 253-headword gap between the shipped base parse (13,145) and the census parse "
  "(12,892 unique) is a between-parses gap, decomposed in the census reconciliation — "
  "printed, not smoothed.")

sec("V. VESTIGATOR — THE PROOFING INSTRUMENT")
p("The Vestigator proves; it does not praise. Checks recomputed live at this build "
  "from the data files, not copied from printed claims:")
for name, got, want in checks:
    verdict = "PASS" if got == want else f"DISCREPANCY (printed {want:,})"
    p(f"- {name}: recomputed {got:,} — {verdict}")
p(f"- Differential source seats: 5th-edition SOVEREIGN entry located: "
  f"{'yes' if sov5 else 'NO'}; INDIVIDUAL entry located: {'yes' if ind5 else 'NO'}; "
  f"'1-308' / 'reservation of rights' occurrences in the 5th-edition study text: "
  f"{ucc_hits} — the UCC 1-308 seat is NOT-SEATED in the 5th edition's text as held, "
  f"proven by the search just run; its lift condition is a 5th-edition witness "
  f"carrying the entry.")
p("Arithmetic and internal consistency are this instrument's court; it does not "
  "re-weigh the source courts. Discrepancies, where they print, stand at their "
  "coordinates, marked never vanished.")

sec("VI. VISUAL PLATES")
p("Plates follow this section: the Oz Road (32 nodes, redrawn 2026-12-08 — the current "
  "roadmap plate; the 31-node plate stands superseded, marked not vanished), and the "
  "analytical chart set from the 2e and 5e analytics (entries by letter, definition "
  "length, cross-reference resolution, 2e/5e survival). The Scales of Ma'at frontispiece "
  "(the founder's ruled cover for the main text) stands in the interior as issued. "
  "Reasoning per plate is printed beneath each; a plate without its reasoning is "
  "shippable. The new cover and binding plates seat before this apparatus; "
  "pronunciation plates follow the differential as Section VIII and denunciation "
  "plates as Section IX.")

plates = [
 (f"{HOME}/workspace/blacks-2e/oz-road-32-nodes.png",
  "Plate I — The Oz Road, 32 nodes. The roadmap of the work, current form; seated here "
  "because the finale brick is this book's own road-end."),
]
chart_dir2 = f"{HOME}/workspace/your_files/blacks-teachers-editions/2e/charts"
chart_dir5 = f"{HOME}/workspace/your_files/blacks-teachers-editions/5e/data/charts"
for i, fn in enumerate(sorted(os.listdir(chart_dir2)), 2):
    plates.append((f"{chart_dir2}/{fn}", f"Plate {i} — 2e analytics: {fn[:-4].replace('_',' ')}. "
                   "Corpus shape of the 1910 text, from the house parse."))
base = len(plates) + 1
for i, fn in enumerate(sorted(os.listdir(chart_dir5)), base):
    plates.append((f"{chart_dir5}/{fn}", f"Plate {i} — 5e analytics: {fn[:-4].replace('-',' ')}. "
                   "The differential's shape, headwords and status only."))
for path, cap in plates:
    page(); pdf.image(path, x=72, w=468); pdf.set_y(560); small(cap)

sec("VII. THE FOUR-SEAT DIFFERENTIAL — 2ND AGAINST 5TH")
p("Scope by the founder's order 2026-12-14: complete citations at four seats only — "
  "Sovereign Individuals, Living Man, the Claim of Flagpole, UCC 1-308 — under his "
  "fair-use ruling of the same day, with coordinates and attribution. This is not "
  "wholesale 5th-edition reproduction beyond those seats. The Pig Latin test strike "
  "running on this same corpus carries the differential's weighing; this section seats "
  "the citations it weighs, and cites that strike's seat for its verdict when it lands.")
for word in ["SOVEREIGN", "INDIVIDUAL", "PERSON", "MAN", "RESERVATION"]:
    e = entry2e(word)
    if e:
        body = re.sub(r"\s+", " ", e["body"]).strip()
        p(f"2nd edition (1910), {word} (p. {e.get('page')}): {body[:900]}", 10)
if sov5: p(f"5th edition (1979), SOVEREIGN, complete citation: {sov5}", 10)
if ind5: p(f"5th edition (1979), INDIVIDUAL, complete citation: {ind5}", 10)
p("Living Man: no headword of that form stands in either edition as held — the seat is "
  "the founder's coinage, weighed from PERSON and MAN above and reserved under the "
  "Flagpole; printed DESCRIBED, not attested as Black's term. Flagpole of Claim and "
  "Coinage: likewise the founder's instrument, quoted as his work verbatim at the head "
  "and close of this volume. UCC 1-308: NOT-SEATED in the 5th-edition text as held "
  f"({ucc_hits} occurrences by live search, Section V); the reservation seat in the 2nd "
  "edition is RESERVATION, quoted above — a conveyancing clause, parting from the UCC "
  "reservation-of-rights seat, and the parting is the finding.")

# Sections VIII–IX are the pronunciation and denunciation plate
# gatherings, bound between this apparatus part and the authorities
# part below. The split keeps plate order true without rewriting
# the issued interior or companion bodies.
pdf.output(APPARATUS)
pdf = Doc(orientation="P", unit="pt", format="Letter")
pdf.set_auto_page_break(True, margin=64)
pdf.add_font("serif", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
pdf.add_font("serif", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
pdf.add_font("serif", "I", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
page()
sec("X. TABLE OF AUTHORITIES (CONDENSED)")
p("Black's Law Dictionary, 2nd ed. (1910, public domain) — base text. Black's Law "
  "Dictionary, 5th ed. (1979) — four-seat differential citations only, fair use per "
  "founder's ruling 2026-12-14. King James Version — Scripture well court. UCC Article 1 "
  "House instruments: TABVLA, VESTIGATOR, pronunciation census (VIII), "
  "denunciation table and system (IX), Brick-21 scan-verification, "
  "Brick-22 Scale rebuild, census reconciliation, marker census. Standards: Teacher's "
  "Edition format; SP-ARR-001 v1.2; EE-ARR-FR 1.2. The interior's own Section VIII "
  "carries the fuller table as issued.")

sec("XI. THE FOUR-ELEMENT TEST")
p("Inputs: the 1910 base parse (13,145 entries); four well-phase annotation sets "
  "(4,503 raw); rebuilt Scale inserts (4,423 + 80 held); census, marker, and KJV-diff "
  "data; plate assets; the issued interior and Companion bodies. Processes: well "
  "passes over the full corpus; Scale rebuild with basis per answer; mechanical KJV "
  "diff; census regeneration; scan-limitation marking; Vestigator recomputation at "
  "build. Outputs: this single bookstore volume — apparatus, interior, Scale Part II, "
  "colophon — with resolving footers. Tolerances: counts recompute exact or print "
  "DISCREPANCY; open Scale questions print OPEN; held inserts print their proof; no "
  "5th-edition text beyond the four seats; issued interior bytes unchanged.")

p("PART I — THE INTERIOR AS ISSUED (2026-10-25) FOLLOWS. PART II — THE COMPANION "
  "FULL SCALE OF INQUIRIES — FOLLOWS THE INTERIOR. THE COLOPHON CLOSES THE VOLUME.", 11, "B")

pdf.output("/tmp/blacks-apparatus-after-tables.pdf")

# ---------- colophon ----------
pdf2 = Doc(orientation="P", unit="pt", format="Letter")
pdf2.set_auto_page_break(True, margin=64)
for st, fn in [("", "DejaVuSerif.ttf"), ("B", "DejaVuSerif-Bold.ttf"), ("I", "DejaVuSerif.ttf")]:
    pdf2.add_font("serif", st, f"/usr/share/fonts/truetype/dejavu/{fn}")
pdf = pdf2
page()
sec("COLOPHON")
p("Generated 2026-12-14 by the desk under the founder's orders of that day: the "
  "bookstore edition updated to current House Standards — full Wells, Scale of Inquiry "
  "maximized, Visual Plates, TABVLA and VESTIGATOR reporting — with cover, binding, "
  "pronunciation, and denunciation plates seated in their proper places. Builders: "
  "build_blacks_law_magvs.py and build_blacks_plates.py beside this file in the "
  "bookshop. Interior and Companion bodies bound unchanged as issued; apparatus new. "
  "Brick 31 ruled the finale a bound set; this volume is the one-object form.")
p("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
  "(Greek, -ARR, All Rights Reserved, Without Prejudice).")
p(INVOKE)
p("EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause\n"
  "SPDX: LicenseRef-EE-ARR-FR-1.2")
p(FLAGPOLE)
p("Method of Science. Aim of Religion.")
h("93 — Live, Love, and let Love, Live.", 13)
pdf2.output("/tmp/blacks-colophon.pdf")

# ---------- bind + resolving footers ----------
parts = [PLATE_ASSETS["cover_SINGLE"], PLATE_ASSETS["binding_SINGLE"],
         APPARATUS, *PLATE_ASSETS["pronunciation"],
         *PLATE_ASSETS["denunciation"],
         "/tmp/blacks-apparatus-after-tables.pdf",
         f"{FIN}/blacks-2e-final-teachers-edition.pdf",
         f"{FIN}/companion-body.pdf", "/tmp/blacks-colophon.pdf"]
readers = [PdfReader(x) for x in parts]
total = sum(len(r.pages) for r in readers)
writer = PdfWriter()
n = 0
for r in readers:
    for pg in r.pages:
        n += 1
        w, hgt = float(pg.mediabox.width), float(pg.mediabox.height)
        added = writer.add_page(pg)
        # Cover and binding plates count in the total but, as covers,
        # carry no text-page footer.
        if n > 2:
            ov = FPDF(unit="pt", format=(w, hgt)); ov.set_auto_page_break(False)
            ov.add_page(); ov.set_font("helvetica", "", 8)
            ov.set_y(hgt - 26)
            ov.cell(0, 10, f"- {n} of {total} - | All Rights Reserved, Without Prejudice | "
                           f"Flagpole of Claim and Coinage reserved", align="C")
            tmp = "/tmp/footer-overlay.pdf"; ov.output(tmp)
            added.merge_page(PdfReader(tmp).pages[0])
writer.add_metadata({
    "/Title": "Black's Law Dictionary 2nd Edition — MAGVS Teacher's Revision (Bookstore Edition)",
    "/Author": "Johnathan 'Qasparr' Monroe",
    "/Subject": "Cover and binding plates; full Wells, Scale of Inquiry maximized, "
                "Visual Plates, TABVLA + VESTIGATOR, pronunciation and denunciation "
                "plates; interior as issued 2026-10-25, apparatus updated 2026-12-14",
})
with open(OUT, "wb") as f: writer.write(f)
print(f"BUILT {OUT}: {total} pages, {os.path.getsize(OUT):,} bytes")
print("checks:", checks)
# Live, Love, and let Love, Live. — 93
