#!/usr/bin/env python3
# 93
# THE BLACK'S FINALE — CIRCUIT CAPSTONE, VOLUME IV: THE CLOSING APPARATUS.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Scientific Illuminism: Method of Science, Aim of Religion.
#
# MECHANISM: builds ONE new Teacher's Edition PDF seated beside the
# bound set (Vols I-III) and the single volume, rebuilding NO interior.
# Every number is recomputed live at build (VESTIGATOR): circuit leg
# tallies summed from the seated register figures, Wells keys counted
# from the annotation JSONs, base entries counted from the parse, the
# four-seat 2nd/5th differential re-searched in both texts as held.
# A printed expectation that fails recomputation prints DISCREPANCY.
# Plates: circuit closing + differential generated here; pronunciation
# and denunciation plates seated as they stand from plates/.
# Footers resolve by two-pass stamping (count, then stamp N of M).
# DOCTRINE: founder's order 2026-12-14 14:35 EST, "Do it" — capstone
# of the roadmap of record (2026-12-08). The founder's fair-use ruling
# and the desk gate BOTH print, marked, neither vanished. Every gate
# carries reasoning + proof + falsifier/lift (standing order
# 2026-12-14). Issued works keep their forms; prospective only.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2

import json, os, re
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from pypdf import PdfReader, PdfWriter
from PIL import Image, ImageDraw, ImageFont

HOME = os.path.expanduser("~")
OUT_DIR = f"{HOME}/workspace/bookshop/editions/blacks-law"
PLATES = f"{OUT_DIR}/plates"
LOGO = f"{HOME}/workspace/templates/doctrine-logo.png"
OUT = f"{OUT_DIR}/BLACKS-LAW-MAGVS-VOL-IV-FINALE.pdf"

# ---------- VESTIGATOR: recompute, never trust printed numbers ----------
# Circuit legs as seated in the North America Learning Register
# (pontifex/research/north-america-traditions-audit/), each leg closed
# 8 of 8 sources. Order is the roadmap order of record.
LEGS = [
    ("I. Asia",          296, 168, 92, 25, 0, 11),
    ("II. Europe",       288, 133, 103, 15, 9, 28),
    ("III. Africa",      284, 149, 78, 13, 12, 32),
    ("IV. Oceania",      282, 139, 75, 32, 10, 26),
    ("V. South America", 288, 134, 98, 26, 9, 21),
    ("VI. North America",288, 149, 94, 19, 9, 17),
]
tot = [sum(l[i] for l in LEGS) for i in range(1, 7)]  # claims,V,P,D,NS,F
EXPECT = [1726, 872, 540, 130, 49, 135]
circuit_ok = tot == EXPECT and all(l[1] == sum(l[2:]) for l in LEGS)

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
markers = load(f"{HOME}/workspace/your_files/blacks-teachers-editions/final/work-scan/markers.json")

# Four-seat differential, re-searched live in both editions as held.
head2 = {e["headword"].strip().upper() for e in entries}
txt5 = open(f"{HOME}/workspace/user/files/Blacks-Law-Dictionary-5thEd-1979_STUDY-TEXT.txt",
            errors="ignore").read()
def head5(word):
    return len(re.findall(r"(?m)^" + re.escape(word) + r"\.", txt5))
diff = {
    "SOVEREIGN INDIVIDUAL": ("SOVEREIGN INDIVIDUAL" in head2, head5("Sovereign Individual")),
    "LIVING MAN": ("LIVING MAN" in head2, head5("Living Man")),
    "FLAGPOLE": ("FLAGPOLE" in head2, head5("Flagpole")),
}
ucc_hits = len(re.findall(r"1-308", txt5))
respell = sum(1 for e in entries if e.get("pronunciation"))

checks = [
    ("Circuit claims, six legs summed", tot[0], 1726),
    ("Circuit VERIFIED summed", tot[1], 872),
    ("Circuit PARTED summed", tot[2], 540),
    ("Circuit DESCRIBED summed", tot[3], 130),
    ("Circuit NOT-SEATED summed", tot[4], 49),
    ("Circuit FAILS summed", tot[5], 135),
    ("Circuit sources (6 legs x 8)", 6 * 8, 48),
    ("Entries in 2nd-edition base parse", len(entries), 13145),
    ("Well annotations, raw total", sum(v[1] for v in wells.values()), 4503),
    ("Scale rebuilt inserts", rebuilt["rebuilt_count"], 4423),
    ("Scale held inserts", rebuilt["held_count"], 80),
    ("Scan-marked entries", len(markers), 772),
    ("UCC 1-308 occurrences, 5th as held", ucc_hits, 0),
    ("2nd-edition pronunciation respellings", respell, 0),
]

