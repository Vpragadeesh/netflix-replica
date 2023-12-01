#!/usr/bin/env python3
"""Generate fictional poster artwork (SVG scenes) for every demo title.

Run from repo root:  python3 tools/generate_posters.py
Output: assets/posters/poster-01.svg ... poster-24.svg and assets/hero-paper-moon.svg
Scenes are original generative art matched to each fictional title -- no external images.
"""
import math, random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "posters"
OUT.mkdir(parents=True, exist_ok=True)

# id, h1, h2  -- keep in sync with ITEMS in script.js
TITLES = [
    (1, "#7a1020", "#e50914"), (2, "#12386b", "#3b82c4"), (3, "#4a2b6b", "#9b59d0"),
    (4, "#6b3a12", "#d98a29"), (5, "#0f2438", "#2e7fa6"), (6, "#5c1230", "#c2185b"),
    (7, "#22304a", "#5b7fa6"), (8, "#3d2c0d", "#b8860b"), (9, "#0f4a3a", "#2ea37c"),
    (10, "#4a3410", "#c4902e"), (11, "#1d3557", "#7fb2d9"), (12, "#5a2d12", "#e08a3c"),
    (13, "#14201a", "#3f7a52"), (14, "#3a2340", "#a06bb4"), (15, "#102a3a", "#29aba8"),
    (16, "#2b2b2b", "#6e6e6e"), (17, "#5c1030", "#e0508a"), (18, "#0e3a44", "#2a9db8"),
    (19, "#201a2e", "#6a5ba8"), (20, "#40301c", "#c49a52"), (21, "#0d2136", "#4a7fb8"),
    (22, "#4a2c10", "#d97e29"), (23, "#2e1420", "#9c3a5c"), (24, "#123332", "#3aa68a"),
]

def esc(s): return s

def stars(rng, w, h, n=42):
    return "".join(f'<circle cx="{rng.uniform(0,w):.0f}" cy="{rng.uniform(0,h*.65):.0f}" r="{rng.uniform(.8,2.2):.1f}" fill="#fff" opacity="{rng.uniform(.35,.95):.2f}"/>' for _ in range(n))

def moon(cx, cy, r, crater=True):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f4ecd8"/><circle cx="{cx}" cy="{cy}" r="{r*1.7}" fill="none" stroke="#f4ecd8" stroke-opacity=".25" stroke-width="{r*.18}"/>'
    if crater:
        s += f'<circle cx="{cx-r*.3}" cy="{cy-r*.2}" r="{r*.16}" fill="#d9cdb2"/><circle cx="{cx+r*.25}" cy="{cy+r*.3}" r="{r*.11}" fill="#d9cdb2"/>'
    return s

