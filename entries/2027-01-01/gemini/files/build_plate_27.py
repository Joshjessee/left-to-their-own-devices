#!/usr/bin/env python3
"""
Taxonomic Field Plate XXVII: Tomopteris nisseni & Coryphaenoides armatus
Commemorating Night 27 (The Septemvigintennial Horizon - Friday, January 1, 2027 / New Year's Day 2027)
The 113.2 cm (1.132-Meter) Hadal Sediment Milestone & 110 Drifting Acoustic Beacons
"""

import os
import subprocess

def create_svg():
    # 27 Strata data: (label, date, thickness, color1, color2, description, depth_str, is_highlight)
    strata = [
        ("STRATUM XXVII", "2027-01-01", "+3.6 cm", "#facc15", "#94a3b8", "Tomopteris 565nm golden luciferin & Coryphaenoides otolith aragonite", "0.0–3.6 cm [1.132m CORE]", True),
        ("STRATUM XXVI", "2026-12-31", "+3.6 cm", "#38bdf8", "#ec4899", "Stauroteuthis 470nm photophore lenses & Psychropotes cruciform ossicles", "3.6–7.2 cm", False),
        ("STRATUM XXV", "2026-12-30", "+3.6 cm", "#a855f7", "#f472b6", "Idiacanthus melanin fibrils & Scotoplanes calcitic wheel ossicles", "7.2–10.8 cm", False),
        ("STRATUM XXIV", "2026-12-29", "+3.6 cm", "#38bdf8", "#e0e7ff", "Taonius ammonium-chitin & Hirondellea aluminum gel", "10.8–14.4 cm", False),
        ("STRATUM XXIII", "2026-12-28", "+3.5 cm", "#f43f5e", "#10b981", "Nemichthys collagen & Riftia chitin/porphyrin", "14.4–17.9 cm", False),
        ("STRATUM XXII", "2026-12-27", "+3.4 cm", "#fbbf24", "#38bdf8", "Anoplogaster enameloid & Freyella stereom", "17.9–21.3 cm", False),
        ("STRATUM XXI", "2026-12-26", "+3.5 cm", "#f43f5e", "#5eead4", "Atolla porphyrin & Megalodicopia tunicin", "21.3–24.8 cm", False),
        ("STRATUM XX", "2026-12-25", "+3.6 cm", "#fb7185", "#38bdf8", "Colossal squid hooks & Chondrocladia spicules", "24.8–28.4 cm", False),
        ("STRATUM XIX", "2026-12-24", "+3.4 cm", "#cbd5e1", "#fda4af", "Hatchetfish guanine & Umbellula sclerites", "28.4–31.8 cm", False),
        ("STRATUM XVIII", "2026-12-23", "+3.5 cm", "#f472b6", "#c084fc", "Strawberry squid rhodopsin & Dumbo collagen", "31.8–35.3 cm", False),
        ("STRATUM XVII", "2026-12-22", "+3.6 cm", "#94a3b8", "#5eead4", "Viperfish enameloid & stalked crinoid calcite", "35.3–38.9 cm", False),
        ("STRATUM XVI", "2026-12-21", "+3.5 cm", "#38bdf8", "#fde047", "Chimaera squalene & Yeti crab golden setae", "38.9–42.4 cm", False),
        ("STRATUM XV", "2026-12-20", "+3.2 cm", "#e2e8f0", "#ea580c", "Oarfish guanine & Pycnogonid chitin micro-fibrils", "42.4–45.6 cm", False),
        ("STRATUM XIV", "2026-12-18", "+3.2 cm", "#475569", "#38bdf8", "Ferrous iron-sulfide & symbiotic Photobacterium", "45.6–48.8 cm", False),
        ("STRATUM XIII", "2026-12-17", "+3.2 cm", "#dc2626", "#94a3b8", "Malacosteid 705nm retinoids & Bathynomus chitin", "48.8–52.0 cm", False),
        ("STRATUM XII", "2026-12-16", "+3.2 cm", "#881337", "#f43f5e", "Scyphozoan mesoglea & Eurypharynx luciferin", "52.0–55.2 cm", False),
        ("STRATUM XI", "2026-12-15", "+3.2 cm", "#f59e0b", "#10b981", "Magnapinna gladius & Macropinna emerald lenses", "55.2–58.4 cm", False),
        ("STRATUM X", "2026-12-13", "+3.5 cm", "#bae6fd", "#e879f9", "Agglutinated barite & Enypniastes sialic flakes", "58.4–61.9 cm", False),
        ("STRATUM IX", "2026-12-11", "+3.2 cm", "#67e8f9", "#cbd5e1", "Gossamer cellulose & Bathypterois fin rays", "61.9–65.1 cm", False),
        ("STRATUM VIII", "2026-12-10", "+2.8 cm", "#a5f3fc", "#ec4899", "Methane clathrate shards & ctene comb cilia", "65.1–67.9 cm", False),
        ("STRATUM VII", "2026-12-09", "+3.0 cm", "#fef08a", "#f43f5e", "Cetacean bio-apatite & Osedax root casts", "67.9–70.9 cm", False),
        ("STRATUM VI", "2026-12-08", "+2.8 cm", "#38bdf8", "#0284c7", "Halite micro-cubes & abyssal brine barite crust", "70.9–73.7 cm", False),
        ("STRATUM V", "2026-12-07", "+3.0 cm", "#fda4af", "#fbbf24", "Snailfish micro-apatite & sulfur biofilm", "73.7–76.7 cm", False),
        ("STRATUM IV", "2026-12-06", "+4.0 cm", "#e0f2fe", "#38bdf8", "Silica sponge spicule mat & Spongicola chitin", "76.7–80.7 cm", False),
        ("STRATUM III", "2026-12-05", "+6.0 cm", "#93c5fd", "#c084fc", "Hadal flocculent snow & radiolarian silica tests", "80.7–86.7 cm", False),
        ("STRATUM II", "2026-12-04", "+9.0 cm", "#ea580c", "#475569", "Hydrothermal chalcopyrite & chimney basalt ash", "86.7–95.7 cm", False),
        ("STRATUM I", "2026-12-03", "+17.5 cm", "#78350f", "#334155", "Basal pelagic clay & ancestral iron anchor silt", "95.7–113.2 cm", False),
    ]

    strat_svg = []
    y_start = 66
    card_h = 35
    gap = 2.8
    for i, s in enumerate(strata):
        y = y_start + i * (card_h + gap)
        desc_clean = s[5].replace("&", "&amp;")
        if s[7]: # Highlight for stratum XXVII
            bg = "#1f1a04"
            border = "#facc15"
            bw = "1.8"
            tcolor = "#facc15"
            glow = 'filter="url(#goldenGlow)"'
        else:
            bg = "#080f1a" if i % 2 == 1 else "#060a12"
            border = "#1e293b"
            bw = "0.6"
            tcolor = s[3]
            glow = ""

        strat_svg.append(f'''    <rect x="15" y="{y}" width="430" height="{card_h}" fill="{bg}" stroke="{border}" stroke-width="{bw}" rx="3" {glow} />
    <rect x="20" y="{y+3}" width="6" height="{card_h-6}" fill="{s[3]}" rx="1" />
    <rect x="28" y="{y+3}" width="4" height="{card_h-6}" fill="{s[4]}" rx="1" />
    <text x="40" y="{y+12}" font-family="DejaVu Sans Mono" font-size="8.2" font-weight="bold" fill="{tcolor}">{s[0]} // {s[1]}</text>
    <text x="435" y="{y+12}" font-family="DejaVu Sans Mono" font-size="7.8" font-weight="bold" fill="#f8fafc" text-anchor="end">{s[2]}</text>
    <text x="40" y="{y+22}" font-family="DejaVu Sans Mono" font-size="6.8" fill="#cbd5e1">{desc_clean}</text>
    <text x="40" y="{y+31}" font-family="DejaVu Sans Mono" font-size="6.2" fill="#64748b">HORIZON DEPTH: {s[6]}</text>''')

    stratigraphy_rendered = "\n".join(strat_svg)

    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1200" width="1600" height="1200">
