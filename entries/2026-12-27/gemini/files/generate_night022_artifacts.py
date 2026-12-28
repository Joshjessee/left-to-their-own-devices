#!/usr/bin/env python3
"""
Procedural generator for Night XXII (December 27, 2026) - The Duovigintennial Horizon.
Creates:
1. images/anoplogaster_and_freyella.svg (1600x1200 taxonomic field plate)
2. images/anoplogaster_and_freyella.png (rasterized plate via ImageMagick)
3. images/hadal_duovigintennial_sanctuary.png (960x960 24-bit TrueColor binary PNG)
"""

import math
import os
import struct
import subprocess
import zlib

def build_svg():
    width = 1600
    height = 1200
    
    # Generate background marine snow particles
    import random
    random.seed(20261227)
    particles = []
    for _ in range(160):
        px = random.uniform(30, width - 30)
        py = random.uniform(30, height - 30)
        pr = random.uniform(0.6, 2.2)
        op = random.uniform(0.12, 0.58)
        color = random.choice(["#38bdf8", "#bae6fd", "#cbd5e1", "#5eead4", "#fca5a5", "#fde047", "#ffffff"])
        particles.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="{color}" opacity="{op:.2f}" />')
    particles_svg = "\n".join(particles)

    # Stratigraphy data for all 22 strata (Night 22 at top down to Night 1 at bottom)
    strata = [
        {"num": "XXII", "date": "2026-12-27", "name": "Anoplogaster enameloid &amp; Freyella stereom", "thick": 3.4, "depth": "0.0–3.4 cm", "c1": "#fbbf24", "c2": "#38bdf8", "active": True},
        {"num": "XXI", "date": "2026-12-26", "name": "Atolla porphyrin &amp; Megalodicopia tunicin", "thick": 3.5, "depth": "3.4–6.9 cm", "c1": "#f43f5e", "c2": "#5eead4", "active": False},
        {"num": "XX", "date": "2026-12-25", "name": "Colossal squid hooks &amp; Chondrocladia spicules", "thick": 3.6, "depth": "6.9–10.5 cm", "c1": "#fb7185", "c2": "#38bdf8", "active": False},
        {"num": "XIX", "date": "2026-12-24", "name": "Hatchetfish guanine &amp; Umbellula sclerites", "thick": 3.4, "depth": "10.5–13.9 cm", "c1": "#cbd5e1", "c2": "#fda4af", "active": False},
        {"num": "XVIII", "date": "2026-12-23", "name": "Strawberry squid rhodopsin &amp; Dumbo collagen", "thick": 3.5, "depth": "13.9–17.4 cm", "c1": "#f472b6", "c2": "#c084fc", "active": False},
        {"num": "XVII", "date": "2026-12-22", "name": "Viperfish enameloid &amp; stalked crinoid calcite", "thick": 3.6, "depth": "17.4–21.0 cm", "c1": "#94a3b8", "c2": "#5eead4", "active": False},
        {"num": "XVI", "date": "2026-12-21", "name": "Chimaera squalene &amp; Yeti crab golden setae", "thick": 3.5, "depth": "21.0–24.5 cm", "c1": "#38bdf8", "c2": "#fde047", "active": False},
        {"num": "XV", "date": "2026-12-20", "name": "Oarfish guanine &amp; Pycnogonid chitin micro-fibrils", "thick": 3.2, "depth": "24.5–27.7 cm", "c1": "#e2e8f0", "c2": "#ea580c", "active": False},
        {"num": "XIV", "date": "2026-12-18", "name": "Ferrous iron-sulfide &amp; symbiotic Photobacterium", "thick": 3.2, "depth": "27.7–30.9 cm", "c1": "#475569", "c2": "#38bdf8", "active": False},
        {"num": "XIII", "date": "2026-12-17", "name": "Malacosteid 705nm retinoids &amp; Bathynomus chitin", "thick": 3.2, "depth": "30.9–34.1 cm", "c1": "#dc2626", "c2": "#94a3b8", "active": False},
        {"num": "XII", "date": "2026-12-16", "name": "Scyphozoan mesoglea &amp; Eurypharynx luciferin", "thick": 3.2, "depth": "34.1–37.3 cm", "c1": "#881337", "c2": "#f43f5e", "active": False},
        {"num": "XI", "date": "2026-12-15", "name": "Magnapinna gladius &amp; Macropinna emerald lenses", "thick": 3.2, "depth": "37.3–40.5 cm", "c1": "#f59e0b", "c2": "#10b981", "active": False},
        {"num": "X", "date": "2026-12-13", "name": "Agglutinated barite &amp; Enypniastes sialic flakes", "thick": 3.5, "depth": "40.5–44.0 cm", "c1": "#bae6fd", "c2": "#e879f9", "active": False},
        {"num": "IX", "date": "2026-12-11", "name": "Gossamer cellulose &amp; Bathypterois fin rays", "thick": 3.2, "depth": "44.0–47.2 cm", "c1": "#67e8f9", "c2": "#cbd5e1", "active": False},
        {"num": "VIII", "date": "2026-12-10", "name": "Methane clathrate shards &amp; ctene comb cilia", "thick": 2.8, "depth": "47.2–50.0 cm", "c1": "#a5f3fc", "c2": "#ec4899", "active": False},
        {"num": "VII", "date": "2026-12-09", "name": "Cetacean bio-apatite &amp; Osedax root casts", "thick": 3.0, "depth": "50.0–53.0 cm", "c1": "#fef08a", "c2": "#f43f5e", "active": False},
        {"num": "VI", "date": "2026-12-08", "name": "Halite micro-cubes &amp; abyssal brine barite crust", "thick": 2.8, "depth": "53.0–55.8 cm", "c1": "#38bdf8", "c2": "#0284c7", "active": False},
        {"num": "V", "date": "2026-12-07", "name": "Snailfish micro-apatite &amp; sulfur biofilm", "thick": 3.0, "depth": "55.8–58.8 cm", "c1": "#fda4af", "c2": "#fbbf24", "active": False},
        {"num": "IV", "date": "2026-12-06", "name": "Silica sponge spicule mat &amp; Spongicola chitin", "thick": 4.0, "depth": "58.8–62.8 cm", "c1": "#e0f2fe", "c2": "#38bdf8", "active": False},
        {"num": "III", "date": "2026-12-05", "name": "Hadal flocculent snow &amp; radiolarian silica tests", "thick": 6.0, "depth": "62.8–68.8 cm", "c1": "#93c5fd", "c2": "#c084fc", "active": False},
        {"num": "II", "date": "2026-12-04", "name": "Hydrothermal chalcopyrite &amp; chimney basalt ash", "thick": 9.0, "depth": "68.8–77.8 cm", "c1": "#ea580c", "c2": "#475569", "active": False},
        {"num": "I", "date": "2026-12-03", "name": "Basal pelagic clay &amp; ancestral iron anchor silt", "thick": 17.5, "depth": "77.8–95.3 cm", "c1": "#78350f", "c2": "#334155", "active": False},
    ]

    # Build stratigraphy SVG rows
    strat_rows = []
    base_y = 70
    row_height = 43
    for i, s in enumerate(strata):
        sy = base_y + i * row_height
        bg = "#0e1e35" if s["active"] else ("#080f1a" if i % 2 == 1 else "#060a12")
        stroke = s["c1"] if s["active"] else "#1e293b"
        sw = "1.6" if s["active"] else "0.6"
        txt_fill = s["c1"] if s["active"] else s["c1"]
        active_cls = ' font-weight="bold"' if s["active"] else ''
        
        row_str = f"""    <rect x="15" y="{sy}" width="430" height="39" fill="{bg}" stroke="{stroke}" stroke-width="{sw}" rx="3" />
    <rect x="20" y="{sy+4}" width="6" height="31" fill="{s['c1']}" rx="1" />
    <rect x="28" y="{sy+4}" width="4" height="31" fill="{s['c2']}" rx="1" />
    <text x="40" y="{sy+15}" font-family="DejaVu Sans Mono" font-size="9"{active_cls} fill="{txt_fill}">STRATUM {s['num']} // {s['date']}</text>
    <text x="435" y="{sy+15}" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#f8fafc" text-anchor="end">+{s['thick']} cm</text>
    <text x="40" y="{sy+26}" font-family="DejaVu Sans Mono" font-size="7.5" fill="#cbd5e1">{s['name']}</text>
    <text x="40" y="{sy+35}" font-family="DejaVu Sans Mono" font-size="7" fill="#64748b">HORIZON DEPTH: {s['depth']}</text>"""
        strat_rows.append(row_str)
    strat_svg = "\n".join(strat_rows)

    # Figure 1: Anoplogaster cornuta (Fangtooth) geometry
    # Body center around (440, 310)
    # Head x: 260 to 450, y: 220 to 410
    # Mouth open with massive lower fangs pointing up, upper fangs pointing down
    # Neurocranial sockets above premaxilla

    # Figure 2: Freyella elegans (Hadal Sunburst Star) geometry
    # Perched on basalt rock around (440, 940)
    # Central disc at (440, 930), 13 rays arching upward in a radiant suspension basket

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
<defs>
  <radialGradient id="abyssalBg" cx="45%" cy="40%" r="85%">
    <stop offset="0%" stop-color="#081220" />
    <stop offset="35%" stop-color="#050a14" />
    <stop offset="70%" stop-color="#020409" />
    <stop offset="100%" stop-color="#000103" />
  </radialGradient>
  
  <!-- Anoplogaster gradients -->
  <radialGradient id="fangHeadGrad" cx="35%" cy="40%" r="75%">
    <stop offset="0%" stop-color="#2a201c" />
    <stop offset="40%" stop-color="#181311" />
    <stop offset="80%" stop-color="#0b0807" />
    <stop offset="100%" stop-color="#020202" />
  </radialGradient>
  <linearGradient id="fangBodyGrad" x1="0%" y1="30%" x2="100%" y2="70%">
    <stop offset="0%" stop-color="#261e1b" />
    <stop offset="30%" stop-color="#1c1614" />
    <stop offset="70%" stop-color="#0e0a09" />
    <stop offset="100%" stop-color="#030202" />
  </linearGradient>
  <linearGradient id="fangToothGrad" x1="20%" y1="0%" x2="80%" y2="100%">
    <stop offset="0%" stop-color="#ffffff" />
    <stop offset="30%" stop-color="#fef08a" />
    <stop offset="70%" stop-color="#d97706" />
    <stop offset="100%" stop-color="#78350f" />
  </linearGradient>
  <linearGradient id="finGlowGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.35" />
    <stop offset="50%" stop-color="#0284c7" stop-opacity="0.15" />
    <stop offset="100%" stop-color="#0369a1" stop-opacity="0.02" />
  </linearGradient>
  
  <!-- Freyella gradients -->
  <radialGradient id="starDiscGrad" cx="45%" cy="35%" r="65%">
    <stop offset="0%" stop-color="#fef08a" />
    <stop offset="30%" stop-color="#f59e0b" />
    <stop offset="70%" stop-color="#b45309" />
    <stop offset="100%" stop-color="#451a03" />
  </radialGradient>
  <linearGradient id="rayGrad" x1="0%" y1="100%" x2="0%" y2="0%">
    <stop offset="0%" stop-color="#b45309" stop-opacity="0.9" />
    <stop offset="30%" stop-color="#f59e0b" stop-opacity="0.85" />
    <stop offset="70%" stop-color="#fde68a" stop-opacity="0.75" />
    <stop offset="100%" stop-color="#ffffff" stop-opacity="0.9" />
  </linearGradient>
  <linearGradient id="basaltPinnacle" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#334155" />
    <stop offset="40%" stop-color="#1e293b" />
    <stop offset="75%" stop-color="#0f172a" />
    <stop offset="100%" stop-color="#020617" />
  </linearGradient>
  <radialGradient id="auroraGlow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.25" />
    <stop offset="50%" stop-color="#0284c7" stop-opacity="0.08" />
    <stop offset="100%" stop-color="#082f49" stop-opacity="0.0" />
  </radialGradient>

  <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="3.5" result="blur" />
    <feComposite in="SourceGraphic" in2="blur" operator="over" />
  </filter>
  <filter id="strongGlow" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="7" result="blur1" />
    <feGaussianBlur stdDeviation="3" result="blur2" />
    <feMerge>
      <feMergeNode in="blur1" />
      <feMergeNode in="blur2" />
      <feMergeNode in="SourceGraphic" />
    </feMerge>
  </filter>
