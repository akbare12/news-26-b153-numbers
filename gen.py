# gen.py -- news-image-20261126 entry for account b153 (layout V149)
# V149 "broadsheet ledger": vertical date spine left; masthead top; DATE CHECK
# gold band; big world map top-left with numbered pins + legend; 10 cards as
# horizontal ledger rows under the map; 3 heroes stacked in a right-hand
# column; ALSO in 4 columns; timeline strip; footer. Rendered with PIL.
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.environ.get("GEN_OUT", "entry.png")
SEA = (207, 227, 245)
LAND = (127, 176, 105)
LAND_EDGE = (74, 120, 66)
NAVY = (15, 42, 74)
RED = (200, 40, 40)
GOLD_BG = (247, 215, 116)
INK = (20, 20, 20)
GREY = (90, 90, 90)
WHY_BG = (232, 240, 248)

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(sz, bold=False):
    return ImageFont.truetype(FDB if bold else FD, sz)


# ---------------------------------------------------------------- data
HEROES = [
    {
        "kick": "NEW YORK \u00b7 [C]",
        "head": "MACY'S 100TH PARADE POSTPONED",
        "deck": "First weather delay ever; storm grounds the balloons on Thanksgiving Day.",
        "why": "America's most iconic parade moves to Saturday, and balloon safety rules face a rethink.",
        "stat": "100TH EDITION \u00b7 GUSTS 60 MPH \u00b7 SAT 28 NOV 08:30 ET",
    },
    {
        "kick": "STRAIT OF HORMUZ \u00b7 [CL]",
        "head": "IRGC CLAIMS MINES HIT 2 TANKERS",
        "deck": "Supertanker carrying 2M barrels said ablaze near Khasab; claim unverified.",
        "why": "A widening Iran war threatens the world's oil chokepoint; Brent rose to $93.8.",
        "stat": "2M BARRELS \u00b7 BRENT $93.8 (+0.9%)",
    },
    {
        "kick": "GLOBAL MARKETS \u00b7 [C]",
        "head": "TRUMP TARIFFS: MARKETS REBOUND",
        "deck": "STOXX +1.6%, MSCI +0.4% as the salvo looks milder than feared.",
        "why": "Levies will not stack on July duties, easing a feared global trade shock.",
        "stat": "14 PARTNERS \u00b7 20% CHINA \u00b7 15% EU",
    },
]

CARDS = [
    ("GAZA \u00b7 [C]", "Israel kills Hamas education official Abu Nada and his wife in Deir al-Balah.", "9 KILLED OVERNIGHT"),
    ("KYIV \u00b7 [C]", "Ballistic strike hits Desnianskyi mall; 113 drones in overnight attack.", "7 HURT \u00b7 113 DRONES"),
    ("BOGOR \u00b7 [C]", "Flooded illegal gold mine in Bogor; rescue under way 100 m down.", "13 DEAD \u00b7 13 MISSING"),
    ("JERUSALEM \u00b7 [R]", "Judge urges prosecutors to drop Netanyahu's sole bribery charge.", "CASE 4000 AT RISK"),
    ("PYONGYANG \u00b7 [C]", "Kim tours nuclear-material plant, urges wider tactical nuclear use.", "KIM AT NUCLEAR PLANT"),
    ("WASHINGTON \u00b7 [C]", "FCC approves SpaceX plan for 1M orbital data centres (approved 25 Nov).", "1M SATELLITES"),
    ("LONDON \u00b7 [C]", "UK net migration falls to 77,000, lowest since 1997 outside pandemic.", "77,000 \u00b7 LOWEST SINCE 1997"),
    ("MOSCOW \u00b7 [C]", "Russia approves record post-Soviet military budget.", "RECORD MILITARY BUDGET"),
    ("BANGKOK \u00b7 [C]", "Blast at Bangkok oil depot injures 7; fire out in about 30 minutes.", "7 HURT \u00b7 FIRE OUT ~30 MIN"),
    ("COLOGNE \u00b7 [C]", "Germany holds 2 Iraqis over plot to attack synagogues in late March.", "2 HELD \u00b7 COLOGNE + HEIDELBERG"),
]