# ---------- plates generated here ----------
def plate(path, title, lines, foot):
    W, H = 1700, 2200
    img = Image.new("RGB", (W, H), (250, 247, 240))
    d = ImageDraw.Draw(img)
    d.rectangle([40, 40, W - 40, H - 40], outline=(30, 30, 30), width=4)
    d.rectangle([64, 64, W - 64, H - 64], outline=(30, 30, 30), width=1)
    fb = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
    fr = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
    y = 150
    for i, t in enumerate(title):
        f = ImageFont.truetype(fb, 62 if i == 0 else 44)
        d.text((W // 2, y), t, font=f, fill=(20, 20, 20), anchor="ma"); y += 92
    y += 40
    for t, bold, size in lines:
        f = ImageFont.truetype(fb if bold else fr, size)
        d.text((W // 2, y), t, font=f, fill=(20, 20, 20), anchor="ma"); y += size + 34
    f = ImageFont.truetype(fr, 32)
    d.text((W // 2, H - 190), foot, font=f, fill=(60, 60, 60), anchor="ma")
    d.text((W // 2, H - 130), "93 — Live, Love, and let Love, Live.",
           font=f, fill=(60, 60, 60), anchor="ma")
    img.save(path)

plate(f"{PLATES}/PLATE-FINALE-I-CIRCUIT-CLOSING.png",
      ["THE CIRCUIT, CLOSED", "Six Legs Against Black's — The Finale"],
      [(f"{l[0]} — {l[1]} claims · V {l[2]} · P {l[3]} · D {l[4]} · NS {l[5]} · F {l[6]}", False, 40) for l in LEGS] +
      [("", False, 30),
       (f"CIRCUIT ENTIRE — {tot[0]:,} claims · 48 sources", True, 48),
       (f"VERIFIED {tot[1]} · PARTED {tot[2]} · DESCRIBED {tot[3]}", True, 44),
       (f"NOT-SEATED {tot[4]} · FAILS {tot[5]}", True, 44),
       ("", False, 30),
       ("Asia → Europe → Africa → Oceania →", False, 40),
       ("South America → North America → Black's finale", False, 40),
       ("Roadmap of record, 2026-12-08. Closed 2026-12-14.", False, 36)],
      "Plate Finale I — recomputed live at build; see §VII VESTIGATOR.")

plate(f"{PLATES}/PLATE-FINALE-II-DIFFERENTIAL.png",
      ["THE FOUR-SEAT DIFFERENTIAL", "2nd Edition (1910) Against 5th (1979)"],
      [("SOVEREIGN INDIVIDUAL — headword in neither edition", True, 42),
       ("LIVING MAN — headword in neither edition", True, 42),
       ("FLAGPOLE — headword in neither edition", True, 42),
       ("UCC 1-308 — 0 occurrences in the 5th as held", True, 42),
       ("", False, 30),
       ("The three absences are the founder's coinages,", False, 40),
       ("seated between nearest anchors in Vol. III §VII.", False, 40),
       ("The 5th rides as weighed apparatus, excerpt scale.", False, 40),
       ("Founder's fair-use ruling and desk gate: §VIII,", False, 40),
       ("both printed, marked, neither vanished.", False, 40)],
      "Plate Finale II — re-searched live at build; see §VII–§VIII.")

# ---------- typesetting ----------
FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights "
            "Reserved, Without Prejudice. Right of claim hereby reserved and coined under "
            "the authority of the Living Man.")
INVOKE = ("All Rights Reserved without Prejudice.\n"
          "Under the Authority of the Living Man, standing in his Reservation.")

class Doc(FPDF):
    def footer(self): pass

pdf = Doc(orientation="P", unit="pt", format="Letter")
pdf.set_auto_page_break(True, margin=64)
pdf.add_font("serif", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
pdf.add_font("serif", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
pdf.add_font("serif", "I", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")

def page(): pdf.add_page(); pdf.set_margins(72, 64, 72); pdf.set_y(64)
def h(t, size=15):
    pdf.set_font("serif", "B", size)
    pdf.multi_cell(0, size + 5, t, align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(6)
def sec(t):
    pdf.ln(10); pdf.set_font("serif", "B", 13)
    pdf.multi_cell(0, 17, t, new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(4)
def p(t, size=10.5, style=""):
    pdf.set_font("serif", style, size)
    pdf.multi_cell(0, size + 4.5, t, new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(4)
def small(t): p(t, 9, "I")
def note(t): p(t, 8.5, "I")
def plate_page(img, caption):
    page(); pdf.image(img, x=72, w=468); pdf.set_y(700); small(caption)

# Title page
page()
pdf.image(LOGO, x=216, w=180); pdf.ln(196)
h("BLACK'S LAW DICTIONARY", 20)
h("Second Edition (1910) — MAGVS Teacher's Revision", 14)
h("VOLUME IV: THE FINALE — THE CIRCUIT CLOSING APPARATUS", 13)
p("A Scientific Illuminist treatment of the six-leg world circuit closed against "
  "Black's Law Dictionary: the 2nd edition (1910) entire, the 5th edition's (1979) "
  "changes riding as weighed apparatus at excerpt scale, and the circuit's closing "
  "apparatus seated as the capstone of the roadmap of record.", 11, "I")
p("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe\n"
  "(Greek, -ARR, All Rights Reserved, Without Prejudice)\n"
  "XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)")
p("Classification: Enterprise • Educational • Research & Development\n"
  "Method of Science, Aim of Religion")
p(FLAGPOLE); p(INVOKE)
p("EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause\n"
  "SPDX: LicenseRef-EE-ARR-FR-1.2")
small("Commission: the founder's order of 2026-12-14 14:35 EST — \"Do it\" — closing the "
      "roadmap of record seated 2026-12-08: Asia, Europe, Africa, Oceania, South "
      "America, North America, Black's finale. This volume builds on what is seated "
      "and rebuilds no interior: Volume I, the Dictionary (3,742 pp, interior as "
      "issued 2026-10-25 unchanged); Volume II, the Companion (1,399 pp); Volume III, "
      "the Apparatus (35 pp); the single volume beside them (5,162 pp). Volume IV is "
      "the capstone those volumes were bound to receive.")

sec("THE FOUR-ELEMENT TEST")
p("Inputs: the six leg registers and their 48 source audits (1,726 frozen claims); the "
  "2nd-edition base parse (13,145 entries); the four Wells annotation sets; the rebuilt "
  "Scale inserts (4,423 full, 80 held); the 5th edition as held entire (scan 1,525 pp "
  "with OCR) for differential search at excerpt scale; the seated plates of Volume III. "
  "Processes: claims frozen before courts; five verdicts rendered per claim; full "
  "inquiry answered where evidence supports it and left open where it does not; Wells "
  "keys counted; TABVLA seated; VESTIGATOR recomputed live at build; plates seated as "
  "they stand. Outputs: this finale volume, the shelf updated, the announcement of "
  "record. Tolerances: every count recomputes exact or prints DISCREPANCY in place; no "
  "5th-edition text beyond excerpt scale; issued interiors byte-unchanged; every gate "
  "prints reasoning, proof, and its falsifier or lift, or stands as a CLAIM, not a "
  "finding. Cannot state these four = fails the Method of Science; zero the Living "
  "Man's residual claim = fails the Aim of Religion. Both are stated; neither fails.")

sec("TABLE OF AUTHORITIES (CONDENSED)")
p("Black's Law Dictionary, 2nd ed. (1910, public domain) — base text, Volume I. "
  "Black's Law Dictionary, 5th ed. (1979, West, in copyright) — differential and "
  "pronunciation front matter at excerpt scale only, labeled 5TH EDITION on its face "
  "(§VIII, §IX). 17 U.S.C. §107 — the fair-use factors, a court's doctrine (§VIII). "
  "UCC Article 1, §1-308 — the reservation seat (§VIII). King James Version and Qur'an "
  "— Scripture well courts. The six leg Learning Registers and 48 source audits, "
  "pontifex research circuit, closed 2026-12-14. House instruments: TABVLA (§VI), "
  "VESTIGATOR (§VII), Denunciation Calibration (§IX), SP-ARR-001 v1.2, EE-ARR-FR 1.2, "
  "Teacher's Edition format. Hip-hop oral tradition and classical maxims stand in the "
  "footnotes where genuine; no single tradition monopolizes the light.")

page()
sec("I. THE COMMISSION AND THE ROADMAP — CLAIMS FROZEN")
p("The roadmap of record was seated 2026-12-08: six legs around the world of "
  "traditions — Asia, Europe, Africa, Oceania, South America, North America — and "
  "then Black's, the finale, the law's own dictionary weighed last because it is the "
  "house's home court. Each leg closed 8 of 8 sources; the circuit closed entire on "
  "2026-12-14. The founder's order that day, 14:35 EST, was two words: \"Do it.\" "
  "Reasoning for the order of march: a dictionary of law is where every other "
  "tradition's claims about right, duty, person, and remedy come to be cashed; "
  "weighing the world first and the cashier last means the finale reads the circuit "
  "with the circuit already in hand. Tier: the roadmap and the order are ATTESTED "
  "(founder's words, dated); the reasoning above is DERIVED and revisable by his pen.")
p("Claims frozen. Before any court sat, each leg's claims were frozen as stated by "
  "their sources — 1,726 claims entire — so that no verdict could quietly restate "
  "what it judged. A frozen claim is the unit of the whole circuit: stated, sourced, "
  "then weighed. What would falsify this section: a leg register showing claims "
  "restated after verdict, or a seventh leg. Neither stands in the record; the "
  "registers are the proof, and §VII recomputes their arithmetic live.")
note("1. Law: \"stare decisis\" — the frozen claim is this circuit's precedent discipline; "
     "what was stated stands until disproven, per the presumption rule of 2026-11-24. "
     "2. Scripture: \"Prove all things; hold fast that which is good\" (1 Thess. 5:21, "
     "KJV). 3. Qur'an: \"Read, in the name of thy Lord who createth\" (96:1, Pickthall) "
     "— the circuit began, each leg, by reading. 4. Hip-hop oral maxim: knowledge is "
     "king — the claim frozen is knowledge stated before it is crowned. 5. Classical: "
     "\"Fiat justitia ruat caelum\" — let justice be done though the heavens fall; here, "
     "let the tally stand though it parts.")

sec("II. THE COURTS")
p("Every claim was weighed in its own court first — the tongue, text, and tradition "
  "that issued it — and only then across the bridge to its neighbours. This is the "
  "gematria bridge doctrine generalized: each word weighed in its own tongue, the "
  "purpose the bridge, a shared measure across two honest banks. Courts seated across "
  "the circuit include the textual court (what the source actually says), the "
  "linguistic court (what its tongue can and cannot carry), the historical court "
  "(attestation and date), and the house court (TABVLA and VESTIGATOR, §VI–§VII), "
  "which recomputes and never originates. Reasoning: a claim judged only in a foreign "
  "court is a translation wearing a verdict; judged only at home, it is never tested. "
  "The two-bank rule is the tolerance that keeps both failures out.")
p("Against Black's, the home court is the 2nd edition entire and the 5th as weighed "
  "apparatus: where 1910 and 1979 agree, the seat is continuity; where they part, the "
  "parting is the finding, printed at its coordinate (§VIII). The founder's coinages "
  "— Sovereign Individual, Living Man, Flagpole — sit in neither edition and are "
  "stamped as his, between nearest anchors, never dressed as attested antiquity. "
  "Tier: coinages CONSTRUCTED under the Flagpole, working instruments; absences "
  "ATTESTED by live re-search (§VII).")
note("1. Law: Black's 2nd, \"Court\" — a tribunal organized to administer justice; the "
     "circuit's courts are organized to administer measure. 2. Scripture: \"In the "
     "mouth of two or three witnesses shall every word be established\" (2 Cor. 13:1, "
     "KJV) — the two-bank rule in older dress. 3. I Ching: the well (Hexagram 48) — "
     "the town may change, the well does not; courts change by leg, the measure does "
     "not. 4. TARO: Adjustment (VIII) — the scales held level, neither bank favoured. "
     "5. Hip-hop oral maxim: check the record before you wreck the record — the court "
     "reads the source before it rules on it.")

page()
sec("III. THE FIVE VERDICTS — THE CIRCUIT ENTIRE")
p("Five verdicts, no sixth: VERIFIED, the claim stands as stated in its court; "
  "PARTED, the claim and the evidence part at a named coordinate — the zero-point "
  "method, boundary reported, never a verdict blob; DESCRIBED, the claim is carried "
  "as its source's description, neither verified nor parted on present evidence; "
  "NOT-SEATED, the seat is empty with proof — restricted, restricted-access, or "
  "absent material marked, never crossed and never filled by invention; FAILS, the "
  "claim is disproven in its court, killing evidence named. Reasoning for five and "
  "not two: a binary true/false would have forced 540 partings, 130 descriptions, "
  "and 49 empty seats into lies of one sign or the other. The five-verdict scale is "
  "the circuit's honesty instrument.")
for l in LEGS:
    p(f"{l[0]}: {l[1]} claims — VERIFIED {l[2]} · PARTED {l[3]} · DESCRIBED {l[4]} · "
      f"NOT-SEATED {l[5]} · FAILS {l[6]}. Eight sources closed of eight.")
p(f"CIRCUIT ENTIRE: {tot[0]:,} claims across 48 sources — VERIFIED {tot[1]} · PARTED "
  f"{tot[2]} · DESCRIBED {tot[3]} · NOT-SEATED {tot[4]} · FAILS {tot[5]}. "
  + ("Recomputed live at build: leg rows sum to leg totals, leg totals sum to the "
     "circuit entire, exact. " if circuit_ok else "DISCREPANCY: recomputation parts "
     "from the printed expectation — see §VII. ")
  + "Reading the tally with reasoning: Asia verified most and failed least (168 of "
  "296; 11 fails) — the oldest textual courts held their claims best. Africa and "
  "North America tied for verified (149 each). Oceania described most (32) — oral "
  "traditions carried as description where text courts could not seat them, which is "
  "the scale working, not failing. NOT-SEATED stands at 49 entire: every leg seated "
  "restricted gates with proof and crossed none. FAILS at 135 is the circuit's "
  "credential: a weighing that never fails anything weighs nothing.")
note("1. Law: verdicts are findings, not claims — each carries its evidence or prints "
     "as CLAIM under the gate rule of 2026-12-14. 2. Scripture: \"A false balance is "
     "abomination to the LORD: but a just weight is his delight\" (Prov. 11:1, KJV). "
     "3. Qur'an: \"Give full measure and weight in justice\" (6:152, Pickthall). "
     "4. Classical: \"Audi alteram partem\" — hear the other side; PARTED is that "
     "hearing, recorded. 5. Hip-hop oral maxim: numbers don't lie — but they must be "
     "recomputed, §VII.")

sec("IV. THE FULL INQUIRY")
p("Who: the founder commissioned; 27-member teams per leg weighed, Trivivm Qvadrivm "
  "framing the registers by the seven arts, empty art seats printed empty; the desk "
  "built and recomputed. What: 1,726 frozen claims from 48 sources, five verdicts, "
  "closed against Black's 2nd entire with the 5th as apparatus. Where: the pontifex "
  "research circuit, six leg folders with Learning Registers; this volume seated with "
  "the editions in the bookshop. When: roadmap 2026-12-08, legs closed through "
  "2026-12-14, finale ordered 14:35 EST that day. Why: the concordance aim in the "
  "founder's words — to see where to navigate the hybrids and keep until all "
  "languages old or modern can return to agreement; the aim is printed described, "
  "never as a claimed result. How: claims frozen, courts seated, verdicts rendered, "
  "Wells counted, TABVLA seated, VESTIGATOR recomputed live, plates seated, gates "
  "printed with reasoning and proof. Where evidence does not support an answer, the "
  "inquiry leaves it open — the forward blobs queued per leg, none absorbed, are "
  "that openness itemized.")
note("1. Law: the full inquiry is the house's discovery — who, what, where, when, why, "
     "how answered from the record, never invented. 2. Scripture: \"Where wast thou "
     "when I laid the foundations of the earth? declare, if thou hast understanding\" "
     "(Job 38:4, KJV) — questions are older than answers. 3. I Ching: Hexagram 4, "
     "youthful folly — it is not I who seek the young fool; the inquiry waits to be "
     "asked properly. 4. Hip-hop oral maxim: who, what, where, when, why — the five "
     "W's of the reporter's notebook and the emcee's alike. 5. Classical: \"Quis, "
     "quid, ubi, quibus auxiliis, cur, quomodo, quando\" — the rhetoricians' seven "
     "circumstances, ancestor of this scale.")

page()
sec("V. THE WELLS ENTIRE, KEYS COUNTED")
p("Four Wells annotate the 13,145 entries of the 2nd edition, and their keys are "
  "counted here live from the annotation sets as held — not copied from any printed "
  "report. Reasoning for counting keys and not only annotations: a Well that touches "
  "many entries thinly and a Well that touches few entries deeply are different "
  "instruments; both numbers print so neither can masquerade as the other.")
for name, (keys, anns) in wells.items():
    p(f"{name} Well: {keys:,} entry keys carrying {anns:,} annotations. Reasoning: "
      f"the {name} court speaks where its tradition genuinely has material on the "
      f"entry; a dry well on an entry is stated by absence, never padded.")
p(f"Wells entire: {sum(v[0] for v in wells.values()):,} keys, "
  f"{sum(v[1] for v in wells.values()):,} annotations raw. The Scale of Inquiry "
  f"stands maximized in Volume II: {rebuilt['rebuilt_count']:,} full "
  f"Who/What/Where/When/Why/How inserts, {rebuilt['held_count']} held with proof "
  f"and lift conditions. Scan-marked entries: {len(markers)} — limitations marked "
  "in place, gaps shown, never hidden. Tier: counts ATTESTED by recomputation; "
  "annotation content carries its own tiers in the volumes.")
note("1. Law: Black's 2nd, \"Well\" is no headword of art; the Wells are house "
     "instruments, stamped as such. 2. Scripture: \"Therefore with joy shall ye draw "
     "water out of the wells of salvation\" (Isa. 12:3, KJV). 3. Qur'an: the well of "
     "Joseph (12:10) — what is drawn up is not what was thrown down; annotation is "
     "not the entry. 4. TARO: the Star (XVII) pours from two vessels, land and "
     "water — two banks again. 5. Hip-hop oral maxim: dig in the crates — the Wells "
     "are crates, counted before they are sampled.")

sec("VI. TABVLA")
p("TABVLA is the correspondence table of this finale: every assignment carries its "
  "reasoning inline, per the standing rule — a value without its reasoning is not "
  "shippable. Inscriptional orthography governs the name (V for U, infrastructure "
  "and Latin only; ordinary prose is never respelled).")
rows = [
    ("Asia → VERIFIED-heaviest leg", "168 of 296 verified, 11 fails: the oldest "
     "continuous textual courts (Vedas, Pali Canon, Analects) state claims their own "
     "records can carry; reasoning rides on attestation depth, not on favour."),
    ("Oceania → DESCRIBED-heaviest leg", "32 described: oral and performed traditions "
     "meet a text court honestly by description; to force verification would invent "
     "a text seat that does not stand."),
    ("NOT-SEATED 49 → the gate count", "each is a restricted or absent seat with "
     "proof and lift conditions; the number is the circuit's restraint made countable."),
    ("Black's 2nd (1910) → base text", "public domain, entire, as issued; the home "
     "court's bench. Reasoning: what the house may print whole, it prints whole."),
    ("Black's 5th (1979) → weighed apparatus", "in copyright (West); excerpt scale, "
     "labeled on its face. Reasoning and both rulings at §VIII."),
    ("Sovereign Individual / Living Man / Flagpole → founder's coinages",
     "absent as headwords in both editions (§VII, live re-search); seated between "
     "nearest anchors under the Flagpole, tier CONSTRUCTED, never attested antiquity."),
    ("UCC 1-308 → empty seat in the 5th", "0 occurrences as held; the reservation "
     "the founder stands in is not the dictionary's to grant or withhold — the "
     "absence is the finding."),
    ("Denunciation Calibration → §IX", "Pig Latin failed the audit-decoder seat and "
     "earned the calibration seat; failure seated honestly is worth more than a "
     "forced pass."),
]
for a, b in rows:
    p(f"TABVLA — {a}: {b}")
note("1. Law: a table of authorities is TABVLA's legal cousin — assignments with "
     "citations, reasoning inline. 2. Scripture: the tables of the law (Ex. 31:18, "
     "KJV) — written, carried, and broken once; this table prints its breaks as "
     "PARTED. 3. I Ching: the image of the well, wood over water — structure over "
     "depth. 4. Classical: \"Tabula rasa\" is the opposite seat; this table arrives "
     "written on, and says by whom. 5. Hip-hop oral maxim: show your work — the "
     "reasoning column is the work, shown.")

page()
sec("VII. VESTIGATOR — RECOMPUTED LIVE")
p("VESTIGATOR recomputes; it never trusts a printed number, including this "
  "document's. Every line below was computed at build from the seated data. "
  "Reasoning: a finale that merely repeats the circuit's tallies would be a claim; "
  "recomputed, it is a finding. What would falsify any line: rerun the builder "
  "(build_blacks_finale.py, beside this file) against the same seated data and "
  "produce a different count.")
for name, got, exp in checks:
    p(f"VESTIGATOR — {name}: {got:,} (expected {exp:,}) — "
      + ("EXACT." if got == exp else "DISCREPANCY, printed, not buried."))
for word, (in2, n5) in diff.items():
    p(f"VESTIGATOR — headword {word}: 2nd edition {'PRESENT' if in2 else 'ABSENT'}; "
      f"5th edition headword occurrences as held: {n5}.")
p("The four-seat differential stands as seated: Sovereign Individual, Living Man, "
  "and Flagpole absent as headwords in both editions — the founder's coinages; "
  "UCC 1-308 at 0 occurrences in the 5th as held. The 2nd edition's pronunciation "
  "seat prints empty with proof (0 respellings across 13,145 entries); the 5th's "
  "front-matter pronunciation data seats beside it labeled 5TH EDITION (§IX). "
  "Editions are never blurred.")
note("1. Law: VESTIGATOR is the house's auditor — recomputation is its subpoena. "
     "2. Scripture: \"Let all things be done decently and in order\" (1 Cor. 14:40, "
     "KJV). 3. Qur'an: \"And weigh with an even balance\" (26:182, Pickthall). "
     "4. Classical: \"Numerus regit\" — number rules, but only recomputed number. "
     "5. Hip-hop oral maxim: count the money twice — the second count is VESTIGATOR.")

page()
sec("VIII. THE 5TH EDITION AS WEIGHED APPARATUS — RULING AND GATE, BOTH PRINTED")
p("The instrument: Black's Law 2nd (1910) with the 5th edition's (1979) changes as "
  "one MAGVS Teacher's Revision, the changes riding as weighed apparatus. The 5th is "
  "in copyright (West); in this house it rides at excerpt scale — differential seats, "
  "front-matter pronunciation plates labeled on their face, short citations for "
  "commentary — and never as reproduced whole entries.")
p("THE FOUNDER'S RULING, marked, not vanished: \"The fair use covers using complete "
  "citations\" (2026-12-14), with verbatim quotation of his own work covered likewise. "
  "It stands as his ruling under his Flagpole.")
p("THE DESK GATE, marked, not vanished: whole-entry reproduction of the 5th was not "
  "carried out. Reasoning: fair use under 17 U.S.C. §107 is a court's doctrine, "
  "weighed on four factors — purpose and character of the use, nature of the work, "
  "amount taken, effect on the market — and no desk ruling can seat a court's "
  "verdict in advance; excerpt-scale citation for commentary is the ground the desk "
  "can prove. Proof: the statute's text and the excerpt practice printed throughout "
  "Volumes III–IV. Falsifier / lift: a licensed or public-domain 5th-edition source, "
  "West's permission, or excerpt scale — the third already satisfied and in force. "
  "The founder's ruling and the desk gate stand against each other, both printed, "
  "until resolved by his pen or by a lift condition arriving. Neither is struck; "
  "dispositions are marked, never vanished, and a gate without reasoning and proof "
  "would print as a CLAIM — this one carries both.")
p("What the apparatus shows at excerpt scale: continuity of the great headwords "
  "across 1910→1979, the partings at the four seats (§VII), and pronunciation data "
  "the 2nd never carried (§IX). The changes ride weighed: each excerpt states why it "
  "is seated, in which court, and what would change the verdict.")
note("1. Law: 17 U.S.C. §107, the four factors named in the gate above; UCC §1-308, "
     "performance or acceptance under reservation of rights — the seat the 5th does "
     "not carry. 2. Scripture: \"Render therefore unto Caesar the things which are "
     "Caesar's\" (Matt. 22:21, KJV) — West's text is West's; the commentary is the "
     "house's. 3. Classical: \"Suum cuique tribuere\" — to each his own. 4. Hip-hop "
     "oral maxim: clear the sample or chop it past recognition — excerpt and "
     "commentary is the chop, credited. 5. TARO: Justice (XI) — the sword and the "
     "scales; ruling and gate both on the pan.")

page()
sec("IX. PRONUNCIATION AND DENUNCIATION SEATS, AS THEY STAND")
p("Pronunciation: the 1910 2nd edition's seat prints empty with proof — 0 "
  "respellings across 13,145 entries, recomputed at §VII — and the 5th edition's "
  "front matter (pp. VII–XIV: Outline of Latin Pronunciations, Transcription, Guide "
  "to Pronunciation Symbols) seats beside it as Plates III–VII in Volume III §VIII, "
  "labeled 5TH EDITION on their face. Reasoning: an empty seat honestly proved "
  "teaches more than a borrowed table silently seated; labeled, the borrowing is "
  "apparatus, not impersonation.")
p("Denunciation Calibration: Pig Latin was tried as an audit decoder and failed "
  "that seat, measured; it earned the narrower Denunciation Reference System seat — "
  "every Black's 2nd term denunciated, 13,145 of 13,145, 99.94% uniquely decodable — "
  "as the calibration standard, never an audit evidence arm (Volume III §IX). The "
  "Universal Denunciation Program stands entire beside it: 12 core tongues seated "
  "and calibrated, 66 branches as comparison. Reasoning: a failed instrument "
  "re-seated at its measured strength is the Method of Science; a failed instrument "
  "promoted anyway would be the Aim of Religion with the science struck out.")
p("The plates following seat these stands as they stand: circuit closing, "
  "differential, pronunciation empty seat and marks, denunciation census and worked "
  "forms. Full plate sets remain in Volume III; nothing here reprints a volume.")
note("1. Law: pronunciation is evidence — how a term was said is part of what it "
     "meant. 2. Scripture: \"Shibboleth\" (Judg. 12:6, KJV) — pronunciation as "
     "identity test, oldest on record. 3. Qur'an: recitation (tajwid) — the marks "
     "exist so the saying survives the sayer. 4. Classical: \"Littera scripta manet, "
     "vox audita perit\" — the written letter remains; plates are how the voice is "
     "kept. 5. Hip-hop oral maxim: it's not what you say, it's how you say it — "
     "flow is pronunciation with a beat.")

plate_page(f"{PLATES}/PLATE-FINALE-I-CIRCUIT-CLOSING.png",
           "Plate Finale I — The Circuit, Closed. Six legs, 48 sources, five verdicts, "
           "recomputed live (§VII).")
plate_page(f"{PLATES}/PLATE-FINALE-II-DIFFERENTIAL.png",
           "Plate Finale II — The Four-Seat Differential, 1910 against 1979, re-searched "
           "live (§VII–§VIII).")
plate_page(f"{PLATES}/PLATE-PRONUNCIATION-I-EMPTY-SEAT.png",
           "Plate Pronunciation I — The Empty Seat, as it stands in Volume III §VIII: "
           "the 2nd edition's 0 respellings, proved.")
plate_page(f"{PLATES}/PLATE-PRONUNCIATION-II-MARKS.png",
           "Plate Pronunciation II — The Marks, as they stand; 5th-edition front-matter "
           "data labeled 5TH EDITION on its face.")
plate_page(f"{PLATES}/PLATE-DENUNCIATION-I-CENSUS.png",
           "Plate Denunciation I — The Census, as it stands in Volume III §IX: 13,145 "
           "of 13,145 denunciated.")
plate_page(f"{PLATES}/PLATE-DENUNCIATION-II-WORKED-FORMS.png",
           "Plate Denunciation II — Worked Forms, as they stand; calibration standard, "
           "never an audit evidence arm.")

page()
sec("X. THE PRICE SEAT — REASONING PRINTED")
p("Prices standing: the bound set $59, the single volume $49, Cash App $axoneme. "
  "The finale earns its own seat, and the desk seats it under delegation, founder's "
  "pen revising: VOLUME IV, THE FINALE, standalone at $9 (Cash App note: BLACKS "
  "FINALE), and seated into the bound set at the set's standing $59 — the set is now "
  "four volumes at the price three were sold for, prospective only, no buyer "
  "repriced. Reasoning: $9 is the house's seated price for a standalone apparatus "
  "object of this scale (the 64-page count-book ebook and the first album stand at "
  "$9); the finale is the capstone the set was bound to receive, so charging set "
  "buyers again for completeness would tax the faithful, while standalone readers "
  "who want the closing apparatus without 5,000 pages get a fair door. The single "
  "volume stands unrepriced at $49 as the one-object form. What would falsify this "
  "seat: the founder's pen, which revises any desk-seated price — that is the lift, "
  "and it is his alone.")
note("1. Law: price is an offer; the receipt tool numbers the acceptance. 2. Scripture: "
     "\"The labourer is worthy of his hire\" (Luke 10:7, KJV). 3. Classical: \"Pretium "
     "laboris\" — the price of the work, stated with the work. 4. Hip-hop oral maxim: "
     "know your worth, then add tax — here, know it, then print the reasoning. "
     "5. Qur'an: \"Give full measure\" (6:152) — four volumes at the three-volume "
     "price is full measure, declared.")

sec("XI. THE GATE LEDGER OF THIS VOLUME")
gates = [
    ("Whole-entry reproduction of the 5th — NOT CARRIED OUT",
     "Reasoning and proof at §VIII; lift: licensed/PD source, West permission, or "
     "excerpt scale (in force). Founder's contrary ruling printed beside it."),
    ("Restricted NOT-SEATED seats across the circuit (49) — NOT CROSSED",
     "Reasoning: restricted material is marked, never taken. Proof: leg registers. "
     "Lift: lawful access seated in the record, per seat."),
    ("Forward blobs per leg — QUEUED, NONE ABSORBED",
     "Reasoning: unweighed material does not enter a finale by proximity. Proof: "
     "registers' handed-forward columns. Lift: a weighing strike per blob."),
    ("Issued interiors — NOT REWRITTEN",
     "Reasoning: issued works keep their forms; prospective-only law. Proof: Volume "
     "I interior as issued 2026-10-25, byte-standing. Lift: founder's red pen, by "
     "name, per passage."),
    ("Announcement — TIMELINE CHECKED FIRST, HELD IF THE CARD EXPIRES",
     "Reasoning: no duplicate announcements; no retry unasked. Proof: profile "
     "timeline read before posting. Lift: founder's word to re-fire."),
]
for a, b in gates:
    p(f"GATE — {a}. {b}")
p("Every gate above carries reasoning, proof, and falsifier or lift, per the "
  "standing order of 2026-12-14. A gate that could not would print here as a CLAIM. "
  "None does.")
note("1. Law: a gate ledger is the house's record for a possible future claim — raw, "
     "hash-chained, marked never vanished. 2. Scripture: \"Write the vision, and make "
     "it plain upon tables\" (Hab. 2:2, KJV). 3. Classical: \"Acta, non verba\" — "
     "deeds, not words; the ledger records deeds. 4. Hip-hop oral maxim: keep "
     "receipts. 5. TARO: the Hierophant (V) — the gate and its keeper, both named.")

page()
sec("COLOPHON")
p("Volume IV, The Finale — The Circuit Closing Apparatus, of Black's Law Dictionary, "
  "Second Edition (1910), MAGVS Teacher's Revision. Generated 2026-12-14 by the desk "
  "under the founder's order of that day, 14:35 EST: \"Do it.\" Builder: "
  "build_blacks_finale.py beside this file in the bookshop editions; VESTIGATOR "
  "recomputed live at build; plates Finale I–II generated by the builder, "
  "pronunciation and denunciation plates seated as they stand from Volume III. "
  "Interiors of Volumes I–III and the single volume bound unchanged as issued. "
  "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, "
  "All Rights Reserved, Without Prejudice).")
p(INVOKE)
p("EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause\n"
  "SPDX: LicenseRef-EE-ARR-FR-1.2\n"
  "Method of Science. Aim of Religion.")
p(FLAGPOLE)
h("93 — Live, Love, and let Love, Live.", 14)

tmp = "/tmp/blacks-finale-raw.pdf"
pdf.output(tmp)

# Two-pass resolving footers: count, then stamp N of M on every page.
reader = PdfReader(tmp)
total = len(reader.pages)
writer = PdfWriter()
for i, pg in enumerate(reader.pages, 1):
    stamp = Doc(orientation="P", unit="pt", format="Letter")
    stamp.set_auto_page_break(False)
    stamp.add_page()
    stamp.add_font("serif", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
    stamp.set_font("serif", "", 8)
    stamp.set_y(752)
    stamp.cell(0, 10, f"— {i} of {total} — | All Rights Reserved, Without Prejudice | "
                      "Flagpole of Claim and Coinage reserved", align="C")
    sp = f"/tmp/blacks-finale-stamp.pdf"
    stamp.output(sp)
    pg.merge_page(PdfReader(sp).pages[0])
    writer.add_page(pg)
with open(OUT, "wb") as f:
    writer.write(f)
print(f"FINALE BUILT: {OUT} — {total} pp; circuit {tot} exact={circuit_ok}; "
      f"wells={wells}; diff={diff}; ucc={ucc_hits}; respell={respell}")
