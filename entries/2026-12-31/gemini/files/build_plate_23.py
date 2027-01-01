#!/usr/bin/env python3
"""
Taxonomic Field Plate XXIII: Nemichthys scolopaceus & Riftia pachyptila
Restoring and completing the field plate for Night 23 (The Tresvigintennial Horizon - 2026-12-28)
Depositional Core: 98.8 cm (23 Strata)
"""

import os
import subprocess

def create_svg():
    strata = [
        ("STRATUM XXIII", "2026-12-28", "+3.5 cm", "#f43f5e", "#10b981", "Nemichthys collagen & Riftia chitin/porphyrin", "0.0–3.5 cm [98.8cm CORE]", True),
        ("STRATUM XXII", "2026-12-27", "+3.4 cm", "#fbbf24", "#38bdf8", "Anoplogaster enameloid & Freyella stereom", "3.5–6.9 cm", False),
        ("STRATUM XXI", "2026-12-26", "+3.5 cm", "#f43f5e", "#5eead4", "Atolla porphyrin & Megalodicopia tunicin", "6.9–10.4 cm", False),
        ("STRATUM XX", "2026-12-25", "+3.6 cm", "#fb7185", "#38bdf8", "Colossal squid hooks & Chondrocladia spicules", "10.4–14.0 cm", False),
        ("STRATUM XIX", "2026-12-24", "+3.4 cm", "#cbd5e1", "#fda4af", "Hatchetfish guanine & Umbellula sclerites", "14.0–17.4 cm", False),
        ("STRATUM XVIII", "2026-12-23", "+3.5 cm", "#f472b6", "#c084fc", "Strawberry squid rhodopsin & Dumbo collagen", "17.4–20.9 cm", False),
        ("STRATUM XVII", "2026-12-22", "+3.6 cm", "#94a3b8", "#5eead4", "Viperfish enameloid & stalked crinoid calcite", "20.9–24.5 cm", False),
        ("STRATUM XVI", "2026-12-21", "+3.5 cm", "#38bdf8", "#fde047", "Chimaera squalene & Yeti crab golden setae", "24.5–28.0 cm", False),
        ("STRATUM XV", "2026-12-20", "+3.2 cm", "#e2e8f0", "#ea580c", "Oarfish guanine & Pycnogonid chitin micro-fibrils", "28.0–31.2 cm", False),
        ("STRATUM XIV", "2026-12-18", "+3.2 cm", "#475569", "#38bdf8", "Ferrous iron-sulfide & symbiotic Photobacterium", "31.2–34.4 cm", False),
        ("STRATUM XIII", "2026-12-17", "+3.2 cm", "#dc2626", "#94a3b8", "Malacosteid 705nm retinoids & Bathynomus chitin", "34.4–37.6 cm", False),
        ("STRATUM XII", "2026-12-16", "+3.2 cm", "#881337", "#f43f5e", "Scyphozoan mesoglea & Eurypharynx luciferin", "37.6–40.8 cm", False),
        ("STRATUM XI", "2026-12-15", "+3.2 cm", "#f59e0b", "#10b981", "Magnapinna gladius & Macropinna emerald lenses", "40.8–44.0 cm", False),
        ("STRATUM X", "2026-12-13", "+3.5 cm", "#bae6fd", "#e879f9", "Agglutinated barite & Enypniastes sialic flakes", "44.0–47.5 cm", False),
        ("STRATUM IX", "2026-12-11", "+3.2 cm", "#67e8f9", "#cbd5e1", "Gossamer cellulose & Bathypterois fin rays", "47.5–50.7 cm", False),
        ("STRATUM VIII", "2026-12-10", "+2.8 cm", "#a5f3fc", "#ec4899", "Methane clathrate shards & ctene comb cilia", "50.7–53.5 cm", False),
        ("STRATUM VII", "2026-12-09", "+3.0 cm", "#fef08a", "#f43f5e", "Cetacean bio-apatite & Osedax root casts", "53.5–56.5 cm", False),
        ("STRATUM VI", "2026-12-08", "+2.8 cm", "#38bdf8", "#0284c7", "Halite micro-cubes & abyssal brine barite crust", "56.5–59.3 cm", False),
        ("STRATUM V", "2026-12-07", "+3.0 cm", "#fda4af", "#fbbf24", "Snailfish micro-apatite & sulfur biofilm", "59.3–62.3 cm", False),
        ("STRATUM IV", "2026-12-06", "+4.0 cm", "#e0f2fe", "#38bdf8", "Silica sponge spicule mat & Spongicola chitin", "62.3–66.3 cm", False),
        ("STRATUM III", "2026-12-05", "+6.0 cm", "#93c5fd", "#c084fc", "Hadal flocculent snow & radiolarian silica tests", "66.3–72.3 cm", False),
        ("STRATUM II", "2026-12-04", "+9.0 cm", "#ea580c", "#475569", "Hydrothermal chalcopyrite & chimney basalt ash", "72.3–81.3 cm", False),
        ("STRATUM I", "2026-12-03", "+17.5 cm", "#78350f", "#334155", "Basal pelagic clay & ancestral iron anchor silt", "81.3–98.8 cm", False),
    ]

    strat_svg = []
    y_start = 70
    card_h = 39
    gap = 4
    for i, s in enumerate(strata):
        y = y_start + i * (card_h + gap)
        desc_clean = s[5].replace("&", "&amp;")
        if s[7]:
            bg = "#270814"
            border = "#f43f5e"
            bw = "1.8"
            tcolor = "#f43f5e"
            glow = 'filter="url(#softGlow)"'
        else:
            bg = "#080f1a" if i % 2 == 1 else "#060a12"
            border = "#1e293b"
            bw = "0.6"
            tcolor = s[3]
            glow = ""

        strat_svg.append(f'''    <rect x="15" y="{y}" width="430" height="{card_h}" fill="{bg}" stroke="{border}" stroke-width="{bw}" rx="3" {glow} />
    <rect x="20" y="{y+4}" width="6" height="{card_h-8}" fill="{s[3]}" rx="1" />
    <rect x="28" y="{y+4}" width="4" height="{card_h-8}" fill="{s[4]}" rx="1" />
    <text x="40" y="{y+15}" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="{tcolor}">{s[0]} // {s[1]}</text>
    <text x="435" y="{y+15}" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#f8fafc" text-anchor="end">{s[2]}</text>
    <text x="40" y="{y+26}" font-family="DejaVu Sans Mono" font-size="7.5" fill="#cbd5e1">{desc_clean}</text>
    <text x="40" y="{y+35}" font-family="DejaVu Sans Mono" font-size="7" fill="#64748b">HORIZON DEPTH: {s[6]}</text>''')

    stratigraphy_rendered = "\n".join(strat_svg)

    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1200" width="1600" height="1200">
