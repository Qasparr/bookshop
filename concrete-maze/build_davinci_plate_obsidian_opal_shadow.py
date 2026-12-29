#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

VELVET THRONE — DaVinci Visual MAGVS Plate, Obsidian with Opal Shadow.
A Scientific Illuminist plate-and-proof of the Velvet Throne title.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Seated: 29 December 2026 e.v. (America/Detroit)

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

MECHANISM: Greek isopsephy and English/Latin ordinal weighings are
computed and asserted by code; every word, number, frame, swatch, and
station marker is code-set in Lex Stellarrvm Familia v4. The DaVinci
art is scenery only. Obsidian is the ground; Opal Shadow is a layered,
blurred iridescent offset shadow (pale cyan, rose, lavender, mint)
behind title, seal, frames, and scenery panel. House COLOVRS canon —
PURPLE 88, GOLD 38, GREEN 49 — remains seated and counted.
DOCTRINE: each word weighed in its own tongue; reasoning rides with
the assignment; correspondence is never dressed as proof of intent.
Greek title translation CONSTRUCTED, words ATTESTED, printed plain.

Inputs: exact title, Greek/Latin seats, DaVinci scenery, seal, COLOVRS.
Processes: compute/assert weighings; typeset; count 7 stations, 6 swatches.
Outputs: 1600x2000 plate + Obsidian/Opal Shadow note.
Tolerances: zero on arithmetic and counts; visual readback before done.