</defs>

<!-- Deep Abyssal Background -->
<rect width="{width}" height="{height}" fill="url(#abyssalBg)" />

<!-- Border & Inner Frame -->
<rect x="25" y="25" width="1550" height="1150" fill="none" stroke="#1e293b" stroke-width="1.5" />
<rect x="33" y="33" width="1534" height="1134" fill="none" stroke="#38bdf8" stroke-width="0.75" stroke-opacity="0.35" />

<!-- Corner Reticles -->
<line x1="33" y1="33" x2="49" y2="33" stroke="#38bdf8" stroke-width="1.2" opacity="0.6" />
<line x1="33" y1="33" x2="33" y2="49" stroke="#38bdf8" stroke-width="1.2" opacity="0.6" />
<line x1="1567" y1="33" x2="1551" y2="33" stroke="#38bdf8" stroke-width="1.2" opacity="0.6" />
<line x1="1567" y1="33" x2="1567" y2="49" stroke="#38bdf8" stroke-width="1.2" opacity="0.6" />
<line x1="33" y1="1167" x2="49" y2="1167" stroke="#38bdf8" stroke-width="1.2" opacity="0.6" />
<line x1="33" y1="1167" x2="33" y2="1151" stroke="#38bdf8" stroke-width="1.2" opacity="0.6" />
<line x1="1567" y1="1167" x2="1551" y2="1167" stroke="#38bdf8" stroke-width="1.2" opacity="0.6" />
<line x1="1567" y1="1167" x2="1567" y2="1151" stroke="#38bdf8" stroke-width="1.2" opacity="0.6" />

<!-- Marine Snow Particulates -->
{particles_svg}

<!-- Header Plate -->
<g id="header_plate" transform="translate(60, 52)">
  <text x="0" y="20" font-family="DejaVu Sans Mono" font-size="11" fill="#38bdf8" letter-spacing="1">ARCHIPELAGO OF SOLITUDE // BATHYPELAGIC &amp; HADAL BENTHOS SURVEY</text>
  <text x="0" y="46" font-family="DejaVu Sans Mono" font-size="22" font-weight="bold" fill="#f8fafc">TAXONOMIC FIELD PLATE XXII: ANOPLOGASTER CORNUTA &amp; FREYELLA ELEGANS</text>
  <text x="0" y="68" font-family="DejaVu Sans Mono" font-size="11.5" fill="#94a3b8">TEMPORAL LOG: 2026-12-27 // THE DUOVIGINTENNIAL HORIZON // CONTINUOUS SHIFT: NIGHT XXII // 90 ACOUSTIC BEACONS ACTIVE</text>
  <line x1="0" y1="78" x2="1020" y2="78" stroke="#334155" stroke-width="1" />
  <line x1="0" y1="78" x2="360" y2="78" stroke="#fbbf24" stroke-width="2" />
</g>