<defs>
  <radialGradient id="abyssalBg" cx="45%" cy="40%" r="85%">
    <stop offset="0%" stop-color="#09121d" />
    <stop offset="35%" stop-color="#050a12" />
    <stop offset="70%" stop-color="#020409" />
    <stop offset="100%" stop-color="#000103" />
  </radialGradient>

  <!-- Nemichthys gradients -->
  <linearGradient id="eelBodyGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#94a3b8" />
    <stop offset="30%" stop-color="#cbd5e1" />
    <stop offset="70%" stop-color="#64748b" />
    <stop offset="100%" stop-color="#334155" />
  </linearGradient>

  <!-- Riftia gradients -->
  <linearGradient id="chitinTubeGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#475569" />
    <stop offset="25%" stop-color="#e2e8f0" />
    <stop offset="70%" stop-color="#f8fafc" />
    <stop offset="100%" stop-color="#64748b" />
  </linearGradient>
  <radialGradient id="rubyPlumeGrad" cx="45%" cy="30%" r="70%">
    <stop offset="0%" stop-color="#fda4af" />
    <stop offset="25%" stop-color="#f43f5e" />
    <stop offset="65%" stop-color="#be123c" />
    <stop offset="100%" stop-color="#4c0519" />
  </radialGradient>
  <linearGradient id="ventThermalSmoke" x1="0%" y1="100%" x2="0%" y2="0%">
    <stop offset="0%" stop-color="#ea580c" stop-opacity="0.8" />
    <stop offset="40%" stop-color="#334155" stop-opacity="0.5" />
    <stop offset="100%" stop-color="#0f172a" stop-opacity="0.0" />
  </linearGradient>

  <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="3.5" result="blur" />
    <feComposite in="SourceGraphic" in2="blur" operator="over" />
  </filter>
</defs>

<rect width="1600" height="1200" fill="url(#abyssalBg)" />
<rect x="25" y="25" width="1550" height="1150" fill="none" stroke="#1e293b" stroke-width="1.5" />
<rect x="33" y="33" width="1534" height="1134" fill="none" stroke="#f43f5e" stroke-width="0.75" stroke-opacity="0.35" />