Method of Science. Aim of Religion.
93 — Live, Love, and let Love, Live.
"""
import random
import unicodedata
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = Path.home() / "workspace/music/velvet-throne"
ART = BASE / "davinci/media-generation-davinci-visual-magvs-plate-art-0-fc1be383-1dd0-4c29-a951-b55531217348.webp"
SEAL = Path.home() / "workspace/templates/doctrine-logo.png"
FONTS = BASE / "fonts"
PLATE = BASE / "DAVINCI-VELVET-THRONE-MAGVS-PLATE-COLOVRS-OBSIDIAN-OPAL-SHADOW.png"
NOTE = BASE / "OBSIDIAN-OPAL-SHADOW.md"

GREEK = {'α':1,'β':2,'γ':3,'δ':4,'ε':5,'ϛ':6,'ζ':7,'η':8,'θ':9,'ι':10,
         'κ':20,'λ':30,'μ':40,'ν':50,'ξ':60,'ο':70,'π':80,'ϟ':90,'ρ':100,
         'σ':200,'ς':200,'τ':300,'υ':400,'φ':500,'χ':600,'ψ':700,'ω':800,'ϡ':900}

def strip_marks(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s)
                   if unicodedata.category(c) != 'Mn')

def iso(s):
    return sum(GREEK[c] for c in strip_marks(s.lower()) if c in GREEK)

def ordinal(s):
    return sum(ord(c) - 64 for c in s.upper() if 'A' <= c <= 'Z')

SEATS = {'θρόνος':499, 'βελούδινος':841, 'βελούδινος θρόνος':1340,
         'ὁ Βελούδινος Θρόνος':1410, 'Κασπάρρ':502}
ORD = {'VELVET':86, 'THRONE':80, 'VELVET THRONE':166, 'QASPARR':90,
       'SOLIVM':90, 'THRONVS VELVTINVS':261, 'PURPLE':88, 'GOLD':38,
       'GREEN':49, 'COLOVR':85, 'COLOVRS':104, 'OBSIDIAN':73,
       'OPAL':44, 'SHADOW':70, 'OPAL SHADOW':114,
       'OBSIDIAN OPAL SHADOW':187, 'SOVEREIGN':114}
for w, expect in SEATS.items():
    assert iso(w) == expect, (w, iso(w), expect)
for w, expect in ORD.items():
    assert ordinal(w) == expect, (w, ordinal(w), expect)
assert 29 * 29 == 841 and all(499 % p for p in range(2, 23))
print('weighings asserted:', {**{k: iso(k) for k in SEATS},
                               **{k: ordinal(k) for k in ORD}})

W, H = 1600, 2000
# Obsidian ground: near-black blue-violet stone, never flat printer black.
# Opal shadow hues: the play-of-colour edge, kept pale so COLOVRS leads.
OBSIDIAN = (7, 7, 13)
OBSIDIAN_HI = (24, 19, 38)
OPAL = (235, 248, 242)
OPAL_CYAN = (151, 231, 225)
OPAL_ROSE = (244, 183, 216)
OPAL_LAV = (196, 181, 253)
OPAL_MINT = (167, 243, 208)
INK = (241, 234, 218)
MUTED = (205, 198, 214)
PURPLE = (75, 0, 130)
PURPLE_LIT = (190, 132, 255)
GOLD = (190, 142, 45)
GOLD_BRIGHT = (255, 215, 0)
GREEN = (46, 204, 113)
GREEN_DEEP = (18, 110, 58)

# Vertical obsidian gradient + deterministic mineral speckle.
img = Image.new('RGB', (W, H), OBSIDIAN)
px = img.load()
for y in range(H):
    t = y / (H - 1)
    # Gentle centre lift, darkened crown and foot: polished stone, not paper.
    lift = 1.0 - abs(t - 0.46) * 1.15
    r = int(OBSIDIAN[0] + (OBSIDIAN_HI[0] - OBSIDIAN[0]) * max(0.0, lift))
    g = int(OBSIDIAN[1] + (OBSIDIAN_HI[1] - OBSIDIAN[1]) * max(0.0, lift))
    b = int(OBSIDIAN[2] + (OBSIDIAN_HI[2] - OBSIDIAN[2]) * max(0.0, lift))
    for x in range(W):
        edge = 1.0 - 0.22 * abs(x / (W - 1) - 0.5) * 2
        px[x, y] = (int(r * edge), int(g * edge), int(b * edge))
speck = Image.new('RGBA', (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(speck)
rng = random.Random(93)
for _ in range(2600):
    x, y = rng.randrange(W), rng.randrange(H)
    c = rng.choice([OPAL_CYAN, OPAL_ROSE, OPAL_LAV, OPAL_MINT, GOLD_BRIGHT])
    sd.point((x, y), fill=c + (rng.randrange(10, 42),))
img = Image.alpha_composite(img.convert('RGBA'), speck.filter(ImageFilter.GaussianBlur(0.6)))

def shadow_layer(draw_fn, blur=18):
    """MECHANISM: one blurred RGBA layer; caller draws offset opal shapes."""
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(layer))
    return layer.filter(ImageFilter.GaussianBlur(blur))

# Opal shadow behind the triple COLOVRS frame: four offset iridescent edges.
def frame_shadow(d):
    for (dx, dy, col) in [(10, 12, OPAL_CYAN), (-10, 10, OPAL_ROSE),
                          (12, -8, OPAL_LAV), (-12, -10, OPAL_MINT)]:
        d.rectangle([24 + dx, 24 + dy, W - 25 + dx, H - 25 + dy],
                    outline=col + (105,), width=10)
img = Image.alpha_composite(img, shadow_layer(frame_shadow, 22))
d = ImageDraw.Draw(img)
d.rectangle([24, 24, W - 25, H - 25], outline=PURPLE_LIT, width=7)
d.rectangle([38, 38, W - 39, H - 39], outline=GOLD_BRIGHT, width=3)
d.rectangle([48, 48, W - 49, H - 49], outline=GREEN, width=3)

F = lambda name, size: ImageFont.truetype(str(FONTS / name), size)
SERIF, BOLD, SANS = ('LexStellarrvm-Serif.ttf', 'LexStellarrvm-SerifBold.ttf',
                     'LexStellarrvm-Sans.ttf')

def centre(text, y, font, fill=INK, shadow=False):
    if shadow:
        layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for (dx, dy, col) in [(5, 6, OPAL_CYAN), (-5, 5, OPAL_ROSE),
                              (6, -4, OPAL_LAV), (-6, -5, OPAL_MINT)]:
            ld.text((W // 2 + dx, y + dy), text, font=font,
                    fill=col + (150,), anchor='ma')
        globals()['img'] = Image.alpha_composite(
            globals()['img'], layer.filter(ImageFilter.GaussianBlur(9)))
        globals()['d'] = ImageDraw.Draw(globals()['img'])
    d.text((W // 2, y), text, font=font, fill=fill, anchor='ma')

# Seal with opal shadow halo.
if SEAL.exists():
    halo = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    for (dx, dy, col) in [(8, 10, OPAL_CYAN), (-8, 8, OPAL_ROSE),
                          (10, -6, OPAL_LAV), (-10, -8, OPAL_MINT)]:
        hd.ellipse([70 + dx, 58 + dy, 260 + dx, 248 + dy], fill=col + (95,))
    img = Image.alpha_composite(img, halo.filter(ImageFilter.GaussianBlur(20)))
    d = ImageDraw.Draw(img)
    seal = Image.open(SEAL).convert('RGB').resize((190, 190), Image.LANCZOS)
    mask = Image.new('L', (190, 190), 0)
    ImageDraw.Draw(mask).ellipse([4, 4, 186, 186], fill=255)
    img.paste(seal, (70, 58), mask)
    d = ImageDraw.Draw(img)
    d.ellipse([70, 58, 260, 248], outline=GOLD_BRIGHT, width=3)

centre('VELVET THRONE', 62, F(BOLD, 92), PURPLE_LIT, shadow=True)
centre('ὁ Βελούδινος Θρόνος', 168, F(SERIF, 54), GREEN, shadow=True)
centre('DaVinci Visual MAGVS Plate · House COLOVRS · Obsidian · Opal Shadow · 93',
       232, F(SANS, 29), INK)

# Counted swatches (6): COLOVRS triad + obsidian/opal/shadow ground seats.
SWATCHES = [('PURPLE 88', PURPLE), ('GOLD 38', GOLD_BRIGHT),
            ('GREEN 49', GREEN), ('OBSIDIAN 73', (10, 10, 16)),
            ('OPAL 44', OPAL), ('SHADOW 70', (92, 84, 112))]
assert len(SWATCHES) == 6
for i, (lab, col) in enumerate(SWATCHES):
    x0 = 290 + i * 172
    # Small opal offset shadow under each swatch.
    d.rectangle([x0 + 4, 272, x0 + 154, 290], fill=(120, 110, 150))
    d.rectangle([x0, 268, x0 + 150, 286], fill=col, outline=OPAL, width=1)
    d.text((x0 + 75, 290), lab, font=F(SANS, 16), fill=MUTED, anchor='ma')

# Scenery panel seated on obsidian with a broad opal shadow.
AX, AY, AW, AH = 80, 326, 1440, 976
def panel_shadow(dd):
    for (dx, dy, col) in [(16, 20, OPAL_CYAN), (-16, 16, OPAL_ROSE),
                          (20, -12, OPAL_LAV), (-20, -14, OPAL_MINT),
                          (0, 26, PURPLE_LIT)]:
        dd.rectangle([AX + dx, AY + dy, AX + AW + dx, AY + AH + dy],
                     fill=col + (72,))
img = Image.alpha_composite(img, shadow_layer(panel_shadow, 30))
art = Image.open(ART).convert('RGB')
crop_y0 = 120
crop_h = int(art.width * AH / AW)
panel = art.crop((0, crop_y0, art.width, crop_y0 + crop_h)).resize((AW, AH), Image.LANCZOS)
img.paste(panel, (AX, AY))
d = ImageDraw.Draw(img)
# Obsidian inner edge so the parchment scenery reads set into stone.
d.rectangle([AX, AY, AX + AW, AY + AH], outline=(5, 5, 9), width=10)
d.rectangle([AX + 6, AY + 6, AX + AW - 6, AY + AH - 6], outline=PURPLE_LIT, width=3)
d.rectangle([AX + 12, AY + 12, AX + AW - 12, AY + AH - 12], outline=GOLD_BRIGHT, width=2)

STATIONS = [('I', 'Throne', 590, 880), ('II', 'Lions', 230, 1015),
            ('III', 'Crowns', 930, 215), ('IV', 'Detroit skyline + bridge', 965, 470),
            ('V', 'Gears', 1245, 300), ('VI', 'Waveforms', 1085, 825),
            ('VII', 'Anatomy', 300, 205)]
assert len(STATIONS) == 7
COLOVRS = [PURPLE, GOLD, GREEN_DEEP]
for i, (num, _name, ox, oy) in enumerate(STATIONS):
    px_ = AX + ox * AW / art.width
    py_ = AY + (oy - crop_y0) * AH / crop_h
    # Opal shadow disc behind each counted station.
    d.ellipse([px_ - 31, py_ - 27, px_ + 31, py_ + 35], fill=(150, 140, 180))
    d.ellipse([px_ - 27, py_ - 27, px_ + 27, py_ + 27],
              fill=COLOVRS[i % 3], outline=GOLD_BRIGHT, width=3)
    d.text((px_, py_), num, font=F(BOLD, 26), fill=(255, 240, 200), anchor='mm')
centre('Stations counted: ' + ' · '.join(f"{n} {name}" for n, name, *_ in STATIONS) + '  (7)',
       AY + AH + 14, F(SANS, 23), MUTED)

y = AY + AH + 66
centre('WEIGHINGS — computed by code, reasoning in GREEK-PROOFS.md',
       y, F(BOLD, 31), PURPLE_LIT, shadow=True)
rows = [
    ('θρόνος = 499', 'βελούδινος = 841 = 29²'),
    ('βελούδινος θρόνος = 1340', 'ὁ Βελούδινος Θρόνος = 1410'),
    ('Κασπάρρ = 502', 'VELVET 86 · THRONE 80 · TOTAL 166'),
    ('SOLIVM 90 = QASPARR 90', 'THRONVS VELVTINVS = 261'),
    ('OBSIDIAN 73 · OPAL 44 · SHADOW 70', 'OPAL SHADOW 114 = SOVEREIGN 114'),
]
for i, (left, right) in enumerate(rows):
    yy = y + 50 + i * 42
    d.text((110, yy), left, font=F(SERIF, 32), fill=INK)
    d.text((815, yy), right, font=F(SERIF, 31), fill=INK)
y += 50 + len(rows) * 42 + 6
centre('Greek title translation CONSTRUCTED — words ATTESTED, combination the desk’s',
       y, F(SANS, 27), GREEN)
centre('Formal ὁ Βελούδινος Θρόνος · Short ὁ Θρόνος · Casual ο βελούδινος θρόνος · θρονί',
       y + 40, F(SERIF, 31), INK)
centre('Master: −14.00 LUFS · −1.13 dBTP · 432 Hz bed · title exactly “Velvet Throne”',
       y + 88, F(SANS, 28), MUTED)
centre('Authorship attributed exclusively to Johnathan ‘Qasparr’ Monroe (Greek, -ARR)',
       y + 134, F(SANS, 26), INK)
centre('All Rights Reserved without Prejudice.  Under the Authority of the Living Man, standing in his Reservation.',
       y + 170, F(SANS, 24), MUTED)
centre('93 — Live, Love, and let Love, Live.', y + 206, F(BOLD, 28),
       GOLD_BRIGHT, shadow=True)

img.convert('RGB').save(PLATE)
print('plate', PLATE, img.size, 'stations', len(STATIONS), 'swatches', len(SWATCHES))

NOTE.write_text(f"""# Velvet Throne — Obsidian with Opal Shadow