ALSO = [
    "Bank of Korea lifts rate 0.25pp to 3.25% [C]",
    "ECB picks De Cos as next president [C]",
    "Guinea-Bissau delays election to 2028 [C]",
    "WTI crude +0.2% to $83.32 on Thursday [C]",
    "Diesel tanker sinks off Ibiza; 1 dead [C]",
    "Spain heads to the polls on 29 Nov [C]",
    "Bears beat Lions 39-35 [C]",
    "Eagles edge Cowboys 39-38 [C]",
    "Bills beat Chiefs 13-10 [C]",
    "Andy Taylor dies aged 65 [C]",
    "Steelers release Aaron Rodgers [C]",
    "Musk pledges 2 SpaceX shares per child [R]",
    "Congo Ebola: 12,021 cases, 5,904 dead [C]",
    "S&P warns Nvidia board over strategy [R]",
    "Eisenkot seals first Israel coalition deal [C]",
    "Merz warns Russia aims beyond Ukraine [C]",
    "Norse Atlantic suspends all flights [C]",
    "Poundland in administration; 11,000 jobs [C]",
    "Malaysia sues Google for $146m [C]",
    "Kenya court halts US-backed Ebola site [C]",
    "Belarus offers to fly Zelensky; he declines [R]",
    "Kushner calls Putin 'grandmaster of politics' [C]",
    "Estonia decides to close its border [C]",
    "Copernicus: longest stretch above 2C warming [C]",
    "Nvidia halts AI server exports to 4 nations [R]",
    "US Bitcoin ETFs hit record $4.94bn Nov outflows [C]",
    "UN rights chief warns of Gaza atrocities [C]",
    "Savasleyka: 5 jets hit (3 MiG-31, 2 Su-34) [C]",
    "18 wounded in Kryvyi Rih strike [C]",
    "Kharkiv couple, 37 and 38, killed [C]",
    "Subkhankulovo pump station burns [R]",
    "Cargo ship near Odesa reportedly hit [R]",
    "UKMTO: tanker hit off Khasab, 25 Nov [CL]",
    "Saudi downs 2 missiles to Riyadh, 25 Nov [CL]",
    "Houthi claim Ras Tanura strike, 25 Nov [CL]",
    "Philadelphia parade also cancelled [C]",
    "Mamdani to miss Saturday parade [C]",
]

DATE_CHECK = [
    "DATE CHECK \u2014 NOT 26 NOV: COP31 failed 22 Nov \u00b7 Shenzhou-24 flew 25 Nov \u00b7 Cairo tanker blast, 31 dead, 25 Nov \u00b7 Cartagena hostages freed 25 Nov",
    "Australia\u2013Solomon pact 25 Nov \u00b7 UK energy cap +26% 25 Nov \u00b7 Huawei convicted 24 Nov \u2014 all excluded from today's news.",
]

TIMELINE = [
    ("OVERNIGHT", "Kyiv mall hit"),
    ("10:00 ET", "NYC wind warning"),
    ("MORNING", "Gaza strike kills 9"),
    ("MIDDAY", "Markets rebound"),
    ("AFTERNOON", "UK migration falls"),
    ("EVENING", "IRGC mine claim"),
    ("NIGHT", "Bangkok depot blast"),
]

# pins: (number, lon, lat, legend text)
PINS = [
    (1, -78, 41, "1 NEW YORK \u2014 PARADE"),
    (2, -1, 52.5, "2 LONDON \u2014 MIGRATION"),
    (3, 30.5, 50.4, "3 KYIV \u2014 MISSILE STRIKE"),
    (4, 35.5, 32.2, "4 GAZA \u2014 AIRSTRIKE"),
    (5, 57.5, 27, "5 HORMUZ \u2014 TANKER CLAIM"),
    (6, 100.5, 13.7, "6 BANGKOK \u2014 DEPOT BLAST"),
    (7, 107, -6.8, "7 BOGOR \u2014 MINE FLOOD"),
    (8, 37.6, 55.7, "8 MOSCOW \u2014 MILITARY BUDGET"),
    (9, 116.4, 39.9, "9 BEIJING \u2014 CHINA 20% TARIFF"),
    (10, 46.7, 24.6, "10 RIYADH \u2014 MISSILES DOWNED"),
    (11, 127.5, 37, "11 SEOUL \u2014 RATE 3.25%"),
    (12, 6.95, 50.9, "12 COLOGNE \u2014 SYNAGOGUE PLOT"),
]