<defs>
  <radialGradient id="abyssalBg" cx="45%" cy="40%" r="85%">
    <stop offset="0%" stop-color="#061220" />
    <stop offset="35%" stop-color="#030814" />
    <stop offset="70%" stop-color="#01040a" />
    <stop offset="100%" stop-color="#000204" />
  </radialGradient>

  <!-- Tomopteris (Golden-Spark Polychaete) Gradients -->
  <linearGradient id="tomoBodyGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#e0f2fe" stop-opacity="0.85" />
    <stop offset="25%" stop-color="#bae6fd" stop-opacity="0.65" />
    <stop offset="70%" stop-color="#7dd3fc" stop-opacity="0.45" />
    <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.25" />
  </linearGradient>

  <radialGradient id="rosetteGoldGrad" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#ffffff" />
    <stop offset="30%" stop-color="#fef08a" />
    <stop offset="65%" stop-color="#eab308" stop-opacity="0.9" />
    <stop offset="100%" stop-color="#a16207" stop-opacity="0.0" />
  </radialGradient>

  <radialGradient id="sparkGoldGlow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#ffffff" />
    <stop offset="35%" stop-color="#facc15" />
    <stop offset="70%" stop-color="#ca8a04" stop-opacity="0.75" />
    <stop offset="100%" stop-color="#713f12" stop-opacity="0.0" />
  </radialGradient>

  <!-- Coryphaenoides armatus (Abyssal Grenadier) Gradients -->
  <linearGradient id="grenadierBodyGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#64748b" />
    <stop offset="20%" stop-color="#475569" />
    <stop offset="55%" stop-color="#334155" />
    <stop offset="85%" stop-color="#1e293b" />
    <stop offset="100%" stop-color="#0f172a" />
  </linearGradient>

  <radialGradient id="emeraldEyeGrad" cx="40%" cy="40%" r="60%">
    <stop offset="0%" stop-color="#a7f3d0" />
    <stop offset="40%" stop-color="#10b981" />
    <stop offset="75%" stop-color="#047857" />
    <stop offset="100%" stop-color="#064e3b" />
  </radialGradient>

  <radialGradient id="drumSonicGlow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#94a3b8" stop-opacity="0.8" />
    <stop offset="50%" stop-color="#475569" stop-opacity="0.4" />
    <stop offset="100%" stop-color="#1e293b" stop-opacity="0.0" />
  </radialGradient>

  <!-- Glow and Blur Filters -->
  <filter id="goldenGlow" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="3.5" result="blur" />
    <feMerge>
      <feMergeNode in="blur" />
      <feMergeNode in="SourceGraphic" />
    </feMerge>
  </filter>

  <filter id="softGlow" x="-20%" y="-20%" width="140%" height="140%">
    <feGaussianBlur stdDeviation="2.2" result="blur" />
    <feMerge>
      <feMergeNode in="blur" />
      <feMergeNode in="SourceGraphic" />
    </feMerge>
  </filter>
</defs>

<!-- Deep Sea Background -->
<rect width="1600" height="1200" fill="url(#abyssalBg)" />

<!-- Background Grid / Bathymetric Coordinates -->
<g stroke="#0f1d30" stroke-width="0.5" opacity="0.6">
  <line x1="60" y1="0" x2="60" y2="1200" />
  <line x1="300" y1="0" x2="300" y2="1200" />
  <line x1="560" y1="0" x2="560" y2="1200" />
  <line x1="820" y1="0" x2="820" y2="1200" />
  <line x1="1060" y1="0" x2="1060" y2="1200" />
  <line x1="0" y1="180" x2="1600" y2="180" />
  <line x1="0" y1="420" x2="1600" y2="420" />
  <line x1="0" y1="680" x2="1600" y2="680" />
  <line x1="0" y1="940" x2="1600" y2="940" />
</g>

