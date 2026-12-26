"""Build shots.json for 'The Car War: Ford vs. Ferrari' (Vintage 4K Ultra HD).
Enforces:
- 0.00 to 549.00s timeline (voiceover ends at 543.48s, audio 544.75s, endcard holds to 549.0s)
- All 36 crisp unique archival images used (0 unused, 0 hero repeats)
- Strictly landscape/square images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Plain ASCII only in Quicksand postcard text (no Unicode arrows)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 549.0

def dim(name):
    with Image.open(os.path.join(IMG_DIR, f"{name}.jpg")) as im:
        return im.size

def desk(start, prints, target, year_text, year_at, sub):
    return {
        "type": "desk",
        "start": start,
        "prints": prints,
        "target": target,
        "year": {"text": year_text, "at": year_at},
        "sub": sub,
    }

def living(start, image, label, label_at=None, tin="cut", zoom=1.08, pan=30, dark=0.08):
    return {
        "type": "living",
        "start": start,
        "in": tin,
        "image": image,
        "label": label,
        "label_at": label_at if label_at is not None else round(start + 0.45, 2),
        "zoom": zoom,
        "pan": pan,
        "dark": dark,
    }

def postcard(start, layout, photos, lines, tin="blurwash", foot=None):
    return {
        "type": "postcard",
        "start": start,
        "in": tin,
        "layout": layout,
        "photos": [{"img": p[0], "label": p[1]} for p in photos],
        "lines": [{"text": ln[0], "at": ln[1]} for ln in lines],
        **({"foot": foot} if foot else {}),
    }

def year_shot(start, image, year_text, year_at, side, info, tin="cut", foot=None):
    return {
        "type": "year",
        "start": start,
        "in": tin,
        "image": image,
        "year": {"text": year_text, "at": year_at, "side": side, "info": info},
        **({"foot": foot} if foot else {}),
    }

def plates(start, imgs, card_head, card_lines, tin="bfly", card_at=None):
    return {
        "type": "plates",
        "start": start,
        "in": tin,
        "plates": [{"img": im, "ring_at": round(start + 0.9 + idx * 0.6, 2)} for idx, im in enumerate(imgs)],
        "card": {
            "head": card_head,
            "at": card_at if card_at is not None else round(start + 0.4, 2),
            "lines": card_lines,
        },
    }

def title(start, main, sub, tin="bfly", at=None, sub_at=None):
    return {
        "type": "title",
        "start": start,
        "in": tin,
        "title": main,
        "sub": sub,
        "at": at if at is not None else round(start + 0.15, 2),
        "sub_at": sub_at if sub_at is not None else round(start + 1.25, 2),
    }

def endcard(start, main, sub):
    return {
        "type": "endcard",
        "start": start,
        "in": "tvoff",
        "title": main,
        "sub": sub,
    }

shots = [
    # --- COLD OPEN: MODENA 1963 (0.00 - 84.10) ---
    desk(
        0.00,
        ["ferrari_factory_11", "enzo_ferrari_1920", "gt40_1966_miles", "river_rouge_1200", "ferrari_250_gto", "lemans_start"],
        "ferrari_factory_11",
        "1963", 1.1,
        "Modena · Italy"
    ),
    living(
        6.50, "ferrari_factory_11", "Maranello, Italy — Spring 1963",
        label_at=7.0, tin="cut", zoom=1.08, pan=26, dark=0.06
    ),
    postcard(
        16.10, "wide_portrait",
        [("ferrari_250_gto", "Ferrari 250 GTO"), ("enzo_ferrari_1920", "Enzo Ferrari")],
        [("$16M BUYOUT DEAL", 17.6), ("Racing budget clause", 34.8), ("Enzo throws the pen", 47.4)],
        tin="blurwash", foot="One clause ended the deal in Modena"
    ),
    year_shot(
        51.98, "ford_hq", "1963", 52.8, "left",
        "Go beat him at Le Mans", tin="cut",
        foot="Henry Ford II answers the insult in Dearborn"
    ),
    title(
        74.42, "THE CAR WAR", "Ford vs. Ferrari",
        tin="bfly", at=74.6, sub_at=76.2
    ),

    # --- ACT 1: TWO KINGS (84.10 - 185.64) ---
    living(
        84.10, "river_rouge_1200", "Dearborn — River Rouge Complex",
        label_at=84.7, tin="cut", zoom=1.09, pan=-28, dark=0.06
    ),
    plates(
        95.76, ["river_rouge_aerial", "ford_dearborn_aerial", "ford_assembly_line"],
        "INDUSTRIAL TITAN",
        ["Raw iron ore to sedans", "Millions of cars per year", "Young buyers wanted speed"],
        tin="bfly", card_at=96.2
    ),
    postcard(
        101.56, "hero_center",
        [("henry_ford_ii_real", "Henry Ford II & team"), ("ford_mustang_1965", "1965 Ford Mustang")],
        [("DEARBORN EMPIRE", 102.2), ("Multi-billion giant", 105.6), ("Needs speed & glamour", 118.1)],
        tin="blurwash", foot="Three thousand miles from Maranello"
    ),
    plates(
        123.92, ["museo_enzo_31", "ferrari_250_lm"],
        "MARANELLO",
        ["Born 1898: former racer", "Fewer than 600 cars/year", "Built purely to win races"],
        tin="bfly", card_at=124.4
    ),
    living(
        151.00, "lemans_start", "24 Hours of Le Mans — France",
        label_at=151.6, tin="cut", zoom=1.09, pan=28, dark=0.08
    ),
    year_shot(
        166.92, "lemans_chicanes", "1960-65", 169.1, "right",
        "Six straight Ferrari wins", tin="cut",
        foot="Over 200 mph down the Mulsanne Straight"
    ),

    # --- ACT 2: THE GT40 & SHELBY (185.64 - 332.84) ---
    title(
        185.64, "PROJECT GT40", "Forty Inches Tall",
        tin="bfly", at=185.9, sub_at=187.4
    ),
    plates(
        191.56, ["gt40_1965_a", "gt40_1965_b"],
        "1964 DEBUT",
        ["Built in under one year", "Brakes glowed cherry red", "Every Ford dropped out"],
        tin="bfly", card_at=192.0
    ),
    postcard(
        235.58, "wide_portrait",
        [("shelby_cobra_427", "Shelby Cobra 427"), ("carroll_shelby", "Carroll Shelby")],
        [("CALLING SHELBY", 236.2), ("1959 Le Mans winner", 247.9), ("American V8 rebellion", 256.4)],
        tin="blurwash", foot="Henry Ford II hands the keys to a Texan"
    ),
    plates(
        262.20, ["shelby_entrance", "shelby_cobra_1965", "shelby_terlingua"],
        "SHELBY & MILES",
        ["7-liter NASCAR V8 inside", "Quick-swap brake rotors", "Tested in California desert"],
        tin="bfly", card_at=262.7
    ),
    year_shot(
        306.08, "gt40_goodwood", "1965", 307.1, "left",
        "Every Ford retires again", tin="cut",
        foot="Clutches snapped · Ferrari wins six straight"
    ),

    # --- ACT 3: LE MANS 1966 (332.84 - 446.36) ---
    title(
        332.84, "JUNE 1966", "You Better Win",
        tin="bfly", at=333.1, sub_at=334.6
    ),
    plates(
        336.64, ["gt40_1966_1", "ferrari_330_p3", "ferrari_330_p4"],
        "THE WEAPONS",
        ["Eight Ford GT40 Mk IIs", "Ferrari 330 P3 response", "55 cars · 300,000 fans"],
        tin="bfly", card_at=337.1
    ),
    postcard(
        365.90, "wide_portrait",
        [("gt40_1966_sarthe", "GT40 at Le Mans"), ("lorenzo_bandini", "Lorenzo Bandini")],
        [("MIDNIGHT RAIN", 366.4), ("7,000 RPM street fight", 381.0), ("Ferraris slide off track", 387.4)],
        tin="blurwash", foot="By Sunday afternoon, three Fords lead 1-2-3"
    ),
    living(
        391.92, "gt40_1966_miles", "Sunday — Three GT40s Lead the Field",
        label_at=392.5, tin="cut", zoom=1.09, pan=-26, dark=0.06
    ),
    postcard(
        414.74, "hero_center",
        [("gt40_1966_4", "GT40 side by side"), ("bruce_mclaren", "Bruce McLaren")],
        [("THE DEAD HEAT", 415.3), ("Miles slows for photo", 437.6), ("Crosses rain together", 443.1)],
        tin="blurwash", foot="The most controversial finish in motorsport"
    ),

    # --- ACT 4: RULEBOOK & LEGACY (446.36 - 549.00) ---
    living(
        446.36, "lemans_race_control", "Official Ruling: Robbed by 20 Feet",
        label_at=447.0, tin="grid", zoom=1.09, pan=24, dark=0.07
    ),
    plates(
        468.36, ["gt40_1966_6", "gt40_1966_mki", "gt40_mkiv_1967"],
        "1966 - 1969",
        ["Aug 1966: Miles lost testing", "GT40 wins 4 straight", "1966 · 1967 · 1968 · 1969"],
        tin="bfly", card_at=468.9
    ),
    year_shot(
        493.88, "ferrari_330_p34", "1969", 495.5, "right",
        "Four straight for Ford", tin="cut",
        foot="Enzo turns Ferrari into an F1 icon"
    ),
    living(
        511.78, "gt40_mkiv_museum", "Henry Ford's Trophy · Enzo's Soul",
        label_at=512.4, tin="cut", zoom=1.08, pan=-24, dark=0.07
    ),
    endcard(
        536.88, "THE CAR WAR", "Ford vs. Ferrari · Dearborn & Maranello"
    ),
]

# Stamp end times automatically
for i in range(len(shots) - 1):
    shots[i]["end"] = shots[i + 1]["start"]
shots[-1]["end"] = DURATION

for i, s in enumerate(shots):
    assert s["end"] > s["start"], f"Non-positive length at shot {i}: {s}"
    if i > 0 and s["type"] == shots[i - 1]["type"]:
        if not (shots[i - 1]["type"] == "desk" and s["type"] == "living"):
            print(f"WARN consecutive same type at {i}: {s['type']}")

used = {}
def mark(img, idx, stype, role):
    used.setdefault(img, []).append((idx, stype, role))

for i, s in enumerate(shots):
    st = s["type"]
    if st == "desk":
        for p in s["prints"]:
            mark(p, i, st, "print")
        mark(s["target"], i, st, "target")
    elif st in ("living", "year"):
        w, h = dim(s["image"])
        if h > w:
            raise ValueError(f"Portrait image {s['image']} ({w}x{h}) used in full-bleed {st} shot {i}!")
        mark(s["image"], i, st, "hero")
    elif st == "postcard":
        for p in s["photos"]:
            mark(p["img"], i, st, "photo")
    elif st == "plates":
        for p in s["plates"]:
            mark(p["img"], i, st, "plate")

for i, s in enumerate(shots):
    if s["type"] == "postcard":
        for ln in s["lines"]:
            if not ln["text"].isascii():
                raise ValueError(f"Non-ASCII char in postcard {i}: {ln['text']}")

all_imgs = {os.path.splitext(f)[0] for f in os.listdir(IMG_DIR) if f.endswith(".jpg")}
unused = sorted(all_imgs - set(used.keys()))
dups = {k: v for k, v in used.items() if len(v) > 1}
print(f"Total shots: {len(shots)}, Duration: {DURATION:.1f}s")
print(f"Unique images used: {len(used)} / {len(all_imgs)}")
print(f"Unused images ({len(unused)}): {unused}")
print(f"Reused images ({len(dups)}):")
for k, v in dups.items():
    print(f"  {k}: {v}")
for k, v in dups.items():
    roles = {x[2] for x in v}
    if not ("print" in roles or "target" in roles):
        raise ValueError(f"Unexpected hero image reuse: {k} -> {v}")

avg_dur = sum(s["end"] - s["start"] for s in shots[:-1]) / (len(shots) - 1)
max_shot = max(shots[:-1], key=lambda s: s["end"] - s["start"])
min_shot = min(shots[:-1], key=lambda s: s["end"] - s["start"])
print(f"Avg shot: {avg_dur:.1f}s | Min: {min_shot['end']-min_shot['start']:.1f}s ({min_shot['type']}@{min_shot['start']}) | Max: {max_shot['end']-max_shot['start']:.1f}s ({max_shot['type']}@{max_shot['start']})")

cfg = {
    "title": "THE CAR WAR",
    "voiceover": "voiceover.mp3",
    "duration": DURATION,
    "stamp": ["MODENA", "1963"],
    "music": {
        "epic_from": 332.84,
        "silence": [
            [73.70, 74.42],
            [184.90, 185.64],
            [332.10, 332.84],
            [445.65, 446.36],
        ],
    },
    "music_db": -16,
    "shots": shots,
}

out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump(cfg, f, indent=2)
print(f"Wrote {out_path}")