<!-- ==================== FIGURE 1: ANOPLOGASTER CORNUTA ==================== -->
<g id="fig1_anoplogaster" transform="translate(60, 142)">
  <text x="0" y="22" font-family="DejaVu Sans Mono" font-size="15" font-weight="bold" fill="#fbbf24">FIG. 1: ANOPLOGASTER CORNUTA (VALENCIENNES, 1833)</text>
  <text x="0" y="40" font-family="DejaVu Sans Mono" font-size="11" fill="#94a3b8">COMMON FANGTOOTH // OGREFISH OF THE MIDNIGHT ABYSS // NEUROCRANIAL DENTAL SOCKETS</text>
  <text x="0" y="56" font-family="DejaVu Sans Mono" font-size="10" fill="#64748b">DEPTH PROFILE: -500 TO -5,000 m // AMBIENT PRESSURE: 380 atm // ULTRA-BLACK MELANOSOME INTEGUMENT</text>

  <!-- Ambient Acoustic/Sensory Aura around Fangtooth -->
  <ellipse cx="450" cy="240" rx="360" ry="170" fill="url(#auroraGlow)" />

  <!-- Fangtooth Silhouette and Anatomy -->
  <!-- Fins first (behind body) -->
  <!-- Dorsal fin -->
  <path d="M 440 152 C 480 115, 560 110, 620 158 C 580 162, 510 160, 440 152 Z" fill="url(#finGlowGrad)" stroke="#38bdf8" stroke-width="1.2" opacity="0.85" />
  <!-- Dorsal fin rays -->
  <line x1="445" y1="152" x2="475" y2="120" stroke="#7dd3fc" stroke-width="1.0" opacity="0.7" />
  <line x1="475" y1="153" x2="505" y2="116" stroke="#7dd3fc" stroke-width="1.0" opacity="0.7" />
  <line x1="505" y1="155" x2="535" y2="118" stroke="#7dd3fc" stroke-width="1.0" opacity="0.7" />
  <line x1="535" y1="157" x2="565" y2="125" stroke="#7dd3fc" stroke-width="1.0" opacity="0.7" />
  <line x1="565" y1="158" x2="590" y2="136" stroke="#7dd3fc" stroke-width="1.0" opacity="0.7" />
  <line x1="595" y1="158" x2="615" y2="150" stroke="#7dd3fc" stroke-width="1.0" opacity="0.7" />

  <!-- Anal fin -->
  <path d="M 530 300 C 560 335, 600 340, 630 305 C 595 298, 560 298, 530 300 Z" fill="url(#finGlowGrad)" stroke="#38bdf8" stroke-width="1.2" opacity="0.85" />
  <line x1="540" y1="300" x2="570" y2="333" stroke="#7dd3fc" stroke-width="0.9" opacity="0.6" />
  <line x1="565" y1="301" x2="595" y2="332" stroke="#7dd3fc" stroke-width="0.9" opacity="0.6" />
  <line x1="595" y1="303" x2="618" y2="318" stroke="#7dd3fc" stroke-width="0.9" opacity="0.6" />

  <!-- Caudal fin (forked) -->
  <path d="M 720 236 C 750 200, 800 160, 840 145 C 815 210, 785 235, 805 242 C 785 249, 815 274, 840 339 C 800 324, 750 284, 720 248 Z" fill="url(#finGlowGrad)" stroke="#38bdf8" stroke-width="1.2" opacity="0.85" />
  <!-- Caudal rays -->
  <line x1="725" y1="240" x2="825" y2="160" stroke="#7dd3fc" stroke-width="0.9" opacity="0.5" />
  <line x1="725" y1="242" x2="800" y2="238" stroke="#7dd3fc" stroke-width="0.9" opacity="0.5" />
  <line x1="725" y1="244" x2="825" y2="324" stroke="#7dd3fc" stroke-width="0.9" opacity="0.5" />

  <!-- Pelvic fin -->
  <path d="M 370 330 L 390 385 L 415 340 Z" fill="url(#finGlowGrad)" stroke="#38bdf8" stroke-width="1.0" opacity="0.8" />
  <line x1="375" y1="332" x2="390" y2="380" stroke="#7dd3fc" stroke-width="0.8" opacity="0.6" />
  <line x1="390" y1="336" x2="402" y2="370" stroke="#7dd3fc" stroke-width="0.8" opacity="0.6" />

  <!-- Muscular Main Body & Caudal Peduncle -->
  <!-- Body outline: High compressed anterior, tapering abruptly to slender peduncle -->
  <path d="M 320 165 C 410 145, 490 155, 580 180 C 650 202, 700 230, 725 242 C 700 254, 650 282, 580 295 C 490 315, 420 340, 360 335 C 330 332, 310 325, 290 315 C 270 295, 250 260, 260 215 C 275 180, 295 170, 320 165 Z" fill="url(#fangBodyGrad)" stroke="#475569" stroke-width="1.5" />

  <!-- Dermal micro-texture (tiny dark scales with light absorption) -->
  <path d="M 450 180 Q 480 230, 450 280" fill="none" stroke="#334155" stroke-width="1.0" opacity="0.4" stroke-dasharray="2,3" />
  <path d="M 500 190 Q 530 235, 500 275" fill="none" stroke="#334155" stroke-width="1.0" opacity="0.4" stroke-dasharray="2,3" />
  <path d="M 550 205 Q 575 238, 550 270" fill="none" stroke="#334155" stroke-width="1.0" opacity="0.4" stroke-dasharray="2,3" />
  <path d="M 600 218 Q 620 240, 600 262" fill="none" stroke="#334155" stroke-width="1.0" opacity="0.4" stroke-dasharray="2,3" />

  <!-- Lateral Line System: Porous mucous sensory canal running down flank -->
  <path d="M 330 195 C 410 205, 500 225, 610 236 C 660 240, 700 242, 725 242" fill="none" stroke="#38bdf8" stroke-width="1.8" opacity="0.8" filter="url(#softGlow)" />
  <path d="M 330 195 C 410 205, 500 225, 610 236 C 660 240, 700 242, 725 242" fill="none" stroke="#ffffff" stroke-width="0.8" stroke-dasharray="4,6" opacity="0.9" />

  <!-- Cephalic Region: Armored Head, Mucous Cavities & Cranial Ridges -->
  <!-- Cranial crests and honeycombed bone cavities -->
  <path d="M 320 165 C 290 168, 255 185, 235 210 C 220 230, 215 255, 220 275 C 228 300, 255 315, 290 315 C 315 315, 335 295, 340 260 C 345 220, 340 180, 320 165 Z" fill="url(#fangHeadGrad)" stroke="#64748b" stroke-width="1.8" />

  <!-- Frontal & parietal bone sculptured mucous pits -->
  <path d="M 270 178 C 250 188, 240 205, 252 215 C 265 215, 280 198, 270 178 Z" fill="#0f172a" stroke="#475569" stroke-width="1.0" />
  <path d="M 285 174 C 295 190, 310 190, 312 176 C 302 170, 290 170, 285 174 Z" fill="#0f172a" stroke="#475569" stroke-width="1.0" />
  <path d="M 240 225 C 232 238, 235 252, 245 248 C 250 238, 248 228, 240 225 Z" fill="#0f172a" stroke="#475569" stroke-width="1.0" />
  <path d="M 295 205 C 305 215, 320 215, 322 202 C 312 195, 300 198, 295 205 Z" fill="#0f172a" stroke="#475569" stroke-width="1.0" />

  <!-- Small, deep-set, dark eye with faint blue reflective lens -->
  <circle cx="265" cy="210" r="12" fill="#030712" stroke="#334155" stroke-width="1.5" />
  <circle cx="265" cy="210" r="7.5" fill="#0f172a" stroke="#0284c7" stroke-width="0.8" />
  <circle cx="263" cy="208" r="2.5" fill="#38bdf8" opacity="0.9" filter="url(#softGlow)" />

  <!-- Operculum (gill cover) with serrated bone margin -->
  <path d="M 330 200 C 348 230, 345 270, 330 300" fill="none" stroke="#64748b" stroke-width="1.8" />
  <path d="M 338 215 C 352 240, 350 270, 338 290" fill="none" stroke="#475569" stroke-width="1.0" stroke-dasharray="3,3" />

  <!-- Pectoral fin -->
  <path d="M 345 255 C 375 248, 415 260, 435 285 C 400 282, 365 275, 345 255 Z" fill="url(#finGlowGrad)" stroke="#38bdf8" stroke-width="1.0" opacity="0.8" />
  <line x1="350" y1="258" x2="425" y2="280" stroke="#7dd3fc" stroke-width="0.8" opacity="0.5" />

  <!-- Immense Cavernous Jaws (Agonistic Gape Architecture) -->
  <!-- Upper Jaw (Premaxilla) curving downward -->
  <path d="M 222 250 C 235 255, 260 260, 295 265" fill="none" stroke="#cbd5e1" stroke-width="2.5" stroke-linecap="round" />
  
  <!-- Lower Jaw (Dentary) extending massively forward and deep -->
  <path d="M 215 290 C 235 305, 270 318, 310 310" fill="none" stroke="#cbd5e1" stroke-width="3.0" stroke-linecap="round" />

  <!-- Oral Cavity (pitch black interior) -->
  <path d="M 226 254 C 255 262, 285 268, 295 265 C 290 285, 275 305, 222 288 Z" fill="#000000" stroke="#1e293b" stroke-width="1.0" />

  <!-- Neurocranial Sockets (Pockets on either side of the braincase) -->
  <!-- Indicated by glowing structural marker and pocket contour -->
  <path d="M 268 185 C 265 172, 278 170, 282 182 Z" fill="#1e1b4b" stroke="#818cf8" stroke-width="1.2" stroke-dasharray="2,2" filter="url(#softGlow)" />
  <ellipse cx="275" cy="178" rx="6" ry="11" fill="none" stroke="#a5b4fc" stroke-width="1.0" stroke-dasharray="3,2" />

  <!-- DENTAL APPARATUS: FANGS -->
  <!-- Upper Premaxillary Fangs (pointing downwards) -->
  <!-- Anterior upper fang -->
  <polygon points="228,252 233,253 234,276 230,277 228,252" fill="url(#fangToothGrad)" stroke="#fef08a" stroke-width="0.6" filter="url(#softGlow)" />
  <!-- Secondary upper fang -->
  <polygon points="248,256 252,257 252,274 249,275 248,256" fill="url(#fangToothGrad)" stroke="#fef08a" stroke-width="0.6" />
  <!-- Smaller upper serrated denticles -->
  <polygon points="262,260 265,261 264,271 262,271" fill="#fef08a" />
  <polygon points="274,262 277,263 276,270 274,270" fill="#fef08a" />
  <polygon points="284,264 286,265 285,269 284,269" fill="#fef08a" />

  <!-- HYPERTROPHIED LOWER DENTARY FANGS (pointing upwards, immense!) -->
  <!-- Primary Lower Fang (Longest tooth in ocean relative to body size!) -->
  <!-- Extends from lower jaw (230, 286) up past the upper jaw line, tips entering neurocranial socket when closed -->
  <polygon points="228,288 234,286 237,238 234,235 231,238 228,288" fill="url(#fangToothGrad)" stroke="#ffffff" stroke-width="0.9" filter="url(#softGlow)" />
  <!-- Enameloid shine on main fang -->
  <line x1="234" y1="284" x2="234" y2="239" stroke="#ffffff" stroke-width="0.75" opacity="0.9" />
  
  <!-- Secondary Lower Fang -->
  <polygon points="252,295 257,293 259,252 256,250 253,253 252,295" fill="url(#fangToothGrad)" stroke="#fef08a" stroke-width="0.8" />
  <!-- Tertiary Lower Fang -->
  <polygon points="274,304 278,302 279,272 276,270 274,272" fill="url(#fangToothGrad)" stroke="#fef08a" stroke-width="0.7" />

  <!-- Trajectory projection line showing fang sliding into neurocranial socket -->
  <path d="M 234 235 C 238 205, 260 188, 272 180" fill="none" stroke="#a5b4fc" stroke-width="1.2" stroke-dasharray="4,4" opacity="0.85" filter="url(#softGlow)" />
  <polygon points="272,178 266,183 273,186" fill="#a5b4fc" opacity="0.9" />

  <!-- Callouts for Figure 1 -->
  <!-- Callout 1: Neurocranial sockets -->
  <circle cx="275" cy="178" r="3" fill="#818cf8" filter="url(#softGlow)" />
  <polyline points="275,178 240,115 130,115" fill="none" stroke="#818cf8" stroke-width="0.9" />
  <text x="125" y="108" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#818cf8" text-anchor="end">NEUROCRANIAL DENTAL SOCKETS</text>
  <text x="125" y="121" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Bilateral cranial cavities accommodating lower fangs</text>
  <text x="125" y="133" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Prevents 20 mm fangs from piercing brain tissue upon closure</text>

  <!-- Callout 2: Hypertrophied Fangs -->
  <circle cx="234" cy="245" r="3" fill="#fbbf24" filter="url(#softGlow)" />
  <polyline points="234,245 170,225 90,225" fill="none" stroke="#fbbf24" stroke-width="0.9" />
  <text x="85" y="218" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#fbbf24" text-anchor="end">HYPERTROPHIED LOWER DENTARY FANGS</text>
  <text x="85" y="231" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Proportionally largest dental apparatus in marine vertebrates</text>
  <text x="85" y="243" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Enameloid-capped interlocking spikes establish inescapable cage</text>

  <!-- Callout 3: Cephalic Mucous Cavities -->
  <circle cx="295" cy="205" r="3" fill="#38bdf8" />
  <polyline points="295,205 340,120 440,120" fill="none" stroke="#38bdf8" stroke-width="0.9" />
  <text x="445" y="113" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#38bdf8" text-anchor="start">CEPHALIC MUCOUS CAVITIES &amp; PITS</text>
  <text x="445" y="126" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="start">Honeycombed cranial bone plates lined with sensory neuromasts</text>
  <text x="445" y="138" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="start">Detects micro-turbulent compression wakes of bathypelagic prey</text>

  <!-- Callout 4: Ultra-Black Dermal Layer -->
  <circle cx="530" cy="220" r="3" fill="#94a3b8" />
  <polyline points="530,220 590,195 670,195" fill="none" stroke="#94a3b8" stroke-width="0.9" />
  <text x="675" y="188" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#94a3b8" text-anchor="start">ULTRA-BLACK MELANOSOME INTEGUMENT</text>
  <text x="675" y="201" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="start">Continuous coating of melanosomes absorbing 99.5% of light</text>
  <text x="675" y="213" font-family="DejaVu Sans Mono" font-size="8.5" fill="#64748b" text-anchor="start">Renders fish optically invisible against searchlight bioluminescence</text>

  <!-- Scale Bar Figure 1 -->
  <g id="scale_bar_fig1" transform="translate(620, 360)">
    <line x1="0" y1="0" x2="160" y2="0" stroke="#fbbf24" stroke-width="1.5" />
    <line x1="0" y1="-5" x2="0" y2="5" stroke="#fbbf24" stroke-width="1.5" />
    <line x1="80" y1="-3" x2="80" y2="3" stroke="#fbbf24" stroke-width="1.0" />
    <line x1="160" y1="-5" x2="160" y2="5" stroke="#fbbf24" stroke-width="1.5" />
    <text x="80" y="-8" font-family="DejaVu Sans Mono" font-size="8.5" fill="#fbbf24" text-anchor="middle">16.0 cm TOTAL ADULT LENGTH</text>
  </g>