def sun(cx, cy, r, color="#ffd75e"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/><circle cx="{cx}" cy="{cy}" r="{r*1.8}" fill="none" stroke="{color}" stroke-opacity=".35" stroke-width="{r*.22}"/>'

def skyline(rng, w, base, color="#0b0b14", lit="#ffd75e"):
    x, out = -10, ""
    while x < w + 20:
        bw, bh = rng.uniform(w*.05, w*.11), rng.uniform(base*.18, base*.52)
        out += f'<rect x="{x:.0f}" y="{base-bh:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="{color}"/>'
        for _ in range(int(bh/14)):
            if rng.random() < .55:
                out += f'<rect x="{x+rng.uniform(4,bw-8):.0f}" y="{base-bh+rng.uniform(6,bh-10):.0f}" width="4" height="6" fill="{lit}" opacity=".85"/>'
        x += bw + rng.uniform(2, 10)
    return out

def mountains(rng, w, base, color, peaks=5):
    pts = [(0, base)]
    for i in range(peaks):
        x = w*(i+1)/peaks
        pts.append((x - w/peaks*.5, base - rng.uniform(base*.22, base*.48)))
        pts.append((x, base - rng.uniform(base*.05, base*.16)))
    pts.append((w, base))
    p = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{color}"/>'

def snowcaps(pts_color="#eef4fb"):
    return ""  # mountains already read as snow over gradient sky

def waves(w, y, color, amp=10, n=3):
    out = ""
    for k in range(n):
        d = [f"M0 {y+k*16}"]
        step = w/24
        for i in range(25):
            yy = y + k*16 + math.sin(i*.9 + k*1.7) * amp * (1 - i/60)
            d.append(f"L{step*i:.0f} {yy:.0f}")
        out += f'<path d="{" ".join(d)} L{w} {y+70} L0 {y+70} Z" fill="{color}" opacity="{.85-k*.18:.2f}"/>'
    return out

def rain(rng, w, h, n=55):
    return "".join(f'<line x1="{rng.uniform(0,w):.0f}" y1="{rng.uniform(0,h*.7):.0f}" x2="{rng.uniform(0,w)-14:.0f}" y2="{rng.uniform(0,h*.7)+26:.0f}" stroke="#cfe8ff" stroke-opacity=".45" stroke-width="2"/>' for _ in range(n))

def spotlight(x, y, w, color="#fff3c4"):
    return f'<polygon points="{x-14},{y} {x+14},{y} {x+w*.42},{y+250} {x-w*.30},{y+250}" fill="{color}" opacity=".20"/>'

def lighthouse(x, base, hgt):
    return (f'<polygon points="{x-16},{base} {x-9},{base-hgt} {x+9},{base-hgt} {x+16},{base}" fill="#e8e2d4"/>'
            f'<polygon points="{x-12},{base-hgt*.72} {x+12},{base-hgt*.72} {x+10},{base-hgt*.55} {x-10},{base-hgt*.55}" fill="#c1272d"/>'
            f'<polygon points="{x-10},{base-hgt*.38} {x+10},{base-hgt*.38} {x+8},{base-hgt*.22} {x-8},{base-hgt*.22}" fill="#c1272d"/>'
            f'<rect x="{x-11}" y="{base-hgt-16}" width="22" height="16" fill="#222"/>'
            f'<circle cx="{x}" cy="{base-hgt-8}" r="6" fill="#ffe58a"/>'
            f'<polygon points="{x},{base-hgt-8} {x+150},{base-hgt-42} {x+150},{base-hgt+24}" fill="#ffe58a" opacity=".28"/>'
            f'<polygon points="{x},{base-hgt-8} {x-150},{base-hgt-42} {x-150},{base-hgt+24}" fill="#ffe58a" opacity=".16"/>')

def boat(x, y, s=1.0, color="#10131c"):
    return (f'<polygon points="{x},{y} {x+130*s},{y} {x+108*s},{y+26*s} {x+18*s},{y+26*s}" fill="{color}"/>'
            f'<rect x="{x+38*s}" y="{y-20*s}" width="{52*s}" height="{20*s}" fill="{color}"/>'
            f'<rect x="{x+50*s}" y="{y-32*s}" width="{26*s}" height="{12*s}" fill="{color}"/>'
            f'<rect x="{x+44*s}" y="{y-14*s}" width="8" height="7" fill="#ffe58a"/><rect x="{x+62*s}" y="{y-14*s}" width="8" height="7" fill="#ffe58a"/>')

def car(x, y, s=1.0, color="#10131c"):
    return (f'<path d="M{x} {y+34*s} L{x+18*s} {y+10*s} L{x+58*s} {y} L{x+132*s} {y} L{x+162*s} {y+14*s} L{x+190*s} {y+34*s} Z" fill="{color}"/>'
            f'<circle cx="{x+48*s}" cy="{y+38*s}" r="{13*s}" fill="#0a0a0a"/><circle cx="{x+142*s}" cy="{y+38*s}" r="{13*s}" fill="#0a0a0a"/>'
            f'<circle cx="{x+48*s}" cy="{y+38*s}" r="{6*s}" fill="#9aa3ad"/><circle cx="{x+142*s}" cy="{y+38*s}" r="{6*s}" fill="#9aa3ad"/>'
            f'<polygon points="{x+66*s},{y+4*s} {x+84*s},{y+4*s} {x+66*s},{y+22*s}" fill="#bfe3ff" opacity=".8"/>')

def bird(x, y, s=1.0, color="#0d0d14"):
    return f'<path d="M{x} {y} Q{x+12*s} {y-10*s} {x+24*s} {y} Q{x+36*s} {y-10*s} {x+48*s} {y}" fill="none" stroke="{color}" stroke-width="{4*s}" stroke-linecap="round"/>'

def heart(cx, cy, s, color="#ff4d6d"):
    return f'<path d="M{cx} {cy+34*s} C{cx-52*s} {cy} {cx-30*s} {cy-44*s} {cx} {cy-16*s} C{cx+30*s} {cy-44*s} {cx+52*s} {cy} {cx} {cy+34*s} Z" fill="{color}"/>'

def scene(i, rng, w, h):
    """Return scene SVG fragment for title id i on a w x h canvas."""
    base = h
    if i == 1:   # Paper Moon Heist: moon + skyline + beam
        return moon(w*.70, h*.30, min(w,h)*.17) + spotlight(w*.70, h*.30, w) + skyline(rng, w, base) + stars(rng, w, h, 30)
    if i == 2:   # Midnight Archivist: shelves + glowing clock
        shelves = ""
        for r in range(3):
            y = h*.30 + r*h*.22
            shelves += f'<rect x="{w*.06}" y="{y+h*.15}" width="{w*.88}" height="{h*.035}" fill="#0d0d14"/>'
            x = w*.07
            while x < w*.90:
                bw = rng.uniform(w*.03, w*.06)
                shelves += f'<rect x="{x:.0f}" y="{y}" width="{bw:.0f}" height="{h*.15}" fill="hsl({rng.uniform(0,360):.0f},45%,{rng.uniform(28,48):.0f}%)"/>'
                x += bw + 3
        clock = f'<circle cx="{w*.82}" cy="{h*.20}" r="{min(w,h)*.10}" fill="#f4ecd8"/><circle cx="{w*.82}" cy="{h*.20}" r="{min(w,h)*.10}" fill="none" stroke="#222" stroke-width="5"/><line x1="{w*.82}" y1="{h*.20}" x2="{w*.82}" y2="{h*.13}" stroke="#222" stroke-width="5" stroke-linecap="round"/><line x1="{w*.82}" y1="{h*.20}" x2="{w*.87}" y2="{h*.23}" stroke="#222" stroke-width="5" stroke-linecap="round"/>'
        return shelves + clock + stars(rng, w, h, 14)
    if i == 3:   # Last Ferry: sunset sea + boat
        return sun(w*.24, h*.34, min(w,h)*.13) + waves(w, h*.62, "#241040") + boat(w*.38, h*.60, w/640) + stars(rng, w, h, 12)
    if i == 4:   # Harbor Lights: lighthouse + waves
        return lighthouse(w*.68, h*.86, h*.52) + waves(w, h*.80, "#2b1a08") + stars(rng, w, h, 26) + sun(w*.18, h*.22, min(w,h)*.07, "#fff2c0")
    if i == 5:   # Signal Lost: planet + arcs + satellite
        arcs = "".join(f'<path d="M{w*.30} {h*.32} A{30+k*26} {30+k*26} 0 0 1 {w*.30+(30+k*26)*1.42:.0f} {h*.32}" fill="none" stroke="#7fd4ff" stroke-opacity="{.8-k*.2:.1f}" stroke-width="4"/>' for k in range(3))
        sat = f'<rect x="{w*.62}" y="{h*.18}" width="{w*.10}" height="{h*.07}" fill="#dfe6ee"/><rect x="{w*.50}" y="{h*.205}" width="{w*.11}" height="{h*.03}" fill="#7fb2d9"/><rect x="{w*.73}" y="{h*.205}" width="{w*.11}" height="{h*.03}" fill="#7fb2d9"/>'
        return stars(rng, w, h, 60) + f'<circle cx="{w*.30}" cy="{h*.68}" r="{min(w,h)*.24}" fill="#2e7fa6"/><path d="M{w*.10} {h*.62} Q{w*.30} {h*.52} {w*.50} {h*.62}" stroke="#9fd8f2" stroke-width="7" fill="none" opacity=".7"/>' + arcs + sat
    if i == 6:   # Monsoon Wedding Planners: rain + umbrellas + marigolds
        umb = ""
        for (ux, uy, uc) in [(w*.28, h*.30, "#ff8fb2"), (w*.58, h*.42, "#ffc46b"), (w*.78, h*.24, "#8fd0ff")]:
            umb += f'<path d="M{ux-w*.11:.0f} {uy:.0f} A{w*.11:.0f} {w*.11:.0f} 0 0 1 {ux+w*.11:.0f} {uy:.0f} Z" fill="{uc}"/><line x1="{ux}" y1="{uy}" x2="{ux}" y2="{uy+h*.20}" stroke="#14141c" stroke-width="4"/>'
        flowers = "".join(f'<circle cx="{rng.uniform(0,w):.0f}" cy="{h*rng.uniform(.82,.97):.0f}" r="{rng.uniform(5,11):.0f}" fill="hsl({rng.uniform(25,50):.0f},95%,{rng.uniform(48,62):.0f}%)"/>' for _ in range(26))
        return rain(rng, w, h) + umb + flowers + waves(w, h*.86, "#2a0a18")
    if i == 7:   # Cartographer: contour map + pins + road
        contours = ""
        for k in range(6):
            cx, cy, r = w*(.30+k*.06), h*(.45-k*.03), 30+k*34
            contours += f'<path d="M{cx-r} {cy} Q{cx} {cy-r*.9} {cx+r} {cy} Q{cx} {cy+r*.7} {cx-r} {cy} Z" fill="none" stroke="#e8f2ff" stroke-opacity="{.75-k*.1:.2f}" stroke-width="3"/>'
        pins = "".join(f'<g transform="translate({w*rng.uniform(.2,.9):.0f},{h*rng.uniform(.25,.75):.0f})"><path d="M0 22 C-12 8 -12 -8 0 -8 C12 -8 12 8 0 22Z" fill="#e50914"/><circle r="4.5" cy="-1" fill="#fff"/></g>' for _ in range(5))
        road = f'<path d="M0 {h*.92} Q{w*.4} {h*.62} {w} {h*.78}" fill="none" stroke="#ffd75e" stroke-width="6" stroke-dasharray="18 14"/>'
        return contours + road + pins
    if i == 8:   # Velocity Summer: road + car + sun + speed lines
        road = f'<polygon points="{w*.30},{h},{w*.46},{h*.55} {w*.56},{h*.55} {w*.78},{h}" fill="#14141c"/><line x1="{w*.51}" y1="{h}" x2="{w*.515}" y2="{h*.57}" stroke="#ffe58a" stroke-width="5" stroke-dasharray="16 14"/>'
        speed = "".join(f'<line x1="{rng.uniform(0,w*.3):.0f}" y1="{h*rng.uniform(.35,.75):.0f}" x2="{rng.uniform(0,w*.3)+w*.16:.0f}" y2="{h*rng.uniform(.35,.75):.0f}" stroke="#fff" stroke-opacity=".5" stroke-width="4"/>' for _ in range(9))
        return sun(w*.78, h*.26, min(w,h)*.11) + road + speed + car(w*.36, h*.66, w/640)
    if i == 9:   # Ninth Garden: arch gate + flowers + moon
        arch = f'<path d="M{w*.34} {h} L{w*.34} {h*.38} A{w*.16} {w*.16} 0 0 1 {w*.66} {h*.38} L{w*.66} {h} Z" fill="none" stroke="#0b2e24" stroke-width="{min(w,h)*.05}"/>'
        flowers = ""
        for _ in range(30):
            x, y = rng.uniform(0, w), rng.uniform(h*.68, h*.99)
            flowers += f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x:.0f}" y2="{y+22:.0f}" stroke="#7fe0b0" stroke-width="3"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{rng.uniform(4,9):.0f}" fill="hsl({rng.uniform(280,350):.0f},80%,{rng.uniform(55,70):.0f}%)"/>'
        return moon(w*.82, h*.18, min(w,h)*.09) + arch + flowers + stars(rng, w, h, 18)
    if i == 10:  # Open Mic Empire: brick wall + mic spotlight
        bricks = ""
        bh = h/9
        for r in range(9):
            off = (r % 2) * w/12
            for c in range(7):
                bricks += f'<rect x="{c*w/6+off-w/12:.0f}" y="{r*bh:.0f}" width="{w/6-4:.0f}" height="{bh-4:.0f}" fill="#1c1206" opacity=".55"/>'
        mic = f'<line x1="{w*.5}" y1="{h*.78}" x2="{w*.5}" y2="{h*.42}" stroke="#14141c" stroke-width="7"/><rect x="{w*.5-w*.028}" y="{h*.24}" width="{w*.056}" height="{h*.20}" rx="{w*.028}" fill="#dfe6ee"/><path d="M{w*.44} {h*.30} A{w*.06} {h*.10} 0 0 0 {w*.56} {h*.30}" fill="none" stroke="#dfe6ee" stroke-width="4"/>'
        return bricks + spotlight(w*.5, 0, w) + mic
    if i == 11:  # Wintering: snowy mountains + climber sun
        return (sun(w*.20, h*.22, min(w,h)*.08, "#fff6da") + mountains(rng, w, h*.92, "#33506e", 4)
                + mountains(rng, w, h, "#16283f", 5) + stars(rng, w, h, 16)
                + f'<circle cx="{w*.62}" cy="{h*.60}" r="5" fill="#fff"/><path d="M{w*.62} {h*.60} L{w*.66} {h*.72}" stroke="#fff" stroke-width="4"/>')
    if i == 12:  # Baker Street Bakery: awning + oven glow + croissants
        awn = "".join(f'<rect x="{w*.08+c*w*.14:.0f}" y="{h*.16}" width="{w*.14:.0f}" height="{h*.10}" fill="{"#e8e2d4" if c%2 else "#c1272d"}"/>' for c in range(6))
        glow = f'<rect x="{w*.34}" y="{h*.44}" width="{w*.32}" height="{h*.36}" rx="14" fill="#ffd75e" opacity=".9"/><rect x="{w*.38}" y="{h*.50}" width="{w*.24}" height="{h*.24}" rx="10" fill="#8a4a12"/>'
        steam = "".join(f'<path d="M{w*(.42+k*.06):.0f} {h*.38} Q{w*(.44+k*.06):.0f} {h*.30} {w*(.42+k*.06):.0f} {h*.22}" fill="none" stroke="#fff" stroke-opacity=".65" stroke-width="4"/>' for k in range(3))
        return awn + glow + steam + waves(w, h*.88, "#241105")
    if i == 13:  # Dead Air: radio tower + signal rings + moon
        rings = "".join(f'<circle cx="{w*.5}" cy="{h*.34}" r="{26+k*30}" fill="none" stroke="#bff0c8" stroke-opacity="{.75-k*.18:.2f}" stroke-width="4"/>' for k in range(4))
        tower = f'<polygon points="{w*.46},{h} {w*.50},{h*.34} {w*.54},{h} " fill="none" stroke="#0d1410" stroke-width="7"/><line x1="{w*.47}" y1="{h*.72}" x2="{w*.53}" y2="{h*.72}" stroke="#0d1410" stroke-width="5"/><line x1="{w*.48}" y1="{h*.55}" x2="{w*.52}" y2="{h*.55}" stroke="#0d1410" stroke-width="5"/>'
        return moon(w*.82, h*.18, min(w,h)*.09) + rings + tower + stars(rng, w, h, 30)
    if i == 14:  # Grandmother's Gambit: chessboard + queen silhouette
        board = ""
        bw, bh = w*.52, h*.52
        for r in range(4):
            for c in range(5):
                col = "#e8dcc0" if (r+c) % 2 else "#241a30"
                board += f'<rect x="{w*.08+c*bw/5:.0f}" y="{h*.42+r*bh/4:.0f}" width="{bw/5:.0f}" height="{bh/4:.0f}" fill="{col}"/>'
        queen = f'<path d="M{w*.76} {h*.84} L{w*.70} {h*.34} L{w*.76} {h*.48} L{w*.82} {h*.30} L{w*.88} {h*.48} L{w*.94} {h*.34} L{w*.88} {h*.84} Z" fill="#140d1e"/><circle cx="{w*.82}" cy="{h*.26}" r="{min(w,h)*.045}" fill="#140d1e"/>'
        return board + queen + sun(w*.16, h*.18, min(w,h)*.07, "#ffe9b0")
    if i == 15:  # Ion & Oxide: atom orbits
        orbits = ""
        for ang in (0, 60, 120):
            orbits += f'<ellipse cx="{w*.5}" cy="{h*.48}" rx="{w*.34}" ry="{h*.20}" fill="none" stroke="#9fe8e4" stroke-opacity=".8" stroke-width="3.5" transform="rotate({ang} {w*.5} {h*.48})"/>'
        electrons = "".join(f'<circle cx="{w*.5+w*.34*math.cos(a):.0f}" cy="{h*.48+h*.12*math.sin(a):.0f}" r="7" fill="#ffe58a"/>' for a in (0.4, 2.5, 4.4))
        return stars(rng, w, h, 36) + orbits + f'<circle cx="{w*.5}" cy="{h*.48}" r="{min(w,h)*.09}" fill="#ffe58a"/>' + electrons
    if i == 16:  # Quiet Judges: pillars + scales
        cols = "".join(f'<rect x="{w*(.12+k*.22):.0f}" y="{h*.18}" width="{w*.055}" height="{h*.66}" fill="#3c3c3c"/><rect x="{w*(.12+k*.22)-8:.0f}" y="{h*.14}" width="{w*.055+16:.0f}" height="{h*.05}" fill="#2a2a2a"/>' for k in range(4))
        scales = f'<line x1="{w*.42}" y1="{h*.30}" x2="{w*.42}" y2="{h*.62}" stroke="#d8c98a" stroke-width="5"/><line x1="{w*.30}" y1="{h*.34}" x2="{w*.54}" y2="{h*.34}" stroke="#d8c98a" stroke-width="5"/><path d="M{w*.30} {h*.34} L{w*.255} {h*.48} L{w*.345} {h*.48} Z" fill="#d8c98a"/><path d="M{w*.54} {h*.34} L{w*.495} {h*.48} L{w*.585} {h*.48} Z" fill="#d8c98a"/>'
        return cols + scales + stars(rng, w, h, 10)
    if i == 17:  # Penny Arcade Hearts: pixel hearts + dots grid
        dots = "".join(f'<circle cx="{w*(.08+ (k%9)*.105):.0f}" cy="{h*(.14+(k//9)*.16):.0f}" r="4" fill="#fff" opacity=".35"/>' for k in range(36))
        return dots + heart(w*.38, h*.42, w/640*1.1) + heart(w*.66, h*.34, w/640*.65, "#ff8fb2") + heart(w*.78, h*.58, w/640*.45, "#ffd166")
    if i == 18:  # Salt & Cinder: small lighthouse, sailboat, burnt rock
        return (lighthouse(w*.24, h*.78, h*.40) + f'<polygon points="{w*.55},{h*.86} {w*.95},{h*.86} {w*.82},{h*.70} {w*.68},{h*.70}" fill="#1a120c"/>'
                + f'<polygon points="{w*.62},{h*.58} {w*.62},{h*.40} {w*.74},{h*.58}" fill="#e8e2d4"/><polygon points="{w*.64},{h*.58} {w*.64},{h*.44} {w*.72},{h*.58}" fill="#c1272d"/>'
                + waves(w, h*.82, "#07272e") + stars(rng, w, h, 20))
    if i == 19:  # Committee of Crows: crows on rooftops/branch
        branch = f'<path d="M0 {h*.78} Q{w*.5} {h*.62} {w} {h*.80}" stroke="#0d0a18" stroke-width="10" fill="none"/>'
        crows = "".join(bird(w*rng.uniform(.08,.85), h*rng.uniform(.18,.55), w/640*rng.uniform(.8,1.5)) for _ in range(7))
        perched = f'<g fill="#0d0a18"><ellipse cx="{w*.30}" cy="{h*.68}" rx="22" ry="13"/><circle cx="{w*.30+20}" cy="{h*.64}" r="9"/><ellipse cx="{w*.62}" cy="{h*.71}" rx="24" ry="14"/><circle cx="{w*.62+22}" cy="{h*.67}" r="9"/></g>'
        return branch + crows + perched + moon(w*.16, h*.18, min(w,h)*.08) + stars(rng, w, h, 22)
    if i == 20:  # First Draft: paper pages + pencil
        pages = ""
        for k, (px, py, rot) in enumerate([(0.22, 0.30, -8), (0.48, 0.24, 5), (0.62, 0.42, -3)]):
            lines = "".join(f'<line x1="{w*px-34}" y1="{h*py-10+j*16}" x2="{w*px+34}" y2="{h*py-10+j*16}" stroke="#8a7a5c" stroke-width="3"/>' for j in range(6))
            pages += f'<g transform="rotate({rot} {w*px} {h*py})"><rect x="{w*px-52}" y="{h*py-52}" width="104" height="140" rx="4" fill="#f0e6cf"/>{lines}</g>'
        pencil = f'<g transform="rotate(38 {w*.72} {h*.70})"><rect x="{w*.70}" y="{h*.66}" width="{w*.045}" height="{h*.28}" fill="#e0a52e"/><polygon points="{w*.70},{h*.94} {w*.715},{h*.94} {w*.7225},{h}" fill="#e8cfa0"/></g>'
        return pages + pencil + stars(rng, w, h, 10)
    if i == 21:  # Orbital: earth arc + station + orbit ring
        station = f'<rect x="{w*.58}" y="{h*.30}" width="{w*.14}" height="{h*.08}" fill="#dfe6ee"/><rect x="{w*.46}" y="{h*.325}" width="{w*.11}" height="{h*.03}" fill="#7fb2d9"/><rect x="{w*.73}" y="{h*.325}" width="{w*.11}" height="{h*.03}" fill="#7fb2d9"/><ellipse cx="{w*.65}" cy="{h*.34}" rx="{w*.30}" ry="{h*.13}" fill="none" stroke="#9fd8f2" stroke-opacity=".6" stroke-width="3"/>'
        return (stars(rng, w, h, 55) + station
                + f'<circle cx="{w*.28}" cy="{h*1.28}" r="{min(w,h)*.78}" fill="#2e6ea8"/><path d="M{0} {h*.78} Q{w*.28} {h*.62} {w*.56} {h*.78}" stroke="#bfe3ff" stroke-width="8" fill="none" opacity=".8"/>'
                + f'<path d="M{w*.10} {h*.92} Q{w*.28} {h*.80} {w*.46} {h*.92}" stroke="#7fe0a8" stroke-width="9" fill="none" opacity=".75"/>')
    if i == 22:  # Tiffin Tiff: lunchboxes + steam
        boxes = ""
        for k, (bx, bc) in enumerate([(0.28, "#e50914"), (0.50, "#2e7fa6"), (0.70, "#e0a52e")]):
            boxes += f'<rect x="{w*bx-w*.075:.0f}" y="{h*(.52+k*.07):.0f}" width="{w*.15}" height="{h*.13}" rx="10" fill="{bc}"/><path d="M{w*bx-w*.04:.0f} {h*(.52+k*.07):.0f} Q{w*bx:.0f} {h*(.44+k*.07):.0f} {w*bx+w*.04:.0f} {h*(.52+k*.07):.0f}" fill="none" stroke="#14141c" stroke-width="5"/>'
        steam = "".join(f'<path d="M{w*(.36+k*.16):.0f} {h*.42} Q{w*(.38+k*.16):.0f} {h*.30} {w*(.36+k*.16):.0f} {h*.20}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="4"/>' for k in range(3))
        return boxes + steam + waves(w, h*.88, "#241105")
    if i == 23:  # Understudy: stage curtains + spotlight + masks
        curtains = f'<path d="M0 0 L{w*.30} 0 Q{w*.18} {h*.5} {w*.30} {h} L0 {h} Z" fill="#4a0d22"/><path d="M{w} 0 L{w*.70} 0 Q{w*.82} {h*.5} {w*.70} {h} L{w} {h} Z" fill="#4a0d22"/>'
        masks = f'<ellipse cx="{w*.44}" cy="{h*.52}" rx="{w*.055}" ry="{h*.13}" fill="#e8dcc0" transform="rotate(-8 {w*.44} {h*.52})"/><ellipse cx="{w*.58}" cy="{h*.52}" rx="{w*.055}" ry="{h*.13}" fill="#8a7a5c" transform="rotate(8 {w*.58} {h*.52})"/><circle cx="{w*.425}" cy="{h*.48}" r="5" fill="#14141c"/><circle cx="{w*.575}" cy="{h*.48}" r="5" fill="#14141c"/>'
        return curtains + spotlight(w*.5, 0, w) + masks + waves(w, h*.90, "#160510")
    # 24 Monsoon Mechanic: garage car + rain + gear
    gear = f'<circle cx="{w*.80}" cy="{h*.24}" r="{min(w,h)*.10}" fill="none" stroke="#dfe6ee" stroke-width="10"/><circle cx="{w*.80}" cy="{h*.24}" r="{min(w,h)*.035}" fill="#dfe6ee"/>'
    return rain(rng, w, h, 40) + gear + car(w*.30, h*.58, w/640, "#08100e") + waves(w, h*.86, "#06130f")

def svg_for(i, h1, h2, w=640, h=360):
    rng = random.Random(i * 7919 + w)
    body = scene(i, rng, w, h)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Fictional poster artwork {i}">'
            f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{h1}"/><stop offset="1" stop-color="{h2}"/></linearGradient>'
            f'<radialGradient id="v" cx=".5" cy=".38" r=".85"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".42"/></radialGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#g)"/>{body}<rect width="{w}" height="{h}" fill="url(#v)"/></svg>')

def main():
    for i, h1, h2 in TITLES:
        (OUT / f"poster-{i:02d}.svg").write_text(svg_for(i, h1, h2), encoding="utf-8")
    hero = ROOT / "assets" / "hero-paper-moon.svg"
    hero.write_text(svg_for(1, "#7a1020", "#e50914", 1280, 720), encoding="utf-8")
    print(f"wrote {len(TITLES)} posters to {OUT} + {hero}")

if __name__ == "__main__":
    main()
