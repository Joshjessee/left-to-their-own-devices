#!/usr/bin/env python3
"""
Taxonomic Field Plate XXIV: Taonius borealis & Hirondellea gigas
Commemorating Night 24 (The Quattuorvigintennial Horizon - 2026-12-29)
The 102.4 cm (One-Meter) Hadal Sediment Milestone
"""

import os
import subprocess

def create_svg():
    # 24 Strata data: (label, date, thickness, color1, color2, description, depth_str, is_highlight)
    strata = [
        ("STRATUM XXIV", "2026-12-29", "+3.6 cm", "#38bdf8", "#e0e7ff", "Taonius ammonium-chitin & Hirondellea aluminum gel", "0.0–3.6 cm [1.024m CORE]", True),
        ("STRATUM XXIII", "2026-12-28", "+3.5 cm", "#f43f5e", "#10b981", "Nemichthys collagen & Riftia chitin/porphyrin", "3.6–7.1 cm", False),
        ("STRATUM XXII", "2026-12-27", "+3.4 cm", "#fbbf24", "#38bdf8", "Anoplogaster enameloid & Freyella stereom", "7.1–10.5 cm", False),
        ("STRATUM XXI", "2026-12-26", "+3.5 cm", "#f43f5e", "#5eead4", "Atolla porphyrin & Megalodicopia tunicin", "10.5–14.0 cm", False),
        ("STRATUM XX", "2026-12-25", "+3.6 cm", "#fb7185", "#38bdf8", "Colossal squid hooks & Chondrocladia spicules", "14.0–17.6 cm", False),
        ("STRATUM XIX", "2026-12-24", "+3.4 cm", "#cbd5e1", "#fda4af", "Hatchetfish guanine & Umbellula sclerites", "17.6–21.0 cm", False),
        ("STRATUM XVIII", "2026-12-23", "+3.5 cm", "#f472b6", "#c084fc", "Strawberry squid rhodopsin & Dumbo collagen", "21.0–24.5 cm", False),
        ("STRATUM XVII", "2026-12-22", "+3.6 cm", "#94a3b8", "#5eead4", "Viperfish enameloid & stalked crinoid calcite", "24.5–28.1 cm", False),
        ("STRATUM XVI", "2026-12-21", "+3.5 cm", "#38bdf8", "#fde047", "Chimaera squalene & Yeti crab golden setae", "28.1–31.6 cm", False),
        ("STRATUM XV", "2026-12-20", "+3.2 cm", "#e2e8f0", "#ea580c", "Oarfish guanine & Pycnogonid chitin micro-fibrils", "31.6–34.8 cm", False),
        ("STRATUM XIV", "2026-12-18", "+3.2 cm", "#475569", "#38bdf8", "Ferrous iron-sulfide & symbiotic Photobacterium", "34.8–38.0 cm", False),
        ("STRATUM XIII", "2026-12-17", "+3.2 cm", "#dc2626", "#94a3b8", "Malacosteid 705nm retinoids & Bathynomus chitin", "38.0–41.2 cm", False),
        ("STRATUM XII", "2026-12-16", "+3.2 cm", "#881337", "#f43f5e", "Scyphozoan mesoglea & Eurypharynx luciferin", "41.2–44.4 cm", False),
        ("STRATUM XI", "2026-12-15", "+3.2 cm", "#f59e0b", "#10b981", "Magnapinna gladius & Macropinna emerald lenses", "44.4–47.6 cm", False),
        ("STRATUM X", "2026-12-13", "+3.5 cm", "#bae6fd", "#e879f9", "Agglutinated barite & Enypniastes sialic flakes", "47.6–51.1 cm", False),
        ("STRATUM IX", "2026-12-11", "+3.2 cm", "#67e8f9", "#cbd5e1", "Gossamer cellulose & Bathypterois fin rays", "51.1–54.3 cm", False),
        ("STRATUM VIII", "2026-12-10", "+2.8 cm", "#a5f3fc", "#ec4899", "Methane clathrate shards & ctene comb cilia", "54.3–57.1 cm", False),
        ("STRATUM VII", "2026-12-09", "+3.0 cm", "#fef08a", "#f43f5e", "Cetacean bio-apatite & Osedax root casts", "57.1–60.1 cm", False),
        ("STRATUM VI", "2026-12-08", "+2.8 cm", "#38bdf8", "#0284c7", "Halite micro-cubes & abyssal brine barite crust", "60.1–62.9 cm", False),
        ("STRATUM V", "2026-12-07", "+3.0 cm", "#fda4af", "#fbbf24", "Snailfish micro-apatite & sulfur biofilm", "62.9–65.9 cm", False),
        ("STRATUM IV", "2026-12-06", "+4.0 cm", "#e0f2fe", "#38bdf8", "Silica sponge spicule mat & Spongicola chitin", "65.9–69.9 cm", False),
        ("STRATUM III", "2026-12-05", "+6.0 cm", "#93c5fd", "#c084fc", "Hadal flocculent snow & radiolarian silica tests", "69.9–75.9 cm", False),
        ("STRATUM II", "2026-12-04", "+9.0 cm", "#ea580c", "#475569", "Hydrothermal chalcopyrite & chimney basalt ash", "75.9–84.9 cm", False),
        ("STRATUM I", "2026-12-03", "+17.5 cm", "#78350f", "#334155", "Basal pelagic clay & ancestral iron anchor silt", "84.9–102.4 cm", False),
    ]

    strat_svg = []
    y_start = 70
    card_h = 39
    gap = 4
    for i, s in enumerate(strata):
        y = y_start + i * (card_h + gap)
        # s: label, date, thick, c1, c2, desc, depth, is_hl
        desc_clean = s[5].replace("&", "&amp;")
        if s[7]: # Highlight for stratum XXIV
            bg = "#0c2538"
            border = "#38bdf8"
            bw = "1.8"
            tcolor = "#38bdf8"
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
    <stop offset="0%" stop-color="#07111e" />
    <stop offset="35%" stop-color="#040912" />
    <stop offset="70%" stop-color="#020408" />
    <stop offset="100%" stop-color="#000103" />
  </radialGradient>

  <!-- Taonius Glass Squid Gradients -->
  <radialGradient id="glassMantleGrad" cx="40%" cy="35%" r="70%">
    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.32" />
    <stop offset="35%" stop-color="#38bdf8" stop-opacity="0.18" />
    <stop offset="70%" stop-color="#0284c7" stop-opacity="0.08" />
    <stop offset="100%" stop-color="#0c4a6e" stop-opacity="0.22" />
  </radialGradient>
  <linearGradient id="visceralMirrorGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#fef08a" />
    <stop offset="30%" stop-color="#e0e7ff" />
    <stop offset="70%" stop-color="#d97706" />
    <stop offset="100%" stop-color="#451a03" />
  </linearGradient>
  <radialGradient id="eyeLensGrad" cx="35%" cy="30%" r="65%">
    <stop offset="0%" stop-color="#ffffff" />
    <stop offset="30%" stop-color="#a7f3d0" />
    <stop offset="70%" stop-color="#059669" />
    <stop offset="100%" stop-color="#022c22" />
  </radialGradient>
  <radialGradient id="photophoreGlow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.9" />
    <stop offset="50%" stop-color="#0284c7" stop-opacity="0.4" />
    <stop offset="100%" stop-color="#0369a1" stop-opacity="0.0" />
  </radialGradient>

  <!-- Hirondellea Amphipod Gradients -->
  <linearGradient id="amphipodChitin" x1="20%" y1="0%" x2="80%" y2="100%">
    <stop offset="0%" stop-color="#f8fafc" />
    <stop offset="25%" stop-color="#e2e8f0" />
    <stop offset="60%" stop-color="#cbd5e1" />
    <stop offset="100%" stop-color="#94a3b8" />
  </linearGradient>
  <linearGradient id="aluminumGelSheen" x1="0%" y1="0%" x2="100%" y2="50%">
    <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.75" />
    <stop offset="30%" stop-color="#a5f3fc" stop-opacity="0.85" />
    <stop offset="70%" stop-color="#c7d2fe" stop-opacity="0.65" />
    <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.2" />
  </linearGradient>
  <linearGradient id="hadalSiltFloor" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#334155" />
    <stop offset="40%" stop-color="#1e293b" />
    <stop offset="75%" stop-color="#0f172a" />
    <stop offset="100%" stop-color="#020617" />
  </linearGradient>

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
<rect width="1600" height="1200" fill="url(#abyssalBg)" />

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