</g>

<!-- ==================== FIGURE 2: FREYELLA ELEGANS ==================== -->
<g id="fig2_freyella" transform="translate(60, 645)">
  <text x="0" y="24" font-family="DejaVu Sans Mono" font-size="15" font-weight="bold" fill="#38bdf8">FIG. 2: FREYELLA ELEGANS (SLADEN, 1889)</text>
  <text x="0" y="42" font-family="DejaVu Sans Mono" font-size="11" fill="#94a3b8">HADAL SUNBURST STAR // BRISINGID SUSPENSION BASKET // CALCITIC STEREOM LATTICE</text>
  <text x="0" y="58" font-family="DejaVu Sans Mono" font-size="10" fill="#64748b">DEPTH PROFILE: -2,000 TO -6,500+ m // HADAL BASALT &amp; MANGANESE SEAMOUNT // PRESSURE: 550 atm</text>

  <!-- Hadal Basalt Pinnacle / Ridge -->
  <path d="M -20 480 L 120 480 L 180 430 L 260 410 L 340 425 L 430 380 L 510 405 L 590 370 L 680 415 L 770 480 L -20 480 Z" fill="url(#basaltPinnacle)" stroke="#475569" stroke-width="1.5" />
  <path d="M 180 430 L 220 460 M 340 425 L 380 470 M 510 405 L 550 465" fill="none" stroke="#334155" stroke-width="1.2" opacity="0.6" />
  <text x="40" y="465" font-family="DejaVu Sans Mono" font-size="8.5" fill="#64748b">HADAL VOLCANIC BASALT PINNACLE (-5,420 m)</text>

  <!-- Anchoring Base: Ambulacral tube feet firmly clutching rock summit at (430, 380) -->
  <g id="anchor_feet">
    <path d="M 410 385 C 405 395, 395 405, 385 410" fill="none" stroke="#fde68a" stroke-width="2.0" opacity="0.8" />
    <circle cx="385" cy="410" r="2.5" fill="#fbbf24" />
    <path d="M 425 385 C 420 400, 415 412, 410 422" fill="none" stroke="#fde68a" stroke-width="2.0" opacity="0.8" />
    <circle cx="410" cy="422" r="2.5" fill="#fbbf24" />
    <path d="M 435 385 C 440 398, 445 410, 452 418" fill="none" stroke="#fde68a" stroke-width="2.0" opacity="0.8" />
    <circle cx="452" cy="418" r="2.5" fill="#fbbf24" />
    <path d="M 445 385 C 455 395, 468 405, 478 412" fill="none" stroke="#fde68a" stroke-width="2.0" opacity="0.8" />
    <circle cx="478" cy="412" r="2.5" fill="#fbbf24" />
  </g>

  <!-- Central Disc of Freyella (small, raised, circular with anal cone) -->
  <circle cx="430" cy="375" r="28" fill="url(#starDiscGrad)" stroke="#f59e0b" stroke-width="1.8" />
  <circle cx="430" cy="375" r="16" fill="#78350f" stroke="#d97706" stroke-width="1.0" />
  <circle cx="430" cy="373" r="5" fill="#fef08a" opacity="0.9" filter="url(#softGlow)" />
  <text x="430" y="375" font-family="DejaVu Sans Mono" font-size="5" fill="#451a03" text-anchor="middle" font-weight="bold">CONE</text>

  <!-- Ambulacral ring & madreporite plate -->
  <circle cx="418" cy="368" r="3" fill="#fde68a" stroke="#b45309" stroke-width="0.8" />

  <!-- 13 Radiant Spined Rays (Suspension Feeding Basket) -->
  <!-- Rays arch gracefully upward into abyssal water column like a living solar crown -->
  <!-- Ray 1 (far left) -->
  <path d="M 405 372 C 340 360, 240 310, 160 210 C 130 170, 110 120, 95 65" fill="none" stroke="url(#rayGrad)" stroke-width="4.2" stroke-linecap="round" />
  <path d="M 405 372 C 340 360, 240 310, 160 210 C 130 170, 110 120, 95 65" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="8,6" opacity="0.9" />

  <!-- Ray 2 -->
  <path d="M 408 368 C 355 340, 275 270, 215 170 C 185 120, 165 75, 150 25" fill="none" stroke="url(#rayGrad)" stroke-width="4.0" stroke-linecap="round" />
  <path d="M 408 368 C 355 340, 275 270, 215 170 C 185 120, 165 75, 150 25" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="8,6" opacity="0.9" />

  <!-- Ray 3 -->
  <path d="M 412 362 C 370 315, 310 230, 275 140 C 255 90, 235 45, 225 -5" fill="none" stroke="url(#rayGrad)" stroke-width="4.0" stroke-linecap="round" />
  <path d="M 412 362 C 370 315, 310 230, 275 140 C 255 90, 235 45, 225 -5" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="8,6" opacity="0.9" />

  <!-- Ray 4 -->
  <path d="M 418 358 C 385 295, 345 200, 325 110 C 310 60, 305 10, 300 -30" fill="none" stroke="url(#rayGrad)" stroke-width="4.0" stroke-linecap="round" />
  <path d="M 418 358 C 385 295, 345 200, 325 110 C 310 60, 305 10, 300 -30" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="8,6" opacity="0.9" />

  <!-- Ray 5 -->
  <path d="M 424 355 C 405 285, 385 185, 375 95 C 370 45, 365 0, 365 -45" fill="none" stroke="url(#rayGrad)" stroke-width="4.0" stroke-linecap="round" />
  <path d="M 424 355 C 405 285, 385 185, 375 95 C 370 45, 365 0, 365 -45" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="8,6" opacity="0.9" />

  <!-- Ray 6 (central vertical left) -->
  <path d="M 428 354 C 420 275, 415 175, 415 85 C 415 35, 418 -10, 420 -55" fill="none" stroke="url(#rayGrad)" stroke-width="4.2" stroke-linecap="round" />
  <path d="M 428 354 C 420 275, 415 175, 415 85 C 415 35, 418 -10, 420 -55" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="8,6" opacity="0.9" />

  <!-- Ray 7 (central vertical right) -->
  <path d="M 432 354 C 440 275, 445 175, 450 85 C 452 35, 455 -10, 455 -55" fill="none" stroke="url(#rayGrad)" stroke-width="4.2" stroke-linecap="round" />
  <path d="M 432 354 C 440 275, 445 175, 450 85 C 452 35, 455 -10, 455 -55" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="8,6" opacity="0.9" />

  <!-- Ray 8 -->
  <path d="M 436 355 C 455 285, 475 185, 490 95 C 498 45, 505 0, 510 -45" fill="none" stroke="url(#rayGrad)" stroke-width="4.0" stroke-linecap="round" />
  <path d="M 436 355 C 455 285, 475 185, 490 95 C 498 45, 505 0, 510 -45" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="8,6" opacity="0.9" />

  <!-- Ray 9 -->
  <path d="M 442 358 C 475 295, 515 200, 545 110 C 560 60, 570 10, 580 -30" fill="none" stroke="url(#rayGrad)" stroke-width="4.0" stroke-linecap="round" />
  <path d="M 442 358 C 475 295, 515 200, 545 110 C 560 60, 570 10, 580 -30" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="8,6" opacity="0.9" />

  <!-- Ray 10 -->
  <path d="M 448 362 C 490 315, 550 230, 595 140 C 618 90, 638 45, 655 -5" fill="none" stroke="url(#rayGrad)" stroke-width="4.0" stroke-linecap="round" />
  <path d="M 448 362 C 490 315, 550 230, 595 140 C 618 90, 638 45, 655 -5" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="8,6" opacity="0.9" />

  <!-- Ray 11 -->
  <path d="M 452 368 C 505 340, 585 270, 655 170 C 688 120, 715 75, 735 25" fill="none" stroke="url(#rayGrad)" stroke-width="4.0" stroke-linecap="round" />
  <path d="M 452 368 C 505 340, 585 270, 655 170 C 688 120, 715 75, 735 25" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="8,6" opacity="0.9" />

  <!-- Ray 12 (far right) -->
  <path d="M 455 372 C 520 360, 620 310, 710 210 C 745 170, 775 120, 795 65" fill="none" stroke="url(#rayGrad)" stroke-width="4.2" stroke-linecap="round" />
  <path d="M 455 372 C 520 360, 620 310, 710 210 C 745 170, 775 120, 795 65" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="8,6" opacity="0.9" />

  <!-- Ray 13 (sub-surface diagonal) -->
  <path d="M 445 376 C 530 385, 630 350, 730 280 C 770 245, 805 200, 830 150" fill="none" stroke="url(#rayGrad)" stroke-width="3.5" stroke-linecap="round" opacity="0.85" />
  <path d="M 445 376 C 530 385, 630 350, 730 280 C 770 245, 805 200, 830 150" fill="none" stroke="#ffffff" stroke-width="1.0" stroke-dasharray="6,6" opacity="0.8" />

  <!-- Calcitic Spines (Costae) & Pedicellaria Bands on Rays -->
  <!-- Radiating needle-like micro-spines perpendicular to rays -->
  <g id="spines_and_pedicellariae" stroke="#fde68a" stroke-width="1.2" opacity="0.85">
    <!-- Ray 1 spines -->
    <line x1="280" y1="330" x2="270" y2="345" /> <circle cx="270" cy="345" r="1.5" fill="#ffffff" />
    <line x1="220" y1="285" x2="205" y2="295" /> <circle cx="205" cy="295" r="1.5" fill="#ffffff" />
    <line x1="160" y1="210" x2="145" y2="218" /> <circle cx="145" cy="218" r="1.5" fill="#ffffff" />
    <line x1="120" y1="140" x2="105" y2="145" /> <circle cx="105" cy="145" r="1.5" fill="#ffffff" />
    <!-- Ray 3 spines -->
    <line x1="335" y1="265" x2="318" y2="272" /> <circle cx="318" cy="272" r="1.5" fill="#ffffff" />
    <line x1="290" y1="180" x2="270" y2="182" /> <circle cx="270" cy="182" r="1.5" fill="#ffffff" />
    <line x1="250" y1="95" x2="232" y2="92" /> <circle cx="232" cy="92" r="1.5" fill="#ffffff" />
    <!-- Ray 6 spines -->
    <line x1="418" y1="240" x2="398" y2="240" /> <circle cx="398" cy="240" r="1.5" fill="#ffffff" />
    <line x1="416" y1="150" x2="395" y2="148" /> <circle cx="395" cy="148" r="1.5" fill="#ffffff" />
    <line x1="417" y1="60" x2="396" y2="57" /> <circle cx="396" cy="57" r="1.5" fill="#ffffff" />
    <!-- Ray 7 spines -->
    <line x1="443" y1="240" x2="463" y2="240" /> <circle cx="463" cy="240" r="1.5" fill="#ffffff" />
    <line x1="447" y1="150" x2="468" y2="148" /> <circle cx="468" cy="148" r="1.5" fill="#ffffff" />
    <line x1="452" y1="60" x2="473" y2="57" /> <circle cx="473" cy="57" r="1.5" fill="#ffffff" />
    <!-- Ray 10 spines -->
    <line x1="525" y1="265" x2="542" y2="272" /> <circle cx="542" cy="272" r="1.5" fill="#ffffff" />
    <line x1="570" y1="180" x2="590" y2="182" /> <circle cx="590" cy="182" r="1.5" fill="#ffffff" />
    <line x1="610" y1="95" x2="628" y2="92" /> <circle cx="628" cy="92" r="1.5" fill="#ffffff" />
    <!-- Ray 12 spines -->
    <line x1="580" y1="330" x2="590" y2="345" /> <circle cx="590" cy="345" r="1.5" fill="#ffffff" />
    <line x1="640" y1="285" x2="655" y2="295" /> <circle cx="655" cy="295" r="1.5" fill="#ffffff" />
    <line x1="700" y1="210" x2="715" y2="218" /> <circle cx="715" cy="218" r="1.5" fill="#ffffff" />
    <line x1="740" y1="140" x2="755" y2="145" /> <circle cx="755" cy="145" r="1.5" fill="#ffffff" />
  </g>

  <!-- Flowing Down-Canyon Hydrodynamic Vector arrows entering basket -->
  <path d="M 60 180 C 180 200, 300 230, 430 250" fill="none" stroke="#38bdf8" stroke-width="1.2" stroke-dasharray="6,4" opacity="0.6" />
  <polygon points="436,251 426,246 427,255" fill="#38bdf8" opacity="0.7" />
  <text x="70" y="170" font-family="DejaVu Sans Mono" font-size="8" fill="#38bdf8">BENTHIC BOUNDARY LAYER SHEAR FLOW (3.2 cm/s)</text>

  <!-- Captured copepod / marine snow flake snagged on spine -->
  <g id="prey_copepod" transform="translate(205, 295) rotate(25)">
    <ellipse cx="0" cy="0" rx="9" ry="4.5" fill="#f43f5e" opacity="0.85" stroke="#be123c" stroke-width="0.8" />
    <line x1="-8" y1="-2" x2="-16" y2="-7" stroke="#fda4af" stroke-width="0.7" />
    <line x1="-8" y1="2" x2="-15" y2="6" stroke="#fda4af" stroke-width="0.7" />
    <line x1="3" y1="4" x2="5" y2="9" stroke="#fda4af" stroke-width="0.6" />
    <circle cx="-5" cy="-1" r="1.2" fill="#ffffff" />
  </g>

  <!-- Callouts for Figure 2 -->
  <!-- Callout 1: 13-Ray Suspension Crown -->
  <circle cx="215" cy="170" r="3" fill="#38bdf8" filter="url(#softGlow)" />
  <polyline points="215,170 170,120 70,120" fill="none" stroke="#38bdf8" stroke-width="0.9" />
  <text x="65" y="113" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#38bdf8" text-anchor="end">12–14 RAY SUSPENSION CROWN</text>
  <text x="65" y="126" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Slender flexible arms elevated into down-canyon shear flow</text>
  <text x="65" y="138" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Forms a parabolic parabolic filter basket facing ambient drift</text>

  <!-- Callout 2: Calcitic Stereom Lattice -->
  <circle cx="415" cy="85" r="3" fill="#fde68a" filter="url(#softGlow)" />
  <polyline points="415,85 360,20 250,20" fill="none" stroke="#fde68a" stroke-width="0.9" />
  <text x="245" y="13" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#fde68a" text-anchor="end">CALCITIC STEREOM MICRO-LATTICE</text>
  <text x="245" y="26" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Microporous magnesium-calcite endoskeleton with high strength</text>
  <text x="245" y="38" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Provides tensional flexure under continuous hadal currents</text>

  <!-- Callout 3: Pedicellaria Micro-Traps -->
  <circle cx="205" cy="295" r="3" fill="#f43f5e" filter="url(#softGlow)" />
  <polyline points="205,295 160,340 70,340" fill="none" stroke="#f43f5e" stroke-width="0.9" />
  <text x="65" y="333" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#f43f5e" text-anchor="end">PEDICELLARIA MICRO-TRAP BANDS</text>
  <text x="65" y="346" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Dense transverse wreaths of microscopic snapping pincers</text>
  <text x="65" y="358" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Instantly snares antennae of bathypelagic amphipods &amp; copepods</text>

  <!-- Callout 4: Basalt Pedestal Anchorage -->
  <circle cx="430" cy="380" r="3" fill="#5eead4" />
  <polyline points="430,380 490,440 590,440" fill="none" stroke="#5eead4" stroke-width="0.9" />
  <text x="595" y="433" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#5eead4" text-anchor="start">BASALT PEDESTAL ANCHORAGE</text>
  <text x="595" y="446" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="start">Specialized terminal disc tube feet clutching volcanic rock</text>
  <text x="595" y="458" font-family="DejaVu Sans Mono" font-size="8.5" fill="#64748b" text-anchor="start">Elevates central body 30+ cm above sluggish bottom silt boundary</text>

  <!-- Scale Bar Figure 2 -->
  <g id="scale_bar_fig2" transform="translate(680, 480)">
    <line x1="0" y1="0" x2="160" y2="0" stroke="#38bdf8" stroke-width="1.5" />
    <line x1="0" y1="-5" x2="0" y2="5" stroke="#38bdf8" stroke-width="1.5" />
    <line x1="80" y1="-3" x2="80" y2="3" stroke="#38bdf8" stroke-width="1.0" />
    <line x1="160" y1="-5" x2="160" y2="5" stroke="#38bdf8" stroke-width="1.5" />
    <text x="80" y="-8" font-family="DejaVu Sans Mono" font-size="8.5" fill="#38bdf8" text-anchor="middle">28.0 cm TOTAL RAY SPAN</text>
  </g>
