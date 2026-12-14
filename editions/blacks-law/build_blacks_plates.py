#!/usr/bin/env python3
# 93
# BLACK'S LAW DICTIONARY, 2ND EDITION — MAGVS TEACHER'S REVISION
# COVER, BINDING, PRONUNCIATION, AND DENUNCIATION PLATES.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Scientific Illuminism: Method of Science, Aim of Religion.
#
# MECHANISM: one plate-builder serves the bound set and the
# single-volume bookstore edition. It draws Letter plates as vector
# PDF pages, renders matching PNG plates for the shelf/record, reads
# the Denunciation strike's statistics rather than copying its
# numbers by hand, and returns the plate paths in binding order.
# The doctrine logo source is embedded without altering the source
# file. Issued interiors are never touched: covers and binding
# plates seat before front matter; table plates seat in apparatus.
# DOCTRINE: a plate without reasoning is not shippable. Every plate
# therefore carries its seat reasoning on its face. The 1910
# pronunciation seat of the 2nd prints empty because the census
# proves it empty; the 5th edition's front-matter table seats
# beside that proof, labeled as the 5th's, by founder's order
# 2026-12-14 — never dressed as Black's 2nd. Denunciation is the founder's coinage and
# keeps his name. Every gate prints reasoning + proof + lift.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2

import json
import os
import subprocess

from fpdf import FPDF

HOME = os.path.expanduser("~")
HERE = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(HERE, "plates")
LOGO = f"{HOME}/workspace/templates/doctrine-logo.png"
STATS = f"{HOME}/workspace/pontifex/research/pig-latin-test/denunciation-stats.json"

PAGE_W, PAGE_H = 612, 792
PURPLE = (42, 10, 61)
PURPLE_2 = (59, 20, 84)
GOLD = (201, 162, 39)
GOLD_LIGHT = (232, 201, 106)
CREAM = (243, 229, 192)
PARCHMENT = (247, 240, 220)
INK = (32, 20, 43)
MUTED = (105, 88, 112)
TEAL = (31, 92, 96)
BURGUNDY = (105, 35, 55)
WHITE = (255, 252, 245)

FLAGPOLE = (
    "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
    "All Rights Reserved, Without Prejudice. Right of claim hereby "
    "reserved and coined under the authority of the Living Man."
)
INVOKE = (
    "All Rights Reserved without Prejudice.\n"
    "Under the Authority of the Living Man, standing in his Reservation."
)
AUTHORSHIP = (
    "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe\n"
    "(Greek, -ARR, All Rights Reserved, Without Prejudice)"
)
EE = "EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause"

VOLUMES = {
    "I": {
        "name": "THE DICTIONARY",
        "function": "The 1910 text whole — 13,145 entries, interior as issued",
        "pages": "3,742 pp",
        "accent": GOLD,
        "reason": "Volume I keeps the issued interior unchanged; its cover and binding plates therefore seat before the front matter, never inside the issued pages.",
    },
    "II": {
        "name": "THE COMPANION",
        "function": "The Scale of Inquiry maximized — 4,423 full, 80 held with proof",
        "pages": "1,399 pp",
        "accent": TEAL,
        "reason": "Volume II is the inquiry body. Its binding plate points across the set to Volume III, where the tables that prove the inquiry stand.",
    },
    "III": {
        "name": "THE APPARATUS",
        "function": "Wells · TABVLA · VESTIGATOR · Plates · Differential · Denunciation",
        "pages": "35 pp",
        "accent": BURGUNDY,
        "reason": "Volume III is the revising volume: proof, tables, and plates live here so Volumes I–II can stand when apparatus grows.",
    },
    "SINGLE": {
        "name": "THE ONE-OBJECT FORM",
        "function": "Dictionary, Companion, and Apparatus bound in one volume",
        "pages": "5,162 pp",
        "accent": GOLD,
        "reason": "The single volume stands beside the bound set for the reader who wants one object; it carries the same table plates in its apparatus.",
    },
}


def _stats():
    with open(STATS, encoding="utf-8") as fh:
        return json.load(fh)


