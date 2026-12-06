#!/usr/bin/env python3
"""NI05 — News Image 5 December 2026. v3.0 Clear Broadsheet, 1024x1024.
Fresh-composed for this build (Sun 6 Dec 2026). Renders entry.png with Pillow
locally; the submitted main.py is stdlib-only and only copies the PNG out.
All stories from NI05-NEWS-BRIEF.md BUILD-TIME REFRESH (~15:30 WIB), which
supersedes earlier sections. Nothing invented; every story sourced.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# ---------------------------------------------------------------- fonts
def _font(names, size):
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except Exception:
            continue
    return ImageFont.load_default()

SERIF_B = ["/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
           "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"]
SERIF = ["/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"]
SERIF_I = ["/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
           "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"]
SANS_B = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
          "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
SANS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"]

def F(kind, size):
    return _font({"sb": SERIF_B, "s": SERIF, "si": SERIF_I,
                  "b": SANS_B, "n": SANS}[kind], size)

# ---------------------------------------------------------------- palette
PAPER = (255, 255, 255)
INK = (17, 17, 17)
NAVY = (13, 38, 68)
NAVY2 = (20, 52, 88)
RED = (200, 16, 46)
GOLD = (176, 132, 16)
GOLD_L = (232, 196, 84)
GREY = (90, 90, 90)
LGREY = (238, 238, 238)
GREEN = (28, 122, 54)
BLUE = (18, 84, 160)
AMBER = (166, 96, 0)
PURPLE = (106, 27, 154)
CREAM = (250, 246, 236)

TAGC = {"CONFIRMED": GREEN, "OFFICIAL": BLUE, "REPORTED": AMBER, "CLAIM": PURPLE}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
WARN = []

def warn(msg):
    WARN.append(msg)
    print("WARN:", msg)

# ---------------------------------------------------------------- helpers
def wrap(text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, lines, font, fill=INK, leading=None, max_lines=None):
    """Draw wrapped lines; returns bottom y. Warns if truncated."""
    lh = leading or int(font.size * 1.22)
    if max_lines is not None and len(lines) > max_lines:
        warn("truncated %d->%d lines: %r" % (len(lines), max_lines, lines[0][:40]))
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def tag_chip(x, y, tag):
    """Right-aligned tag chip ending at x. Returns left edge."""
    f = F("b", 10)
    tw = d.textlength(tag, font=f) + 10
    x0 = x - tw
    d.rounded_rectangle([x0, y, x, y + 14], radius=3, fill=TAGC[tag])
    d.text((x0 + 5, y + 2), tag, font=f, fill=(255, 255, 255))
    return x0

def num_badge(x, y, n, r=11):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED, outline=(255, 255, 255), width=2)
    f = F("b", 12)
    t = str(n)
    d.text((x + r - d.textlength(t, font=f) / 2, y + r - 7), t, font=f, fill=(255, 255, 255))

def banner(x, y, w, text, fill=RED):
    f = F("b", 11)
    d.rectangle([x, y, x + w, y + 18], fill=fill)
    d.text((x + 8, y + 3), text, font=f, fill=(255, 255, 255))

def sky_grad(box, top, bot):
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    for i in range(h):
        t = i / h
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)

def building(x, y, w, h, col, win=(255, 220, 120)):
    x, y, w, h = int(x), int(y), int(w), int(h)
    d.rectangle([x, y, x + w, y + h], fill=col, outline=(0, 0, 0))
    for wy in range(y + 6, y + h - 4, 10):
        for wx in range(x + 4, x + w - 4, 9):
            if (wx * 7 + wy * 13) % 5:
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=win)

def flag_us(x, y, w, h):
    for i in range(13):
        col = (178, 34, 52) if i % 2 == 0 else (255, 255, 255)
        d.rectangle([x, y + i * h // 13, x + w, y + (i + 1) * h // 13], fill=col)
    d.rectangle([x, y, x + int(w * 0.4), y + int(h * 7 / 13)], fill=(30, 50, 110))
    for r in range(4):
        for c in range(5):
            d.ellipse([x + 4 + c * 12, y + 3 + r * 7, x + 8 + c * 12, y + 6 + r * 7],
                      fill=(255, 255, 255))

# ---------------------------------------------------------------- data
# (num, region, field, headline, body, why, source, tag, banner)
HEROES = [
    (1, "UKRAINE", "WAR",
     "Russian strikes kill at least 12 across Ukraine",
     "123 drones + 25 cruise missiles overnight; Kyiv 2 killed, 17 injured; "
     "Kaniv dam hit, traffic halted. Deaths also in Zaporizhzhia, Balabyne, Rivne, Izium.",
     "Fifth straight day of strikes; grid attacks leave millions facing winter blackouts.",
     "5 Dec · Reuters · Al Jazeera", "CONFIRMED", "12 KILLED"),
    (2, "UNITED STATES", "JUSTICE",
     "Firing squad executes Fort Hood gunman",
     "Nidal Hasan, who killed 13 at Fort Hood in 2009, pronounced dead 1:17 p.m. CST; "
     "Supreme Court rejected his final appeal under an hour before.",
     "First US military execution since 1961; first by firing squad since WWII.",
     "5 Dec · AP · Reuters", "CONFIRMED", "1ST SINCE 1961"),
    (3, "PAKISTAN", "SECURITY",
     "Reko Diq mine siege ends: 8 hostages dead",
     "SSG rescue operation over; 8 killed — 3 foreign, 5 Pakistani workers; "
     "7 attackers killed; more than 1,000 employees evacuated to safety.",
     "One of the world's largest untapped copper-gold deposits; BLF claimed the raid.",
     "5 Dec · AP · The News", "CONFIRMED", "8 HOSTAGES DEAD"),
]

# (num, region, field, headline, body, source, tag, banner)
SMALLS = [
    (4, "THE GAMBIA", "ELECTION", "Gambia votes as Barrow seeks third term",
     "Marbles in drums; 1.14m registered; counting under way.", "5 Dec · IEC · AP", "CONFIRMED", "MARBLE VOTE"),
    (5, "GAZA", "HUMANITARIAN", "Winter storms flood Gaza tent camps",
     "Rain swamps 12 camps, 4,000+ affected; 1.4m still live in tents.", "5 Dec · WHO · AP", "REPORTED", "TENTS FLOODED"),
    (6, "SAUDI ARABIA", "YEMEN", "Saudis say Houthi missile downed over Riyadh",
     "Coalition says it downed a missile and a drone; Farasan pier hit.", "5 Dec · Reuters · Xinhua", "REPORTED", "INTERCEPTED"),
    (7, "QATAR", "DIPLOMACY", "Doha Forum opens with UN's Guterres",
     "MI6 chief: 600,000+ Russian troops killed since Feb 2022.", "5 Dec · AP · BBC", "CLAIM", "24TH FORUM"),
    (8, "VENEZUELA", "POLITICS", "Stones thrown at Machado's convoy",
     "Opposition leader unhurt en route to Coromoto shrine, Guanare.", "5 Dec · Reuters · SNTP", "CONFIRMED", "LEADER UNHURT"),
    (9, "UAE", "FORMULA 1", "Hadjar takes first F1 pole in Abu Dhabi",
     "Hadjar 1:23.956; Antonelli 2nd, already 2026 champion.", "5 Dec · F1 · Reuters", "CONFIRMED", "MAIDEN POLE"),
    (10, "ENGLAND", "FOOTBALL", "Chelsea beat 10-man Liverpool 3–0",
     "Rout at Stamford Bridge after a red card; Caicedo headed in.", "5 Dec · Sky Sports · Guardian", "CONFIRMED", "CHE 3–0 LIV"),
    (11, "GREECE", "CYBER", "Cyber-attack takes Greek tax portal offline",
     "myAADE down ~3 hrs Sat; hackers inside for days; no data exposed.", "5 Dec · BBC", "REPORTED", "3 HOURS"),
    (12, "INDIA", "AVIATION", "SpiceJet halts its scheduled flights",
     "Flights halted 5–10 Dec; charters continue; ICBC wins court.", "5 Dec · Reuters", "OFFICIAL", "6-DAY HALT"),
    (13, "IRAN", "GULF", "US probes friendly-fire claim in F-16 crash",
     "F-16 down 4 Dec; pilot rescued. US probes friendly-fire claim.", "5 Dec · Reuters · WSJ", "CLAIM", "PROBE"),
]

# briefs: (num, region, lead, source, tag-or-None)
BRIEFS = [
    (14, "UKRAINE", "Kaniv dam hit; traffic cut", "Governor", None),
    (15, "UKRAINE", "Zaporizhzhia plant on diesel", "IAEA", None),
    (16, "PAKISTAN", "BLF claims Reko Diq raid", "AP", None),
    (17, "PAKISTAN", "1,000+ mine staff evacuated", "AP", None),
    (18, "YEMEN", "Houthis target Riyadh, 3rd night", "Al Jazeera", None),
    (19, "IRAN", "IRGC: 5 tankers exploded in Gulf", "AP", "CLAIM"),
    (20, "LEBANON", "Qassem launches campaign", "BBC", None),
    (21, "NEW ZEALAND", "$31.6m cocaine seized", "NZ Police", None),
    (22, "SERBIA", "Students: halt arms to Israel", "Al Jazeera", None),
    (23, "ITALY", "Meloni speaks at Atreju", "Guardian", None),
    (24, "BOLIVIA", "Diesel strike, day six", "Infobae", None),
    (25, "UGANDA", "Bus–taxi crash kills 10", "Police", None),
    (26, "S. AFRICA", "Gales, hail hit KwaZulu-Natal", "SAWS", None),
    (27, "AFGHANISTAN", "Kunar landslide kills 3", "Local media", None),
    (28, "NAURU", "HIV tests for Fiji travellers", "ABC", None),
    (29, "INDIA", "Modi at police chiefs' summit", "PIB", None),
    (30, "GREECE", "Mitsotakis opens Gulf tour", "Gov", None),
    (31, "US", "NBA Cup quarter-finals played", "NBA", None),
    (32, "BRAZIL", "Bolsonaro sentence law in court", "Al Jazeera", None),
    (33, "CHESS", "Sindarov–Gukesh match goes on", "FIDE", None),
    (34, "MARKETS", "Bitcoin slides toward $42,000", "CoinDesk", None),
    (35, "CHINA", "Tianwen-2 samples asteroid", "CNSA", None),
    (36, "US", "Mangione seeks 25-year maximum", "BBC", None),
    (37, "US", "‘Chicago Med’ actress Barrett dies, 48", "LA Times", None),
    (38, "MERCOSUR", "Summit opens in Montevideo", "EFE", None),
    (39, "KOREA", "Kim plans 2nd 2026 meeting with Xi", "Yonhap", None),
    (40, "US", "Huang faces House panel 10 Dec", "House Intel.", None),
    (41, "UN", "LatAm bloc pushes next chief from region", "UN", None),
]

STATS = [
    ("12", "killed in Ukraine strikes"),
    ("8", "hostages dead, Reko Diq"),
    ("1961", "last US military execution"),
    ("1.14m", "registered Gambian voters"),
    ("123", "Russian drones launched"),
    ("600k+", "Russian troops killed (MI6)"),
]

TIMELINE = [
    ("00:29", "Missile downed"),
    ("08:00", "Gambia polls open"),
    ("12:30", "Chelsea v Liverpool"),
    ("14:00", "Hadjar on pole"),
    ("17:00", "Gambia polls close"),
    ("19:17", "Hasan executed"),
]

DATE_CHECK = ("DATE CHECK — LEFT OUT, NOT 5 DEC:  Fujian tunnel fire, 26 killed (4 Dec) · "
              "US F-16 down over Hormuz (4 Dec — incident; probe is 5 Dec) · US jobs −6,000 (4 Dec) · "
              "Duterte ICC: Alston testimony (4 Dec) · Kyiv Fri-evening toll, 2 killed / 12 injured (4 Dec) · "
              "Spain election PP 132 / PSOE 116 / Vox 52 · Aleutian tsunami warning (29 Nov) · "
              "F1 Abu Dhabi GP race (Sun 6 Dec) · Gambia result (not yet declared)")

REGIONS = [("EUROPE", 8), ("ASIA", 8), ("MIDDLE EAST", 8), ("AFRICA", 3),
           ("AMERICAS", 9), ("OCEANIA", 2), ("GLOBAL", 3)]

# ---------------------------------------------------------------- scenes
def scene_kyiv(box):
    x0, y0, x1, y1 = box
    sky_grad(box, (12, 20, 48), (38, 52, 92))
    # stars
    for sx, sy in [(30, 12), (90, 22), (150, 8), (210, 18), (270, 10), (60, 30), (180, 28)]:
        d.ellipse([x0 + sx, y0 + sy, x0 + sx + 2, y0 + sy + 2], fill=(255, 255, 220))
    # moon + glow
    d.ellipse([x0 + 268, y0 + 8, x0 + 292, y0 + 32], fill=(240, 230, 180))
    # skyline
    base = y1
    for bx, bw, bh in [(0, 34, 34), (38, 26, 48), (68, 40, 30), (112, 30, 52),
                       (146, 36, 38), (186, 28, 46), (218, 44, 32), (266, 36, 44)]:
        building(x0 + bx, base - bh, bw, bh, (24, 30, 52))
    # missile trails (orange arcs with heads)
    for (ax, ay, bx, by) in [(20, 30, 90, 6), (120, 34, 190, 10), (200, 28, 260, 4)]:
        d.line([(x0 + ax, y0 + ay), (x0 + bx, y0 + by)], fill=(255, 140, 40), width=2)
        d.ellipse([x0 + bx - 2, y0 + by - 2, x0 + bx + 3, y0 + by + 3], fill=(255, 200, 90))
    # explosion glow bottom-left + dam
    d.ellipse([x0 + 6, y1 - 26, x0 + 46, y1 - 2], fill=(255, 120, 30))
    d.ellipse([x0 + 14, y1 - 20, x0 + 34, y1 - 6], fill=(255, 200, 80))
    d.polygon([(x0 + 250, y1), (x0 + 300, y1), (x0 + 300, y1 - 14), (x0 + 250, y1 - 14)],
              fill=(90, 100, 110))
    d.line([(x0 + 250, y1 - 14), (x0 + 300, y1 - 14)], fill=(200, 220, 240), width=2)
    d.rectangle([x0, y1 - 2, x1, y1], fill=(40, 70, 110))

def scene_forthood(box):
    x0, y0, x1, y1 = box
    sky_grad(box, (135, 180, 220), (235, 225, 190))
    d.ellipse([x0 + 250, y0 + 8, x0 + 286, y0 + 44], fill=(250, 210, 90))  # sun
    # base buildings + watchtower
    d.rectangle([x0 + 8, y1 - 42, x0 + 120, y1 - 6], fill=(150, 140, 120))
    d.rectangle([x0 + 130, y1 - 30, x0 + 210, y1 - 6], fill=(120, 110, 95))
    d.rectangle([x0 + 220, y1 - 62, x0 + 228, y1 - 6], fill=(90, 80, 70))
    d.rectangle([x0 + 210, y1 - 74, x0 + 238, y1 - 62], fill=(110, 95, 80))
    # fence
    for fx in range(x0 + 4, x1 - 4, 12):
        d.line([(fx, y1 - 22), (fx, y1 - 6)], fill=(70, 70, 70), width=2)
    d.line([(x0, y1 - 22), (x1, y1 - 22)], fill=(70, 70, 70), width=2)
    # US flag on pole, centre-right
    d.line([(x0 + 268, y0 + 6), (x0 + 268, y1 - 6)], fill=(60, 60, 60), width=3)
    flag_us(x0 + 270, y0 + 8, 44, 26)
    # firing-squad silhouettes (tasteful, small, at dusk line)
    for i, sx in enumerate([30, 48, 66, 84, 102]):
        d.ellipse([x0 + sx, y1 - 34, x0 + sx + 7, y1 - 27], fill=(30, 30, 34))
        d.rectangle([x0 + sx + 1, y1 - 27, x0 + sx + 6, y1 - 12], fill=(30, 30, 34))
    d.rectangle([x0, y1 - 6, x1, y1], fill=(120, 100, 70))

def scene_rekodiq(box):
    x0, y0, x1, y1 = box
    sky_grad(box, (250, 200, 120), (245, 170, 90))
    d.ellipse([x0 + 20, y0 + 8, x0 + 52, y0 + 40], fill=(255, 240, 170))  # sun
    # mountains
    d.polygon([(x0, y1 - 34), (x0 + 60, y1 - 66), (x0 + 120, y1 - 34)], fill=(150, 100, 60))
    d.polygon([(x0 + 100, y1 - 34), (x0 + 180, y1 - 70), (x0 + 260, y1 - 34)], fill=(130, 85, 50))
    d.polygon([(x0 + 60, y1 - 66), (x0 + 48, y1 - 52), (x0 + 74, y1 - 52)], fill=(245, 235, 220))
    # desert floor + mine camp: headframe + buildings + trucks
    d.rectangle([x0, y1 - 34, x1, y1], fill=(210, 160, 100))
    d.polygon([(x0 + 200, y1 - 34), (x0 + 214, y1 - 34), (x0 + 212, y1 - 74), (x0 + 202, y1 - 74)],
              fill=(60, 55, 50))
    d.line([(x0 + 200, y1 - 74), (x0 + 228, y1 - 34)], fill=(60, 55, 50), width=3)
    d.line([(x0 + 214, y1 - 74), (x0 + 190, y1 - 34)], fill=(60, 55, 50), width=3)
    d.rectangle([x0 + 230, y1 - 26, x0 + 280, y1 - 8], fill=(240, 230, 210))
    d.rectangle([x0 + 40, y1 - 22, x0 + 90, y1 - 8], fill=(235, 225, 200))
    d.rectangle([x0 + 100, y1 - 18, x0 + 130, y1 - 8], fill=(90, 80, 60))
    # helicopters (body + rotor + tail)
    for hx, hy in [(120, 16), (250, 26)]:
        d.ellipse([x0 + hx, y0 + hy, x0 + hx + 26, y0 + hy + 10], fill=(40, 50, 45))
        d.line([(x0 + hx - 8, y0 + hy + 2), (x0 + hx + 34, y0 + hy + 2)], fill=(30, 30, 30), width=2)
        d.line([(x0 + hx + 26, y0 + hy + 5), (x0 + hx + 38, y0 + hy + 1)], fill=(40, 50, 45), width=2)

def scene_small(kind, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    if kind == 4:  # Gambia: sky, ballot drum + marbles
        sky_grad(box, (120, 180, 230), (240, 235, 210))
        d.ellipse([x0 + 8, y0 + 6, x0 + 34, y0 + 32], fill=(250, 210, 90))
        d.rectangle([x0 + 60, y0 + 14, x0 + 130, y0 + h - 4], fill=(60, 90, 140))
        d.ellipse([x0 + 60, y0 + 8, x0 + 130, y0 + 20], fill=(90, 120, 170))
        for mx, my, c in [(150, 20, (200, 40, 60)), (162, 30, (40, 120, 60)), (142, 34, (240, 180, 40))]:
            d.ellipse([x0 + mx, y0 + my, x0 + mx + 9, y0 + my + 9], fill=c)
        d.rectangle([x0, y1 - 4, x1, y1], fill=(120, 100, 70))
    elif kind == 5:  # Gaza: rain + flooded tents
        sky_grad(box, (90, 110, 140), (160, 175, 195))
        for rx in range(6, w, 16):
            d.line([(x0 + rx, y0 + 4), (x0 + rx - 4, y0 + 16)], fill=(220, 230, 245), width=2)
        for tx in [8, 62, 116]:
            d.polygon([(x0 + tx, y1 - 6), (x0 + tx + 22, y1 - 30), (x0 + tx + 44, y1 - 6)],
                      fill=(235, 225, 200), outline=(120, 110, 90))
        d.rectangle([x0, y1 - 8, x1, y1], fill=(70, 110, 150))
    elif kind == 6:  # Houthi intercept: city + missile + burst
        sky_grad(box, (20, 30, 60), (60, 70, 110))
        for bx, bw, bh in [(6, 22, 18), (34, 18, 26), (58, 26, 14), (90, 20, 22), (116, 24, 16), (146, 22, 24)]:
            building(x0 + bx, y1 - bh, bw, bh, (35, 40, 60))
        d.line([(x0 + 150, y0 + 34), (x0 + 128, y0 + 10)], fill=(255, 160, 60), width=2)
        d.ellipse([x0 + 120, y0 + 2, x0 + 136, y0 + 18], fill=(255, 200, 90))
        d.ellipse([x0 + 112, y0 + 8, x0 + 122, y0 + 14], fill=(255, 120, 40))
    elif kind == 7:  # Doha Forum: hall + flags
        sky_grad(box, (200, 220, 240), (240, 235, 220))
        d.rectangle([x0 + 20, y0 + 14, x0 + w - 20, y1 - 6], fill=(180, 160, 120))
        d.polygon([(x0 + 20, y0 + 14), (x0 + w // 2, y0 - 2), (x0 + w - 20, y0 + 14)], fill=(140, 110, 70))
        for cx in range(34, w - 30, 26):
            d.rectangle([x0 + cx, y0 + 24, x0 + cx + 12, y1 - 6], fill=(245, 240, 225))
        for fx, c in [(8, (140, 30, 60)), (w - 16, (30, 90, 60))]:
            d.line([(x0 + fx, y0 + 6), (x0 + fx, y1 - 6)], fill=(60, 60, 60), width=2)
            d.rectangle([x0 + fx, y0 + 6, x0 + fx + 12, y0 + 16], fill=c)
    elif kind == 8:  # Machado convoy: road + cars + shrine
        sky_grad(box, (140, 190, 230), (240, 230, 200))
        d.polygon([(x0 + 130, y0 + 6), (x0 + 150, y0 + 6), (x0 + 158, y0 + 26), (x0 + 122, y0 + 26)],
                  fill=(200, 180, 140))
        d.rectangle([x0, y1 - 16, x1, y1], fill=(80, 80, 85))
        d.line([(x0, y1 - 8), (x1, y1 - 8)], fill=(255, 255, 255), width=2)
        for cx, c in [(14, (30, 60, 120)), (58, (180, 40, 40)), (100, (40, 40, 40))]:
            d.rectangle([x0 + cx, y1 - 30, x0 + cx + 34, y1 - 16], fill=c)
            d.rectangle([x0 + cx + 6, y1 - 38, x0 + cx + 26, y1 - 30], fill=(180, 210, 230))
            d.ellipse([x0 + cx + 5, y1 - 18, x0 + cx + 11, y1 - 12], fill=(20, 20, 20))
            d.ellipse([x0 + cx + 23, y1 - 18, x0 + cx + 29, y1 - 12], fill=(20, 20, 20))
    elif kind == 9:  # F1: track + car + chequered flag
        sky_grad(box, (30, 40, 70), (90, 100, 130))
        d.rectangle([x0, y1 - 18, x1, y1], fill=(50, 50, 55))
        d.line([(x0, y1 - 10), (x1, y1 - 10)], fill=(255, 255, 255), width=2)
        d.rectangle([x0 + 60, y1 - 34, x0 + 130, y1 - 20], fill=(200, 30, 40))
        d.rectangle([x0 + 84, y1 - 40, x0 + 104, y1 - 34], fill=(220, 220, 220))
        d.ellipse([x0 + 66, y1 - 22, x0 + 76, y1 - 12], fill=(15, 15, 15))
        d.ellipse([x0 + 114, y1 - 22, x0 + 124, y1 - 12], fill=(15, 15, 15))
        for r in range(3):
            for c in range(3):
                if (r + c) % 2 == 0:
                    d.rectangle([x0 + 150 + c * 8, y0 + 6 + r * 8,
                                 x0 + 158 + c * 8, y0 + 14 + r * 8], fill=(20, 20, 20))
    elif kind == 10:  # Chelsea: stadium + scoreboard
        sky_grad(box, (40, 90, 50), (120, 160, 110))
        d.rectangle([x0 + 8, y0 + 8, x0 + w - 8, y0 + 26], fill=(20, 40, 90))
        d.text((x0 + 16, y0 + 11), "CHE 3–0 LIV", font=F("b", 12), fill=(255, 255, 255))
        for sx in range(10, w - 10, 18):
            d.rectangle([x0 + sx, y0 + 30, x0 + sx + 12, y1 - 8], fill=(200, 210, 200))
        d.rectangle([x0, y1 - 10, x1, y1], fill=(60, 140, 70))
    elif kind == 11:  # Greece: building + dark screen
        sky_grad(box, (150, 170, 200), (220, 225, 235))
        d.rectangle([x0 + 20, y0 + 10, x0 + w - 60, y1 - 6], fill=(200, 190, 160))
        for cx in range(28, w - 66, 18):
            d.rectangle([x0 + cx, y0 + 18, x0 + cx + 10, y1 - 12], fill=(90, 100, 115))
        d.rectangle([x0 + w - 52, y0 + 8, x0 + w - 8, y0 + 34], fill=(25, 25, 35))
        d.text((x0 + w - 48, y0 + 15), "404", font=F("b", 12), fill=(255, 80, 80))
    elif kind == 12:  # SpiceJet: grounded planes
        sky_grad(box, (130, 180, 225), (235, 230, 210))
        for px in [10, 70, 130]:
            d.polygon([(x0 + px, y0 + 22), (x0 + px + 44, y0 + 22), (x0 + px + 50, y0 + 28),
                       (x0 + px + 6, y0 + 28)], fill=(220, 220, 225))
            d.polygon([(x0 + px + 30, y0 + 14), (x0 + px + 38, y0 + 14), (x0 + px + 36, y0 + 22),
                       (x0 + px + 28, y0 + 22)], fill=(200, 40, 50))
        d.rectangle([x0, y1 - 8, x1, y1], fill=(110, 110, 115))
    else:  # 13 Hormuz: sea + F-16 + strait
        sky_grad(box, (120, 170, 215), (225, 225, 210))
        d.rectangle([x0, y1 - 16, x1, y1], fill=(30, 90, 140))
        for wx in range(4, w, 22):
            d.line([(x0 + wx, y1 - 8), (x0 + wx + 12, y1 - 8)], fill=(180, 210, 235), width=2)
        d.polygon([(x0 + 60, y0 + 18), (x0 + 120, y0 + 18), (x0 + 132, y0 + 26), (x0 + 60, y0 + 26)],
                  fill=(120, 130, 140))
        d.polygon([(x0 + 96, y0 + 8), (x0 + 104, y0 + 8), (x0 + 102, y0 + 18), (x0 + 96, y0 + 18)],
                  fill=(120, 130, 140))
        d.polygon([(x0 + 60, y0 + 22), (x0 + 76, y0 + 30), (x0 + 60, y0 + 30)], fill=(120, 130, 140))

HERO_SCENES = {1: scene_kyiv, 2: scene_forthood, 3: scene_rekodiq}

# ---------------------------------------------------------------- world map
def draw_map(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 232, 242), outline=(150, 170, 185))
    # stylised landmasses (rough polygons, tan)
    land = (226, 214, 178)
    d.polygon([(x0 + 8, y0 + 30), (x0 + 30, y0 + 12), (x0 + 52, y0 + 22), (x0 + 58, y0 + 44),
               (x0 + 40, y0 + 66), (x0 + 22, y0 + 78), (x0 + 10, y0 + 58)], fill=land)  # N America
    d.polygon([(x0 + 34, y0 + 82), (x0 + 52, y0 + 78), (x0 + 58, y0 + 96), (x0 + 44, y0 + 112),
               (x0 + 34, y0 + 100)], fill=land)  # S America
    d.polygon([(x0 + 150, y0 + 14), (x0 + 190, y0 + 8), (x0 + 205, y0 + 22), (x0 + 195, y0 + 40),
               (x0 + 168, y0 + 38), (x0 + 152, y0 + 28)], fill=land)  # Europe
    d.polygon([(x0 + 168, y0 + 42), (x0 + 200, y0 + 44), (x0 + 210, y0 + 66), (x0 + 198, y0 + 92),
               (x0 + 182, y0 + 96), (x0 + 170, y0 + 70)], fill=land)  # Africa
    d.polygon([(x0 + 208, y0 + 10), (x0 + 280, y0 + 6), (x0 + 310, y0 + 26), (x0 + 300, y0 + 52),
               (x0 + 262, y0 + 60), (x0 + 230, y0 + 44), (x0 + 212, y0 + 30)], fill=land)  # Asia
    d.polygon([(x0 + 288, y0 + 92), (x0 + 312, y0 + 90), (x0 + 316, y0 + 104), (x0 + 296, y0 + 110)],
              fill=land)  # Australia
    pins = {1: (0.585, 0.20), 2: (0.13, 0.38), 3: (0.72, 0.42), 4: (0.52, 0.55),
            5: (0.595, 0.34), 6: (0.62, 0.56), 7: (0.675, 0.45), 8: (0.185, 0.62),
            9: (0.695, 0.52), 10: (0.50, 0.14), 11: (0.545, 0.26), 12: (0.73, 0.42),
            13: (0.65, 0.38)}
    f = F("b", 8)
    for n, (fx, fy) in pins.items():
        px, py = x0 + int(fx * w), y0 + int(fy * h)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
        t = str(n)
        d.text((px - d.textlength(t, font=f) / 2, py - 5), t, font=f, fill=(255, 255, 255))
    return pins

# ---------------------------------------------------------------- layout
MX = 20                      # side margin
CW = W - 2 * MX              # 984 content width
y = 0

# --- kicker band
d.rectangle([0, 0, W, 22], fill=NAVY)
d.text((MX, 5), "THE WORLD IN ONE DAY  ·  EVERY STORY HAPPENED OR WAS FIRST REPORTED ON SAT 5 DEC 2026  ·  TIMES UTC",
       font=F("b", 11), fill=GOLD_L)
y = 26

# --- masthead: giant serif date LEADS, then title line with 2026
date_font = F("sb", 104)
date_text = "Saturday 5 December"
dw = d.textlength(date_text, font=date_font)
date_x = MX + (CW - dw) / 2
d.text((date_x, y), date_text, font=date_font, fill=INK)
# measure: rendered date line bbox height -> pt at 96 dpi
bbox = d.textbbox((date_x, y), date_text, font=date_font)
date_line_h_px = bbox[3] - bbox[1]
date_line_pt = date_line_h_px * 72 / 96
y = y + 100
d.text((MX, y), "2026", font=F("sb", 34), fill=RED)
sub = "—  THE WORLD IN ONE PICTURE  ·  Russian strikes kill 12  ·  Fort Hood gunman executed  ·  Reko Diq mine siege ends"
d.text((MX + 92, y + 8), sub, font=F("si", 17), fill=RED)
y += 36

# --- stats strip
y += 4
d.rectangle([0, y, W, y + 38], fill=CREAM, outline=(200, 190, 160))
d.text((MX, y + 11), "SATURDAY\nIN NUMBERS", font=F("b", 10), fill=RED)
sw = (CW - 110) / 6
for i, (num, lab) in enumerate(STATS):
    x = MX + 110 + i * sw
    d.text((x + 4, y + 2), num, font=F("sb", 24), fill=RED)
    text_block(x + 4, y + 26, wrap(lab, F("n", 9), sw - 8), F("n", 9), fill=GREY,
               leading=10, max_lines=1)
    if i:
        d.line([(x, y + 4), (x, y + 34)], fill=(200, 190, 160), width=1)
y += 40

# --- UTC timeline strip
d.rectangle([0, y, W, y + 22], fill=NAVY)
d.text((MX, y + 6), "THE DAY IN UTC", font=F("b", 11), fill=GOLD_L)
tw = (CW - 130) / 6
for i, (t, ev) in enumerate(TIMELINE):
    x = MX + 130 + i * tw
    d.ellipse([x, y + 8, x + 8, y + 16], fill=GOLD_L, outline=(255, 255, 255), width=1)
    d.text((x + 11, y + 2), t, font=F("b", 11), fill=(255, 255, 255))
    d.text((x + 11, y + 12), ev, font=F("n", 8), fill=(200, 210, 225))
y += 24

# --- heroes: 3 columns
HY, HH = y, 226
hw = int((CW - 16) / 3)
for i, (n, region, field, head, body, why, src, tag, ban) in enumerate(HEROES):
    x = MX + i * (hw + 8)
    d.rectangle([x, HY, x + hw, HY + HH], outline=(180, 180, 180), width=1)
    HERO_SCENES[n]((x, HY, x + hw, HY + 86))
    banner(x, HY + 68, 132, ban)
    num_badge(x + 6, HY + 6, n)
    yy = HY + 92
    d.text((x + 6, yy), "%s · %s" % (region, field), font=F("b", 11), fill=RED)
    yy += 15
    yy = text_block(x + 6, yy, wrap(head, F("sb", 17), hw - 12), F("sb", 17),
                    leading=19, max_lines=3)
    yy = text_block(x + 6, yy + 2, wrap(body, F("n", 11), hw - 12), F("n", 11),
                    leading=12, max_lines=3)
    yy = text_block(x + 6, yy + 3,
                    wrap("WHY IT MATTERS: " + why, F("n", 10), hw - 12), F("n", 10),
                    fill=(30, 90, 50), leading=11, max_lines=2)
    d.text((x + 6, HY + HH - 14), src, font=F("n", 10), fill=GREY)
    tag_chip(x + hw - 6, HY + HH - 15, tag)
y = HY + HH + 4

# --- smalls: 2 rows x 5
SY, SH = y, 116
swd = int((CW - 32) / 5)
for i, (n, region, field, head, body, src, tag, ban) in enumerate(SMALLS):
    r, c = divmod(i, 5)
    x = MX + c * (swd + 8)
    yy0 = SY + r * (SH + 6)
    d.rectangle([x, yy0, x + swd, yy0 + SH], outline=(180, 180, 180), width=1)
    scene_small(n, (x, yy0, x + swd, yy0 + 40))
    banner(x, yy0 + 22, 108, ban)
    num_badge(x + 4, yy0 + 4, n, r=9)
    yy = yy0 + 43
    d.text((x + 5, yy), "%s · %s" % (region, field), font=F("b", 9), fill=RED)
    yy += 12
    yy = text_block(x + 5, yy, wrap(head, F("sb", 13), swd - 10), F("sb", 13),
                    leading=13, max_lines=2)
    yy = text_block(x + 5, yy + 1, wrap(body, F("n", 10), swd - 10), F("n", 10),
                    leading=11, max_lines=2)
    d.text((x + 5, yy0 + SH - 11), src, font=F("n", 9), fill=GREY)
    tag_chip(x + swd - 5, yy0 + SH - 12, tag)
y = SY + 2 * SH + 4

# --- section headers
d.text((MX, y), "WHERE IT HAPPENED · PINS 1–13 · 6 CONTINENTS", font=F("b", 11), fill=NAVY)
d.text((MX + 360, y), "ALSO ON SATURDAY 5 DECEMBER  —  28 MORE STORIES, ALL SOURCED",
       font=F("b", 11), fill=NAVY)
y += 16

# --- map (left) + briefs (right, 2 cols x 14 rows)
MAPW, MAPH = 330, 150
map_y = y
draw_map(MX, map_y, MAPW, MAPH)
# region tabs under map
ty = map_y + MAPH + 8
d.text((MX, ty), "41 STORIES · 6 CONTINENTS", font=F("b", 11), fill=RED)
ty += 16
for ri, (rn, rc) in enumerate(REGIONS):
    rx = MX + (ri % 4) * 84
    ry = ty + (ri // 4) * 20
    d.rectangle([rx, ry, rx + 80, ry + 16], fill=NAVY)
    d.text((rx + 5, ry + 3), "%s %d" % (rn, rc), font=F("b", 8), fill=(255, 255, 255))
# briefs
bx0 = MX + 360
bw2 = int((W - MX - bx0 - 6) / 2)
for i, (n, region, lead, src, btag) in enumerate(BRIEFS):
    c, r = divmod(i, 14)
    x = bx0 + c * (bw2 + 6)
    yy = map_y + r * 15
    f_b, f_n = F("b", 10), F("n", 10)
    prefix = "%d %s — " % (n, region)
    # fit lead into column
    lead_txt = lead
    while d.textlength(prefix + lead_txt + " · " + src, font=f_n) > bw2 - 4 and " " in lead_txt:
        lead_txt = lead_txt.rsplit(" ", 1)[0] + "…"
    d.text((x, yy), prefix, font=f_b, fill=RED)
    px = x + d.textlength(prefix, font=f_b)
    d.text((px, yy), lead_txt, font=f_n, fill=INK)
    sx = px + d.textlength(lead_txt, font=f_n)
    d.text((sx + 3, yy), "· " + src, font=f_n, fill=GREY)
    if btag:
        d.text((x + bw2 - 34, yy), btag, font=f_b, fill=PURPLE)
y = map_y + 14 * 15 + 6

# --- DATE CHECK footer
d.rectangle([MX, y, W - MX, y + 46], outline=RED, width=2)
d.text((MX + 8, y + 4), "DATE CHECK", font=F("b", 11), fill=(255, 255, 255))
d.rectangle([MX + 8, y + 4, MX + 8 + d.textlength("DATE CHECK", font=F("b", 11)) + 10, y + 19],
            fill=RED)
d.text((MX + 13, y + 5), "DATE CHECK", font=F("b", 11), fill=(255, 255, 255))
dc_lines = wrap(DATE_CHECK.split(":", 1)[1].strip(), F("n", 10), CW - 16)
text_block(MX + 8, y + 21, dc_lines, F("n", 10), leading=12, max_lines=2)
y += 50

# --- HOW SURE legend + footer
lx = MX
d.text((lx, y), "HOW SURE:", font=F("b", 10), fill=INK)
lx += d.textlength("HOW SURE: ", font=F("b", 10))
for tag, desc in [("CONFIRMED", "2+ outlets"), ("OFFICIAL", "govt / agency"),
                  ("REPORTED", "one outlet"), ("CLAIM", "unverified")]:
    f = F("b", 9)
    twd = d.textlength(tag, font=f) + 8
    d.rounded_rectangle([lx, y, lx + twd, y + 13], radius=3, fill=TAGC[tag])
    d.text((lx + 4, y + 2), tag, font=f, fill=(255, 255, 255))
    lx += twd + 4
    d.text((lx, y + 1), desc, font=F("n", 9), fill=GREY)
    lx += d.textlength(desc, font=F("n", 9)) + 12
d.text((MX, y + 15), "Compiled 6 Dec 2026 from reports filed after 5 Dec ended in every time zone. "
                     "All scenes drawn, not photos. 41 stories · 13 drawn scenes · 6 continents.",
       font=F("n", 9), fill=GREY)
y += 28

img.save(OUT)
print("saved", OUT)
print("date: type 104px Liberation Serif Bold; width %.0fpx; line height %dpx = %.1fpt @96dpi"
      % (dw, date_line_h_px, date_line_pt))
print("date block (masthead, 2 lines): 136px = %.1fpt @96dpi" % (136 * 72 / 96))
print("stories: %d = %d heroes + %d smalls + %d briefs"
      % (len(HEROES) + len(SMALLS) + len(BRIEFS), len(HEROES), len(SMALLS), len(BRIEFS)))
print("regions:", REGIONS, "total", sum(c for _, c in REGIONS))
print("warnings:", len(WARN))
for w_ in WARN:
    print(" -", w_)
print("final y:", y, "of", H)