# land polygons in (lon, lat); drawn on the map layer only
NA = [(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60), (-135, 58), (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20), (-97, 16), (-92, 15), (-88, 14), (-84, 11), (-80, 9), (-79, 9), (-82, 10), (-85, 12), (-87, 14), (-90, 15), (-92, 16), (-95, 18), (-97, 19), (-94, 19), (-91, 19), (-88, 21), (-86, 21), (-84, 22), (-81, 25), (-80, 27), (-80, 30), (-81, 32), (-79, 34), (-76, 35), (-76, 38), (-74, 40), (-70, 42), (-68, 44), (-65, 45), (-60, 47), (-55, 47), (-60, 52), (-65, 55), (-68, 58), (-75, 62), (-80, 66), (-85, 66), (-90, 68), (-95, 69), (-110, 68), (-125, 70), (-140, 70), (-155, 71), (-165, 68)]
GREENLAND = [(-45, 60), (-40, 64), (-30, 68), (-22, 70), (-25, 76), (-35, 80), (-55, 80), (-58, 76), (-53, 70), (-50, 64)]
SA = [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-70, -50), (-68, -55), (-65, -55), (-68, -50), (-65, -45), (-62, -40), (-57, -35), (-52, -32), (-48, -28), (-41, -23), (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-75, 10)]
AFRICA = [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-5, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (35, 28), (37, 22), (39, 20), (43, 12), (48, 11), (51, 10), (44, 2), (41, -2), (40, -10), (36, -18), (33, -26), (28, -33), (20, -35), (17, -32), (14, -22), (12, -12), (13, -5), (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 12)]
EURASIA = [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-1, 49), (2, 51), (4, 53), (7, 54), (8, 57), (10, 59), (13, 56), (18, 56), (21, 55), (24, 58), (21, 60), (25, 62), (23, 65), (28, 68), (32, 70), (40, 68), (44, 68), (50, 69), (55, 69), (60, 69), (66, 70), (72, 72), (78, 73), (85, 74), (95, 76), (103, 77), (110, 74), (115, 73), (122, 72), (130, 71), (138, 71), (145, 72), (152, 70), (158, 69), (162, 66), (170, 66), (178, 65), (178, 62), (170, 60), (163, 60), (160, 55), (157, 52), (155, 50), (150, 54), (142, 50), (140, 45), (135, 43), (130, 42), (127, 39), (124, 38), (121, 32), (119, 26), (112, 22), (109, 20), (106, 10), (104, 9), (101, 7), (99, 9), (97, 14), (94, 17), (91, 22), (88, 22), (85, 19), (81, 15), (78, 9), (76, 10), (74, 15), (71, 20), (68, 23), (65, 25), (61, 25), (58, 25), (56, 26), (55, 25), (53, 24), (51, 24), (50, 26), (50, 28), (48, 29), (47, 30), (44, 31), (41, 32), (38, 32.5), (35, 31.5), (34.3, 31.3), (34.5, 32.8), (35.8, 33.3), (36, 36), (33, 36), (30, 36), (27, 37), (23, 36), (22, 37), (20, 39), (19, 40), (18, 40), (16, 38), (15, 38), (14, 41), (12, 44), (10, 44), (8, 44), (6, 43), (3, 42), (0, 38), (-2, 37), (-6, 36)]
UK = [(-5, 50), (-3, 53.5), (-5, 56.5), (-2, 58.5), (-1, 57), (0, 52.5), (-1, 51), (-3, 51)]
JAPAN = [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41), (143, 43), (141, 44), (140, 42), (138, 39), (135, 37), (132, 35)]
SUMATRA = [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (104, -5), (100, -1), (97, 2)]
JAVA = [(105, -5.8), (108, -6.2), (111, -6.8), (114, -8), (114, -9.3), (110, -8.8), (106, -7.8)]
BORNEO = [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (113, -4), (110, -2)]
NEWGUINEA = [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (147, -9), (143, -8), (138, -7), (134, -4)]
KOREA = [(126, 35), (127.5, 37), (129, 38.5), (130, 38), (128.5, 36), (126.5, 34.5)]
AUSTRALIA = [(114, -22), (114, -30), (116, -35), (120, -34), (124, -33), (129, -32), (132, -32), (135, -35), (137, -35), (140, -38), (145, -38), (147, -39), (150, -37), (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (49, -20), (45, -25), (43, -21)]
ARABIA = [(56, 26), (54, 25), (52, 24), (51, 26), (50, 28), (48, 29), (47, 30), (43, 28), (40, 25), (39, 22), (38, 18), (40, 15), (43, 12), (45, 12), (48, 14), (52, 15), (55, 17), (58, 21), (59, 23), (57, 26)]
NZ = [(167, -45), (170, -42), (173, -39), (175, -37), (177, -38), (174, -41), (170, -44)]
LAND_POLYS = [NA, GREENLAND, SA, AFRICA, EURASIA, UK, JAPAN, SUMATRA, JAVA,
              BORNEO, NEWGUINEA, KOREA, AUSTRALIA, MADAGASCAR, NZ, ARABIA]

# ---------------------------------------------------------------- registry
TEXT_BOXES = []  # (x0, y0, x1, y1, label)
ART_BOXES = []   # (x0, y0, x1, y1, label)


def reg_text(x0, y0, x1, y1, label):
    TEXT_BOXES.append((x0, y0, x1, y1, label))


def reg_art(x0, y0, x1, y1, label):
    ART_BOXES.append((x0, y0, x1, y1, label))


def overlap(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])