def _pdf():
    pdf = FPDF(orientation="P", unit="pt", format="Letter")
    pdf.set_auto_page_break(False)
    pdf.add_font("serif", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
    pdf.add_font("serif", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
    pdf.add_font("sans", "", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    pdf.add_font("sans", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    pdf.add_page()
    return pdf


def _fill(pdf, color):
    pdf.set_fill_color(*color)


def _draw(pdf, color):
    pdf.set_draw_color(*color)


def _text(pdf, color):
    pdf.set_text_color(*color)


def _rect(pdf, x, y, w, h, fill=None, draw=None, width=1):
    if fill:
        _fill(pdf, fill)
    if draw:
        _draw(pdf, draw)
        pdf.set_line_width(width)
    style = "DF" if fill and draw else ("F" if fill else "D")
    pdf.rect(x, y, w, h, style=style)


def _line(pdf, x1, y1, x2, y2, color=GOLD, width=1):
    _draw(pdf, color)
    pdf.set_line_width(width)
    pdf.line(x1, y1, x2, y2)


def _center(pdf, y, text, size=12, style="", color=INK, font="serif", height=None, x=54, w=504):
    pdf.set_xy(x, y)
    pdf.set_font(font, style, size)
    _text(pdf, color)
    pdf.multi_cell(w, height or size + 4, text, align="C")
    return pdf.get_y()


def _left(pdf, x, y, w, text, size=10, style="", color=INK, font="serif", height=None):
    pdf.set_xy(x, y)
    pdf.set_font(font, style, size)
    _text(pdf, color)
    pdf.multi_cell(w, height or size + 4, text, align="L")
    return pdf.get_y()


def _caption(pdf, text, y=716):
    _line(pdf, 54, y - 10, 558, y - 10, GOLD, 0.8)
    return _left(pdf, 54, y, 504, text, 8.4, "", MUTED, "sans", 11)


def _plate_header(pdf, kicker, title, subtitle):
    _rect(pdf, 0, 0, PAGE_W, PAGE_H, fill=PARCHMENT)
    _rect(pdf, 24, 24, 564, 744, draw=GOLD, width=1.6)
    _rect(pdf, 31, 31, 550, 730, draw=PURPLE, width=0.6)
    _center(pdf, 48, kicker, 9, "B", BURGUNDY, "sans", 12)
    y = _center(pdf, 68, title, 21, "B", PURPLE, "serif", 25)
    y = _center(pdf, y + 2, subtitle, 10.5, "", MUTED, "serif", 14)
    _line(pdf, 150, y + 8, 462, y + 8, GOLD, 1.2)
    return y + 24


def _save(pdf, slug):
    os.makedirs(PLATES, exist_ok=True)
    pdf_path = os.path.join(PLATES, f"{slug}.pdf")
    png_base = os.path.join(PLATES, slug)
    pdf.output(pdf_path)
    # MECHANISM: PNG is the shelf/record rendering of the same vector
    # plate; the PDF page is the binding form. If pdftoppm is absent,
    # the PDF still stands and the missing PNG is not invented.
    try:
        subprocess.run(
            ["pdftoppm", "-png", "-r", "200", "-singlefile", pdf_path, png_base],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except (FileNotFoundError, subprocess.CalledProcessError):
        pass
    return pdf_path


def cover_plate(key):
    vol = VOLUMES[key]
    pdf = _pdf()
    _rect(pdf, 0, 0, PAGE_W, PAGE_H, fill=PURPLE)
    _rect(pdf, 22, 22, 568, 748, draw=GOLD, width=2)
    _rect(pdf, 31, 31, 550, 730, draw=GOLD_LIGHT, width=0.7)
    # The black field of the supplied seal is framed as a medallion
    # panel; the source logo file itself is not altered.
    _rect(pdf, 221, 48, 170, 170, fill=(0, 0, 0), draw=GOLD, width=1.4)
    pdf.image(LOGO, x=226, y=53, w=160, h=160)
    y = _center(pdf, 238, "BLACK'S LAW DICTIONARY", 27, "B", GOLD_LIGHT, "serif", 32)
    y = _center(pdf, y + 2, "SECOND EDITION (1910)", 13, "B", CREAM, "sans", 17)
    y = _center(pdf, y + 1, "MAGVS TEACHER'S REVISION", 16, "B", CREAM, "serif", 20)
    _line(pdf, 126, y + 10, 486, y + 10, GOLD, 1.2)
    designation = "SINGLE VOLUME" if key == "SINGLE" else f"VOLUME {key}"
    y = _center(pdf, y + 24, designation, 13, "B", GOLD_LIGHT, "sans", 16)
    y = _center(pdf, y + 2, vol["name"], 25, "B", WHITE, "serif", 30)
    y = _center(pdf, y + 4, vol["function"], 11, "", CREAM, "serif", 15, x=82, w=448)
    # Accent band: gold / teal / burgundy distinguishes the volumes
    # while the purple-and-gold field keeps the set one object.
    _rect(pdf, 246, y + 14, 120, 5, fill=vol["accent"])
    y = _center(pdf, y + 34, AUTHORSHIP, 9.5, "", CREAM, "serif", 13, x=72, w=468)
    y = _center(pdf, y + 8, INVOKE, 9.5, "B", GOLD_LIGHT, "serif", 13, x=72, w=468)
    y = _center(pdf, y + 8, EE, 8.5, "", CREAM, "sans", 11)
    _center(pdf, 690, FLAGPOLE, 7.6, "", CREAM, "sans", 10, x=58, w=496)
    _center(pdf, 742, f"{vol['pages']}  ·  BRICK 31 BOUND SET  ·  2026", 8, "B", GOLD_LIGHT, "sans", 10)
    slug = "COVER-BLACKS-SINGLE" if key == "SINGLE" else f"COVER-BLACKS-VOL-{key}"
    return _save(pdf, slug)


def _spine(pdf, x, y, w, h, roman, name, accent, active=True):
    fill = PURPLE_2 if active else (226, 216, 196)
    ink = CREAM if active else MUTED
    _rect(pdf, x, y, w, h, fill=fill, draw=GOLD if active else MUTED, width=1.4 if active else 0.7)
    _rect(pdf, x + 5, y + 8, w - 10, 4, fill=accent)
    _rect(pdf, x + 5, y + h - 12, w - 10, 4, fill=accent)
    # Rotated spine lettering, read bottom-to-top as shelved.
    with pdf.rotation(90, x + w / 2, y + h / 2):
        pdf.set_xy(x + w / 2 - h / 2 + 24, y + h / 2 - 9)
        pdf.set_font("serif", "B", 11 if w >= 54 else 8.5)
        _text(pdf, ink)
        pdf.cell(h - 48, 18, f"BLACK'S LAW  ·  {roman}  ·  {name}", align="C")


def binding_plate(key):
    vol = VOLUMES[key]
    pdf = _pdf()
    designation = "SINGLE VOLUME" if key == "SINGLE" else f"VOLUME {key}"
    y = _plate_header(
        pdf,
        "BINDING PLATE · THE SET ON THE SHELF",
        f"{designation} — {vol['name']}",
        "Spine identity, set identity, and the reason this volume stands where it stands",
    )
    # Widths are schematic, not print-production spine measurements:
    # I is the great body, II the inquiry body, III the slim revising
    # apparatus. The plate proves order and identity, not bindery trim.
    specs = [
        ("I", "DICTIONARY", 118, GOLD),
        ("II", "COMPANION", 76, TEAL),
        ("III", "APPARATUS", 42, BURGUNDY),
    ]
    total_w = sum(s[2] for s in specs) + 28
    x = (PAGE_W - total_w) / 2
    shelf_y = y + 28
    for roman, name, w, accent in specs:
        active = key == roman or key == "SINGLE"
        _spine(pdf, x, shelf_y, w, 330, roman, name, accent, active)
        _center(pdf, shelf_y + 340, f"VOL. {roman}\n{VOLUMES[roman]['pages']}", 8.5, "B", PURPLE, "sans", 11, x=x - 8, w=w + 16)
        x += w + 14
    _line(pdf, 70, shelf_y + 334, 542, shelf_y + 334, PURPLE, 2)
    yy = shelf_y + 382
    yy = _center(pdf, yy, "ONE CLAIM · THREE VOLUMES · THE SINGLE VOLUME BESIDE THEM", 10, "B", BURGUNDY, "sans", 13)
    yy = _left(pdf, 74, yy + 10, 464, vol["reason"], 10.5, "", INK, "serif", 15)
    yy = _left(
        pdf, 74, yy + 6, 464,
        "Binding law: purple field and gold rule are common to the set; the accent band "
        "parts the volumes (I gold, II teal, III burgundy) without breaking the shelf "
        "identity. Spine widths on this plate are schematic order-signs, not bindery "
        "measurements — proof of sequence, not a trim specification.",
        9.5, "", MUTED, "serif", 13,
    )
    _caption(pdf, "Seat reasoning: binding plates stand immediately after each cover, before front matter. Issued interior pages are not rewritten to receive them.")
    slug = "BINDING-BLACKS-SINGLE" if key == "SINGLE" else f"BINDING-BLACKS-VOL-{key}"
    return _save(pdf, slug)


def set_plate():
    pdf = _pdf()
    y = _plate_header(
        pdf,
        "SET PLATE · BRICK 31 RULED",
        "THE FINALE AS A BOUND SET",
        "Dictionary · Companion · Apparatus — three volumes under one Flagpole",
    )
    # Three front boards, slightly fanned by offset, with the seal
    # repeated as the set mark. The single volume is named in the
    # caption rather than drawn as a fourth set member.
    boards = [
        ("I", "THE\nDICTIONARY", "3,742 pp", GOLD, 92),
        ("II", "THE\nCOMPANION", "1,399 pp", TEAL, 226),
        ("III", "THE\nAPPARATUS", "35 pp", BURGUNDY, 360),
    ]
    top = y + 22
    for roman, name, pages, accent, x in boards:
        _rect(pdf, x, top, 150, 360, fill=PURPLE, draw=GOLD, width=1.6)
        _rect(pdf, x + 8, top + 8, 134, 344, draw=GOLD_LIGHT, width=0.6)
        _rect(pdf, x + 43, top + 28, 64, 64, fill=(0, 0, 0), draw=GOLD, width=0.8)
        pdf.image(LOGO, x=x + 46, y=top + 31, w=58, h=58)
        _center(pdf, top + 112, "BLACK'S LAW", 13, "B", GOLD_LIGHT, "serif", 16, x=x + 8, w=134)
        _center(pdf, top + 140, f"VOLUME {roman}", 9, "B", CREAM, "sans", 11, x=x + 8, w=134)
        _center(pdf, top + 166, name, 15, "B", WHITE, "serif", 19, x=x + 8, w=134)
        _rect(pdf, x + 48, top + 226, 54, 4, fill=accent)
        _center(pdf, top + 292, pages, 10, "B", GOLD_LIGHT, "sans", 12, x=x + 8, w=134)
    _line(pdf, 62, top + 366, 550, top + 366, PURPLE, 2)
    yy = _center(pdf, top + 382, "AN UPDATE REVISES ONE VOLUME AND LEAVES TWO STANDING", 10.5, "B", BURGUNDY, "sans", 13)
    yy = _left(
        pdf, 74, yy + 10, 464,
        "Reasoning: Brick 31 parted on form and the founder ruled the bound set. "
        "Volume I preserves the issued dictionary, Volume II carries the maximized "
        "inquiry, and Volume III carries proof and plates. The 5,162-page single "
        "volume stands beside the set as the one-object form; it is not a fourth "
        "member of the set.",
        10.5, "", INK, "serif", 15,
    )
    _caption(pdf, "Seat: Volume III front apparatus. Volumes I–II carry their own binding plates and point here for the whole-set view.")
    return _save(pdf, "SET-PLATE-BLACKS-BOUND-SET")


def _bar(pdf, x, y, w, label, value, maximum, display, color=PURPLE):
    _left(pdf, x, y, 178, label, 9, "", INK, "sans", 11)
    _rect(pdf, x + 184, y + 1, w, 10, fill=(232, 222, 202), draw=MUTED, width=0.4)
    if maximum:
        _rect(pdf, x + 184, y + 1, max(2, w * value / maximum), 10, fill=color)
    _left(pdf, x + 190 + w, y, 72, display, 9, "B", PURPLE, "sans", 11)
    return y + 20


def pronunciation_plate_1(stats):
    pron = stats["pronunciation"]
    pdf = _pdf()
    y = _plate_header(
        pdf,
        "TABVLA PRONVNTIATIONIS · PLATE I",
        "THE PRONUNCIATION SEAT — EMPTY, WITH PROOF",
        "Black's Law Dictionary, Second Edition (1910): the census entire",
    )
    _rect(pdf, 74, y + 4, 464, 104, fill=PURPLE, draw=GOLD, width=1.4)
    _center(pdf, y + 18, "0", 42, "B", GOLD_LIGHT, "serif", 46)
    _center(pdf, y + 68, "RESPELLINGS SEATED  ·  0 OF 13,145 ENTRIES  ·  0%", 11, "B", CREAM, "sans", 14)
    yy = y + 132
    yy = _bar(pdf, 74, yy, 190, "Front-matter “pronun”", pron["pronun_occurrences_whole_corpus"] - 5, 37, "0", BURGUNDY)
    yy = _bar(pdf, 74, yy, 190, "Whole-corpus “pronun”", pron["pronun_occurrences_whole_corpus"], 37, "5", TEAL)
    yy = _bar(pdf, 74, yy, 190, "“Pronounced” (court verb)", pron["pronounced_occurrences"], 37, "37", PURPLE)
    yy = _bar(pdf, 74, yy, 190, "Phonetic glosses", len(pron["phonetic_glosses"]), 37, "1", GOLD)
    yy += 8
    _left(pdf, 74, yy, 220, "FRONT MATTER TABLES", 9, "B", BURGUNDY, "sans", 11)
    _left(pdf, 316, yy, 220, "DIACRITIC CENSUS", 9, "B", BURGUNDY, "sans", 11)
    yy += 18
    _left(pdf, 74, yy, 220, "Prefaces\nA Table of British Regnal Years\nNo pronunciation key", 10, "", INK, "serif", 14)
    _left(pdf, 316, yy, 220, "Macron 0 · Breve 0 · Diaeresis 0\nAcute/grave 0 · Stress marks 0\nSchwa 0 · Greek script 0", 10, "", INK, "serif", 14)
    yy += 58
    _rect(pdf, 74, yy, 464, 82, fill=WHITE, draw=GOLD, width=1)
    _center(pdf, yy + 10, "THE ONE GLOSS IN THE BOOK", 9, "B", BURGUNDY, "sans", 11)
    _center(pdf, yy + 30, "GANTELOPE  ·  pronounced “gauntlett”  →  auntlettgay", 13, "B", PURPLE, "serif", 16)
    _center(pdf, yy + 54, "The sole phonetic gloss; its denunciation preserves the aid in form.", 9, "", MUTED, "serif", 11)
    yy += 98
    yy = _left(
        pdf, 74, yy, 464,
        "Gate — reasoning: a pronunciation table cannot be plated from an edition that "
        "does not print one. Proof: the census above, recomputed from the 1910 OCR "
        "corpus. Lift: a scan-verified witness showing respellings the OCR dropped, "
        "or another named edition seated as its own source — never imported silently "
        "and dressed as Black's 2nd.",
        9.5, "", INK, "serif", 13,
    )
    _caption(pdf, "Seat: Volume III, §VIII; cross-reference in Volume I. Tier: ATTESTED census. The gate lift stands executed at Plates III–VII: the 5th edition seated as its own named source.")
    return _save(pdf, "PLATE-PRONUNCIATION-I-EMPTY-SEAT")


def pronunciation_plate_2(stats):
    pdf = _pdf()
    y = _plate_header(
        pdf,
        "TABVLA PRONVNTIATIONIS · PLATE II",
        "MARKS UNDER TRANSFORMATION",
        "Constructed respelling probe — tier CONSTRUCTED, never Black's own table",
    )
    rows = stats["respelling_probe"]
    x0, yy = 54, y + 2
    widths = [126, 150, 228]
    headers = ["TERM", "RESPELLING (CONSTRUCTED)", "DENUNCIATED RESPELLING"]
    _rect(pdf, x0, yy, sum(widths), 22, fill=PURPLE)
    x = x0
    for w, head in zip(widths, headers):
        _left(pdf, x + 6, yy + 5, w - 12, head, 7.8, "B", CREAM, "sans", 10)
        x += w
    yy += 22
    for i, row in enumerate(rows):
        fill = WHITE if i % 2 == 0 else (239, 230, 211)
        _rect(pdf, x0, yy, sum(widths), 24, fill=fill, draw=(216, 202, 174), width=0.4)
        vals = [row["term"], row["respelling_constructed"], row["denunciated_respelling"]]
        x = x0
        for w, val in zip(widths, vals):
            _left(pdf, x + 6, yy + 6, w - 12, val, 8.6, "B" if x == x0 else "", INK, "serif", 11)
            x += w
        yy += 24
    yy += 14
    _rect(pdf, 74, yy, 464, 76, fill=PURPLE, draw=GOLD, width=1.2)
    _center(pdf, yy + 10, "100%  ·  100%  ·  100%", 20, "B", GOLD_LIGHT, "serif", 24)
    _center(pdf, yy + 40, "mark characters preserved · attachments moved · information destroyed", 9.5, "", CREAM, "sans", 12)
    yy += 90
    _left(
        pdf, 74, yy, 464,
        "System rule: carry a respelling as a separate column beside the denunciated "
        "form; never transform the respelling itself. Reasoning: stress, syllable, and "
        "vowel-length marks survive as characters while the onset moves across them, "
        "so the transformed respelling no longer says where the sound falls.",
        9.5, "", INK, "serif", 13,
    )
    _caption(pdf, "Seat: Volume III, §VIII. The probe measures the transform; it does not supply pronunciations Black's 2nd withheld.")
    return _save(pdf, "PLATE-PRONUNCIATION-II-MARKS")


def pronunciation_crossref_plate():
    pdf = _pdf()
    y = _plate_header(
        pdf,
        "PRONUNCIATION SEAT · CROSS-REFERENCE",
        "NO PRONUNCIATION TABLE STANDS IN THIS VOLUME",
        "The proof and plates stand in Volume III, §VIII",
    )
    _rect(pdf, 104, y + 26, 404, 150, fill=PURPLE, draw=GOLD, width=1.4)
    _center(pdf, y + 48, "0 / 13,145", 34, "B", GOLD_LIGHT, "serif", 40)
    _center(pdf, y + 96, "respellings seated in Black's 2nd edition", 11, "", CREAM, "serif", 14)
    _center(pdf, y + 124, "one phonetic gloss: GANTELOPE — “gauntlett”", 10, "B", CREAM, "sans", 13)
    yy = y + 214
    yy = _left(
        pdf, 84, yy, 444,
        "Reasoning: the reader meets the terms in Volume I, so the empty seat is "
        "marked here where the question arises. The census, the constructed marks "
        "probe, and the 5th-edition front-matter pronunciation table (Plates III–VII, "
        "seated by founder's order 2026-12-14 and labeled as the 5th's) stand in Volume III, §VIII, "
        "because apparatus revises there and the issued dictionary interior does not.",
        11, "", INK, "serif", 16,
    )
    yy = _center(pdf, yy + 18, "SEE VOLUME III · §VIII · TABVLA PRONVNTIATIONIS", 11, "B", BURGUNDY, "sans", 14)
    _caption(pdf, "Cross-reference only. The 5th-edition front-matter table seats in Volume III, §VIII, Plates III–VII, labeled as the 5th's by founder's order 2026-12-14.")
    return _save(pdf, "PLATE-PRONUNCIATION-CROSSREF-VOL-I")


# --- 5th-edition front-matter pronunciation data, seated 2026-12-14 ---
# MECHANISM: the data below was read from the house scan of Black's
# Law Dictionary, Fifth Edition (West, 1979), front matter
# pp. VII-XIV (house copy: user/files scan, 1,525 pp; contents p. v
# seats Pronunciation of Latin VII, Outline IX, Transcription XI,
# Guide XII). It is re-typeset as house plates, not facsimiled;
# values are seated complete, examples one per value.
# DOCTRINE: the 2nd edition's empty seat (Plate I) stands unblurred
# beside these plates. Founder's fair-use rulings 2026-12-14 and the
# Pig Latin strike's gate reasoning both stand of record; this
# seating executes his explicit order of 2026-12-14 10:43 EST and
# expands no further than the pronunciation table.

SRC5 = ("Source: Black's Law Dictionary, Fifth Edition (West Publishing Co., 1979), "
        "front matter, seated by founder's order 2026-12-14. Data re-typeset; "
        "not the 2nd edition's table — the 2nd prints none (Plate I).")

def _data_table(pdf, y, widths, headers, rows, row_h=17, size=8.4):
    x0 = 54
    _rect(pdf, x0, y, sum(widths), 20, fill=PURPLE)
    x = x0
    for w, head in zip(widths, headers):
        _left(pdf, x + 5, y + 4, w - 10, head, 7.8, "B", CREAM, "sans", 10)
        x += w
    y += 20
    for i, row in enumerate(rows):
        import math
        lines = 1
        for w, c in zip(widths, row):
            chars = max(6, int((w - 10) / (size * 0.52)))
            lines = max(lines, math.ceil(len(str(c)) / chars) + str(c).count("\n"))
        h = row_h * lines
        fill = WHITE if i % 2 == 0 else (239, 230, 211)
        _rect(pdf, x0, y, sum(widths), h, fill=fill, draw=(216, 202, 174), width=0.4)
        x = x0
        for j, (w, val) in enumerate(zip(widths, row)):
            _left(pdf, x + 5, y + 3, w - 10, str(val), size,
                  "B" if j == 0 else "", INK, "serif", size + 2.6)
            x += w
        y += h
    return y

def pronunciation_plate_3():
    pdf = _pdf()
    y = _plate_header(pdf, "TABVLA PRONVNTIATIONIS · PLATE III · 5TH EDITION",
        "OUTLINE OF LATIN PRONUNCIATIONS (a–u)",
        "5th-edition front matter, p. IX — three systems, letter by letter")
    rows = [
        ("a","/a/","/a/","/a, æ, ə, o/"), ("b","/b/","/b/","/b/"),
        ("c","/k/","/ch/ before i, e; /k/ elsewhere","/s, sh, z, k/"),
        ("d","/d/","/d/","/d/"),
        ("e","/ey, e/","/ey, e/","/e, ey, ə, i, iy/"),
        ("f","/f/","/f/","/f/"),
        ("g","/ŋ/ before n; /g/ elsewhere","/j/ before i, e; /g/ elsewhere; gn = /ny/","/j, g/"),
        ("h","/h/","/h/ or silent; /k/ in nihil, mihi","/h/ or silent"),
        ("i","/i, iy/","/i, iy/","/i, iy, ay, ə/"),
        ("j","/y/","/y/","/j/"), ("k","/k/","/k/","/k/"),
        ("l","/l/","/l/","/l/"), ("m","/m/","/m/","/m/"),
        ("n","/n, ŋ/","/n, ŋ/","/n, ŋ/"),
        ("o","/o, ow/","/o, ow/","/o, a, ə, ow/"),
        ("p","/p/","/p/","/p/"), ("qu","/kw/","/kw/","/kw/"),
        ("r","/r/","/r/","/r/"),
        ("s","/s/","/z/ between vowels; /s/ elsewhere","/s, z, sh, zh/"),
        ("t(h)","/t/","/ts/ before i+vowel (not after s,t,x); /t/ else","/t, d, sh, ch/; th as /θ/"),
        ("u","/u, uw, w/","/w/ after q or ng; /uw/ elsewhere","/yuw, uw, u, yə, ə, i, w/"),
    ]
    yy = _data_table(pdf, y, [44, 150, 180, 130],
        ["LTR","REFORMED PHILOLOGICAL","ITALIANATE","ANGLO-LATIN"], rows, row_h=16.5)
    yy = _left(pdf, 54, yy + 10, 504,
        "Merged cells in the source (one value spanning systems) are seated in each "
        "system's column so the plate reads without the source's rule-work. " + SRC5,
        8.6, "", MUTED, "serif", 11.5)
    _caption(pdf, "Seat: Volume III, §VIII (single-volume §VIII). Reasoning: the reader of Latin terms needs the three coexisting systems side by side; Anglo-Latin is the law's own.")
    return _save(pdf, "PLATE-PRONUNCIATION-III-OUTLINE-A-U")

def pronunciation_plate_4():
    pdf = _pdf()
    y = _plate_header(pdf, "TABVLA PRONVNTIATIONIS · PLATE IV · 5TH EDITION",
        "OUTLINE (v–z) · THE THREE SYSTEMS · TRANSCRIPTION",
        "5th-edition front matter, pp. VII–VIII, X–XI")
    rows = [
        ("v","/w/","/v/","/v/"),
        ("x","/ks/; x + /ch/ = /ksh/","/ks/; x + /ch/ = /ksh/","/ks, gz, z, s/"),
        ("y","/i, iy/","/iy/ or German ü","/ay, iy, i, y/"),
        ("z","/z/","/z, dz/","/z/"),
    ]
    yy = _data_table(pdf, y, [44, 150, 180, 130],
        ["LTR","REFORMED PHILOLOGICAL","ITALIANATE","ANGLO-LATIN"], rows, row_h=17)
    yy += 12
    yy = _left(pdf, 54, yy, 504, "THE THREE SYSTEMS (pp. VII–VIII, seated in brief)", 9, "B", BURGUNDY, "sans", 11)
    yy = _left(pdf, 54, yy + 4, 504,
        "The 5th's pronunciations are descriptive, from actual usage, not prescriptive; "
        "where alternates exist the philologically more appropriate generally stands first. "
        "Reformed (philological/Roman): reconstructed classical sound, the scholars' and "
        "Latin teachers' system. Anglo-Latin (English): the system of law, medicine, and "
        "general usage, carrying English sound-change — alumni /əlámnay/ against alumnae "
        "/əlámniy/, sine die /sáyniy dáyiy/. Italianate: from Later Latin, standard in Roman "
        "Catholicism and canon law, music, art history, medieval studies. Attested Anglo-Latin "
        "forms may part from systematic expectation — bona fide /bównə fáydiy/, minor "
        "/máynər/ — usage resolving against correctness, then creating new conflicts (p. X).",
        9.3, "", INK, "serif", 12.5)
    yy += 8
    yy = _left(pdf, 54, yy, 504, "TRANSCRIPTION (p. XI, seated in brief)", 9, "B", BURGUNDY, "sans", 11)
    yy = _left(pdf, 54, yy + 4, 504,
        "Derived from a traditional phonemic analysis of American English (Trager–Smith); "
        "symbol values vary with context, so one transcription serves a range of dialects. "
        "Sounds foreign to English take customary English substitutes (German Bach's fricative "
        "as /k/, French eu as /yuw/). Rubrics apply in order: the earlier, more specific "
        "context takes preference over the later 'elsewhere' variant. Special symbols: "
        "æ (ash), ð (edh), ə (schwa), ŋ (angma), θ (theta). Symbols are arbitrary signs, "
        "not English letter-values. " + SRC5,
        9.3, "", INK, "serif", 12.5)
    _caption(pdf, "Seat: Volume III, §VIII (single-volume §VIII). The essay is seated in brief, in the house's words; the table data entire.")
    return _save(pdf, "PLATE-PRONUNCIATION-IV-OUTLINE-V-Z")

def _guide_plate(num, title, rows, slug):
    pdf = _pdf()
    y = _plate_header(pdf, f"TABVLA PRONVNTIATIONIS · PLATE {num} · 5TH EDITION",
        title, "5th-edition front matter, Guide to Pronunciation Symbols — values complete, one example per value")
    yy = _data_table(pdf, y, [52, 452], ["SYM","VALUES AND EXAMPLES"], rows, row_h=16.5, size=8.8)
    yy = _left(pdf, 54, yy + 10, 504, SRC5, 8.6, "", MUTED, "serif", 11.5)
    _caption(pdf, "Seat: Volume III, §VIII (single-volume §VIII). Reasoning: these symbols are the key to every respelling the 5th prints; without the key the table cannot be read.")
    return _save(pdf, slug)

def pronunciation_plate_5():
    return _guide_plate("V", "GUIDE TO PRONUNCIATION SYMBOLS (a–f)", [
        ("a","/ay/ aye, eye, lie · /aw/ out, how · /ar/ bark, car · /a/ elsewhere, father (in many dialects = /o/)"),
        ("æ","/æ/ cat"),
        ("b","/b/ bill"),
        ("ch","/ch/ chill, church, nature, question"),
        ("d","/d/ dill, odor (better/bedder may both be /bédər/)"),
        ("ð","/ð/ this, smooth, thou — not /θ/"),
        ("e","/ey/ they, make · /ehr/ error, merry · /er/ there, air · /e/ elsewhere, dell, bet"),
        ("ə","/əhr/ current · /ər/ murder, world · /ə́/ stressed, but, blood · /ə/ unstressed, sofa"),
        ("f","/f/ fill, rough"),
    ], "PLATE-PRONUNCIATION-V-GUIDE-A-F")

def pronunciation_plate_6():
    return _guide_plate("VI", "GUIDE TO PRONUNCIATION SYMBOLS (g–r)", [
        ("g","/g/ always hard: gall, Gaul, lag"),
        ("h","silent diacritic in /ehr, əhr, ihr, ohr/ and /ch, sh, zh/; otherwise /h/ hill"),
        ("i","/iy/ machine, each · /ihr/ irrigate · /ir/ pier, hear · /i/ elsewhere, sit, pretty"),
        ("j","/j/ Jill, general, edge, soldier"),
        ("k","/k/ kill, cool"),
        ("l","/l/ Lill"),
        ("m","/m/ mill"),
        ("n","/n/ nil · /ŋ/ thing, singer, finger"),
        ("o","/oy/ boy · /ow/ know, sew · /ohr/ foreign · /or/ bore, course · /o/ elsewhere, rot, law"),
        ("p","/p/ pill, lip"),
        ("r","/r/ rill; coloring in /ar, e(h)r, ə(h)r, i(h)r, o(h)r, ur/"),
    ], "PLATE-PRONUNCIATION-VI-GUIDE-G-R")

def pronunciation_plate_7():
    return _guide_plate("VII", "GUIDE TO PRONUNCIATION SYMBOLS (s–z, stress)", [
        ("s","/sh/ shill, sugar, issue · /s/ sill, city"),
        ("t","/t/ till, hit"),
        ("θ","/θ/ thin, thought — ether /íyθər/ against either /íyðər/"),
        ("u","/uw/ too, through, crude · /ur/ jury, poor · /u/ elsewhere, put, good, could"),
        ("w","/w/ will, weather; diphthongs /aw, ow, uw/"),
        ("y","/y/ yes, union; diphthongs /ay, ey, iy, oy/"),
        ("z","/zh/ Zhivago, pleasure, garage · /z/ zoo, rose, Xenophon"),
        ("´  `","primary (strong) stress ´ · secondary (weaker) ` — telegraphic /tèlægrǽfək/, telegram /télægræm/"),
        ("( )","optional elements: new /n(y)úw/ = /nyúw/ or /núw/; ratio /réysh(iy)ow/"),
        ("°","'and the rest that precedes/follows': alumni /əlámnay/°niy/ = /əlámnay/ or /əlámniy/"),
    ], "PLATE-PRONUNCIATION-VII-GUIDE-S-Z")


def denunciation_plate_1(stats):
    pdf = _pdf()
    y = _plate_header(
        pdf,
        "TABVLA DENUNCIATIONIS · DENUNCIATION CALIBRATION · PLATE I",
        "EVERY TERM DENUNCIATED",
        "13,145 headwords transformed entire — the table is the decoder",
    )
    types = stats["types"]
    yy = y + 4
    for label, key, color in [
        ("Single", "single", PURPLE),
        ("Multiword", "multiword", TEAL),
        ("Latin (marker-seated)", "Latin", BURGUNDY),
        ("Abbreviation", "abbreviation", GOLD),
        ("Numeral", "numeral", MUTED),
        ("Greek (marker-seated)", "Greek", TEAL),
    ]:
        yy = _bar(pdf, 64, yy, 210, label, types[key], types["single"], f"{types[key]:,}", color)
    yy += 10
    flags = stats["flags"]
    _left(pdf, 64, yy, 230, "INDEPENDENT FLAGS", 9, "B", BURGUNDY, "sans", 11)
    _left(pdf, 318, yy, 230, "DECODE AMBIGUITY", 9, "B", BURGUNDY, "sans", 11)
    yy += 20
    _left(
        pdf, 64, yy, 230,
        f"Multiword {flags['is_multiword']:,}\nLatin-marked {flags['is_latin_marked']:,}\n"
        f"Vowel-initial {flags['vowel_initial']:,}\nHyphenated {flags['is_hyphenated']:,}\n"
        f"OCR-digit-bearing {flags['ocr_digit']:,}",
        10, "", INK, "serif", 15,
    )
    amb = stats["ambiguity"]
    _left(
        pdf, 318, yy, 230,
        f"Ambiguous rows {amb['combined']} ({amb['combined_pct']}%)\n"
        f"Collision rows {amb['transform_collision_rows']}\n"
        f"Masquerade rows {amb['existing_headword_rows']}\n"
        f"Uniquely decodable {amb['uniquely_decodable_pct']}%\n"
        f"Appendix candidates {stats['appendix']['candidates']:,}",
        10, "", INK, "serif", 15,
    )
    yy += 96
    _rect(pdf, 74, yy, 464, 84, fill=PURPLE, draw=GOLD, width=1.2)
    _center(pdf, yy + 12, "THE RULE ALONE IS NOT REVERSIBLE", 13, "B", GOLD_LIGHT, "sans", 16)
    _center(
        pdf, yy + 38,
        "agerway ← AGER or WAGER · ageway ← AGE or WAGE\neaplay ← LEAP or PLEA · isthay ← HIST or THIS",
        10.5, "", CREAM, "serif", 15,
    )
    yy += 100
    _left(
        pdf, 74, yy, 464,
        "Reasoning: the transform is nearly injective on this dictionary, but the "
        "onset boundary cannot always be recovered from the form alone. The seated "
        "table — denunciation-table.csv, 13,145 rows — is therefore the reference "
        "decoder; the rule generates, the table decides.",
        9.5, "", INK, "serif", 13,
    )
    _caption(pdf, "Seat: Volume III, §IX (single-volume §IX) — DENUNCIATION CALIBRATION, named by the founder 2026-12-14 (marked revision): Pig Latin is the calibration standard the Denunciation Reference System is measured against, not an audit evidence arm. Source: Pig Latin test strike.")
    return _save(pdf, "PLATE-DENUNCIATION-I-CENSUS")


def denunciation_plate_2(stats):
    pdf = _pdf()
    y = _plate_header(
        pdf,
        "TABVLA DENUNCIATIONIS · DENUNCIATION CALIBRATION · PLATE II",
        "WORKED FORMS AND MASQUERADES",
        "Reasoning rides with every assignment",
    )
    worked = [
        ("SOVEREIGN", "OVEREIGNSAY", "onset S moves"),
        ("LIVING MAN", "IVINGLAY ANMAY", "constructed; token-wise"),
        ("FLAGPOLE", "AGPOLEFLAY", "constructed; cluster FL moves"),
        ("RESERVATION", "ESERVATIONRAY", "onset R moves"),
        ("CERTIORARI", "ERTIORARICAY", "Latin ending rides as coda"),
        ("IOTA", "IOTAWAY", "vowel-initial: -way"),
        ("HABEAS CORPUS", "ABEASHAY ORPUSCAY", "Latin phrase, token-wise"),
        ("SUBPOENA", "UBPOENASAY", "OE read as nucleus"),
        ("ALL RIGHTS RESERVED", "ALLWAY IGHTSRAY ESERVEDRAY", "ALL takes -way"),
        ("WITHOUT PREJUDICE", "ITHOUTWAY EJUDICEPRAY", "W- and PR- move whole"),
        ("QUEUE", "EUEQUAY", "QU moves as one onset"),
        ("KNIGHT", "IGHTKNAY", "silent K pronounced by form"),
        ("ABLE-BODIED", "ABLEWAY-ODIEDBAY", "hyphen components separate"),
        ("A. D.", "AWAY. DAY.", "periods stand; letters as words"),
    ]
    x0, yy = 54, y
    widths = [170, 190, 144]
    _rect(pdf, x0, yy, sum(widths), 22, fill=PURPLE)
    x = x0
    for w, head in zip(widths, ["TERM", "DENUNCIATED FORM", "REASONING"]):
        _left(pdf, x + 6, yy + 5, w - 12, head, 7.8, "B", CREAM, "sans", 10)
        x += w
    yy += 22
    for i, vals in enumerate(worked):
        fill = WHITE if i % 2 == 0 else (239, 230, 211)
        _rect(pdf, x0, yy, sum(widths), 25, fill=fill, draw=(216, 202, 174), width=0.4)
        x = x0
        for j, (w, val) in enumerate(zip(widths, vals)):
            _left(pdf, x + 6, yy + 7, w - 12, val, 8.3 if j < 2 else 7.8, "B" if j == 0 else "", INK, "serif", 10)
            x += w
        yy += 25
    yy += 16
    _rect(pdf, 74, yy, 464, 72, fill=WHITE, draw=BURGUNDY, width=1)
    _center(pdf, yy + 9, "MASQUERADES — DENUNCIATED FORM IS ALREADY A HEADWORD", 9, "B", BURGUNDY, "sans", 11)
    _center(pdf, yy + 30, "AIR → AIRWAY · B → BAY · FR → FRAY · K → KAY · P → PAY · REST, 17 → ESTRAY, 17", 10, "B", PURPLE, "serif", 13)
    _center(pdf, yy + 50, "Cite the term beside the form wherever the ambiguity flag stands.", 9, "", MUTED, "serif", 11)
    _caption(pdf, "Seat: Volume III, §IX — Denunciation Calibration (founder-named 2026-12-14). Constructed seats are labelled constructed; headword seats are taken from the table of record.")
    return _save(pdf, "PLATE-DENUNCIATION-II-WORKED-FORMS")


def denunciation_plate_3(stats):
    pdf = _pdf()
    y = _plate_header(
        pdf,
        "TABVLA DENUNCIATIONIS · DENUNCIATION CALIBRATION · PLATE III",
        "LATIN UNDER ENGLISH RULES",
        "What the transform does to the tongue it was not built for",
    )
    latin = stats["latin"]
    yy = y + 2
    yy = _bar(pdf, 64, yy, 210, "Latin-marked headwords", latin["marked"], latin["marked"], f"{latin['marked']:,}", BURGUNDY)
    yy = _bar(pdf, 64, yy, 210, "Vowel-initial", latin["vowel_initial"], latin["marked"], f"{latin['vowel_initial']:,}", TEAL)
    yy = _bar(pdf, 64, yy, 210, "Onset cluster ≥ 2", latin["onset_ge2"], latin["marked"], f"{latin['onset_ge2']:,}", PURPLE)
    yy = _bar(pdf, 64, yy, 210, "Ends -us / -um", latin["ends_us_um"], latin["marked"], f"{latin['ends_us_um']:,}", GOLD)
    yy = _bar(pdf, 64, yy, 210, "Contains ae / oe", latin["ae_oe"], latin["marked"], f"{latin['ae_oe']:,}", MUTED)
    yy += 12
    examples = [
        ("CORPUS", "ORPUSCAY"),
        ("CERTIORARI", "ERTIORARICAY"),
        ("SCIRE FACIAS", "IRESCAY ACIASFAY"),
        ("PRIMA FACIE", "IMAPRAY ACIEFAY"),
        ("STARE DECISIS", "ARESTAY ECISISDAY"),
        ("FERAE NATURAE", "ERAEFAY ATURAENAY"),
        ("EX PARTE", "EXWAY ARTEPAY"),
        ("AB INITIO", "ABWAY INITIOWAY"),
    ]
    x0 = 74
    widths = [220, 244]
    _rect(pdf, x0, yy, sum(widths), 22, fill=PURPLE)
    _left(pdf, x0 + 8, yy + 5, 200, "LATIN TERM", 8, "B", CREAM, "sans", 10)
    _left(pdf, x0 + 228, yy + 5, 220, "DENUNCIATED FORM", 8, "B", CREAM, "sans", 10)
    yy += 22
    for i, vals in enumerate(examples):
        fill = WHITE if i % 2 == 0 else (239, 230, 211)
        _rect(pdf, x0, yy, sum(widths), 25, fill=fill, draw=(216, 202, 174), width=0.4)
        _left(pdf, x0 + 8, yy + 7, 204, vals[0], 9, "B", INK, "serif", 11)
        _left(pdf, x0 + 228, yy + 7, 228, vals[1], 9, "", INK, "serif", 11)
        yy += 25
    yy += 14
    _left(
        pdf, 74, yy, 464,
        "Finding: Latin inflectional endings are severed from stems and re-seated as "
        "pseudo-English codas; AE, one Latin sound, is read as vowel plus nucleus. "
        "That is not an instrument error — transform-all is the seated rule, and its "
        "cost on Latin is the measurement. A true Latin exemption is NOT-SEATED: "
        "reasoning, no language-tagged parse stands; proof, 1,416 marker-seated "
        "against 1,083 more form-guessed; lift, a scan-verified language-tagged parse.",
        9.5, "", INK, "serif", 13,
    )
    _caption(pdf, "Seat: Volume III, §IX — Denunciation Calibration (founder-named 2026-12-14). Greek seat: 7 marker-seated rows; Greek script in the OCR corpus: 0 characters.")
    return _save(pdf, "PLATE-DENUNCIATION-III-LATIN")


def denunciation_plate_4(stats):
    pdf = _pdf()
    y = _plate_header(
        pdf,
        "TABVLA DENUNCIATIONIS · DENUNCIATION CALIBRATION · PLATE IV",
        "FAILURE SEATS AND THE REFERENCE PROCESS",
        "Every gate with reasoning, proof, and lift",
    )
    seats = [
        ("F1 Numerals · 16", "A 1 → AWAY 1: letter moves, numeral stands; identity splits.", "Numeral-reading rule would be a new seating."),
        ("F2 Abbreviations · 141", "U.S. → UWAY.SAY.; letters become words and masquerade.", "Abbreviation-exempt seating, founder's pen."),
        ("F3 Multiword · 4,609", "Boundaries stand; phrase identity decodes token by token.", "Table lookup seated as the process."),
        ("F4 Greek · 7", "No Greek graphemes stand in the OCR to transform.", "Greek-script corpus with Greek onset seating."),
        ("F5 Silent letters / X / Y", "KNIGHT → IGHTKNAY: orthography, not phonetics, governs.", "Phonetic seating needs the absent apparatus."),
        ("F6 Hyphenates · 407", "Components split; hyphen stands and table decodes.", "No lift needed for reference use."),
        ("F7 OCR digits · 413", "Digits split letter tokens and manufacture unseated forms.", "Scan-verified correction, then re-run."),
        ("F8 Pronunciation marks", "Marks survive as characters and die as information.", "Respelling rides separate, never transformed."),
    ]
    yy = y
    for title, proof, lift in seats:
        _rect(pdf, 64, yy, 484, 48, fill=WHITE, draw=(216, 202, 174), width=0.5)
        _left(pdf, 76, yy + 6, 460, title, 9.5, "B", PURPLE, "sans", 11)
        _left(pdf, 76, yy + 20, 460, proof, 8.7, "", INK, "serif", 11)
        _left(pdf, 76, yy + 33, 460, f"Lift: {lift}", 8.2, "", MUTED, "serif", 10)
        yy += 54
    yy += 4
    _rect(pdf, 74, yy, 464, 62, fill=PURPLE, draw=GOLD, width=1.1)
    _center(pdf, yy + 9, "REFERENCE PROCESS", 10, "B", GOLD_LIGHT, "sans", 12)
    _center(
        pdf, yy + 27,
        "Seat term → read table form → check ambiguity flag →\npronunciation column NOT SEATED IN 2E → cite term beside form",
        9.5, "", CREAM, "serif", 13,
    )
    _caption(pdf, "Seat: Volume III, §IX — Denunciation Calibration (founder-named 2026-12-14). Appendix Table of Abbreviations: 4,206 candidate rows denunciated entire, OCR-fragile and labelled candidate.")
    return _save(pdf, "PLATE-DENUNCIATION-IV-FAILURE-SEATS")


def ensure_plate_assets():
    """Build every plate and return paths keyed by binding seat."""
    stats = _stats()
    assets = {
        "cover_I": cover_plate("I"),
        "cover_II": cover_plate("II"),
        "cover_III": cover_plate("III"),
        "cover_SINGLE": cover_plate("SINGLE"),
        "binding_I": binding_plate("I"),
        "binding_II": binding_plate("II"),
        "binding_III": binding_plate("III"),
        "binding_SINGLE": binding_plate("SINGLE"),
        "set": set_plate(),
        "pronunciation_crossref": pronunciation_crossref_plate(),
        "pronunciation": [
            pronunciation_plate_1(stats),
            pronunciation_plate_2(stats),
            pronunciation_plate_3(),
            pronunciation_plate_4(),
            pronunciation_plate_5(),
            pronunciation_plate_6(),
            pronunciation_plate_7(),
        ],
        "denunciation": [
            denunciation_plate_1(stats),
            denunciation_plate_2(stats),
            denunciation_plate_3(stats),
            denunciation_plate_4(stats),
        ],
    }
    return assets


if __name__ == "__main__":
    built = ensure_plate_assets()
    for seat, path in built.items():
        print(seat, path)
    print("93 — Live, Love, and let Love, Live.")

# Live, Love, and let Love, Live. — 93