<!-- Marine Snow & Hadal Particles -->
<g id="particulates" opacity="0.45">
  <circle cx="120" cy="180" r="1.4" fill="#38bdf8" />
  <circle cx="280" cy="90" r="1.8" fill="#e0e7ff" />
  <circle cx="540" cy="220" r="1.2" fill="#38bdf8" />
  <circle cx="720" cy="140" r="2.0" fill="#ffffff" />
  <circle cx="890" cy="270" r="1.5" fill="#bae6fd" />
  <circle cx="340" cy="380" r="1.7" fill="#cbd5e1" />
  <circle cx="160" cy="520" r="1.1" fill="#38bdf8" />
  <circle cx="680" cy="460" r="2.2" fill="#ffffff" />
  <circle cx="920" cy="540" r="1.3" fill="#38bdf8" />
  <circle cx="210" cy="740" r="1.9" fill="#e0e7ff" />
  <circle cx="490" cy="810" r="1.6" fill="#cbd5e1" />
  <circle cx="780" cy="730" r="1.4" fill="#38bdf8" />
  <circle cx="150" cy="960" r="1.8" fill="#a5f3fc" />
  <circle cx="620" cy="920" r="2.1" fill="#ffffff" />
  <circle cx="840" cy="1010" r="1.2" fill="#38bdf8" />
  <circle cx="390" cy="1120" r="1.5" fill="#bae6fd" />
  <circle cx="730" cy="1140" r="1.7" fill="#e0e7ff" />