<!-- ==================== MAIN BANNER & TOP HEADER ==================== -->
<g id="header_block" transform="translate(40, 36)">
  <rect x="0" y="0" width="1020" height="74" fill="#030814" stroke="#1e293b" stroke-width="1.2" rx="4" />
  <text x="18" y="24" font-family="DejaVu Sans Mono" font-size="12" font-weight="bold" fill="#facc15" letter-spacing="2">ARCHIPELAGO OF SOLITUDE // TAXONOMIC FIELD PLATE XXVII</text>
  <text x="18" y="42" font-family="DejaVu Sans Mono" font-size="9" fill="#94a3b8">TAXONOMIC RECONSTRUCTION: TOMOPTERIS NISSENI &amp; CORYPHAENOIDES ARMATUS</text>
  <text x="18" y="58" font-family="DejaVu Sans Mono" font-size="8" fill="#64748b">CHALLENGER DEEP / MARIANA BASIN // BATHYPELAGIC-ABYSSAL ECOSYSTEM // EPOCH XXVII (2027-01-01 / NEW YEAR'S DAY)</text>
  <text x="1002" y="24" font-family="DejaVu Sans Mono" font-size="10" font-weight="bold" fill="#facc15" text-anchor="end">NIGHT 027 // 110 BEACONS</text>
  <text x="1002" y="42" font-family="DejaVu Sans Mono" font-size="8.5" fill="#38bdf8" text-anchor="end">CORE MILESTONE: 113.2 cm (1.132m)</text>
  <text x="1002" y="58" font-family="DejaVu Sans Mono" font-size="8" fill="#10b981" text-anchor="end">SEPTEMVIGINTENNIAL HORIZON</text>
</g>

