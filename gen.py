#!/usr/bin/env python3
"""Render the Friday 4 December 2026 news broadsheet (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
CREAM = (243, 234, 216); INK = (24, 28, 38); COBALT = (16, 42, 92)
COBALT2 = (27, 68, 140); AMBER = (240, 165, 40); RED = (196, 38, 44)
WHITE = (255, 255, 255); PAPER = (255, 252, 244); GREY = (92, 96, 104)
TEAL = (18, 110, 110); PLUM = (96, 44, 92); GREEN = (52, 120, 70)
FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size): return ImageFont.truetype(FD + name, size)
SERIF = "DejaVuSerif-Bold.ttf"; SANSB = "DejaVuSans-Bold.ttf"; SANS = "DejaVuSans.ttf"

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text_block(x, y, text, fnt, fill, width, leading, max_lines=4):
    for i, line in enumerate(wrap(d, text, fnt, width)[:max_lines]):
        d.text((x, y + i * leading), line, font=fnt, fill=fill)
    return y + min(len(wrap(d, text, fnt, width)), max_lines) * leading

def pill(x, y, label, bg):
    f = font(SANSB, 10); w = d.textlength(label, font=f) + 14
    d.rounded_rectangle([x, y, x + w, y + 17], 8, fill=bg)
    d.text((x + 7, y + 3), label, font=f, fill=WHITE)
    return w

def num_circle(cx, cy, n, r=15):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=2)
    f = font(SANSB, 15); s = str(n)
    d.text((cx - d.textlength(s, font=f) / 2, cy - 9), s, font=f, fill=WHITE)

def scene(x, y, w, h, kind, sky):
    d.rectangle([x, y, x + w, y + h], fill=sky)
    d.rectangle([x, y + h - max(8, h // 6), x + w, y + h], fill=(40, 52, 66))
    cx, cy = x + w // 2, y + h // 2
    if kind == "mountain":
        d.polygon([(x+8,y+h-8),(x+w//3,y+10),(x+w//2,y+h-8)], fill=(70,110,80))
        d.polygon([(x+w//3,y+h-8),(x+2*w//3,y+18),(x+w-8,y+h-8)], fill=(52,88,66))
        for i in range(5):
            px = x + 24 + i * (w - 48) // 4
            d.ellipse([px-5, y+h-30, px+5, y+h-20], fill=AMBER)
            d.line([px, y+h-20, px, y+h-8], fill=WHITE, width=3)
    elif kind == "tanker":
        d.rectangle([x+14, cy+6, x+w-14, cy+24], fill=(30,34,48))
        d.polygon([(x+w-14,cy+6),(x+w-2,cy+24),(x+w-14,cy+24)], fill=(30,34,48))
        d.rectangle([x+26, cy-14, x+52, cy+6], fill=WHITE)
        for i, fx in enumerate((cx-10, cx+24, cx+52)):
            d.polygon([(fx,cy+8),(fx+12,cy-30-i*6),(fx+24,cy+8)], fill=(244,110,32))
            d.polygon([(fx+6,cy+8),(fx+12,cy-16),(fx+18,cy+8)], fill=AMBER)
        for i in range(4):
            d.arc([x+16+i*44, y+h-18, x+52+i*44, y+h-2], 180, 360, fill=(120,190,230), width=3)
    elif kind == "chartdown":
        pts = [(x+16,y+16),(x+w//4,y+24),(x+w//2,y+14),(x+3*w//4,y+h//2),(x+w-18,y+h-20)]
        d.line(pts, fill=RED, width=5)
        for px, py in pts: d.ellipse([px-5,py-5,px+5,py+5], fill=WHITE, outline=RED, width=2)
        for i in range(5):
            bh = 14 + i * 7
            d.rectangle([x+22+i*(w-44)//5, y+h-10-bh, x+40+i*(w-44)//5, y+h-10], fill=(90,140,200))
    elif kind == "factory":
        for i in range(3):
            bx = x + 18 + i * (w - 36) // 3
            d.rectangle([bx, cy, bx+34, y+h-10], fill=(120,90,80))
            d.rectangle([bx+12, y+14, bx+22, cy], fill=(90,70,64))
        d.polygon([(cx-8,cy+4),(cx+8,y+8),(cx+24,cy+4)], fill=(244,110,32))
        d.ellipse([cx-4, y+8, cx+22, y+30], fill=(70,70,78))
    elif kind == "drone":
        d.line([cx-34,cy-8,cx+34,cy+8], fill=INK, width=4)
        d.line([cx-34,cy+8,cx+34,cy-8], fill=INK, width=4)
        for px, py in ((cx-34,cy-8),(cx+34,cy-8),(cx-34,cy+8),(cx+34,cy+8)):
            d.ellipse([px-11,py-4,px+11,py+4], outline=WHITE, width=3)
        d.rectangle([cx-13,cy-7,cx+13,cy+9], fill=AMBER)
        d.polygon([(cx,y+h-12),(cx-20,y+h-26),(cx+20,y+h-26)], fill=(120,90,80))
    elif kind == "tents":
        for i in range(3):
            bx = x + 16 + i * (w - 32) // 3
            d.polygon([(bx,y+h-14),(bx+30,y+18),(bx+60,y+h-14)], fill=WHITE if i!=1 else AMBER)
            d.polygon([(bx+22,y+h-14),(bx+30,y+h-34),(bx+38,y+h-14)], fill=INK)
        d.rectangle([x, y+h-13, x+w, y+h-6], fill=(90,150,200))
    elif kind == "phone":
        d.rounded_rectangle([cx-24,y+4,cx+24,y+h-4], 8, fill=INK)
        d.rectangle([cx-18,y+8,cx+18,y+h-10], fill=(190,220,240))
        d.polygon([(cx-10,cy-16),(cx+14,cy-6),(cx-10,cy+6)], fill=RED)
        d.line([x+16,y+18,cx-30,cy], fill=WHITE, width=3)
        d.line([x+w-16,y+18,cx+30,cy], fill=WHITE, width=3)
    elif kind == "bank":
        d.polygon([(x+16,y+h//3),(cx,y+4),(x+w-16,y+h//3)], fill=WHITE)
        for i in range(4):
            bx = x + 26 + i * (w - 52) // 3
            d.rectangle([bx-6,y+h//3+3,bx+6,y+h-10], fill=WHITE)
        d.rectangle([x+14,y+h-9,x+w-14,y+h-4], fill=AMBER)
        d.text((cx-6, y+6), "%", font=font(SANSB,12), fill=RED)
    elif kind == "coin":
        d.ellipse([cx-30,y+10,cx+30,y+h-12], fill=AMBER, outline=(180,120,20), width=3)
        d.text((cx-9, cy-17), "B", font=font(SERIF,32), fill=(120,76,8))
        d.line([(x+14,y+14),(cx-38,cy),(x+20,y+h-16)], fill=RED, width=4)
        d.line([(x+w-14,y+14),(cx+38,cy),(x+w-20,y+h-16)], fill=RED, width=4)
    elif kind == "chip":
        d.rounded_rectangle([cx-30,y+12,cx+30,y+h-12], 6, fill=(28,80,60))
        d.rounded_rectangle([cx-16,cy-14,cx+16,cy+14], 4, outline=AMBER, width=3)
        for i in range(4):
            px = cx - 24 + i * 16
            d.line([px,y+4,px,y+12], fill=WHITE, width=3)
            d.line([px,y+h-12,px,y+h-4], fill=WHITE, width=3)
    elif kind == "gavel":
        d.line([cx-34,y+h-16,cx+26,y+20], fill=(140,92,52), width=9)
        d.rounded_rectangle([cx+2,y+8,cx+42,y+30], 5, fill=(110,70,40))
        d.rectangle([x+18,y+h-14,x+w-18,y+h-7], fill=INK)
    elif kind == "sub":
        d.rounded_rectangle([x+14,cy-4,x+w-20,cy+22], 13, fill=(44,58,74))
        d.rectangle([cx-16,cy-22,cx+14,cy-4], fill=(44,58,74))
        d.line([cx,cy-22,cx,cy-32], fill=WHITE, width=3)
        for i in range(4):
            px = x + 36 + i * (w - 80) // 3
            d.ellipse([px-5,cy+4,px+5,cy+14], fill=AMBER)
        for i in range(4):
            d.arc([x+18+i*42, y+h-16, x+50+i*42, y+h-2], 180, 360, fill=(120,190,230), width=3)
    elif kind == "missile":
        d.line([x+18,y+h-14,cx+18,y+18], fill=WHITE, width=5)
        d.polygon([(cx+18,y+8),(cx+30,y+26),(cx+8,y+28)], fill=RED)
        d.arc([cx-6,y+8,x+w-10,y+h-8], 270, 90, fill=AMBER, width=5)
        d.polygon([(x+30,y+h-10),(x+52,y+h-34),(x+74,y+h-10)], fill=(200,180,140))

HEROES = [
 ("INDONESIA · PAPUA", "62 dead in Papua, 2 more in Kendari",
  "Police Fri: 69 injured, 11,111 displaced; Wamena 39 dead. Main unrest 1–2 Dec.",
  "Reuters · AP", "OFFICIAL", "mountain", (150,190,170), "62+2 DEAD"),
 ("IRAN · HORMUZ", "IRGC claims 3 tankers hit mines",
  "Burned overnight, IRGC said: 2 north of Khasab, 1 near Musandam. Unverified.",
  "AP · Arab News", "CLAIM", "tanker", (120,170,210), "3 TANKERS?"),
 ("UNITED STATES · JOBS", "US payrolls fall 6,000 in November",
  "Vs +90,000 forecast; jobless 4.1%→4.0%. October revised to +144,000.",
  "Reuters · BLS", "OFFICIAL", "chartdown", (210,215,225), "−6,000"),
]
CARDS = [
 ("RUSSIA · NUCLEAR", "5 die at Sarov weapons centre",
  "Thu-night blast disclosed Fri; gunpowder self-detonated, radiation normal.", "Reuters · AP", "OFFICIAL", "factory", (215,180,160)),
 ("UKRAINE · WAR", "Kyiv says it hit explosives plant",
  "Sverdlov plant, Dzerzhinsk, overnight; 53rd GRAU arsenal also targeted.", "Reuters · Ukraine GS", "REPORTED", "drone", (180,200,220)),
 ("GAZA · AID", "Shelters called “disaster zones”",
  "Winter committee Fri urged moving higher; 22,500 tents hit (Thu figure).", "Anadolu · ANTARA", "REPORTED", "tents", (200,210,225)),
 ("RUSSIA · UK/FRANCE", "Call-transcript row escalates",
  "UK envoy Casey in Moscow called it fake; France summoned Russian official.", "Reuters · AP", "CONFIRMED", "phone", (190,200,230)),
 ("INDIA · RATES", "RBI raises repo rate to 6.00%",
  "+50 bp, MPC 5–1; October inflation 6.09%, above the 6% cap.", "RBI · Reuters", "OFFICIAL", "bank", (235,205,160)),
 ("MARKETS · CRYPTO", "Bitcoin tests $50,000",
  "About $51,100 Friday, lowest since Aug 2024; ETFs lost $715.6m Thu.", "CoinDesk · Reuters", "TODAY", "coin", (240,225,190)),
 ("TECH · OPENAI", "OpenAI revenue flat near $50bn",
  "WSJ: annualised to Nov, ~20% below Q4 target; Nvidia about −4% early.", "WSJ · Investopedia", "REPORTED", "chip", (170,215,200)),
 ("SOUTH KOREA · COURTS", "Yoon sentence cut 30 to 23 years",
  "Seoul appeal Fri in drone case; Kim 23 years, Yeo 10 years.", "Reuters · Yonhap", "CONFIRMED", "gavel", (225,210,190)),
 ("NORTH KOREA · SUBMARINE", "Nuclear sub exterior nearly done",
  "Seoul intel Fri: 8,700-ton boat in final stage; reactor unclear.", "Reuters · Yonhap", "REPORTED", "sub", (150,190,215)),
 ("SAUDI ARABIA · HOUTHI", "Saudi intercepts cruise missile",
  "Toward Riyadh Fri, second straight night; Thu debris injured four.", "Al Jazeera · SPA", "REPORTED", "missile", (235,215,175)),
]
ALSO = [
 "OECD lifts global growth to 3.2% in 2026 — OECD·Reuters",
 "EU duties: China tyres 23.89–24.01% — Reuters·MLex",
 "Mercosur meets Montevideo; Milei–Lula tension — Reuters·CNA",
 "Abby Choi ex-husband + 2 jailed for life — AP·BBC",
 "Ethiopia amended constitution eff. 8 Dec — Abay·EBC",
 "Paris shadow-fleet talks, ~40 states — Reuters·Le Monde",
 "Estonia: could close Baltic if Russia attacks — RND·DW",
 "Kyiv mourning; power 700 of 1,600 MW — Reuters·SRN",
 "Bodies of 4 Syrian officers reach Damascus; died Thu — SANA·MEE",
 "Trump: Putin not expected at G20 14–15 Dec — AP·NYP",
 "Bolton sentencing Fri; 5 yrs + $2.25m sought — Reuters·AP",
 "Japan weighs ¥70tn ($439bn) defence budget — Reuters",
 "France backs EU Tesla driving approval — Reuters",
 "Six EU banks plan ≥€500m defence funds — Reuters",
 "Tesla assisted-driving upgrade starts in China — Reuters",
 "Kioxia US listing draft; buyback up to 25% — Reuters",
 "AirAsia carbon surcharge RM2–RM15 from 15 Jan — Reuters·AFP",
 "Sensex +429.57 to 83,796.94; Nifty 25,698.90 — HBL·TradeBrains",
]
STATUS_BG = {"OFFICIAL": TEAL, "CLAIM": RED, "REPORTED": (196,120,20),
             "CONFIRMED": GREEN, "TODAY": PLUM}

# Masthead
d.rectangle([0, 0, W, 116], fill=COBALT)
d.rectangle([0, 116, W, 122], fill=AMBER)
d.text((22, 12), "FRIDAY · WORLD NEWS IN ONE PAGE", font=font(SANSB, 15), fill=AMBER)
d.text((20, 34), "4 DECEMBER 2026", font=font(SERIF, 56), fill=WHITE)
d.rounded_rectangle([742, 16, 1002, 100], 10, fill=COBALT2, outline=AMBER, width=2)
d.text((762, 26), "31 STORIES · 13 SCENES", font=font(SANSB, 19), fill=WHITE)
d.text((762, 54), "MAP PINS 1–13 · DATE-CHECKED", font=font(SANSB, 14), fill=AMBER)
# Ticker
d.rectangle([0, 122, W, 150], fill=AMBER)
d.text((18, 128), "PAPUA 62+2  •  HORMUZ CLAIM  •  US JOBS −6,000  •  RBI 6.00%  •  YOON 30→23  •  BITCOIN ~$51,100",
       font=font(SANSB, 16), fill=INK)
# KPI strip
KPIS = [("62+2", "PAPUA TOLL ¹"), ("−6,000", "US PAYROLL ³"), ("6.00%", "RBI REPO ⁸"),
        ("30→23", "YOON YEARS ¹¹"), ("$51,100", "BTC SNAPSHOT ⁹"), ("8,700t", "N.KOREA SUB ¹²")]
d.text((18, 158), "FRIDAY IN NUMBERS", font=font(SANSB, 13), fill=RED)
for i, (big, small) in enumerate(KPIS):
    x = 168 + i * 141
    d.rounded_rectangle([x, 154, x + 133, 202], 8, fill=COBALT, outline=AMBER, width=2)
    d.text((x + 10, 160), big, font=font(SERIF, 24), fill=WHITE)
    d.text((x + 10, 188), small, font=font(SANSB, 10), fill=AMBER)

# Heroes
for i, (kick, head, deck, src, status, kind, sky, chip) in enumerate(HEROES):
    x, y, w, h = 14 + i * 336, 210, 324, 238
    d.rounded_rectangle([x, y, x + w, y + h], 10, fill=PAPER, outline=INK, width=2)
    scene(x + 3, y + 3, w - 6, 96, kind, sky)
    cf = font(SANSB, 14); cw = d.textlength(chip, font=cf) + 16
    d.rounded_rectangle([x + w - cw - 10, y + 10, x + w - 10, y + 36], 6, fill=RED)
    d.text((x + w - cw - 2, y + 15), chip, font=cf, fill=WHITE)
    num_circle(x + 24, y + 24, i + 1, 16)
    d.text((x + 14, y + 106), kick, font=font(SANSB, 12), fill=RED)
    yy = text_block(x + 14, y + 124, head, font(SERIF, 21), INK, w - 28, 25, 2)
    text_block(x + 14, max(yy + 2, y + 176), deck, font(SANS, 13), (52, 56, 66), w - 28, 16, 3)
    d.text((x + 14, y + h - 24), src, font=font(SANSB, 11), fill=GREY)
    pill(x + w - 108, y + h - 26, status, STATUS_BG[status])

# Small cards 4-13, five across
for i, (kick, head, deck, src, status, kind, sky) in enumerate(CARDS):
    col, row = i % 5, i // 5
    x, y, w, h = 14 + col * 200, 456 + row * 148, 192, 140
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=PAPER, outline=(150, 140, 120), width=1)
    scene(x + 3, y + 3, w - 6, 36, kind, sky)
    num_circle(x + 17, y + 18, i + 4, 12)
    d.text((x + 9, y + 43), kick, font=font(SANSB, 9), fill=RED)
    yy = text_block(x + 9, y + 56, head, font(SANSB, 14), INK, w - 18, 16, 2)
    text_block(x + 9, max(yy + 1, y + 88), deck, font(SANS, 10), (52, 56, 66), w - 18, 11, 3)
    d.text((x + 9, y + h - 17), src, font=font(SANSB, 8), fill=GREY)
    pill(x + w - 82, y + h - 19, status, STATUS_BG[status])

# Bottom: map left, ALSO right
my = 758
d.rounded_rectangle([14, my, 394, my + 204], 10, fill=(214, 228, 238), outline=COBALT, width=2)
d.text((28, my + 10), "WHERE IT HAPPENED · PINS = CARD NUMBERS", font=font(SANSB, 12), fill=COBALT)
# Stylised continents
land = (86, 150, 120)
d.polygon([(34,my+70),(110,my+52),(150,my+78),(128,my+112),(92,my+108),(70,my+132),(44,my+104)], fill=land)  # Americas N
d.polygon([(96,my+126),(128,my+122),(138,my+158),(116,my+190),(100,my+160)], fill=land)  # S America
d.polygon([(196,my+58),(252,my+48),(292,my+62),(300,my+92),(262,my+104),(224,my+96),(200,my+82)], fill=land)  # Europe/Asia W
d.polygon([(212,my+104),(258,my+102),(272,my+140),(244,my+178),(222,my+150)], fill=(110,160,105))  # Africa
d.polygon([(292,my+62),(356,my+56),(378,my+86),(348,my+116),(306,my+108),(288,my+86)], fill=land)  # Asia E
d.polygon([(322,my+140),(366,my+136),(376,my+164),(336,my+172)], fill=(110,160,105))  # Oceania
PINS = {1:(352,my+150),2:(272,my+104),3:(92,my+82),4:(262,my+66),5:(238,my+74),
        6:(248,my+96),7:(222,my+66),8:(308,my+104),9:(70,my+96),10:(62,my+76),
        11:(348,my+84),12:(356,my+74),13:(266,my+112)}
for n, (px, py) in PINS.items():
    r = 11 if n <= 3 else 9
    d.ellipse([px-r, py-r, px+r, py+r], fill=RED if n <= 3 else AMBER, outline=WHITE, width=2)
    f = font(SANSB, 11 if n <= 3 else 10); s = str(n)
    d.text((px - d.textlength(s, font=f)/2, py - 7), s, font=f, fill=WHITE if n <= 3 else INK)

d.rounded_rectangle([406, my, 1010, my + 204], 10, fill=INK, outline=AMBER, width=2)
d.text((422, my + 10), "ALSO ON FRIDAY · 14–31", font=font(SANSB, 15), fill=AMBER)
for i, line in enumerate(ALSO):
    col, row = i // 9, i % 9
    x, y = 422 + col * 298, my + 38 + row * 18
    d.ellipse([x, y + 1, x + 17, y + 18], fill=AMBER)
    f = font(SANSB, 9); s = str(14 + i)
    d.text((x + 8.5 - d.textlength(s, font=f)/2, y + 4), s, font=f, fill=INK)
    d.text((x + 22, y + 3), line, font=font(SANS, 8), fill=WHITE)

# Footer date check
d.rectangle([0, 970, W, H], fill=INK)
d.text((16, 976), "DATE CHECK — excluded 3 Dec: Huang Senate · Kim train home · González return · Nepal 3,915 · Kyiv mall strike",
       font=font(SANSB, 12), fill=AMBER)
d.text((16, 998), "Status: OFFICIAL / CONFIRMED / REPORTED / CLAIM (Hormuz unverified). Drawings are illustrations, not photos. Times UTC unless stated.",
       font=font(SANS, 11), fill=WHITE)

img.save("entry.png")
print("entry.png", img.size)