def wrap(text, fnt, maxw, meas):
    words = text.split(" ")
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if meas(trial, fnt) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def draw_text(d, x, y, s, fnt, fill=INK, label=""):
    d.text((x, y), s, font=fnt, fill=fill)
    w = d.textlength(s, font=fnt)
    h = fnt.size
    reg_text(x, y, x + w, y + h, label or s[:30])
    return x + w


def draw_wrapped(d, x, y, lines, fnt, fill=INK, lh=None, label=""):
    lh = lh or (fnt.size + 3)
    for i, ln in enumerate(lines):
        draw_text(d, x, y + i * lh, ln, fnt, fill, "%s L%d" % (label, i))
    return y + len(lines) * lh

# ---------------------------------------------------------------- map layer
MAP_X, MAP_Y, MAP_W, MAP_H = 26, 98, 614, 232


def proj(lon, lat):
    return ((lon + 170.0) / 360.0 * MAP_W, (75.0 - lat) / 130.0 * MAP_H)


def build_map_layer():
    layer = Image.new("RGB", (MAP_W, MAP_H), SEA)
    d = ImageDraw.Draw(layer)
    for poly in LAND_POLYS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    # equator + graticule hints (thin, art only)
    for lat in (-30, 0, 30, 60):
        _, yy = proj(0, lat)
        d.line([(0, yy), (MAP_W, yy)], fill=(190, 212, 232), width=1)
    # pins: red disc, white number centred, bbox inside panel margin >= 2
    for num, lon, lat, _leg in PINS:
        cx, cy = proj(lon, lat)
        r = 8
        assert cx - r >= 2 and cy - r >= 2, "pin %d circle escapes top/left" % num
        assert cx + r <= MAP_W - 2 and cy + r <= MAP_H - 2, "pin %d circle escapes bottom/right" % num
        pix = layer.getpixel((int(round(cx)), int(round(cy))))
        assert pix == LAND, "pin %d centre not on land pixel %r" % (num, pix)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=1)
        fnt = font(7, bold=True)
        s = str(num)
        tw = d.textlength(s, font=fnt)
        d.text((cx - tw / 2, cy - 5), s, font=fnt, fill=(255, 255, 255))
    return layer