93

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
Seated: 29 December 2026 e.v. (America/Detroit) · Classification: Enterprise • Educational • Research & Development · Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

Plate: `{PLATE.name}` (1600×2000, Lex Stellarrvm Familia v4, code-set; DaVinci art scenery only; seal TVRRIS VERITATIS).

## Ground and shadow — reasoning inline

- **OBSIDIAN 73** — the ground seat: near-black blue-violet polished stone gradient with deterministic mineral speckle. Reasoning: the founder ordered the plate *on Obsidian*; a flat black field would read as printer void, so the stone carries a centre lift and darkened edges. Tier: CONSTRUCTED dressing on an attested material word; the weighing is ordinal English, computed by code.
- **OPAL 44 · SHADOW 70 · OPAL SHADOW 114** — the shadow seat: layered blurred offsets in pale cyan, rose, lavender, and mint behind title, seal, frame, panel, swatches, and stations — opal play-of-colour carried as shadow, never as body text. OPAL SHADOW 114 lands on SOVEREIGN 114 at correspondence tier only; no intent claimed from the shared cell.
- **House COLOVRS retained entire:** PURPLE 88 · GOLD 38 · GREEN 49 (triad 175), COLOVR 85 = CONVOKE, COLOVRS 104. Purple is lightened for text legibility on obsidian; the swatch keeps canon purple exact. Reasoning: ground changed, house law did not.
- **Counts asserted by code:** 7 stations (I Throne · II Lions · III Crowns · IV Detroit skyline + bridge · V Gears · VI Waveforms · VII Anatomy), 6 swatches. Greek seats unchanged: θρόνος 499 prime · βελούδινος 841 = 29² · ὁ Βελούδινος Θρόνος 1410 · Κασπάρρ 502 · VELVET THRONE 166 · SOLIVM 90 = QASPARR 90. Greek title translation CONSTRUCTED, words ATTESTED.
- **Prior plate preserved marked, never vanished:** `DAVINCI-VELVET-THRONE-MAGVS-PLATE-COLOVRS-PRIOR-2026-12-29.png`.

Inputs: exact title, Greek/Latin seats, DaVinci scenery, seal, COLOVRS canon, founder ground/shadow order. Processes: compute/assert weighings, typeset in Lex v4, count stations/swatches, visual readback. Outputs: this plate and note. Tolerances: zero on arithmetic and counts.

93 — Live, Love, and let Love, Live.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

Method of Science. Aim of Religion.
""", encoding='utf-8')
print('note', NOTE)