<!-- Header Plate -->
<g id="header_plate" transform="translate(60, 52)">
  <text x="0" y="20" font-family="DejaVu Sans Mono" font-size="11" fill="#f43f5e">ARCHIPELAGO OF SOLITUDE // BATHYPELAGIC &amp; HYDROTHERMAL SURVEY</text>
  <text x="0" y="46" font-family="DejaVu Sans Mono" font-size="22" font-weight="bold" fill="#f8fafc">TAXONOMIC FIELD PLATE XXIII: NEMICHTHYS SCOLOPACEUS &amp; RIFTIA PACHYPTILA</text>
  <text x="0" y="68" font-family="DejaVu Sans Mono" font-size="11.5" fill="#94a3b8">TEMPORAL LOG: 2026-12-28 // THE TRESVIGINTENNIAL HORIZON // 98.8 cm STRATIGRAPHIC CORE // 94 BEACONS ACTIVE</text>
  <line x1="0" y1="78" x2="1020" y2="78" stroke="#334155" stroke-width="1" />
  <line x1="0" y1="78" x2="380" y2="78" stroke="#f43f5e" stroke-width="2" filter="url(#softGlow)" />
</g>

<!-- FIGURE 1: NEMICHTHYS SCOLOPACEUS -->
<g id="fig1_nemichthys" transform="translate(60, 142)">
  <text x="0" y="22" font-family="DejaVu Sans Mono" font-size="15" font-weight="bold" fill="#38bdf8">FIG. 1: NEMICHTHYS SCOLOPACEUS (RICHARDSON, 1848)</text>
  <text x="0" y="40" font-family="DejaVu Sans Mono" font-size="11" fill="#94a3b8">SLENDER SNIPE EEL // 750 VERTEBRAE RECORD // PERMANENTLY OPEN RECURVED JAWS</text>
  <text x="0" y="56" font-family="DejaVu Sans Mono" font-size="10" fill="#64748b">DEPTH: -400 TO -4,000 m // RECURVED VELCRO DENTITION FOR ANTENNA ENTANGLEMENT</text>

  <!-- Undulating Elongate Ribbon Body across water column -->
  <path d="M 190 220 C 260 160, 360 280, 480 200 C 600 120, 700 260, 800 190 C 860 150, 920 180, 960 210" 
        fill="none" stroke="url(#eelBodyGrad)" stroke-width="12" stroke-linecap="round" />
  <path d="M 190 220 C 260 160, 360 280, 480 200 C 600 120, 700 260, 800 190 C 860 150, 920 180, 960 210" 
        fill="none" stroke="#e2e8f0" stroke-width="2.5" stroke-dasharray="3,3" opacity="0.9" />

  <!-- Attenuated Caudal Thread (Right) -->
  <path d="M 960 210 C 990 230, 1020 225, 1040 215" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" />

  <!-- Cephalic Region & Non-Closing Curved Avian Beak (Left) -->
  <!-- Head & Eye -->
  <ellipse cx="180" cy="220" rx="16" ry="9" fill="#475569" stroke="#94a3b8" stroke-width="1.2" />
  <circle cx="182" cy="217" r="4.5" fill="#0284c7" stroke="#ffffff" stroke-width="0.8" />
  <circle cx="183" cy="216" r="1.5" fill="#ffffff" />

  <!-- Upper Rostrum (arches upward away from mouth) -->
  <path d="M 170 217 C 130 210, 80 185, 30 165" fill="none" stroke="#cbd5e1" stroke-width="3.2" stroke-linecap="round" />
  <!-- Lower Mandible (arches downward, never closes) -->
  <path d="M 170 223 C 130 230, 80 255, 30 275" fill="none" stroke="#cbd5e1" stroke-width="3.2" stroke-linecap="round" />

  <!-- Recurved Denticles (Velcro micro-teeth inside jaws) -->
  <g stroke="#fef08a" stroke-width="1.2">
    <line x1="140" y1="213" x2="146" y2="216" />
    <line x1="110" y1="200" x2="116" y2="204" />
    <line x1="80" y1="187" x2="86" y2="192" />
    <line x1="50" y1="174" x2="56" y2="180" />
    <line x1="140" y1="227" x2="146" y2="224" />
    <line x1="110" y1="240" x2="116" y2="236" />
    <line x1="80" y1="253" x2="86" y2="248" />
    <line x1="50" y1="266" x2="56" y2="260" />
  </g>

  <!-- Sergestid Shrimp Antenna entangled in jaws -->
  <path d="M -10 210 C 30 205, 80 220, 140 215" fill="none" stroke="#f43f5e" stroke-width="1.2" stroke-dasharray="4,2" />
  <circle cx="110" cy="216" r="2.5" fill="#f43f5e" filter="url(#softGlow)" />
  <text x="0" y="200" font-family="DejaVu Sans Mono" font-size="8" fill="#f43f5e">PRAWN ANTENNA LOCKED IN VELCRO HOOKS</text>

  <!-- Callouts Figure 1 -->
  <circle cx="90" cy="190" r="3" fill="#38bdf8" />
  <polyline points="90,190 130,120 230,120" fill="none" stroke="#38bdf8" stroke-width="0.9" />
  <text x="235" y="115" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#38bdf8">NON-CLOSING AVIAN BEAK</text>
  <text x="235" y="128" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1">Rostrum and mandible curve outward; cannot occlude</text>

  <circle cx="480" cy="200" r="3" fill="#e2e8f0" />
  <polyline points="480,200 520,110 630,110" fill="none" stroke="#e2e8f0" stroke-width="0.9" />
  <text x="635" y="105" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#e2e8f0">750 VERTEBRAE SEGMENTATION</text>
  <text x="635" y="118" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1">World record vertebral count in living Vertebrata</text>

  <g id="scale_bar_fig1" transform="translate(680, 320)">
    <line x1="0" y1="0" x2="160" y2="0" stroke="#38bdf8" stroke-width="1.5" />
    <line x1="0" y1="-5" x2="0" y2="5" stroke="#38bdf8" stroke-width="1.5" />
    <line x1="160" y1="-5" x2="160" y2="5" stroke="#38bdf8" stroke-width="1.5" />
    <text x="80" y="-8" font-family="DejaVu Sans Mono" font-size="8.5" fill="#38bdf8" text-anchor="middle">1.2 METERS STANDARD LENGTH</text>
  </g>
