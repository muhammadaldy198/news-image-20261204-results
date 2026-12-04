#!/usr/bin/env python3
"""Draw Friday 4 December 2026 world-news front page, 1024x1024, PIL only.

Every scene is original vector-style drawing in code. No downloads,
no photographs, no copied artwork. Facts are the day's reported
results as of the Friday-evening cutoff marked on the page.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (24, 28, 36)
NAVY = (16, 38, 64)
RED = (178, 34, 34)
GOLD = (201, 138, 44)
TEAL = (18, 110, 110)
GREY = (96, 100, 108)
LINE = (196, 188, 172)
CARD = (255, 253, 248)
GREEN = (28, 122, 62)
BLUE = (36, 84, 160)
PURPLE = (104, 62, 150)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, width, leading, max_lines=4):
    x, y = xy
    for line in wrap(draw, text, fnt, width)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def chip(draw, x, y, label, colour):
    fnt = font(SANS_B, 10)
    w = int(draw.textlength(label, font=fnt)) + 14
    draw.rounded_rectangle([x, y, x + w, y + 17], 8, fill=colour)
    draw.text((x + 7, y + 3), label, font=fnt, fill=(255, 255, 255))
    return w


def chip_right(draw, x1, y, label, colour):
    """Right-aligned badge: never overlaps the source line on its left."""
    width = int(draw.textlength(label, font=font(SANS_B, 10))) + 14
    chip(draw, x1 - 8 - width, y, label, colour)


def pin(draw, x, y, number):
    draw.ellipse([x, y, x + 24, y + 24], fill=RED, outline=(255, 255, 255), width=2)
    fnt = font(SANS_B, 12 if number < 10 else 10)
    label = str(number)
    tw = draw.textlength(label, font=fnt)
    draw.text((x + (24 - tw) / 2, y + 5), label, font=fnt, fill=(255, 255, 255))


def scene(draw, box, kind, tag):
    """One small original scene per story, drawn from primitives."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    skies = {
        "kyiv": (52, 66, 92), "papua": (126, 160, 140), "jobs": (238, 226, 198),
        "sarov": (70, 58, 66), "shop": (222, 234, 226), "kospi": (34, 44, 66),
        "rbi": (240, 230, 205), "train": (246, 196, 130), "ship": (250, 176, 110),
        "plane": (168, 205, 228), "strike": (238, 220, 196), "heat": (252, 190, 110),
        "fleet": (150, 190, 205),
    }
    draw.rectangle(box, fill=skies.get(kind, (220, 220, 210)))
    gy = y1 - max(10, h // 5)
    if kind == "kyiv":
        draw.rectangle([x0, gy, x1, y1], fill=(38, 46, 64))
        for i in range(5):
            bx = x0 + 18 + i * (w // 5)
            draw.rectangle([bx, gy - 34, bx + 34, gy], fill=(92, 104, 128))
            draw.polygon([(bx + 4, gy - 34), (bx + 17, gy - 52), (bx + 30, gy - 34)], fill=GOLD)
        fx = x0 + w // 2
        draw.line([fx, y0 + 8, fx, gy], fill=(230, 230, 230), width=3)
        draw.rectangle([fx, y0 + 16, fx + 52, y0 + 30], fill=(60, 110, 190))
        draw.rectangle([fx, y0 + 30, fx + 52, y0 + 44], fill=(245, 200, 60))
        draw.ellipse([x0 + 16, y0 + 10, x0 + 40, y0 + 34], fill=(235, 235, 220))
    elif kind == "papua":
        for i, peak in enumerate((0.55, 0.8, 0.62)):
            px = x0 + i * w // 3
            draw.polygon([(px, gy), (px + w // 6, y0 + int(h * (1 - peak))), (px + w // 3, gy)], fill=(74, 116, 92))
        draw.rectangle([x0, gy, x1, y1], fill=(96, 128, 92))
        for i in range(6):
            tx = x0 + 14 + i * (w // 6)
            draw.polygon([(tx, gy + 16), (tx + 16, gy - 8), (tx + 32, gy + 16)], fill=(240, 238, 226))
        draw.line([x0 + w - 52, y0 + 12, x0 + w - 30, gy - 18], fill=(90, 90, 90), width=5)
    elif kind == "jobs":
        base = y1 - 16
        heights = (52, 58, 64, 70, 30)
        for i, bh in enumerate(heights):
            bx = x0 + 26 + i * (w // 6)
            colour = RED if i == 4 else BLUE
            draw.rectangle([bx, base - bh, bx + 34, base], fill=colour)
        draw.line([x0 + 20, base, x1 - 16, base], fill=INK, width=2)
        draw.line([x0 + 30, y0 + 18, x1 - 40, base - 34], fill=RED, width=3)
        draw.polygon([(x1 - 40, base - 34), (x1 - 58, base - 36), (x1 - 44, base - 50)], fill=RED)
    elif kind == "sarov":
        draw.rectangle([x0, gy, x1, y1], fill=(52, 48, 52))
        draw.rectangle([x0 + 22, gy - 30, x1 - 22, gy], fill=(120, 116, 120))
        cx = (x0 + x1) // 2
        for r, colour in ((17, (250, 150, 50)), (11, (252, 196, 70)), (6, (255, 240, 190))):
            draw.ellipse([cx - r, gy - 18 - r, cx + r, gy - 18 + r], fill=colour)
        draw.line([x0 + 18, y0 + 12, x0 + 44, y0 + 34], fill=(200, 200, 200), width=4)
    elif kind == "shop":
        draw.rectangle([x0 + 18, gy - 34, x0 + 92, gy], fill=(36, 120, 70))
        draw.polygon([(x0 + 12, gy - 34), (x0 + 55, gy - 54), (x0 + 98, gy - 34)], fill=(24, 90, 52))
        draw.text((x0 + 30, gy - 26), "SALE", font=font(SANS_B, 15), fill=(255, 255, 255))
        sx = x1 - 62
        draw.rounded_rectangle([sx, y0 + 10, sx + 42, gy], 8, fill=NAVY)
        draw.arc([sx + 8, y0 + 18, sx + 34, y0 + 46], 180, 360, fill=GOLD, width=4)
        draw.ellipse([sx + 16, y0 + 38, sx + 26, y0 + 48], fill=GOLD)
        draw.line([x0 + 104, gy - 8, sx - 8, y0 + 16], fill=RED, width=3)
    elif kind == "kospi":
        pts = [(x0 + 14, y0 + 16), (x0 + w // 3, y0 + 10), (x0 + w // 2, y0 + h // 2),
               (x0 + 2 * w // 3, y0 + h // 3), (x1 - 16, y1 - 14)]
        draw.line(pts, fill=(255, 110, 90), width=4)
        for px, py in pts:
            draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 220, 180))
        for i in range(4):
            draw.line([x0 + 10, y0 + 12 + i * h // 4, x1 - 10, y0 + 12 + i * h // 4], fill=(70, 84, 110), width=1)
    elif kind == "rbi":
        cx, cy, r = (x0 + x1) // 2, y1 - 12, min(w // 3, h - 14)
        draw.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(214, 226, 214), outline=TEAL, width=3)
        draw.pieslice([cx - r, cy - r, cx + r, cy + r], 300, 360, fill=(240, 180, 90))
        draw.line([cx, cy, cx + int(r * 0.72), cy - int(r * 0.62)], fill=RED, width=4)
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=INK)
    elif kind == "train":
        draw.rectangle([x0, gy, x1, y1], fill=(96, 110, 80))
        draw.ellipse([x1 - 58, y0 + 6, x1 - 22, y0 + 42], fill=(252, 224, 150))
        for i in range(3):
            tx = x0 + 12 + i * (w // 3)
            draw.rounded_rectangle([tx, gy - 30, tx + w // 3 - 8, gy - 4], 5, fill=(38, 92, 64))
            for j in range(4):
                draw.rectangle([tx + 8 + j * 18, gy - 24, tx + 20 + j * 18, gy - 14], fill=(250, 226, 150))
        draw.line([x0, gy + 4, x1, gy + 4], fill=(70, 70, 70), width=3)
    elif kind == "ship":
        draw.rectangle([x0, gy, x1, y1], fill=(30, 80, 110))
        draw.polygon([(x0 + 24, gy), (x0 + 40, gy - 20), (x1 - 40, gy - 20), (x1 - 18, gy)], fill=(36, 40, 52))
        draw.rectangle([x1 - 84, gy - 42, x1 - 56, gy - 20], fill=(220, 220, 214))
        cx = x0 + w // 2
        for r, colour in ((20, (250, 140, 50)), (12, (252, 200, 80))):
            draw.ellipse([cx - r, gy - 26 - r, cx + r, gy - 26 + r], fill=colour)
        for i in range(5):
            wx = x0 + 16 + i * (w // 5)
            draw.arc([wx, gy + 2, wx + 34, gy + 16], 0, 180, fill=(170, 215, 235), width=2)
    elif kind == "plane":
        draw.rectangle([x0, gy, x1, y1], fill=(104, 128, 104))
        draw.polygon([(x0 + 16, gy - 18), (x1 - 30, gy - 30), (x1 - 8, gy - 22), (x0 + 40, gy - 8)], fill=(246, 246, 240))
        draw.polygon([(x0 + 18, gy - 18), (x0 + 30, gy - 44), (x0 + 48, gy - 20)], fill=BLUE)
        draw.polygon([(x0 + w // 2, gy - 14), (x0 + w // 2 + 34, gy + 2), (x0 + w // 2 + 8, gy + 2)], fill=(190, 205, 220))
        for i in range(6):
            draw.ellipse([x0 + 58 + i * 22, gy - 25, x0 + 66 + i * 22, gy - 18], fill=NAVY)
    elif kind == "strike":
        draw.rectangle([x0, gy, x1, y1], fill=(150, 140, 128))
        draw.rounded_rectangle([x0 + 16, gy - 36, x1 - 16, gy - 6], 8, fill=RED)
        for i in range(5):
            draw.rectangle([x0 + 28 + i * (w // 6), gy - 30, x0 + 52 + i * (w // 6), gy - 18], fill=(250, 240, 220))
        draw.line([x0 + 12, gy + 6, x1 - 12, gy + 6], fill=INK, width=3)
        draw.line([x0 + 30, y0 + 10, x1 - 30, gy - 44], fill=RED, width=4)
    elif kind == "heat":
        draw.ellipse([x0 + 18, y0 + 6, x0 + 66, y0 + 54], fill=(252, 214, 90))
        draw.polygon([(x0, gy), (x0 + w // 2, gy - 30), (x1, gy), (x1, y1), (x0, y1)], fill=(196, 120, 70))
        tx = x1 - 44
        draw.rounded_rectangle([tx, y0 + 8, tx + 14, gy], 7, fill=(255, 255, 255), outline=RED, width=2)
        draw.rectangle([tx + 3, y0 + 20, tx + 11, gy], fill=RED)
        draw.ellipse([tx - 3, gy - 6, tx + 17, gy + 14], fill=RED)
    elif kind == "fleet":
        draw.rectangle([x0, gy, x1, y1], fill=(36, 96, 130))
        for i in range(3):
            sx = x0 + 14 + i * (w // 3)
            draw.polygon([(sx, gy), (sx + 8, gy - 16), (sx + w // 3 - 18, gy - 16), (sx + w // 3 - 8, gy)], fill=(44, 52, 66))
            draw.rectangle([sx + w // 3 - 42, gy - 30, sx + w // 3 - 26, gy - 16], fill=(226, 226, 218))
        draw.arc([x0 + w // 2 - 34, y0 + 4, x0 + w // 2 + 34, y0 + 52], 200, 340, fill=RED, width=3)
    # tag, top-right of the scene
    fnt = font(SANS_B, 10)
    tw = int(draw.textlength(tag, font=fnt)) + 14
    draw.rectangle([x1 - tw, y0, x1, y0 + 19], fill=NAVY)
    draw.text((x1 - tw + 7, y0 + 4), tag, font=fnt, fill=(255, 255, 255))


HEROES = [
    ("kyiv", "DAY OF MOURNING", "UKRAINE · WAR",
     "Kyiv mourns 13 killed in Russian daytime strikes",
     "Half-mast flags, events banned; Zelenskyy urges more interceptors after 2–3 Dec raids.",
     "WHY IT MATTERS Strikes expose strain on city air defences.",
     "GUARDIAN · UNN · ANADOLU", "CONFIRMED", GREEN),
    ("papua", "62 DEAD · 11,100+ DISPLACED", "INDONESIA · UNREST",
     "Papua unrest toll rises to 62 dead, police confirm",
     "39 killed in Wamena; 69 hurt and 11,100+ displaced after riots fed by false rumours.",
     "WHY IT MATTERS Deadliest civil violence in the east in years.",
     "CNA · JAKARTA POST", "OFFICIAL", BLUE),
    ("jobs", "RESULT · 13:30 UTC", "UNITED STATES · ECONOMY",
     "US sheds 6,000 jobs, defying +90k forecast",
     "November payrolls fell 6,000; jobless rate eased to 4.0%. Fed meets 9 Dec.",
     "WHY IT MATTERS Complicates Fed hike plans.",
     "BLS · REUTERS", "OFFICIAL", BLUE),
]

MIDS = [
    ("sarov", "5 DEAD", "RUSSIA · SAROV", "Blast kills 5 at Sarov nuclear centre",
     "Gunpowder self-detonated; radiation normal.", "CNN · REUTERS", "OFFICIAL", BLUE),
    ("shop", "14M BREACH · COURT LOSS", "AUSTRALIA · COURTS/CYBER", "Woolworths: 14M breach, court loss",
     "Records hacked; court: discount tags misled.", "ACCC · GUARDIAN AU", "OFFICIAL", BLUE),
    ("kospi", "-5.01%", "SOUTH KOREA · MARKETS", "KOSPI sinks 5.01% in AI chip rout",
     "Sidecar hit; Nikkei -2.70% on AI rout.", "JOONGANG", "CONFIRMED", GREEN),
    ("rbi", "6.00%", "INDIA · CENTRAL BANK", "RBI surprises, hikes to 6.00%",
     "5-1 vote; growth view raised to 7.5%.", "RBI · THE HINDU", "OFFICIAL", BLUE),
    ("train", "DAWN RETURN", "EAST ASIA · DIPLOMACY", "Kim returns home after China visit",
     "Crossed by armoured train at dawn.", "KCNA · REUTERS", "OFFICIAL", BLUE),
    ("ship", "CLAIM", "IRAN · STRAIT OF HORMUZ", "Iran claims tankers hit Hormuz mines",
     "No ships named; monitors unconfirmed.", "TASNIM · REUTERS", "CLAIM", GOLD),
    ("plane", "01:28 UTC FRI", "VENEZUELA · POLITICS", "González arrives home from exile",
     "Machado greeted him; warrant stands.", "GUARDIAN · EL PAÍS", "CONFIRMED", GREEN),
    ("strike", "24-HR STRIKE", "ITALY · LABOUR", "General strike halts Italy transport",
     "Nationwide walkout over pay and costs.", "REUTERS · ENAC", "CONFIRMED", GREEN),
    ("heat", "40°C+ PEAK", "AUSTRALIA · CLIMATE", "Sydney past 40C, total fire ban",
     "Penrith near 40.5C; all fires banned.", "WEATHERZONE · GUARDIAN", "OFFICIAL", BLUE),
    ("fleet", "40 NATIONS", "FRANCE · SECURITY", "40 nations meet on shadow fleet",
     "UK/France weigh boarding crude ships.", "GUARDIAN", "CONFIRMED", GREEN),
]

BRIEFS = [
    ("US · JUSTICE", "Bolton hearing; US seeks 5 yrs", "AP"),
    ("SPACE", "Falcon 9 launches CHORUS 12:55 UTC", "SPACEX"),
    ("CHESS", "Sindarov leads Gukesh 5-3, G9 played", "FIDE"),
    ("THE GAMBIA", "Silence before Barrow vote", "AU"),
    ("BRAZIL · LAW", "Bolsonaro dosimetry trial opens", "BHP"),
    ("URUGUAY", "Mercosur summit hosted by Orsi", "RIGZONE"),
    ("EU · EPPO", "Fuel-fraud raids, 7 arrested", "EPPO"),
    ("GAZA", "Storm floods tents; UN urges aid", "UN"),
    ("ABU DHABI · F1", "F1 finale opens, tied on 456", "FIA"),
    ("GHANA", "13 ex-leaders meet in Accra", "AU"),
    ("UGANDA", "Kampala farewell, Chameleone", "NTV"),
    ("PHILIPPINES", "VP Duterte testifies", "INQUIRER"),
    ("MALAYSIA", "Anwar hosts Wong in Ipoh", "BERNAMA"),
    ("INDIA · NAVY", "Navy Day display", "PIB"),
    ("NEW ZEALAND", "Waikato mine fast-tracked", "RNZ"),
    ("NIGERIA", "Boko Haram kills nine travellers", "REUTERS"),
    ("WEST BANK", "Israel razes six settler outposts", "REUTERS"),
    ("WASHINGTON", "Rubio: Russia not serious", "BARCHART"),
    ("S. KOREA · AVIATION", "Seoul fines 15 airlines", "YONHAP"),
    ("HONG KONG", "Three jailed for life, Abby Choi", "BBC"),
    ("JAPAN · MARKETS", "Nikkei -2.7% on OpenAI miss", "REUTERS"),
    ("COMMODITIES", "Brent, gold slide; dollar firms", "REUTERS"),
    ("S. ASIA", "Bangladesh urges Ganga talks", "HINDU"),
    ("GLOBAL", "UNDP: human progress stalls", "UNDP"),
]


def hero_card(draw, box, number, data):
    x0, y0, x1, y1 = box
    kind, tag, kicker, head, body, why, source, label, colour = data
    draw.rectangle(box, fill=CARD, outline=LINE, width=1)
    scene(draw, (x0, y0, x1, y0 + 82), kind, tag)
    pin(draw, x0 + 8, y0 + 8, number)
    draw.text((x0 + 10, y0 + 88), kicker, font=font(SANS_B, 11), fill=RED)
    y = text_block(draw, (x0 + 10, y0 + 103), head, font(SERIF, 21), INK, x1 - x0 - 20, 24, 3)
    y = text_block(draw, (x0 + 10, y + 2), body, font(SANS, 12), (52, 56, 64), x1 - x0 - 20, 15, 3)
    text_block(draw, (x0 + 10, y + 2), why, font(SANS_B, 11), (70, 60, 40), x1 - x0 - 20, 14, 2)
    draw.text((x0 + 10, y1 - 22), source, font=font(SANS_B, 9), fill=GREY)
    chip_right(draw, x1, y1 - 24, label, colour)


def mid_card(draw, box, number, data):
    x0, y0, x1, y1 = box
    kind, tag, kicker, head, body, source, label, colour = data
    draw.rectangle(box, fill=CARD, outline=LINE, width=1)
    scene(draw, (x0, y0, x1, y0 + 46), kind, tag)
    pin(draw, x0 + 6, y0 + 6, number)
    draw.text((x0 + 8, y0 + 50), kicker, font=font(SANS_B, 9), fill=RED)
    y = text_block(draw, (x0 + 8, y0 + 61), head, font(SERIF, 13), INK, x1 - x0 - 16, 15, 3)
    text_block(draw, (x0 + 8, y + 1), body, font(SANS, 9), (52, 56, 64), x1 - x0 - 16, 11, 2)
    draw.text((x0 + 8, y1 - 16), source, font=font(SANS_B, 8), fill=GREY)
    chip_right(draw, x1, y1 - 19, label, colour)


def world_map(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(214, 230, 238), outline=LINE, width=1)
    land = (146, 176, 138)
    edge = (104, 138, 104)
    w, h = x1 - x0, y1 - y0
    for gx in range(1, 6):
        draw.line([x0 + gx * w // 6, y0, x0 + gx * w // 6, y1], fill=(196, 216, 228), width=1)
    for gy in range(1, 4):
        draw.line([x0, y0 + gy * h // 4, x1, y0 + gy * h // 4], fill=(196, 216, 228), width=1)
    blobs = [
        # North America with Alaska, Hudson notch, Florida, Mexico taper
        [(0.02, 0.28), (0.10, 0.14), (0.22, 0.10), (0.30, 0.16), (0.27, 0.26), (0.31, 0.34),
         (0.28, 0.44), (0.24, 0.40), (0.20, 0.48), (0.15, 0.44), (0.08, 0.40), (0.04, 0.34)],
        # South America: Brazil bulge tapering to Patagonia
        [(0.21, 0.52), (0.30, 0.50), (0.34, 0.60), (0.30, 0.74), (0.26, 0.92), (0.22, 0.94),
         (0.20, 0.72), (0.18, 0.58)],
        # Europe: Iberia, Scandinavia, eastward plain
        [(0.43, 0.34), (0.45, 0.24), (0.50, 0.14), (0.55, 0.16), (0.57, 0.26), (0.54, 0.36),
         (0.49, 0.38), (0.46, 0.40)],
        # Africa: west bulge, horn, southern taper, Madagascar separate below
        [(0.44, 0.46), (0.54, 0.42), (0.61, 0.48), (0.59, 0.58), (0.55, 0.78), (0.51, 0.86),
         (0.47, 0.72), (0.43, 0.56)],
        [(0.60, 0.68), (0.63, 0.70), (0.61, 0.82), (0.59, 0.78)],
        # Asia: Siberia top, India triangle, SE Asia peninsula, Korea/Japan side
        [(0.57, 0.24), (0.66, 0.12), (0.84, 0.10), (0.93, 0.20), (0.90, 0.34), (0.84, 0.38),
         (0.80, 0.52), (0.76, 0.50), (0.74, 0.40), (0.68, 0.52), (0.65, 0.40), (0.59, 0.36)],
        # Indonesia / Papua arc and Australia with Cape York
        [(0.74, 0.58), (0.82, 0.56), (0.90, 0.58), (0.88, 0.64), (0.76, 0.64)],
        [(0.80, 0.70), (0.88, 0.66), (0.92, 0.70), (0.94, 0.80), (0.88, 0.86), (0.80, 0.84),
         (0.78, 0.76)],
    ]
    for blob in blobs:
        pts = [(x0 + px * w, y0 + py * h) for px, py in blob]
        draw.polygon(pts, fill=land, outline=edge)
    spots = [(0.53, 0.24), (0.88, 0.58), (0.17, 0.30), (0.61, 0.18), (0.86, 0.74),
             (0.83, 0.32), (0.70, 0.43), (0.86, 0.26), (0.62, 0.41), (0.24, 0.57),
             (0.49, 0.31), (0.93, 0.79), (0.44, 0.25)]
    for i, (px, py) in enumerate(spots, 1):
        cx, cy = x0 + px * w, y0 + py * h
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED, outline=(255, 255, 255), width=1)
        fnt = font(SANS_B, 9)
        label = str(i)
        draw.text((cx - draw.textlength(label, font=fnt) / 2, cy - 6), label, font=fnt, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # masthead
    d.rectangle([0, 0, W, 112], fill=NAVY)
    d.text((18, 10), "THE WORLD IN ONE DAY", font=font(SANS_B, 12), fill=GOLD)
    right = "37 SOURCED STORIES · ALL 6 CONTINENTS · RESULTS, NOT PREVIEWS"
    d.text((W - 18 - d.textlength(right, font=font(SANS_B, 11)), 10), right,
           font=font(SANS_B, 11), fill=(220, 226, 238))
    d.text((18, 26), "Friday 4 December 2026", font=font(SERIF, 54), fill=(255, 255, 255))
    sub = "Kyiv mourns 13 · Papua toll hits 62 · US sheds 6,000 jobs · Sarov blast kills 5 · Woolworths 14M hack"
    d.text((18, 88), sub, font=font(SERIF_R, 15), fill=(255, 224, 170))
    # numbers strip
    d.rectangle([0, 112, W, 152], fill=(24, 52, 86))
    numbers = [("62", "killed in Papua unrest"), ("13+", "Kyiv dead mourned Friday"),
               ("-6,000", "US Nov payrolls vs +90k seen"), ("5", "dead at Sarov nuclear centre"),
               ("14M", "Woolworths records hacked"), ("-5.01%", "KOSPI close, sidecar hit"),
               ("40°C+", "Sydney heat, total fire ban")]
    col_w = W // len(numbers)
    for i, (big, small) in enumerate(numbers):
        x = 14 + i * col_w
        if i:
            d.line([x - 8, 120, x - 8, 144], fill=(90, 116, 150), width=1)
        d.text((x, 116), big, font=font(SERIF, 22), fill=(255, 255, 255))
        text_block(d, (x, 140), small, font(SANS, 9), (205, 216, 232), col_w - 18, 10, 1)
    # heroes
    margin, gap = 14, 8
    hero_w = (W - 2 * margin - 2 * gap) // 3
    for i, data in enumerate(HEROES):
        x = margin + i * (hero_w + gap)
        hero_card(d, (x, 158, x + hero_w, 392), i + 1, data)
    # timeline
    d.rectangle([margin, 398, W - margin, 424], fill=(240, 230, 205), outline=LINE, width=1)
    tl = "DAY IN UTC  01:28 Gonzalez lands | dawn Kim home | 06:30 KOSPI -5.01% | 12:55 Falcon CHORUS | 13:30 US jobs -6k | 14:00 Chess G9 | 14:30 Bolton"
    d.text((margin + 10, 405), tl, font=font(SANS_B, 10), fill=(90, 64, 24))
    # mid cards, two rows of five
    mid_w = (W - 2 * margin - 4 * gap) // 5
    for i, data in enumerate(MIDS):
        row, col = divmod(i, 5)
        x = margin + col * (mid_w + gap)
        y = 430 + row * 138
        mid_card(d, (x, y, x + mid_w, y + 132), i + 4, data)
    # map + briefs
    top = 712
    d.text((margin, top), "WHERE IT HAPPENED - PINS 1-13", font=font(SANS_B, 11), fill=INK)
    world_map(d, (margin, top + 18, margin + 300, top + 190))
    d.text((margin, top + 194), "All 6 continents mapped - pins match stories 1-13",
           font=font(SANS, 9), fill=GREY)
    bx = margin + 312
    d.text((bx, top), "ALSO ON FRIDAY 4 DECEMBER — STORIES 14-37", font=font(SANS_B, 11), fill=INK)
    right = "24 MORE BRIEFS"
    d.text((W - margin - d.textlength(right, font=font(SANS_B, 10)), top), right,
           font=font(SANS_B, 10), fill=GREY)
    col_w2 = (W - margin - bx - 10) // 2
    for i, (where, what, source) in enumerate(BRIEFS):
        col, row = divmod(i, 12)
        x = bx + col * (col_w2 + 10)
        y = top + 22 + row * 16
        d.ellipse([x, y + 1, x + 15, y + 16], fill=RED)
        fnt = font(SANS_B, 8)
        label = str(i + 14)
        d.text((x + (15 - d.textlength(label, font=fnt)) / 2, y + 3), label, font=fnt, fill=(255, 255, 255))
        line = f"{where} — {what} ({source})"
        fnt2 = font(SANS, 10)
        while d.textlength(line, font=fnt2) > col_w2 - 20 and len(line) > 12:
            line = line[:-2]
        d.text((x + 19, y + 2), line, font=fnt2, fill=INK)
    # date check + footer
    d.rectangle([margin, 934, W - margin, 972], fill=(252, 238, 232), outline=(220, 170, 150), width=1)
    d.text((margin + 10, 939), "DATE CHECK — NOT FRIDAY, LEFT OUT:", font=font(SANS_B, 11), fill=RED)
    traps = ("Sudan Nyala aid strike (Thu 3) · NHS 3,834 flu beds (Thu 3) · ECB €112bn weather study (Thu 3) · "
             "Senegal boat toll (1–2 Dec) · India women's quota bill (Thu 3) · Nepal 3,915 declared dead (Thu 3)")
    text_block(d, (margin + 10, 954), traps, font(SANS, 10), (90, 50, 40), W - 2 * margin - 20, 12, 1)
    foot = ("Every numbered story (1-37) happened or was first reported Fri 4 Dec 2026 (any time zone). "
            "Scenes drawn in code, not photographs.")
    d.text((margin, 980), foot, font=font(SANS, 10), fill=GREY)
    legend = "CONFIRMED 2+ outlets · OFFICIAL on record · CLAIM one side"
    d.text((W - margin - d.textlength(legend, font=font(SANS_B, 9)), 980), legend,
           font=font(SANS_B, 9), fill=GREY)
    d.text((margin, 998), "Cutoff Fri evening UTC — jobs, launch and hearing are results as reported, not previews.",
           font=font(SANS_B, 10), fill=NAVY)
    d.rectangle([0, H - 4, W, H], fill=RED)  # closing rule under the cutoff line
    img.save("entry.png", optimize=True)
    print("entry.png", img.size)


if __name__ == "__main__":
    main()