# ---------------------------------------------------------------- hero art
def art_balloon(bx, by, bw, bh):
    layer = Image.new("RGB", (bw, bh), (183, 216, 240))
    d = ImageDraw.Draw(layer)
    d.rectangle([0, bh - 26, bw, bh], fill=(120, 120, 128))
    for bx0 in (30, 120, 210, 300):
        d.rectangle([bx0, bh - 52, bx0 + 34, bh - 26], fill=(90, 90, 100))
        for wy in range(bh - 48, bh - 28, 8):
            d.rectangle([bx0 + 5, wy, bx0 + 12, wy + 4], fill=(250, 220, 120))
            d.rectangle([bx0 + 20, wy, bx0 + 27, wy + 4], fill=(250, 220, 120))
    d.ellipse([bw // 2 - 52, 4, bw // 2 + 52, 56], fill=(214, 48, 49))
    d.ellipse([bw // 2 - 30, 4, bw // 2 + 30, 56], fill=(43, 87, 160))
    d.ellipse([bw // 2 - 10, 4, bw // 2 + 10, 56], fill=(250, 200, 60))
    d.line([(bw // 2 - 40, 52), (bw // 2 - 18, bh - 26)], fill=(60, 60, 60), width=2)
    d.line([(bw // 2 + 40, 52), (bw // 2 + 18, bh - 26)], fill=(60, 60, 60), width=2)
    d.ellipse([20, 8, 62, 26], fill=(255, 255, 255))
    d.ellipse([bw - 70, 14, bw - 28, 30], fill=(255, 255, 255))
    return layer


def art_tanker(bx, by, bw, bh):
    layer = Image.new("RGB", (bw, bh), (24, 52, 88))
    d = ImageDraw.Draw(layer)
    d.rectangle([0, bh - 30, bw, bh], fill=(16, 70, 110))
    d.line([(0, bh - 30), (bw, bh - 30)], fill=(120, 190, 230), width=2)
    d.polygon([(30, bh - 30), (bw - 30, bh - 30), (bw - 55, bh - 52), (55, bh - 52)], fill=(40, 40, 46))
    d.rectangle([bw - 95, bh - 74, bw - 55, bh - 52], fill=(200, 200, 205))
    for cx0 in (70, 120, 170, 220):
        d.rectangle([cx0, bh - 66, cx0 + 38, bh - 52], fill=(214, 120, 40))
    for fx, fh in ((90, 26), (130, 34), (170, 24), (210, 30)):
        d.polygon([(fx, bh - 52), (fx + 12, bh - 52 - fh), (fx + 24, bh - 52)], fill=(240, 140, 30))
        d.polygon([(fx + 6, bh - 52), (fx + 12, bh - 52 - fh + 10), (fx + 18, bh - 52)], fill=(250, 210, 60))
    d.ellipse([bw - 150, 6, bw - 120, 26], fill=(120, 120, 120))
    d.ellipse([bw - 138, 16, bw - 108, 36], fill=(100, 100, 100))
    d.ellipse([40, 10, 62, 24], fill=(255, 255, 255))
    return layer


def art_chart(bx, by, bw, bh):
    layer = Image.new("RGB", (bw, bh), (245, 247, 240))
    d = ImageDraw.Draw(layer)
    base = bh - 22
    d.line([(36, 8), (36, base)], fill=(60, 60, 60), width=2)
    d.line([(36, base), (bw - 10, base)], fill=(60, 60, 60), width=2)
    bars = [14, 20, 16, 26, 22, 34, 30, 44]
    bw_bar = (bw - 60) // len(bars)
    for i, v in enumerate(bars):
        x0 = 44 + i * bw_bar
        d.rectangle([x0, base - v, x0 + bw_bar - 6, base], fill=(43, 140, 90))
    pts = [(44 + i * bw_bar + bw_bar // 2 - 3, base - v - 6) for i, v in enumerate(bars)]
    d.line(pts, fill=(200, 40, 40), width=3)
    d.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 12, pts[-1][1] + 2), (pts[-1][0] - 4, pts[-1][1] + 10)], fill=(200, 40, 40))
    return layer


ART_BUILDERS = [art_balloon, art_tanker, art_chart]

# ---------------------------------------------------------------- render
HERO_DECK_BOTTOM = []
HERO_WHY_TOP = []


def render():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    meas = lambda s, f: d.textlength(s, font=f)

    # spine (art layer: rotated date text, pasted, not in text registry)
    d.rectangle([0, 0, 26, H], fill=NAVY)
    spine = Image.new("RGB", (720, 22), NAVY)
    sd = ImageDraw.Draw(spine)
    sd.text((0, 0), "THURSDAY 26 NOVEMBER 2026  \u00b7  50 STORIES", font=font(13, bold=True), fill=(255, 255, 255))
    spine = spine.rotate(90, expand=True)
    assert spine.size[0] <= 24 and spine.size[1] <= H - 40, "spine text too big"
    img.paste(spine, (2, (H - spine.size[1]) // 2))
    reg_art(0, 0, 26, H, "spine")

    # masthead
    d.rectangle([26, 0, W, 58], fill=(255, 255, 255))
    draw_text(d, 40, 12, "THE WORLD IN ONE DAY", font(30, bold=True), NAVY, "masthead title")
    rt = "THURSDAY 26 NOVEMBER 2026"
    draw_text(d, W - 14 - meas(rt, font(13, bold=True)), 12, rt, font(13, bold=True), NAVY, "masthead date")
    rs = "50 STORIES \u00b7 10+ REGIONS \u00b7 ONE DAY"
    draw_text(d, W - 14 - meas(rs, font(9)), 34, rs, font(9), GREY, "masthead sub")
    d.line([(26, 58), (W, 58)], fill=NAVY, width=2)

    # DATE CHECK band (2 lines, all 7 banned items, no "tariffs announced")
    d.rectangle([26, 58, W, 98], fill=GOLD_BG)
    for i, ln in enumerate(DATE_CHECK):
        assert meas(ln, font(11, bold=True)) <= 998 - 28, "DATE CHECK line %d too wide" % i
        draw_text(d, 40, 62 + i * 18, ln, font(11, bold=True), INK, "datecheck L%d" % i)

    # map panel (own layer, pasted exactly panel-sized)
    mlayer = build_map_layer()
    img.paste(mlayer, (MAP_X, MAP_Y))
    reg_art(MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H, "map panel")
    land_px = sum(1 for x in range(0, MAP_W, 4) for y in range(0, MAP_H, 4)
                  if mlayer.getpixel((x, y)) == LAND)
    total_px = (MAP_W // 4) * (MAP_H // 4)
    assert land_px / total_px > 0.15, "map land fraction too low: %.3f" % (land_px / total_px)
    # legend below the panel (3 cols x 4 rows), never overlapping the panel
    for i, (_n, _lo, _la, leg) in enumerate(PINS):
        cx = 40 + (i % 3) * 210
        cy = 334 + (i // 3) * 10
        assert meas(leg, font(9)) <= 200, "legend too wide: %s" % leg
        draw_text(d, cx, cy, leg, font(9), INK, "legend %d" % _n)

    # cards: ledger rows under the map
    for i, (kick, deck, stat) in enumerate(CARDS):
        y0 = 372 + i * 42
        d.rectangle([36, y0 + 9, 60, y0 + 33], fill=NAVY)
        num = "%02d" % (i + 1)
        nw = meas(num, font(11, bold=True))
        draw_text(d, 36 + (24 - nw) / 2, y0 + 14, num, font(11, bold=True), (255, 255, 255), "card num %d" % i)
        draw_text(d, 70, y0 + 4, kick, font(11, bold=True), NAVY, "card kick %d" % i)
        sw = meas(stat, font(9, bold=True))
        sx = 632 - sw - 12
        d.rounded_rectangle([sx, y0 + 3, 632, y0 + 19], radius=8, fill=(232, 240, 248))
        draw_text(d, sx + 6, y0 + 6, stat, font(9, bold=True), NAVY, "card stat %d" % i)
        assert meas(deck, font(10)) <= 632 - 70, "card deck too wide: %s" % deck[:20]
        draw_text(d, 70, y0 + 22, deck, font(10), INK, "card deck %d" % i)
        if i < 9:
            d.line([(36, y0 + 41), (632, y0 + 41)], fill=(220, 220, 220), width=1)

    # heroes: right column, art band on its own layer per hero
    for hi, hero in enumerate(HEROES):
        y0 = 98 + hi * 234
        d.rectangle([644, y0 + 4, 1020, y0 + 230], outline=(200, 200, 200), width=1)
        ax, ay, aw, ah = 652, y0 + 10, 360, 82
        art = ART_BUILDERS[hi](ax, ay, aw, ah)
        img.paste(art, (ax, ay))
        reg_art(ax, ay, ax + aw, ay + ah, "hero %d art" % hi)
        draw_text(d, 652, y0 + 98, hero["kick"], font(10, bold=True), RED, "hero kick %d" % hi)
        hl = wrap(hero["head"], font(13, bold=True), 360, meas)
        assert len(hl) <= 2, "hero headline wraps >2 lines"
        y = draw_wrapped(d, 652, y0 + 112, hl, font(13, bold=True), NAVY, lh=16, label="hero head %d" % hi)
        dl = wrap(hero["deck"], font(10), 360, meas)
        assert len(dl) <= 2, "hero deck wraps >2 lines"
        y = draw_wrapped(d, 652, y + 4, dl, font(10), INK, lh=13, label="hero deck %d" % hi)
        HERO_DECK_BOTTOM.append(y)
        wy = y0 + 174
        HERO_WHY_TOP.append(wy)
        assert y < wy, "hero %d deck bottom %d hits WHY top %d" % (hi, y, wy)
        d.rectangle([652, wy, 1012, wy + 34], fill=WHY_BG)
        wl = wrap("WHY IT MATTERS: " + hero["why"], font(9), 348, meas)
        assert len(wl) <= 2, "hero WHY wraps >2 lines: %s" % hero["why"][:20]
        draw_wrapped(d, 658, wy + 4, wl, font(9), INK, lh=12, label="hero why %d" % hi)
        assert meas(hero["stat"], font(10, bold=True)) <= 360, "hero stat too wide"
        draw_text(d, 652, y0 + 214, hero["stat"], font(10, bold=True), NAVY, "hero stat %d" % hi)

    # ALSO: 4 columns x 10 rows, font 9px minimum
    draw_text(d, 40, 806, "ALSO TODAY \u2014 MORE FROM 26 NOVEMBER", font(11, bold=True), NAVY, "also header")
    assert len(ALSO) == 37, "ALSO must be 37 items, got %d" % len(ALSO)
    for i, item in enumerate(ALSO):
        col, row = divmod(i, 10)
        x = 40 + col * 244
        y = 824 + row * 12
        assert meas(item, font(9)) <= 236, "ALSO item too wide: %s" % item
        draw_text(d, x, y, item, font(9), INK, "also %d" % i)

    # timeline strip: unique labels, each item <= 28 chars, no overlap
    labels = [lab for lab, _t in TIMELINE]
    assert len(set(labels)) == len(labels), "timeline labels not unique"
    d.line([(40, 962), (1010, 962)], fill=NAVY, width=2)
    slot = (1010 - 40) / len(TIMELINE)
    for i, (lab, txt) in enumerate(TIMELINE):
        item = "%s %s" % (lab, txt)
        assert len(item) <= 28, "timeline item too long: %s" % item
        x = 40 + i * slot
        assert meas(item, font(8)) <= slot - 6, "timeline item too wide: %s" % item
        cx = x + slot / 2
        d.ellipse([cx - 3, 959, cx + 3, 965], fill=RED)
        draw_text(d, x + 3, 946, item, font(8), INK, "timeline %d" % i)

    # footer
    f1 = "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 UKMTO \u00b7 ONS \u00b7 FCC \u00b7 KCNA \u00b7 Euronews \u00b7 Al Jazeera \u2014 all stories 26 Nov 2026 unless noted."
    f2 = "Entry news-26-b153-numbers \u00b7 50 stories (3 heroes + 10 cards + 37 also) \u00b7 10+ regions \u00b7 Image 1024 x 1024"
    draw_text(d, 40, 982, f1, font(9), GREY, "footer 1")
    draw_text(d, 40, 998, f2, font(9), GREY, "footer 2")
    return img


def run_asserts(img):
    # every text box fully inside the canvas with >= 2 px margin
    for (x0, y0, x1, y1, lab) in TEXT_BOXES:
        assert x0 >= 2 and y0 >= 2 and x1 <= W - 2 and y1 <= H - 2, "text out of bounds: %s" % lab
    # no two text boxes overlap
    for i in range(len(TEXT_BOXES)):
        for j in range(i + 1, len(TEXT_BOXES)):
            assert not overlap(TEXT_BOXES[i], TEXT_BOXES[j]), "text overlap: %s vs %s" % (TEXT_BOXES[i][4], TEXT_BOXES[j][4])
    # art vs text: zero intersection
    for a in ART_BOXES:
        for t in TEXT_BOXES:
            assert not overlap(a, t), "art/text overlap: %s vs %s" % (a[4], t[4])
    # hero deck bottom strictly above WHY box top
    assert len(HERO_DECK_BOTTOM) == 3 and len(HERO_WHY_TOP) == 3
    for i in range(3):
        assert HERO_DECK_BOTTOM[i] < HERO_WHY_TOP[i], "hero %d deck/WHY collision" % i
    # banned phrases must not appear in ALSO / cards / heroes (DATE CHECK only)
    banned = ["Shenzhou", "Cartagena", "Australia", "energy cap", "Huawei", "COP31", "Cairo tanker"]
    body = " ".join(ALSO) + " " + " ".join(k + " " + de + " " + s for k, de, s in CARDS)
    body += " " + " ".join(h["kick"] + " " + h["head"] + " " + h["deck"] + " " + h["why"] + " " + h["stat"] for h in HEROES)
    for ph in banned:
        assert ph not in body, "banned phrase in body: %s" % ph
    assert "Bangchak" not in body, "Bangchak in body"
    assert "AWACS" not in body, "AWACS in body (23 Nov, not 26 Nov)"
    assert "third senior Hamas official" not in body.lower(), "third senior Hamas official in body"
    assert "tariffs announced" not in " ".join(DATE_CHECK).lower(), "tariffs announced in DATE CHECK"
    dc = " ".join(DATE_CHECK)
    for ph in banned:
        assert ph in dc, "DATE CHECK missing banned phrase: %s" % ph
    # every 25 Nov ALSO item carries [CL] + literal "25 Nov"
    for it in ALSO:
        if "25 Nov" in it:
            assert "[CL]" in it, "25 Nov ALSO item without [CL]: %s" % it
    # every card and hero carries a literal [C]/[R]/[CL] tag
    for k, _de, _s in CARDS:
        assert any(t in k for t in ("[C]", "[R]", "[CL]")), "card without tag: %s" % k
    for h in HEROES:
        assert any(t in h["kick"] for t in ("[C]", "[R]", "[CL]")), "hero without tag"
    for it in ALSO:
        assert any(t in it for t in ("[C]", "[R]", "[CL]")), "ALSO without tag: %s" % it
    # story count
    assert 3 + len(CARDS) + len(ALSO) == 50, "story count != 50"


if __name__ == "__main__":
    image = render()
    run_asserts(image)
    image.save(OUT, "PNG", optimize=True)
    print("saved %s %dx%d" % (OUT, W, H))
    print("text boxes: %d art boxes: %d" % (len(TEXT_BOXES), len(ART_BOXES)))