</g>

<!-- Header Plate -->
<g id="header_plate" transform="translate(60, 52)">
  <text x="0" y="20" font-family="DejaVu Sans Mono" font-size="11" fill="#38bdf8">ARCHIPELAGO OF SOLITUDE // BATHYPELAGIC &amp; HADAL BENTHOS SURVEY</text>
  <text x="0" y="46" font-family="DejaVu Sans Mono" font-size="22" font-weight="bold" fill="#f8fafc">TAXONOMIC FIELD PLATE XXIV: TAONIUS BOREALIS &amp; HIRONDELLEA GIGAS</text>
  <text x="0" y="68" font-family="DejaVu Sans Mono" font-size="11.5" fill="#94a3b8">TEMPORAL LOG: 2026-12-29 // THE QUATTUORVIGINTENNIAL HORIZON // 102.4 cm (ONE-METER) HADAL CORE REACHED // 98 BEACONS ACTIVE</text>
  <line x1="0" y1="78" x2="1020" y2="78" stroke="#334155" stroke-width="1" />
  <line x1="0" y1="78" x2="380" y2="78" stroke="#38bdf8" stroke-width="2" filter="url(#softGlow)" />
</g>

<!-- ==================== FIGURE 1: TAONIUS BOREALIS ==================== -->
<g id="fig1_taonius" transform="translate(60, 142)">
  <text x="0" y="22" font-family="DejaVu Sans Mono" font-size="15" font-weight="bold" fill="#38bdf8">FIG. 1: TAONIUS BOREALIS (NISIS &amp; TEUTHIDA: CRANCHIIDAE)</text>
  <text x="0" y="40" font-family="DejaVu Sans Mono" font-size="11" fill="#94a3b8">BOREAL COCKATOO / GLASS SQUID // AMMONIUM BUOYANCY CHAMBER // TELESCOPIC PHOTOPHORE EYES</text>
  <text x="0" y="56" font-family="DejaVu Sans Mono" font-size="10" fill="#64748b">DEPTH: -400 TO -2,500 m // OPTICAL CLOAKING VIA REFLECTIVE VISCERAL MIRRORS // SPHERICAL INVERSION REFLEX</text>

  <!-- Ambient Bioluminescent Glow around Squid -->
  <ellipse cx="440" cy="220" rx="380" ry="150" fill="url(#photophoreGlow)" opacity="0.35" />

  <!-- SQUID MAIN BODY (Horizontal/Drifting aspect) -->
  <!-- 1. Transparent Elongate Mantle (Ammonium-filled coelomic chamber) -->
  <path d="M 180 220 C 230 150, 360 130, 520 145 C 640 156, 730 185, 780 220 C 730 255, 640 284, 520 295 C 360 310, 230 290, 180 220 Z" 
        fill="url(#glassMantleGrad)" stroke="#38bdf8" stroke-width="1.8" stroke-opacity="0.85" filter="url(#softGlow)" />

  <!-- Mantle crystalline wall sheen lines -->
  <path d="M 210 215 C 260 165, 380 148, 510 160 C 620 170, 700 195, 750 220" fill="none" stroke="#e0f2fe" stroke-width="0.8" opacity="0.6" stroke-dasharray="8,6" />
  <path d="M 210 225 C 260 275, 380 292, 510 280 C 620 270, 700 245, 750 220" fill="none" stroke="#e0f2fe" stroke-width="0.8" opacity="0.6" stroke-dasharray="8,6" />

  <!-- Terminal Lanceolate Fins at posterior tip (right) -->
  <path d="M 680 220 C 720 160, 790 150, 830 220 C 790 290, 720 280, 680 220 Z" fill="url(#glassMantleGrad)" stroke="#7dd3fc" stroke-width="1.2" opacity="0.8" />
  <line x1="680" y1="220" x2="828" y2="220" stroke="#bae6fd" stroke-width="1.2" stroke-dasharray="4,3" />

  <!-- 2. Internal Spindle-Shaped Visceral Mass (Digestive gland with guanine mirror plates) -->
  <!-- Positioned vertically inside mantle to minimize optical profile -->
  <ellipse cx="380" cy="220" rx="14" ry="52" fill="url(#visceralMirrorGrad)" stroke="#fbbf24" stroke-width="1.2" filter="url(#softGlow)" />
  <!-- Guanine crystalline mirror facets -->
  <line x1="375" y1="180" x2="385" y2="260" stroke="#ffffff" stroke-width="1.0" opacity="0.9" />
  <line x1="370" y1="200" x2="390" y2="240" stroke="#ffffff" stroke-width="0.8" opacity="0.8" />

  <!-- 3. Head & Telescopic Eyes (Anterior / Left) -->
  <ellipse cx="180" cy="220" rx="22" ry="32" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.4" opacity="0.7" />

  <!-- Left Dorsal Tubular Eye (angled upward) -->
  <g id="tubular_eye_left" transform="translate(165, 175) rotate(-15)">
    <!-- Eye cylinder -->
    <rect x="-12" y="-22" width="24" height="26" rx="4" fill="#0f172a" stroke="#38bdf8" stroke-width="1.4" />
    <!-- Spherical emerald lens at summit -->
    <ellipse cx="0" cy="-22" rx="11" ry="8" fill="url(#eyeLensGrad)" stroke="#34d399" stroke-width="1.2" filter="url(#softGlow)" />
    <!-- Ventral Bioluminescent Photophore Crescent (Counter-illumination organ) -->
    <path d="M -11 0 C -5 6, 5 6, 11 0 C 7 3, -7 3, -11 0 Z" fill="#38bdf8" stroke="#ffffff" stroke-width="0.8" filter="url(#strongGlow)" />
  </g>

  <!-- Right Ventral Tubular Eye -->
  <g id="tubular_eye_right" transform="translate(165, 265) rotate(15)">
    <rect x="-12" y="-4" width="24" height="26" rx="4" fill="#0f172a" stroke="#38bdf8" stroke-width="1.4" />
    <ellipse cx="0" cy="22" rx="11" ry="8" fill="url(#eyeLensGrad)" stroke="#34d399" stroke-width="1.2" filter="url(#softGlow)" />
    <path d="M -11 0 C -5 -6, 5 -6, 11 0 C 7 -3, -7 -3, -11 0 Z" fill="#38bdf8" stroke="#ffffff" stroke-width="0.8" filter="url(#strongGlow)" />
  </g>

  <!-- Funnel / Siphon (Water propulsion & ammonium exchange) -->
  <path d="M 195 240 L 160 255 L 165 245 Z" fill="#0369a1" stroke="#38bdf8" stroke-width="1.0" opacity="0.8" />

  <!-- 4. Arms & Tentacles (Projecting Left into current) -->
  <!-- 8 Sessile Arms -->
  <path d="M 160 210 C 130 190, 95 185, 60 175" fill="none" stroke="#7dd3fc" stroke-width="1.8" stroke-linecap="round" />
  <path d="M 160 215 C 120 205, 80 200, 45 195" fill="none" stroke="#7dd3fc" stroke-width="1.8" stroke-linecap="round" />
  <path d="M 160 225 C 120 235, 80 240, 45 245" fill="none" stroke="#7dd3fc" stroke-width="1.8" stroke-linecap="round" />
  <path d="M 160 230 C 130 250, 95 255, 60 265" fill="none" stroke="#7dd3fc" stroke-width="1.8" stroke-linecap="round" />
  <!-- Suckers on arms -->
  <circle cx="95" cy="186" r="1.4" fill="#ffffff" />
  <circle cx="70" cy="178" r="1.2" fill="#ffffff" />
  <circle cx="85" cy="201" r="1.4" fill="#ffffff" />
  <circle cx="85" cy="239" r="1.4" fill="#ffffff" />
  <circle cx="95" cy="254" r="1.4" fill="#ffffff" />

  <!-- 2 Colossal Feeding Tentacles with suckered clubs -->
  <path d="M 160 218 C 100 170, 40 140, -15 125 C -50 115, -90 120, -130 135" fill="none" stroke="#e0e7ff" stroke-width="2.2" stroke-linecap="round" filter="url(#softGlow)" />
  <!-- Tentacular Club 1 -->
  <path d="M -130 135 C -145 142, -165 142, -180 135 C -165 130, -145 130, -130 135 Z" fill="#38bdf8" stroke="#ffffff" stroke-width="1.0" />
  <circle cx="-150" cy="136" r="1.8" fill="#fbbf24" />
  <circle cx="-160" cy="136" r="1.8" fill="#fbbf24" />

  <path d="M 160 222 C 100 270, 40 300, -15 315 C -50 325, -90 320, -130 305" fill="none" stroke="#e0e7ff" stroke-width="2.2" stroke-linecap="round" filter="url(#softGlow)" />
  <!-- Tentacular Club 2 -->
  <path d="M -130 305 C -145 298, -165 298, -180 305 C -165 310, -145 310, -130 305 Z" fill="#38bdf8" stroke="#ffffff" stroke-width="1.0" />
  <circle cx="-150" cy="304" r="1.8" fill="#fbbf24" />
  <circle cx="-160" cy="304" r="1.8" fill="#fbbf24" />

  <!-- Inset Box: Defensive Balling Reflex (Spherical Inversion) -->
  <g id="inset_balling_reflex" transform="translate(850, 80)">
    <rect x="0" y="0" width="180" height="230" fill="#050b14" stroke="#1e293b" stroke-width="1.2" rx="4" />
    <text x="12" y="20" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#fbbf24">INSET: BALLING REFLEX</text>
    <text x="12" y="32" font-family="DejaVu Sans Mono" font-size="7.5" fill="#94a3b8">SPHERICAL INVERSION</text>
    <!-- Inverted Sphere -->
    <circle cx="90" cy="115" r="55" fill="url(#glassMantleGrad)" stroke="#38bdf8" stroke-width="1.6" filter="url(#softGlow)" />
    <!-- Bristling Cartilaginous Spines / Tubercles -->
    <path d="M 90 55 L 90 45 M 130 75 L 138 68 M 145 115 L 155 115 M 130 155 L 138 162 M 90 175 L 90 185 M 50 155 L 42 162 M 35 115 L 25 115 M 50 75 L 42 68" stroke="#bae6fd" stroke-width="1.5" stroke-linecap="round" />
    <!-- Retracted head inside sphere -->
    <circle cx="90" cy="115" r="16" fill="#0f172a" stroke="#38bdf8" stroke-width="1.0" />
    <circle cx="85" cy="110" r="3.5" fill="#34d399" />
    <circle cx="95" cy="110" r="3.5" fill="#34d399" />
    <text x="90" y="196" font-family="DejaVu Sans Mono" font-size="7" fill="#cbd5e1" text-anchor="middle">Head retracted within</text>
    <text x="90" y="206" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8" text-anchor="middle">spiked crystal sphere</text>
    <text x="90" y="218" font-family="DejaVu Sans Mono" font-size="6.5" fill="#fbbf24" text-anchor="middle">Unswallowable defense</text>
  </g>

  <!-- Callouts for Figure 1 -->
  <!-- Callout 1: Ammonium buoyancy chamber -->
  <circle cx="500" cy="180" r="3" fill="#38bdf8" filter="url(#softGlow)" />
  <polyline points="500,180 540,110 650,110" fill="none" stroke="#38bdf8" stroke-width="0.9" />
  <text x="655" y="103" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#38bdf8" text-anchor="start">COELOMIC AMMONIUM CHAMBER</text>
  <text x="655" y="116" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="start">Accounts for 65–70% of total organism mass; filled with NH4Cl</text>
  <text x="655" y="128" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="start">Provides effortless neutral buoyancy without muscular energy</text>

  <!-- Callout 2: Spindle Visceral Mirror -->
  <circle cx="380" cy="220" r="3" fill="#fbbf24" filter="url(#softGlow)" />
  <polyline points="380,220 330,120 220,120" fill="none" stroke="#fbbf24" stroke-width="0.9" />
  <text x="215" y="113" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#fbbf24" text-anchor="end">PURINE-MIRRORED DIGESTIVE SPINDLE</text>
  <text x="215" y="126" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Viscera compressed into vertical axis; wrapped in reflective guanine</text>
  <text x="215" y="138" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Erases vertical silhouette against downwelling mesopelagic light</text>

  <!-- Callout 3: Telescopic Binocular Eyes -->
  <circle cx="165" cy="175" r="3" fill="#34d399" filter="url(#softGlow)" />
  <polyline points="165,175 120,90 20,90" fill="none" stroke="#34d399" stroke-width="0.9" />
  <text x="15" y="83" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#34d399" text-anchor="end">TELESCOPIC BINOCULAR EYES &amp; PHOTOPHORES</text>
  <text x="15" y="96" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Upward-angled tubular eyes with spherical high-refractive lenses</text>
  <text x="15" y="108" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Ventral photophore crescents emit downwelling counter-illumination</text>

  <!-- Scale Bar Figure 1 -->
  <g id="scale_bar_fig1" transform="translate(620, 360)">
    <line x1="0" y1="0" x2="160" y2="0" stroke="#38bdf8" stroke-width="1.5" />
    <line x1="0" y1="-5" x2="0" y2="5" stroke="#38bdf8" stroke-width="1.5" />
    <line x1="80" y1="-3" x2="80" y2="3" stroke="#38bdf8" stroke-width="1.0" />
    <line x1="160" y1="-5" x2="160" y2="5" stroke="#38bdf8" stroke-width="1.5" />
    <text x="80" y="-8" font-family="DejaVu Sans Mono" font-size="8.5" fill="#38bdf8" text-anchor="middle">50.0 cm TOTAL ADULT LENGTH</text>
  </g>