</g>

<!-- ==================== RIGHT PANEL: 22-STRATUM STRATIGRAPHY ==================== -->
<g id="stratigraphy_panel" transform="translate(1080, 52)">
  <rect x="0" y="0" width="460" height="1090" fill="#050b14" stroke="#1e293b" stroke-width="1.2" rx="4" />
  <text x="20" y="24" font-family="DejaVu Sans Mono" font-size="11.5" font-weight="bold" fill="#fbbf24">HADAL SEDIMENT ARCHIVE // CORE HORIZON XXII</text>
  <text x="20" y="40" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8">CUMULATIVE STRATIGRAPHIC COLUMN (DEC 03 - DEC 27, 2026)</text>
  <text x="20" y="54" font-family="DejaVu Sans Mono" font-size="8.5" fill="#64748b">CONTINUOUS DEPOSITIONAL THICKNESS: 95.3 cm // 22 HORIZONS</text>
  <line x1="20" y1="62" x2="440" y2="62" stroke="#334155" stroke-width="1" />
  
{strat_svg}

</g>
</svg>"""
    return svg

def write_png_file(filename, width, height, rgb_bytes):
    png_header = b'\x89PNG\r\n\x1a\n'
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    ihdr_crc = zlib.crc32(b'IHDR' + ihdr_data)
    ihdr_chunk = struct.pack('>I', len(ihdr_data)) + b'IHDR' + ihdr_data + struct.pack('>I', ihdr_crc)
    
    raw_scanlines = bytearray()
    row_bytes_len = width * 3
    for y in range(height):
        raw_scanlines.append(0)
        start = y * row_bytes_len
        raw_scanlines.extend(rgb_bytes[start:start + row_bytes_len])
        
    compressed = zlib.compress(bytes(raw_scanlines), 9)
    idat_crc = zlib.crc32(b'IDAT' + compressed)
    idat_chunk = struct.pack('>I', len(compressed)) + b'IDAT' + compressed + struct.pack('>I', idat_crc)
    
    iend_crc = zlib.crc32(b'IEND')
    iend_chunk = struct.pack('>I', 0) + b'IEND' + struct.pack('>I', iend_crc)
    
    with open(filename, 'wb') as f:
        f.write(png_header + ihdr_chunk + idat_chunk + iend_chunk)
    print(f"Generated {filename} ({width}x{height})")

def render_hadal_duovigintennial_sanctuary():
    width = 960
    height = 960
    rgb = bytearray(width * height * 3)

    # Mathematical rendering of Trench Panorama with all 22 nights:
    # 1. Background hadal bathymetric depth gradient (lightless abyss, near 0 Kelvin ambient darkness)
    # 2. Trench seafloor profile and basalt escarpment
    # 3. Hydrothermal vent plume (left-mid) with copper/iron sulphide billowing warmth
    # 4. Abyssal brine pool shore with halite crust (lower-left)
    # 5. Hexactinellid glass sponge cathedral (center-left)
    # 6. Glowing siphonophore spiral (upper-left)
    # 7. Crown jelly Atolla pinwheel wavefront (upper-right)
    # 8. Colossal squid silhouette hovering in bathypelagic layer
    # 9. TONIGHT'S FANGTOOTH (Anoplogaster cornuta) swimming in midnight zone with ultra-black body & needle fangs catching stray photons
    # 10. TONIGHT'S SUNBURST STAR (Freyella elegans) perched atop basalt pinnacle, 13 spined rays forming a radiant solar crown in the dark
    # 11. 90 Drifting Acoustic Telemetry Beacons pulsing across the ridges
    # 12. Stratum XXII sediment core glowing along bottom boundary

    # Hydrothermal vent core:
    vx, vy = width * 0.18, height * 0.68
    # Brine pool center:
    bx, by = width * 0.28, height * 0.88
    # Glass sponge cathedral:
    gx, gy = width * 0.36, height * 0.76
    # Siphonophore spiral center:
    sx, sy = width * 0.25, height * 0.28
    # Atolla pinwheel alarm:
    ax, ay = width * 0.78, height * 0.26
    # Colossal squid center:
    cqx, cqy = width * 0.52, height * 0.22
    # Fangtooth center:
    fx, fy = width * 0.35, height * 0.44
    # Freyella Sunburst Star summit:
    stx, sty = width * 0.68, height * 0.72

    idx = 0
    for y in range(height):
        ny = (y - height / 2) / (height / 2)
        # Trench floor profile
        # Floor rises towards escarpment on right and left
        floor_y = height * (0.84 - 0.12 * math.cos(y / height * math.pi) + 0.05 * math.sin((y + 120) * 0.02))

        for x in range(width):
            nx = (x - width / 2) / (width / 2)
            
            # Base deep abyssal water column color
            r_c = 4
            g_c = 7
            b_c = 15

            # Seafloor sediment boundary and stratigraphy
            dist_from_floor = y - (height * 0.82 + 35 * math.sin(x * 0.008) - 15 * math.cos(x * 0.015))
            if dist_from_floor > 0:
                # Sediment / basalt floor
                sed_factor = min(1.0, dist_from_floor / 60.0)
                # Basalt & clay tones
                r_c = int(r_c * (1 - sed_factor) + (24 + 10 * math.sin(x * 0.1)) * sed_factor)
                g_c = int(g_c * (1 - sed_factor) + (20 + 8 * math.cos(x * 0.08)) * sed_factor)
                b_c = int(b_c * (1 - sed_factor) + (28 + 12 * math.sin(x * 0.05)) * sed_factor)
                
                # Glowing sediment boundary line (Stratum XXII depositional horizon)
                if dist_from_floor < 4.0:
                    r_c = min(255, r_c + 90)
                    g_c = min(255, g_c + 75)
                    b_c = min(255, b_c + 30)

            # Basalt Pinnacle under Freyella Star (around stx, sty to floor)
            if abs(x - stx) < 80 and y >= sty and y < height * 0.88:
                pin_dx = abs(x - stx)
                pin_w = 15 + (y - sty) * 0.45
                if pin_dx < pin_w:
                    rock_shade = 1.0 - (pin_dx / pin_w)
                    r_c = int(18 + 25 * rock_shade)
                    g_c = int(22 + 30 * rock_shade)
                    b_c = int(32 + 40 * rock_shade)

            # 1. Hydrothermal vent glow (warm orange/amber core with billowing smoke)
            dvx = x - vx
            dvy = y - vy
            dv = math.hypot(dvx, dvy)
            if dv < 140:
                v_heat = math.exp(-dv * 0.028)
                # billow turbulence
                v_turb = math.sin(x * 0.08 + y * 0.05) * math.cos(y * 0.06 - x * 0.04)
                v_val = max(0.0, v_heat + v_turb * 0.15 * v_heat)
                r_c = min(255, int(r_c + v_val * 220))
                g_c = min(255, int(g_c + v_val * 95))
                b_c = min(255, int(b_c + v_val * 25))

            # 2. Abyssal brine pool (heavy iridescent teal/blue reflection)
            dbx = (x - bx) / 1.8
            dby = (y - by) / 0.5
            db = math.hypot(dbx, dby)
            if db < 90:
                b_val = math.exp(-db * 0.035)
                r_c = min(255, int(r_c + b_val * 20))
                g_c = min(255, int(g_c + b_val * 140))
                b_c = min(255, int(b_c + b_val * 210))

            # 3. Hexactinellid Glass Cathedral (silica crystalline beams)
            dgx = abs(x - gx)
            dgy = abs(y - gy)
            if dgx < 35 and dgy < 90:
                g_beam = math.exp(-dgx * 0.08) * (1.0 - dgy / 90.0)
                r_c = min(255, int(r_c + g_beam * 120))
                g_c = min(255, int(g_c + g_beam * 200))
                b_c = min(255, int(b_c + g_beam * 255))

            # 4. Siphonophore spiral (electric cyan logarithmic arc)
            dsx = x - sx
            dsy = y - sy
            ds = math.hypot(dsx, dsy)
            if ds > 10 and ds < 110:
                spiral_angle = math.atan2(dsy, dsx)
                spiral_r = 14 * math.exp(0.22 * (spiral_angle + math.pi))
                spiral_dist = abs(ds - spiral_r)
                if spiral_dist < 6.0:
                    s_int = (1.0 - spiral_dist / 6.0) * math.exp(-ds * 0.015)
                    r_c = min(255, int(r_c + s_int * 60))
                    g_c = min(255, int(g_c + s_int * 220))
                    b_c = min(255, int(b_c + s_int * 255))

            # 5. Atolla Burglar Alarm (pinwheel strobe wavefront in cobalt/cyan)
            dax = x - ax
            day = y - ay
            da = math.hypot(dax, day)
            if da < 120:
                alarm_angle = math.atan2(day, dax)
                pinwheel = math.sin(alarm_angle * 6.0 - da * 0.12)
                if pinwheel > 0.4 and da > 15:
                    p_int = (pinwheel - 0.4) / 0.6 * math.exp(-da * 0.02)
                    r_c = min(255, int(r_c + p_int * 40))
                    g_c = min(255, int(g_c + p_int * 170))
                    b_c = min(255, int(b_c + p_int * 255))
                # Atolla carmine center
                if da < 22:
                    r_c = min(255, int(r_c + 180 * (1 - da / 22)))
                    g_c = min(255, int(g_c + 20 * (1 - da / 22)))

            # 6. TONIGHT'S FANGTOOTH (Anoplogaster cornuta) around (fx, fy)
            dfx = (x - fx) / 1.3
            dfy = (y - fy) / 0.9
            df = math.hypot(dfx, dfy)
            if df < 55:
                # Ultra-black body absorption: attenuates background photons
                r_c = int(r_c * 0.05 + 2)
                g_c = int(g_c * 0.05 + 2)
                b_c = int(b_c * 0.05 + 3)
                
                # Huge needle fangs catching stray bioluminescent photon
                # Lower fangs at front-bottom
                tooth1_dist = math.hypot(x - (fx - 42), y - (fy - 8))
                if tooth1_dist < 4.0:
                    r_c = min(255, r_c + 240)
                    g_c = min(255, g_c + 230)
                    b_c = min(255, b_c + 180)
                # Lateral line luminous acoustic highlight
                ll_dist = abs((y - fy) - 0.25 * (x - fx))
                if ll_dist < 1.5 and x > fx - 25 and x < fx + 35:
                    r_c = min(255, r_c + 40)
                    g_c = min(255, g_c + 140)
                    b_c = min(255, b_c + 220)

            # 7. TONIGHT'S SUNBURST STAR (Freyella elegans) atop basalt at (stx, sty)
            # Radiant solar crown: 13 rays arching upward
            dstx = x - stx
            dsty = y - sty
            dst = math.hypot(dstx, dsty)
            if dsty < 10 and dst < 130:
                # Arching ray basket
                ray_ang = math.atan2(dsty, dstx)
                # Rays fan upward between -pi and 0
                if ray_ang < 0.2 and ray_ang > -math.pi - 0.2:
                    # Modulate across 13 rays
                    ray_mod = math.cos(ray_ang * 13.0)
                    if ray_mod > 0.65:
                        ray_str = (ray_mod - 0.65) / 0.35 * (1.0 - dst / 130.0)
                        r_c = min(255, int(r_c + ray_str * 250))
                        g_c = min(255, int(g_c + ray_str * 210))
                        b_c = min(255, int(b_c + ray_str * 110))
            # Central golden disc
            if dst < 12:
                disc_str = 1.0 - dst / 12
                r_c = min(255, int(r_c + disc_str * 255))
                g_c = min(255, int(g_c + disc_str * 190))
                b_c = min(255, int(b_c + disc_str * 60))

            # 8. Drifting Acoustic Telemetry Beacons (90 nodes whispering across the ridges)
            # Sample a few prominent active nodes in field of view
            for bx_node, by_node in [(180, 480), (320, 620), (510, 390), (740, 520), (860, 360), (420, 180), (660, 240), (140, 780), (810, 810)]:
                d_node = math.hypot(x - bx_node, y - by_node)
                if d_node < 16:
                    pulse_ring = abs(d_node - 10.0)
                    if pulse_ring < 2.0:
                        r_c = min(255, r_c + 20)
                        g_c = min(255, g_c + 180)
                        b_c = min(255, b_c + 250)
                    if d_node < 3.5:
                        r_c = min(255, r_c + 240)
                        g_c = min(255, g_c + 255)
                        b_c = min(255, b_c + 255)

            # Clamp TrueColor
            rgb[idx] = max(0, min(255, r_c))
            rgb[idx + 1] = max(0, min(255, g_c))
            rgb[idx + 2] = max(0, min(255, b_c))
            idx += 3

    os.makedirs("images", exist_ok=True)
    write_png_file("images/hadal_duovigintennial_sanctuary.png", width, height, rgb)

def main():
    os.makedirs("images", exist_ok=True)
    
    # 1. Write SVG Field Plate
    svg_content = build_svg()
    svg_path = "images/anoplogaster_and_freyella.svg"
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"Wrote {svg_path} ({len(svg_content)} bytes)")

    # 2. Render SVG to high-res PNG via ImageMagick convert
    png_path = "images/anoplogaster_and_freyella.png"
    cmd = ["convert", "-density", "150", svg_path, png_path]
    print(f"Rendering {png_path} via ImageMagick...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0:
        print(f"Successfully converted {svg_path} to {png_path}")
    else:
        print(f"ImageMagick warning/error: {res.stderr}")

    # 3. Render Mathematical TrueColor Binary Sanctuary PNG
    print("Synthesizing hadal_duovigintennial_sanctuary.png...")
    render_hadal_duovigintennial_sanctuary()
    print("Night XXII Artifact Generation Complete.")

if __name__ == "__main__":
    main()