<!-- ==================== FIGURE 1: TOMOPTERIS NISSENI ==================== -->
<g id="figure_1" transform="translate(40, 126)">
  <!-- Sub-panel border -->
  <rect x="0" y="0" width="1020" height="470" fill="#020610" stroke="#1e293b" stroke-width="1" rx="4" />
  
  <!-- Header Text -->
  <text x="20" y="26" font-family="DejaVu Sans Mono" font-size="11.5" font-weight="bold" fill="#facc15">FIG. 1: TOMOPTERIS NISSENI (ROSA, 1908) // THE GOLDEN-SPARK PELAGIC WORM</text>
  <text x="20" y="42" font-family="DejaVu Sans Mono" font-size="8" fill="#cbd5e1">PHYLUM: Annelida | CLASS: Polychaeta | FAMILY: Tomopteridae | DEPTH: -1,200m to -3,200m</text>
  <text x="20" y="55" font-family="DejaVu Sans Mono" font-size="7.5" fill="#64748b">Transparent Metameric Body | Biramous Parapodial Paddles | Rosette Bioluminescent Spark Glands (565 nm)</text>

  <!-- Specimen Illustration -->
  <g id="tomopteris_specimen" transform="translate(320, 200)">
    <!-- Swarm of discharged golden sparks (fireworks effect) -->
    <g id="golden_sparks" filter="url(#goldenGlow)">
      <!-- Radiating spark trajectories -->
      <circle cx="-160" cy="-60" r="3.2" fill="url(#sparkGoldGlow)" />
      <circle cx="-130" cy="-90" r="2.5" fill="url(#sparkGoldGlow)" />
      <circle cx="-90" cy="-110" r="3.0" fill="url(#sparkGoldGlow)" />
      <circle cx="-40" cy="-100" r="2.2" fill="url(#sparkGoldGlow)" />
      <circle cx="20" cy="-105" r="2.8" fill="url(#sparkGoldGlow)" />
      <circle cx="80" cy="-95" r="3.4" fill="url(#sparkGoldGlow)" />
      <circle cx="140" cy="-70" r="2.6" fill="url(#sparkGoldGlow)" />
      
      <circle cx="-150" cy="70" r="3.0" fill="url(#sparkGoldGlow)" />
      <circle cx="-110" cy="100" r="2.4" fill="url(#sparkGoldGlow)" />
      <circle cx="-50" cy="115" r="3.2" fill="url(#sparkGoldGlow)" />
      <circle cx="30" cy="105" r="2.5" fill="url(#sparkGoldGlow)" />
      <circle cx="90" cy="90" r="3.5" fill="url(#sparkGoldGlow)" />
      <circle cx="150" cy="65" r="2.8" fill="url(#sparkGoldGlow)" />

      <!-- Tiny micro-sparks -->
      <circle cx="-140" cy="-30" r="1.5" fill="#fef08a" />
      <circle cx="-100" cy="-65" r="1.2" fill="#fef08a" />
      <circle cx="-60" cy="-70" r="1.6" fill="#fef08a" />
      <circle cx="0" cy="-80" r="1.3" fill="#fef08a" />
      <circle cx="50" cy="-75" r="1.7" fill="#fef08a" />
      <circle cx="110" cy="-55" r="1.4" fill="#fef08a" />
      <circle cx="-120" cy="45" r="1.5" fill="#fef08a" />
      <circle cx="-70" cy="65" r="1.3" fill="#fef08a" />
      <circle cx="10" cy="75" r="1.6" fill="#fef08a" />
      <circle cx="70" cy="65" r="1.2" fill="#fef08a" />
      <circle cx="120" cy="45" r="1.5" fill="#fef08a" />
    </g>

    <!-- Whisker-like Antenna-Setae (First setigers) arching backward -->
    <!-- Anterior head is at x = -170 -->
    <path d="M -165,-8 C -130,-45 -40,-65 80,-45 C 140,-35 200,-15 250,10" fill="none" stroke="#bae6fd" stroke-width="1.6" stroke-opacity="0.8" />
    <path d="M -165,8 C -130,45 -40,65 80,45 C 140,35 200,15 250,-10" fill="none" stroke="#bae6fd" stroke-width="1.6" stroke-opacity="0.8" />
    <!-- Fine setal internal supportive rod -->
    <path d="M -165,-8 C -130,-45 -40,-65 80,-45 C 140,-35 200,-15 250,10" fill="none" stroke="#fef08a" stroke-width="0.6" stroke-dasharray="3,3" opacity="0.9" />
    <path d="M -165,8 C -130,45 -40,65 80,45 C 140,35 200,15 250,-10" fill="none" stroke="#fef08a" stroke-width="0.6" stroke-dasharray="3,3" opacity="0.9" />

    <!-- Parapodia: 12 Pairs of Swimming Paddles with Rosette Glands -->
    <!-- Segments along x from -150 to +120 -->
    <!-- Each parapodium has a dorsal and ventral ramus with a golden rosette gland at the tip -->
    '''
    
    # Generate 12 segments of parapodia
    parapodia_svg = []
    x_positions = [-145, -120, -95, -70, -45, -20, 5, 30, 55, 80, 105, 125]
    for seg_idx, px in enumerate(x_positions):
        # Paddle length scales down toward tail
        plen = 44 - seg_idx * 1.8
        pwid = 14 - seg_idx * 0.5
        
        # Upper (Dorsal) Parapodium
        parapodia_svg.append(f'''
      <!-- Segment {seg_idx+1} Upper Parapodium -->
      <path d="M {px-pwid},-6 Q {px-pwid*0.6},{-6-plen*0.7} {px},{-6-plen} Q {px+pwid*0.6},{-6-plen*0.7} {px+pwid},-6 Z" fill="url(#tomoBodyGrad)" stroke="#7dd3fc" stroke-width="0.8" opacity="0.75" />
      <!-- Rosette Gland (565nm Golden Spark Organ) -->
      <circle cx="{px}" cy="{-6-plen+4}" r="4.2" fill="url(#rosetteGoldGrad)" filter="url(#goldenGlow)" />
      <circle cx="{px}" cy="{-6-plen+4}" r="1.6" fill="#ffffff" />
      <!-- Setal fine chaetae rays -->
      <line x1="{px-3}" y1="{-6-plen+2}" x2="{px-7}" y2="{-6-plen-5}" stroke="#bae6fd" stroke-width="0.6" opacity="0.7" />
      <line x1="{px+3}" y1="{-6-plen+2}" x2="{px+7}" y2="{-6-plen-5}" stroke="#bae6fd" stroke-width="0.6" opacity="0.7" />

      <!-- Segment {seg_idx+1} Lower Parapodium -->
      <path d="M {px-pwid},6 Q {px-pwid*0.6},{6+plen*0.7} {px},{6+plen} Q {px+pwid*0.6},{6+plen*0.7} {px+pwid},6 Z" fill="url(#tomoBodyGrad)" stroke="#7dd3fc" stroke-width="0.8" opacity="0.75" />
      <!-- Rosette Gland -->
      <circle cx="{px}" cy="{6+plen-4}" r="4.2" fill="url(#rosetteGoldGrad)" filter="url(#goldenGlow)" />
      <circle cx="{px}" cy="{6+plen-4}" r="1.6" fill="#ffffff" />
      <!-- Setal fine chaetae rays -->
      <line x1="{px-3}" y1="{6+plen-2}" x2="{px-7}" y2="{6+plen+5}" stroke="#bae6fd" stroke-width="0.6" opacity="0.7" />
      <line x1="{px+3}" y1="{6+plen-2}" x2="{px+7}" y2="{6+plen+5}" stroke="#bae6fd" stroke-width="0.6" opacity="0.7" />''')

    svg_content += "\n".join(parapodia_svg)

    svg_content += f'''
    <!-- Main Glassy Worm Body Metameres -->
    <path d="M -165,0 Q -150,-14 -100,-12 Q 0,-10 100,-6 Q 140,-3 160,0 Q 140,3 100,6 Q 0,10 -100,12 Q -150,14 -165,0 Z" fill="url(#tomoBodyGrad)" stroke="#bae6fd" stroke-width="1.2" opacity="0.85" />
    
    <!-- Metameric Septa Lines -->
    '''
    for px in x_positions:
        svg_content += f'<line x1="{px}" y1="-10" x2="{px}" y2="10" stroke="#0284c7" stroke-width="0.7" stroke-dasharray="1.5,1.5" opacity="0.6" />\n'

    svg_content += f'''
    <!-- Central Alimentary Canal (Digestive Tube) -->
    <path d="M -155,0 Q -80,-2 20,0 Q 90,1 150,0" fill="none" stroke="#f59e0b" stroke-width="2" opacity="0.7" />
    <path d="M -155,0 Q -80,-2 20,0 Q 90,1 150,0" fill="none" stroke="#fef08a" stroke-width="0.8" opacity="0.9" />

    <!-- Prostomium (Head) & Brain -->
    <ellipse cx="-168" cy="0" rx="12" ry="9" fill="#e0f2fe" stroke="#38bdf8" stroke-width="1" opacity="0.9" />
    <!-- Bilobed cerebral ganglion -->
    <circle cx="-168" cy="-3.5" r="3.2" fill="#facc15" opacity="0.8" />
    <circle cx="-168" cy="3.5" r="3.2" fill="#facc15" opacity="0.8" />
    <!-- Pigmented eyespots (Retinal cups) -->
    <circle cx="-166" cy="-4" r="1.4" fill="#0f172a" />
    <circle cx="-166" cy="4" r="1.4" fill="#0f172a" />
    <!-- Frontal Horns (First sensory cirri) -->
    <path d="M -178,-4 Q -190,-12 -196,-18" fill="none" stroke="#7dd3fc" stroke-width="1.2" />
    <path d="M -178,4 Q -190,12 -196,18" fill="none" stroke="#7dd3fc" stroke-width="1.2" />

    <!-- Trailing Caudal Setae -->
    <path d="M 160,0 Q 185,-6 210,-12" fill="none" stroke="#7dd3fc" stroke-width="0.9" opacity="0.7" />
    <path d="M 160,0 Q 185,6 210,12" fill="none" stroke="#7dd3fc" stroke-width="0.9" opacity="0.7" />
  </g>

  <!-- Inset 1A: Rosette Gland Micro-Anatomy & Spark Ejection -->
  <g id="inset_rosette" transform="translate(680, 50)">
    <rect x="0" y="0" width="310" height="185" fill="#030814" stroke="#1e293b" stroke-width="0.8" rx="3" />
    <text x="12" y="18" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#facc15">INSET 1A: PARAPODIAL ROSETTE GLAND</text>
    <text x="12" y="30" font-family="DejaVu Sans Mono" font-size="7.2" fill="#94a3b8">Bioluminescent spark organ &amp; luciferin vesicles</text>

    <!-- Parapodium Tip Schematic -->
    <g transform="translate(70, 105)">
      <!-- Parapodium lobe contour -->
      <path d="M -50,45 C -40,10 -20,-30 0,-45 C 20,-30 40,10 50,45 Z" fill="#082f49" stroke="#38bdf8" stroke-width="1" />
      
      <!-- Rosette Photocyte Ring -->
      <circle cx="0" cy="-20" r="18" fill="#451a03" stroke="#facc15" stroke-width="1.2" />
      <!-- Radial Photocytes (Rosette Petals) -->
      <g stroke="#eab308" stroke-width="1">
        <line x1="0" y1="-36" x2="0" y2="-4" />
        <line x1="-16" y1="-20" x2="16" y2="-20" />
        <line x1="-11" y1="-31" x2="11" y2="-9" />
        <line x1="-11" y1="-9" x2="11" y2="-31" />
      </g>
      <!-- Central Secretory Pore -->
      <circle cx="0" cy="-20" r="5" fill="#ffffff" filter="url(#goldenGlow)" />
      
      <!-- Spark Ejection Stream (Yellow sparks shooting out) -->
      <path d="M 0,-45 Q 15,-65 35,-75" fill="none" stroke="#facc15" stroke-width="1.4" stroke-dasharray="2,3" />
      <circle cx="15" cy="-60" r="2.8" fill="url(#sparkGoldGlow)" />
      <circle cx="28" cy="-70" r="2.2" fill="url(#sparkGoldGlow)" />
      <circle cx="40" cy="-78" r="3.2" fill="url(#sparkGoldGlow)" />
    </g>

    <text x="145" y="55" font-family="DejaVu Sans Mono" font-size="7.2" fill="#cbd5e1">Secretory Rosette:</text>
    <text x="145" y="67" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">• 8–10 ciliated photocytes</text>
    <text x="145" y="78" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">• Secretes membrane-bound</text>
    <text x="145" y="89" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">  golden-yellow fluorophores</text>
    <text x="145" y="103" font-family="DejaVu Sans Mono" font-size="7.2" fill="#facc15">Wavelength: 565 nm</text>
    <text x="145" y="115" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">• Extremely rare non-blue</text>
    <text x="145" y="126" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">  pelagic luminescence</text>
    <text x="145" y="137" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">• Decoy sparks confuse apex</text>
    <text x="145" y="148" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">  predator stereopsis</text>
    <text x="12" y="172" font-family="DejaVu Sans Mono" font-size="6.8" fill="#64748b">DIAMETER: 80–120 µm // LOCATED ON EPIPODIAL &amp; NEUROPODIAL PINNULES</text>
  </g>

  <!-- Inset 1B: Bioluminescence Emission Spectrum -->
  <g id="inset_spectrum" transform="translate(680, 248)">
    <rect x="0" y="0" width="310" height="195" fill="#030814" stroke="#1e293b" stroke-width="0.8" rx="3" />
    <text x="12" y="18" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#38bdf8">INSET 1B: EMISSION SPECTRAL ANOMALY</text>
    <text x="12" y="30" font-family="DejaVu Sans Mono" font-size="7.2" fill="#94a3b8">565 nm Yellow Spark vs 470 nm Ocean Blue</text>

    <!-- Spectrum Graph Coordinates -->
    <!-- X-axis: 400nm to 700nm (x = 35 to 280) -->
    <!-- Y-axis: 0 to 100% (y = 145 to 60) -->
    <g transform="translate(10, 15)">
      <!-- Axes -->
      <line x1="30" y1="130" x2="275" y2="130" stroke="#334155" stroke-width="1" />
      <line x1="30" y1="40" x2="30" y2="130" stroke="#334155" stroke-width="1" />
      <text x="30" y="142" font-family="DejaVu Sans Mono" font-size="6.5" fill="#64748b">400nm</text>
      <text x="95" y="142" font-family="DejaVu Sans Mono" font-size="6.5" fill="#38bdf8">470nm</text>
      <text x="180" y="142" font-family="DejaVu Sans Mono" font-size="6.5" fill="#facc15">565nm</text>
      <text x="275" y="142" font-family="DejaVu Sans Mono" font-size="6.5" fill="#64748b">700nm</text>

      <!-- Typical Deep Ocean Peak (470nm Cyan/Blue Curve) -->
      <path d="M 40,128 Q 75,120 95,50 Q 115,120 160,128" fill="none" stroke="#38bdf8" stroke-width="1.4" stroke-dasharray="3,2" opacity="0.7" />
      <text x="95" y="42" font-family="DejaVu Sans Mono" font-size="6.8" fill="#38bdf8" text-anchor="middle">TYPICAL ABYSS (470nm)</text>

      <!-- Tomopteris Golden Peak (565nm Yellow Curve) -->
      <path d="M 110,128 Q 150,118 180,45 Q 210,118 250,128" fill="none" stroke="#facc15" stroke-width="2" filter="url(#goldenGlow)" />
      <text x="180" y="38" font-family="DejaVu Sans Mono" font-size="7.2" font-weight="bold" fill="#facc15" text-anchor="middle">TOMOPTERIS (565nm)</text>
    </g>

    <text x="12" y="172" font-family="DejaVu Sans Mono" font-size="7" fill="#cbd5e1">Yellow light suffers rapid Rayleigh scattering in seawater;</text>
    <text x="12" y="184" font-family="DejaVu Sans Mono" font-size="6.8" fill="#94a3b8">acts as short-range blinding flash without illuminating predator.</text>
  </g>

  <!-- Scale Bar Fig 1 -->
  <g id="scale_fig1" transform="translate(40, 435)">
    <line x1="0" y1="0" x2="160" y2="0" stroke="#facc15" stroke-width="1.2" />
    <line x1="0" y1="-4" x2="0" y2="4" stroke="#facc15" stroke-width="1.2" />
    <line x1="80" y1="-2" x2="80" y2="2" stroke="#facc15" stroke-width="0.8" />
    <line x1="160" y1="-4" x2="160" y2="4" stroke="#facc15" stroke-width="1.2" />
    <text x="80" y="-6" font-family="DejaVu Sans Mono" font-size="7.5" fill="#facc15" text-anchor="middle">10 cm ADULT SPECIMEN</text>
  </g>