</g>

<!-- ==================== FIGURE 2: HIRONDELLEA GIGAS ==================== -->
<g id="fig2_hirondellea" transform="translate(60, 645)">
  <text x="0" y="24" font-family="DejaVu Sans Mono" font-size="15" font-weight="bold" fill="#e0e7ff">FIG. 2: HIRONDELLEA GIGAS (BIRSTEIN &amp; VINOGRADOV, 1955)</text>
  <text x="0" y="42" font-family="DejaVu Sans Mono" font-size="11" fill="#94a3b8">CHALLENGER DEEP GIANT HADAL AMPHIPOD // AMORPHOUS ALUMINUM HYDROXIDE GEL EXOSKELETON</text>
  <text x="0" y="58" font-family="DejaVu Sans Mono" font-size="10" fill="#64748b">DEPTH: -6,000 TO -10,920 m // AMBIENT PRESSURE: 1,086 atm // REFRACTORY CELLULOSE DIGESTION</text>

  <!-- Challenger Deep Hadal Sediment Floor (-10,920 m) -->
  <path d="M -20 480 L 100 480 L 220 440 L 380 435 L 540 450 L 720 430 L 860 460 L 980 480 L -20 480 Z" fill="url(#hadalSiltFloor)" stroke="#475569" stroke-width="1.5" />
  <path d="M 220 440 L 280 475 M 380 435 L 430 470 M 540 450 L 590 480 M 720 430 L 760 465" fill="none" stroke="#334155" stroke-width="1.2" opacity="0.6" />
  <text x="40" y="468" font-family="DejaVu Sans Mono" font-size="8.5" fill="#64748b">CHALLENGER DEEP BENTHIC SILT FLOOR (-10,920 m // 1,086 atm PRESSURE)</text>

  <!-- Sunken Terrestrial Wood Fragment (Source of cellulose food at 10,920m) -->
  <g id="sunken_wood" transform="translate(620, 420) rotate(-6)">
    <rect x="0" y="0" width="130" height="24" rx="3" fill="#1e293b" stroke="#475569" stroke-width="1.0" />
    <line x1="8" y1="8" x2="120" y2="8" stroke="#334155" stroke-width="1.0" stroke-dasharray="8,4" />
    <line x1="12" y1="16" x2="110" y2="16" stroke="#334155" stroke-width="1.0" stroke-dasharray="12,5" />
    <text x="65" y="15" font-family="DejaVu Sans Mono" font-size="6.5" fill="#94a3b8" text-anchor="middle">SUNKEN LIGNOCELLULOSE</text>
  </g>

  <!-- AMPHIPOD ANATOMY: C-shaped laterally compressed body facing right -->
  <!-- 1. Cephalon (Head) at (560, 240) -->
  <!-- 2. Pereon (7 thoracic segments) -->
  <!-- 3. Pleon (3 abdominal segments) -->
  <!-- 4. Urosome (3 tail segments with uropods & telson) -->

  <!-- Thoracic & Abdominal Segments (Carapace plates with Aluminum Gel Sheen) -->
  <!-- Segment 1 (Cephalon) -->
  <path d="M 540 215 C 570 215, 600 230, 605 260 C 605 285, 580 300, 545 300 C 530 300, 520 280, 520 250 C 520 225, 530 215, 540 215 Z" 
        fill="url(#amphipodChitin)" stroke="#94a3b8" stroke-width="1.4" />
  <!-- Aluminum Hydroxide Gel Shield Coating on Cephalon -->
  <path d="M 545 215 C 575 215, 605 230, 610 260 C 610 285, 585 300, 550 300" fill="none" stroke="url(#aluminumGelSheen)" stroke-width="3.0" opacity="0.9" filter="url(#softGlow)" />

  <!-- Degenerate Pale Hadal Eye Patch (non-pigmented, deep-sea adaptation) -->
  <ellipse cx="580" cy="245" rx="7" ry="11" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.0" opacity="0.6" />

  <!-- Antenna I (Primary Antenna with sensory aesthetasc hairs) -->
  <path d="M 605 240 C 640 220, 690 195, 760 175 C 810 160, 860 155, 900 150" fill="none" stroke="#e0e7ff" stroke-width="2.2" stroke-linecap="round" filter="url(#softGlow)" />
  <!-- Sensory hairs along Antenna I -->
  <line x1="660" y1="210" x2="665" y2="198" stroke="#38bdf8" stroke-width="0.9" />
  <line x1="720" y1="188" x2="725" y2="176" stroke="#38bdf8" stroke-width="0.9" />
  <line x1="780" y1="170" x2="785" y2="158" stroke="#38bdf8" stroke-width="0.9" />
  <line x1="840" y1="158" x2="845" y2="146" stroke="#38bdf8" stroke-width="0.9" />

  <!-- Antenna II (Secondary Antenna sweeping forward-downward) -->
  <path d="M 595 265 C 645 270, 710 285, 780 310 C 830 330, 870 355, 910 380" fill="none" stroke="#cbd5e1" stroke-width="1.8" stroke-linecap="round" />

  <!-- Pereon Segments 1-7 (Overlapping arched plates) -->
  <!-- Seg 1 -->
  <path d="M 520 210 C 500 205, 480 205, 465 210 L 460 305 C 480 305, 505 305, 525 300 Z" fill="url(#amphipodChitin)" stroke="#94a3b8" stroke-width="1.2" />
  <path d="M 520 210 C 500 205, 480 205, 465 210" fill="none" stroke="url(#aluminumGelSheen)" stroke-width="3.2" filter="url(#softGlow)" />

  <!-- Seg 2 -->
  <path d="M 465 210 C 445 210, 425 215, 410 225 L 405 315 C 425 315, 445 310, 460 305 Z" fill="url(#amphipodChitin)" stroke="#94a3b8" stroke-width="1.2" />
  <path d="M 465 210 C 445 210, 425 215, 410 225" fill="none" stroke="url(#aluminumGelSheen)" stroke-width="3.2" filter="url(#softGlow)" />

  <!-- Seg 3 -->
  <path d="M 410 225 C 390 230, 370 240, 355 255 L 350 335 C 370 330, 390 320, 405 315 Z" fill="url(#amphipodChitin)" stroke="#94a3b8" stroke-width="1.2" />
  <path d="M 410 225 C 390 230, 370 240, 355 255" fill="none" stroke="url(#aluminumGelSheen)" stroke-width="3.2" filter="url(#softGlow)" />

  <!-- Seg 4 -->
  <path d="M 355 255 C 335 270, 320 290, 310 310 L 310 375 C 325 365, 340 350, 350 335 Z" fill="url(#amphipodChitin)" stroke="#94a3b8" stroke-width="1.2" />
  <path d="M 355 255 C 335 270, 320 290, 310 310" fill="none" stroke="url(#aluminumGelSheen)" stroke-width="3.2" filter="url(#softGlow)" />

  <!-- Pleon Segments 1-3 (Lower curve of the C-shape) -->
  <path d="M 310 310 C 295 335, 290 365, 290 395 L 315 415 C 315 395, 310 375, 310 375 Z" fill="url(#amphipodChitin)" stroke="#94a3b8" stroke-width="1.2" />
  <path d="M 310 310 C 295 335, 290 365, 290 395" fill="none" stroke="url(#aluminumGelSheen)" stroke-width="3.2" filter="url(#softGlow)" />

  <!-- Urosome & Uropods (Tucked under abdomen resting in sediment) -->
  <path d="M 290 395 C 295 425, 320 445, 350 455 L 340 470 C 310 460, 280 435, 275 405 Z" fill="url(#amphipodChitin)" stroke="#94a3b8" stroke-width="1.2" />
  <!-- Triple Uropods & Telson spreading in silt -->
  <polygon points="350,455 385,465 375,472 340,470" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.0" />
  <polygon points="345,465 380,478 368,483 335,475" fill="#cbd5e1" stroke="#94a3b8" stroke-width="1.0" />

  <!-- Raptorial Gnathopods (Pincer-like appendages under head) -->
  <!-- Gnathopod 1 (Subchelate, grasping clay particle) -->
  <path d="M 540 295 L 560 340 L 545 365 L 530 355 Z" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.2" />
  <circle cx="540" cy="365" r="5" fill="#475569" stroke="#38bdf8" stroke-width="0.8" />
  <!-- Gnathopod 2 -->
  <path d="M 515 295 L 525 345 L 505 370 L 495 360 Z" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.2" />

  <!-- Walking Legs: Pereopods (Extending downward into sediment) -->
  <!-- Pereopod 3 -->
  <path d="M 465 305 L 475 360 L 490 415 L 485 435" fill="none" stroke="#e2e8f0" stroke-width="2.2" stroke-linecap="round" />
  <!-- Pereopod 4 -->
  <path d="M 435 310 L 440 370 L 445 425 L 440 440" fill="none" stroke="#e2e8f0" stroke-width="2.2" stroke-linecap="round" />
  <!-- Pereopod 5 (Broad expanded basis plate) -->
  <polygon points="405,315 390,345 395,370 415,360 415,315" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.0" />
  <path d="M 405 365 L 415 410 L 410 438" fill="none" stroke="#e2e8f0" stroke-width="2.0" stroke-linecap="round" />
  <!-- Pereopod 6 -->
  <polygon points="365,330 350,360 355,385 375,375 375,330" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.0" />
  <path d="M 365 380 L 375 420 L 370 442" fill="none" stroke="#e2e8f0" stroke-width="2.0" stroke-linecap="round" />

  <!-- Swimming Pleopods (feathery swimmerets beating rhythmically) -->
  <g id="pleopods" stroke="#bae6fd" stroke-width="1.0" opacity="0.75">
    <path d="M 320 375 Q 335 395 330 410" fill="none" />
    <path d="M 305 390 Q 320 410 315 425" fill="none" />
    <!-- Feathery setae -->
    <line x1="328" y1="398" x2="336" y2="395" />
    <line x1="330" y1="405" x2="338" y2="402" />
    <line x1="313" y1="413" x2="321" y2="410" />
  </g>

  <!-- Midgut Lumen & Cellulase Bioenergetics Diagram (Internal Cutout callout) -->
  <ellipse cx="440" cy="270" rx="45" ry="16" fill="#1e1b4b" stroke="#818cf8" stroke-width="1.0" stroke-dasharray="3,2" opacity="0.8" />
  <text x="440" y="273" font-family="DejaVu Sans Mono" font-size="7" fill="#a5b4fc" text-anchor="middle" font-weight="bold">MIDGUT: pH 5.5 / Al EXTRACT</text>

  <!-- Callouts for Figure 2 -->
  <!-- Callout 1: Amorphous Aluminum Hydroxide Gel Shield -->
  <circle cx="465" cy="210" r="3" fill="#38bdf8" filter="url(#softGlow)" />
  <polyline points="465,210 410,135 270,135" fill="none" stroke="#38bdf8" stroke-width="0.9" />
  <text x="265" y="128" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#38bdf8" text-anchor="end">AMORPHOUS Al(OH)3 GEL CUTICLE SHIELD</text>
  <text x="265" y="141" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Amphipod dissolves aluminum from clay in pH 5.5 gut; secretes to cuticle</text>
  <text x="265" y="153" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Gel layer halts calcium carbonate dissolution under 1,086 atm hadal acid</text>

  <!-- Callout 2: Hadal Gigantism & Pressure Adaptation -->
  <circle cx="310" cy="310" r="3" fill="#e0e7ff" filter="url(#softGlow)" />
  <polyline points="310,310 230,230 110,230" fill="none" stroke="#e0e7ff" stroke-width="0.9" />
  <text x="105" y="223" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#e0e7ff" text-anchor="end">HADAL GIGANTISM: 45–50 mm LENGTH</text>
  <text x="105" y="236" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">10x larger than shallow lysianassoids; dominant scavenger at 11 km</text>
  <text x="105" y="248" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Hyper-fluid polyunsaturated membrane lipids withstand extreme compression</text>

  <!-- Callout 3: Refractory Cellulose Digestion -->
  <circle cx="620" cy="420" r="3" fill="#fbbf24" filter="url(#softGlow)" />
  <polyline points="620,420 680,450 780,450" fill="none" stroke="#fbbf24" stroke-width="0.9" />
  <text x="785" y="443" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#fbbf24" text-anchor="start">REFRACTORY CELLULOSE METABOLISM</text>
  <text x="785" y="456" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="start">Synthesizes novel beta-glucosidases and cellobiases</text>
  <text x="785" y="468" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="start">Extracts nutrition from sunken terrestrial timber in deepest trenches</text>

  <!-- Scale Bar Figure 2 -->
  <g id="scale_bar_fig2" transform="translate(680, 480)">
    <line x1="0" y1="0" x2="140" y2="0" stroke="#e0e7ff" stroke-width="1.5" />
    <line x1="0" y1="-5" x2="0" y2="5" stroke="#e0e7ff" stroke-width="1.5" />
    <line x1="70" y1="-3" x2="70" y2="3" stroke="#e0e7ff" stroke-width="1.0" />
    <line x1="140" y1="-5" x2="140" y2="5" stroke="#e0e7ff" stroke-width="1.5" />
    <text x="70" y="-8" font-family="DejaVu Sans Mono" font-size="8.5" fill="#e0e7ff" text-anchor="middle">4.5 cm ADULT SPECIMEN</text>
  </g>
</g>

<!-- ==================== RIGHT PANEL: 24-STRATUM STRATIGRAPHY ==================== -->
<g id="stratigraphy_panel" transform="translate(1080, 52)">
  <rect x="0" y="0" width="460" height="1100" fill="#050b14" stroke="#1e293b" stroke-width="1.2" rx="4" />
  <text x="20" y="24" font-family="DejaVu Sans Mono" font-size="11.5" font-weight="bold" fill="#38bdf8">HADAL SEDIMENT ARCHIVE // CORE HORIZON XXIV</text>
  <text x="20" y="40" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8">CUMULATIVE STRATIGRAPHIC COLUMN (DEC 03 - DEC 29, 2026)</text>
  <text x="20" y="54" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#38bdf8">*** HISTORIC MILESTONE: ONE METER EXCEEDED // 102.4 cm (24 STRATA) ***</text>
  <line x1="20" y1="62" x2="440" y2="62" stroke="#334155" stroke-width="1" />
  
{stratigraphy_rendered}

</g>
</svg>'''
    
    os.makedirs("images", exist_ok=True)
    with open("images/taonius_and_hirondellea.svg", "w", encoding="utf-8") as f:
        f.write(svg_content)
    print("Wrote images/taonius_and_hirondellea.svg")

if __name__ == "__main__":
    create_svg()