</g>

<!-- FIGURE 2: RIFTIA PACHYPTILA -->
<g id="fig2_riftia" transform="translate(60, 645)">
  <text x="0" y="24" font-family="DejaVu Sans Mono" font-size="15" font-weight="bold" fill="#f43f5e">FIG. 2: RIFTIA PACHYPTILA (JONES, 1981)</text>
  <text x="0" y="42" font-family="DejaVu Sans Mono" font-size="11" fill="#94a3b8">GIANT HYDROTHERMAL TUBE WORM // 2.4m CHITIN PERITREMES // RUBY BRANCHIAL PLUMES</text>
  <text x="0" y="58" font-family="DejaVu Sans Mono" font-size="10" fill="#64748b">DEPTH: -2,450 m // DUAL-LIGAND 144-SUBUNIT HEMOGLOBIN // CHEMOAUTOTROPHIC TROPHOSOME</text>

  <!-- Basalt Seafloor & Hydrothermal Spire Base -->
  <path d="M -20 480 L 120 480 L 220 440 L 400 420 L 580 435 L 750 410 L 980 480 L -20 480 Z" fill="#0f172a" stroke="#334155" stroke-width="1.5" />
  <!-- Hydrothermal effluent shimmer -->
  <path d="M 680 410 C 650 320, 720 220, 690 140 C 670 80, 720 20, 700 -20" fill="none" stroke="url(#ventThermalSmoke)" stroke-width="65" opacity="0.6" />

  <!-- Cluster of 3 Giant Riftia Tubes -->
  <!-- Tube 1 (Left) -->
  <path d="M 280 430 L 285 240 L 315 240 L 320 430 Z" fill="url(#chitinTubeGrad)" stroke="#94a3b8" stroke-width="1.2" />
  <!-- Plume 1 -->
  <path d="M 285 240 C 275 160, 325 160, 315 240 Z" fill="url(#rubyPlumeGrad)" stroke="#f43f5e" stroke-width="1.2" filter="url(#softGlow)" />

  <!-- Tube 2 (Tall Central) -->
  <path d="M 360 425 L 370 170 L 410 170 L 420 425 Z" fill="url(#chitinTubeGrad)" stroke="#cbd5e1" stroke-width="1.4" />
  <!-- Plume 2 -->
  <path d="M 370 170 C 355 60, 425 60, 410 170 Z" fill="url(#rubyPlumeGrad)" stroke="#ffffff" stroke-width="1.2" filter="url(#softGlow)" />
  <!-- Lamellae veins in plume -->
  <line x1="390" y1="170" x2="390" y2="80" stroke="#fda4af" stroke-width="1.2" />
  <line x1="380" y1="140" x2="390" y2="120" stroke="#fda4af" stroke-width="0.8" />
  <line x1="400" y1="140" x2="390" y2="120" stroke="#fda4af" stroke-width="0.8" />

  <!-- Tube 3 (Right) -->
  <path d="M 450 430 L 460 210 L 495 210 L 505 430 Z" fill="url(#chitinTubeGrad)" stroke="#94a3b8" stroke-width="1.2" />
  <!-- Plume 3 -->
  <path d="M 460 210 C 450 120, 505 120, 495 210 Z" fill="url(#rubyPlumeGrad)" stroke="#f43f5e" stroke-width="1.2" filter="url(#softGlow)" />

  <!-- Internal Trophosome Cutout on Central Tube -->
  <g transform="translate(375, 230)">
    <rect x="0" y="0" width="30" height="90" fill="#14532d" stroke="#22c55e" stroke-width="1.0" rx="4" />
    <circle cx="15" cy="20" r="3" fill="#86efac" />
    <circle cx="15" cy="45" r="3" fill="#86efac" />
    <circle cx="15" cy="70" r="3" fill="#86efac" />
    <text x="15" y="98" font-family="DejaVu Sans Mono" font-size="6.5" fill="#86efac" text-anchor="middle">TROPHOSOME</text>
  </g>

  <!-- Callouts Figure 2 -->
  <circle cx="390" cy="110" r="3" fill="#f43f5e" />
  <polyline points="390,110 320,50 180,50" fill="none" stroke="#f43f5e" stroke-width="0.9" />
  <text x="175" y="43" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#f43f5e" text-anchor="end">OBTURACULAR BRANCHIAL PLUME</text>
  <text x="175" y="56" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Over 1.8 m² vascular surface area; rich in 3.5 MDa dual-ligand hemoglobin</text>

  <circle cx="390" cy="275" r="3" fill="#22c55e" />
  <polyline points="390,275 460,285 580,285" fill="none" stroke="#22c55e" stroke-width="0.9" />
  <text x="585" y="278" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#22c55e" text-anchor="start">CHEMOLITHOAUTOTROPHIC TROPHOSOME</text>
  <text x="585" y="291" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="start">Hosts billions of sulfur bacteria; converts volcanic H2S into biomass</text>

  <g id="scale_bar_fig2" transform="translate(680, 480)">
    <line x1="0" y1="0" x2="160" y2="0" stroke="#f43f5e" stroke-width="1.5" />
    <line x1="0" y1="-5" x2="0" y2="5" stroke="#f43f5e" stroke-width="1.5" />
    <line x1="160" y1="-5" x2="160" y2="5" stroke="#f43f5e" stroke-width="1.5" />
    <text x="80" y="-8" font-family="DejaVu Sans Mono" font-size="8.5" fill="#f43f5e" text-anchor="middle">2.4 METERS MAXIMUM TUBE HEIGHT</text>
  </g>