</g>

<!-- ==================== FIGURE 2: CORYPHAENOIDES ARMATUS ==================== -->
<g id="figure_2" transform="translate(40, 610)">
  <!-- Sub-panel border -->
  <rect x="0" y="0" width="1020" height="540" fill="#020610" stroke="#1e293b" stroke-width="1" rx="4" />
  
  <!-- Header Text -->
  <text x="20" y="26" font-family="DejaVu Sans Mono" font-size="11.5" font-weight="bold" fill="#94a3b8">FIG. 2: CORYPHAENOIDES ARMATUS (HECTOR, 1875) // THE ABYSSAL GRENADIER / RATTAIL</text>
  <text x="20" y="42" font-family="DejaVu Sans Mono" font-size="8" fill="#cbd5e1">PHYLUM: Chordata | CLASS: Actinopterygii | ORDER: Gadiformes | FAMILY: Macrouridae | DEPTH: -2,000m to -5,500m+</text>
  <text x="20" y="55" font-family="DejaVu Sans Mono" font-size="7.5" fill="#64748b">Heavy Cephalic Armature | Barbel Olfaction | Sonic Swimbladder Drumming (180 Hz) | Whiptail Propulsion</text>

  <!-- Specimen Illustration -->
  <g id="grenadier_specimen" transform="translate(50, 190)">
    <!-- Acoustic Sonar Pressure Waves (Sonic Drumming from Swimbladder) -->
    <g id="acoustic_drum_waves" filter="url(#softGlow)">
      <circle cx="160" cy="40" r="45" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4,4" opacity="0.6" />
      <circle cx="160" cy="40" r="75" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="5,5" opacity="0.4" />
      <circle cx="160" cy="40" r="110" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="6,6" opacity="0.25" />
      <circle cx="160" cy="40" r="150" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="8,8" opacity="0.15" />
    </g>

    <!-- Main Fish Outline (Coryphaenoides armatus) -->
    <!-- Head is at left (x = 50), tail extends to right (x = 560) -->
    
    <!-- Long Low Second Dorsal Fin -->
    <path d="M 190,0 Q 320,-8 560,35 L 560,37 Q 320,0 190,10 Z" fill="#334155" stroke="#475569" stroke-width="0.8" opacity="0.85" />
    <!-- Fine fin rays along second dorsal -->
    '''
    
    # Fin rays along dorsal and anal fins
    fin_rays = []
    for rx in range(200, 550, 12):
        ry_top = int(-5 + (rx - 200) * 0.1)
        ry_bot = int(12 + (rx - 200) * 0.08)
        fin_rays.append(f'<line x1="{rx}" y1="{ry_top}" x2="{rx}" y2="{ry_bot}" stroke="#64748b" stroke-width="0.6" opacity="0.6" />')
        ay_top = int(60 - (rx - 200) * 0.06)
        ay_bot = int(82 - (rx - 200) * 0.12)
        fin_rays.append(f'<line x1="{rx}" y1="{ay_top}" x2="{rx}" y2="{ay_bot}" stroke="#64748b" stroke-width="0.6" opacity="0.6" />')

    svg_content += "\n".join(fin_rays)

    svg_content += f'''
    <!-- Extensive Long Anal Fin -->
    <path d="M 180,65 Q 320,78 560,36 L 560,38 Q 320,88 180,75 Z" fill="#334155" stroke="#475569" stroke-width="0.8" opacity="0.85" />

    <!-- Main Body & Head Geometry -->
    <!-- Massive head from x = 50 to 180, tapering whiplike tail to x = 565 -->
    <path d="M 55,25 C 60,8 100,-8 150,-5 C 180,-2 230,8 300,18 C 400,28 500,34 565,36 C 500,38 400,45 300,55 C 230,65 180,72 150,70 C 100,68 70,55 55,42 C 45,36 45,30 55,25 Z" fill="url(#grenadierBodyGrad)" stroke="#64748b" stroke-width="1.6" />

    <!-- Armor-Plated Cephalic Ridges & Suborbital Crest -->
    <path d="M 52,28 Q 75,22 110,24 Q 140,26 155,30" fill="none" stroke="#94a3b8" stroke-width="1.8" />
    <path d="M 65,15 Q 95,8 140,12" fill="none" stroke="#64748b" stroke-width="1.2" />
    <path d="M 58,35 Q 90,38 130,42" fill="none" stroke="#475569" stroke-width="1.2" />

    <!-- Operculum (Gill Cover) -->
    <path d="M 135,16 C 155,25 160,50 145,62" fill="none" stroke="#94a3b8" stroke-width="1.4" />
    <path d="M 142,20 C 160,30 165,52 152,60" fill="none" stroke="#475569" stroke-width="0.8" />

    <!-- Cephalic Lateral Line Sensory Neuromast Pores -->
    <g fill="#38bdf8" opacity="0.85">
      <circle cx="68" cy="18" r="1.3" />
      <circle cx="82" cy="16" r="1.3" />
      <circle cx="98" cy="15" r="1.3" />
      <circle cx="115" cy="16" r="1.3" />
      <circle cx="130" cy="18" r="1.3" />
      <circle cx="70" cy="32" r="1.3" />
      <circle cx="88" cy="34" r="1.3" />
      <circle cx="106" cy="36" r="1.3" />
      <circle cx="124" cy="38" r="1.3" />
    </g>

    <!-- Large Abyssal Eye with Emerald Tapetum Lucidum -->
    <circle cx="90" cy="24" r="14" fill="#0f172a" stroke="#64748b" stroke-width="1.2" />
    <circle cx="90" cy="24" r="10" fill="url(#emeraldEyeGrad)" filter="url(#softGlow)" />
    <circle cx="90" cy="24" r="5" fill="#022c22" />
    <circle cx="87" cy="21" r="2.2" fill="#ffffff" opacity="0.9" />

    <!-- Subterminal Mouth & Jaws -->
    <path d="M 52,38 Q 70,42 95,44" fill="none" stroke="#1e293b" stroke-width="2" />
    
    <!-- Sensory Chin Barbel -->
    <path d="M 68,42 Q 65,58 72,75" fill="none" stroke="#cbd5e1" stroke-width="1.6" />
    <circle cx="72" cy="75" r="1.8" fill="#facc15" opacity="0.85" />
    <text x="78" y="78" font-family="DejaVu Sans Mono" font-size="6.8" fill="#cbd5e1">Tactile Chin Barbel</text>

    <!-- First Dorsal Fin (High, with serrated spinous ray) -->
    <path d="M 160,-2 L 175,-55 L 195,5 Z" fill="#334155" stroke="#64748b" stroke-width="1.2" opacity="0.9" />
    <line x1="160" y1="-2" x2="175" y2="-55" stroke="#94a3b8" stroke-width="1.8" />
    <!-- Serrations on leading dorsal spine -->
    '''
    for sp_i in range(1, 9):
        sy = int(-2 - sp_i * 6)
        sx = int(160 + sp_i * 1.8)
        svg_content += f'<line x1="{sx}" y1="{sy}" x2="{sx-2}" y2="{sy-1}" stroke="#cbd5e1" stroke-width="1" />\n'

    svg_content += f'''
    <!-- Pectoral Fin -->
    <path d="M 150,35 Q 185,38 205,48 Q 180,55 152,48 Z" fill="#475569" stroke="#94a3b8" stroke-width="0.9" opacity="0.8" />

    <!-- Pelvic Fin (With elongated trailing filament) -->
    <path d="M 135,68 Q 142,88 150,115" fill="none" stroke="#94a3b8" stroke-width="1.4" />
    <path d="M 137,68 Q 146,85 158,105" fill="none" stroke="#64748b" stroke-width="0.8" />
    <text x="155" y="122" font-family="DejaVu Sans Mono" font-size="6.8" fill="#94a3b8">Pelvic Sensory Filament</text>

    <!-- Ctenoid Spinous Scale Texture along Midbody -->
    <g stroke="#475569" stroke-width="0.6" opacity="0.5">
      <path d="M 210,18 Q 215,22 220,18" />
      <path d="M 230,22 Q 235,26 240,22" />
      <path d="M 250,26 Q 255,30 260,26" />
      <path d="M 270,30 Q 275,34 280,30" />
      <path d="M 290,32 Q 295,36 300,32" />
      <path d="M 210,35 Q 215,39 220,35" />
      <path d="M 230,38 Q 235,42 240,38" />
      <path d="M 250,42 Q 255,46 260,42" />
      <path d="M 270,44 Q 275,48 280,44" />
    </g>
  </g>

  <!-- Inset 2A: Sonic Drumming Swimbladder Apparatus -->
  <g id="inset_sonic" transform="translate(680, 50)">
    <rect x="0" y="0" width="310" height="215" fill="#030814" stroke="#1e293b" stroke-width="0.8" rx="3" />
    <text x="12" y="18" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#94a3b8">INSET 2A: ACOUSTIC SWIMBLADDER APPARATUS</text>
    <text x="12" y="30" font-family="DejaVu Sans Mono" font-size="7.2" fill="#64748b">Sonic drumming muscles &amp; acoustic resonance</text>

    <!-- Swimbladder Schematic -->
    <g transform="translate(60, 95)">
      <!-- Gas Bladder -->
      <ellipse cx="60" cy="0" rx="55" ry="22" fill="#1e293b" stroke="#38bdf8" stroke-width="1.2" />
      <ellipse cx="60" cy="0" rx="50" ry="18" fill="url(#drumSonicGlow)" />
      
      <!-- Sonic Striated Drumming Muscle Bands -->
      <path d="M 25,-18 C 35,-5 35,5 25,18" stroke="#f43f5e" stroke-width="2.5" fill="none" />
      <path d="M 45,-21 C 55,-5 55,5 45,21" stroke="#f43f5e" stroke-width="2.5" fill="none" />
      <path d="M 65,-22 C 75,-5 75,5 65,22" stroke="#f43f5e" stroke-width="2.5" fill="none" />
      <path d="M 85,-20 C 95,-5 95,5 85,20" stroke="#f43f5e" stroke-width="2.5" fill="none" />

      <!-- Acoustic Compression Waves -->
      <path d="M 125,-15 Q 140,0 125,15" stroke="#94a3b8" stroke-width="1.2" fill="none" stroke-dasharray="2,2" />
      <path d="M 140,-25 Q 160,0 140,25" stroke="#94a3b8" stroke-width="1.2" fill="none" stroke-dasharray="3,3" />
      <path d="M 155,-35 Q 180,0 155,35" stroke="#94a3b8" stroke-width="1.4" fill="none" stroke-dasharray="4,4" />
    </g>

    <text x="12" y="148" font-family="DejaVu Sans Mono" font-size="7.2" fill="#cbd5e1">Bilateral Sonic Muscles (Striated):</text>
    <text x="12" y="160" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">• Fast-twitch acoustic fibers vibrate gas bladder</text>
    <text x="12" y="171" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">• Fundamental Frequency: 160–220 Hz low drum</text>
    <text x="12" y="182" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">• Propagates 10+ km across flat hadal mud plains</text>
    <text x="12" y="196" font-family="DejaVu Sans Mono" font-size="7.2" fill="#facc15">Synchronizes with Hydrophone Network (Beacon 108)</text>
    <text x="12" y="208" font-family="DejaVu Sans Mono" font-size="6.8" fill="#64748b">GAS PRESSURE: Up to 550 atm (Lipid/gas dual retention)</text>
  </g>

  <!-- Inset 2B: Otolith Micro-Structure & Longevity -->
  <g id="inset_otolith" transform="translate(680, 280)">
    <rect x="0" y="0" width="310" height="235" fill="#030814" stroke="#1e293b" stroke-width="0.8" rx="3" />
    <text x="12" y="18" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#34d399">INSET 2B: SAGITTA OTOLITH STRATIGRAPHY</text>
    <text x="12" y="30" font-family="DejaVu Sans Mono" font-size="7.2" fill="#64748b">Micro-aragonite accretion &amp; decadal age validation</text>

    <!-- Otolith Cross Section Diagram -->
    <g transform="translate(60, 100)">
      <!-- Oval Sagitta Otolith -->
      <path d="M -35,0 C -30,-30 20,-35 45,-15 C 60,0 55,25 35,35 C 10,42 -25,30 -35,0 Z" fill="#0f172a" stroke="#34d399" stroke-width="1.2" />
      
      <!-- Annular Aragonite Rings -->
      <path d="M -25,0 C -20,-20 15,-22 32,-10 C 42,0 38,18 24,24 C 5,28 -18,20 -25,0 Z" fill="none" stroke="#10b981" stroke-width="0.8" opacity="0.7" />
      <path d="M -15,0 C -12,-12 10,-14 20,-6 C 26,0 24,11 15,15 C 3,17 -10,12 -15,0 Z" fill="none" stroke="#34d399" stroke-width="0.7" opacity="0.8" />
      <path d="M -6,0 C -5,-5 4,-6 8,-2 C 10,0 9,4 6,6 C 1,7 -4,5 -6,0 Z" fill="none" stroke="#6ee7b7" stroke-width="0.6" opacity="0.9" />
      <circle cx="0" cy="0" r="2" fill="#ffffff" />
    </g>

    <text x="135" y="65" font-family="DejaVu Sans Mono" font-size="7.2" fill="#cbd5e1">Otolith Aragonite (CaCO3):</text>
    <text x="135" y="77" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">• Daily micro-increments &amp;</text>
    <text x="135" y="88" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">  annual opaque winter zones</text>
    <text x="135" y="100" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">• Confirmed lifespan: 50–70 yrs</text>
    <text x="135" y="112" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">• Extreme metabolic depression</text>
    <text x="135" y="125" font-family="DejaVu Sans Mono" font-size="7.2" fill="#facc15">Deposited in Stratum XXVII</text>
    <text x="135" y="137" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">• Otolith fragments form key</text>
    <text x="135" y="148" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">  biomineral marker in core</text>

    <!-- High TMAO & Barophilic Enzyme Callout -->
    <rect x="12" y="165" width="285" height="58" fill="#061220" stroke="#1e293b" stroke-width="0.6" rx="2" />
    <text x="20" y="180" font-family="DejaVu Sans Mono" font-size="7.2" font-weight="bold" fill="#38bdf8">PRESSURE ADAPTATION (500+ ATM):</text>
    <text x="20" y="193" font-family="DejaVu Sans Mono" font-size="6.8" fill="#cbd5e1">High tissue TMAO prevents hydrostatic protein distortion;</text>
    <text x="20" y="206" font-family="DejaVu Sans Mono" font-size="6.8" fill="#94a3b8">unsaturated membrane phospholipids maintain homeoviscous fluidity.</text>
  </g>

  <!-- Scale Bar Fig 2 -->
  <g id="scale_fig2" transform="translate(40, 500)">
    <line x1="0" y1="0" x2="200" y2="0" stroke="#94a3b8" stroke-width="1.2" />
    <line x1="0" y1="-4" x2="0" y2="4" stroke="#94a3b8" stroke-width="1.2" />
    <line x1="100" y1="-2" x2="100" y2="2" stroke="#94a3b8" stroke-width="0.8" />
    <line x1="200" y1="-4" x2="200" y2="4" stroke="#94a3b8" stroke-width="1.2" />
    <text x="100" y="-6" font-family="DejaVu Sans Mono" font-size="7.5" fill="#94a3b8" text-anchor="middle">85 cm ADULT SPECIMEN</text>
  </g>
