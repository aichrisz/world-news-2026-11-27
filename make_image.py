from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (10, 15, 30)
TEXT = (236, 241, 250)
MUTED = (150, 163, 184)
GOLD = (245, 198, 87)

FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
bold = lambda s: ImageFont.truetype(FONT_BOLD, s)
reg = lambda s: ImageFont.truetype(FONT_REG, s)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

d.text((40, 26), "FRIDAY  27 NOVEMBER  2026", font=bold(46), fill=TEXT)
d.text((42, 86), "THE WORLD IN ONE DAY", font=bold(22), fill=GOLD)
d.rectangle((40, 122, 984, 125), fill=GOLD)

SECTIONS = [
    ((40, 148), (255, 107, 94), "MIDDLE EAST", [
        "US disables ship breaching Iran blockade",
        "Two Italians killed by drone debris in Kuwait",
        "Trump says Iran war ends whenever he wants",
        "Brent near monthly high on Hormuz attacks",
    ]),
    ((526, 148), (90, 169, 255), "UKRAINE  /  EUROPE", [
        "Zelenskyy warns of major Russian attack",
        "Trump urges Putin to pull back",
        "IAEA seeks ceasefire to repair nuclear plant link",
        "EU leaders weigh Ukraine funding for 2027",
    ]),
    ((40, 448), (87, 211, 140), "ECONOMY  /  TRADE", [
        "S&P lifts South Africa, cuts France outlook",
        "US urged Venezuela and Iraq to quit OPEC",
        "Asian stocks rebound on AI shares",
        "Dutch PM to raise chip curbs at G20",
    ]),
    ((526, 448), (185, 140, 255), "TECHNOLOGY  /  AI", [
        "US curbs delay Chinese AI model roadmaps",
        "Japan rewrites military AI rules: humans decide",
        "India's TRAI drafts responsible-AI telecom rules",
        "Korea urges G20 safeguards against AI boom risks",
    ]),
    ((40, 720), (255, 179, 92), "AFRICA  /  HUMANITARIAN", [
        "UN warns of new famine hotspots, cites El Niño",
        "African Union rejects interference in Somalia",
        "Kenya urges lifting of Zimbabwe sanctions",
        "Gavi restores malaria vaccine funding",
    ]),
    ((526, 720), (79, 209, 217), "ASIA  /  AMERICAS  /  SCIENCE", [
        "North Sumatra floods and landslides kill 29",
        "Peru's Piura floods disrupt water supply",
        "Mexico files US complaint over DEA tip line",
        "Falcon 9 set for USSF-380 launch",
    ]),
]

def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        nxt = w if not cur else cur + " " + w
        if d.textlength(nxt, font=font) <= max_w:
            cur = nxt
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

for (x, y), color, title, items in SECTIONS:
    d.rectangle((x, y, x + 458, y + 5), fill=color)
    d.text((x, y + 16), title, font=bold(24), fill=color)
    ty = y + 54
    for item in items:
        lines = wrap(item, reg(21), 426)[:2]
        d.ellipse((x + 2, ty + 7, x + 10, ty + 15), fill=color)
        for n, line in enumerate(lines):
            d.text((x + 20, ty + n * 24), line, font=reg(21), fill=TEXT)
        ty += 24 * len(lines) + 7

d.text((40, 1002), "Reported 27 Nov 2026  -  Reuters / AP / Al Jazeera / AFP / NASA / UN", font=reg(14), fill=MUTED)
img.save("/root/.hermes/cache/scratch/makefun/news/entry/entry.png", optimize=True)
print("saved", img.size)