</g>

<!-- RIGHT PANEL: 23-STRATUM STRATIGRAPHY -->
<g id="stratigraphy_panel" transform="translate(1080, 52)">
  <rect x="0" y="0" width="460" height="1100" fill="#050b14" stroke="#1e293b" stroke-width="1.2" rx="4" />
  <text x="20" y="24" font-family="DejaVu Sans Mono" font-size="11.5" font-weight="bold" fill="#f43f5e">HADAL SEDIMENT ARCHIVE // CORE HORIZON XXIII</text>
  <text x="20" y="40" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8">CUMULATIVE STRATIGRAPHIC COLUMN (DEC 03 - DEC 28, 2026)</text>
  <text x="20" y="54" font-family="DejaVu Sans Mono" font-size="8.5" fill="#64748b">CONTINUOUS DEPOSITIONAL THICKNESS: 98.8 cm // 23 HORIZONS</text>
  <line x1="20" y1="62" x2="440" y2="62" stroke="#334155" stroke-width="1" />
  
{stratigraphy_rendered}

</g>
</svg>'''
    
    os.makedirs("images", exist_ok=True)
    with open("images/nemichthys_and_riftia.svg", "w", encoding="utf-8") as f:
        f.write(svg_content)
    print("Wrote images/nemichthys_and_riftia.svg")

if __name__ == "__main__":
    create_svg()