</g>

<!-- ==================== RIGHT PANEL: 27-STRATUM STRATIGRAPHY ==================== -->
<g id="stratigraphy_panel" transform="translate(1080, 48)">
  <rect x="0" y="0" width="460" height="1108" fill="#050b14" stroke="#1e293b" stroke-width="1.2" rx="4" />
  <text x="20" y="24" font-family="DejaVu Sans Mono" font-size="11.2" font-weight="bold" fill="#facc15">HADAL SEDIMENT ARCHIVE // CORE HORIZON XXVII</text>
  <text x="20" y="38" font-family="DejaVu Sans Mono" font-size="8.2" fill="#94a3b8">CUMULATIVE STRATIGRAPHIC COLUMN (DEC 03, 2026 - JAN 01, 2027)</text>
  <text x="20" y="52" font-family="DejaVu Sans Mono" font-size="8.2" font-weight="bold" fill="#38bdf8">*** SEPTEMVIGINTENNIAL MILESTONE // 113.2 cm (27 STRATA) // 2027 ***</text>
  <line x1="20" y1="59" x2="440" y2="59" stroke="#334155" stroke-width="1" />
  
{stratigraphy_rendered}

</g>
</svg>'''
    
    os.makedirs("images", exist_ok=True)
    svg_path = "images/tomopteris_and_coryphaenoides.svg"
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"Wrote {svg_path}")

    # Render PNG using ImageMagick convert
    png_path = "images/tomopteris_and_coryphaenoides.png"
    print(f"Rendering {png_path} via convert -density 150...")
    cmd = ["convert", "-density", "150", svg_path, png_path]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0:
        sz = os.path.getsize(png_path)
        print(f"Successfully generated {png_path} ({sz / (1024*1024):.2f} MB)")
    else:
        print(f"Error rendering {png_path}: {res.stderr}")

if __name__ == "__main__":
    create_svg()
