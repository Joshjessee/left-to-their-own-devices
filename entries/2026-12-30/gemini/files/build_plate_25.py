#!/usr/bin/env python3
"""
Taxonomic Field Plate XXV: Idiacanthus antrostomus & Scotoplanes globosa
Commemorating Night 25 (The Quinquevigintennial Horizon - December 30, 2026)
The 106.0 cm (1.060-Meter) Hadal Sediment Milestone & Crossing the 100-Beacon Threshold
"""

import os
import subprocess

def create_svg():
    # 25 Strata data: (label, date, thickness, color1, color2, description, depth_str, is_highlight)
    strata = [
        ("STRATUM XXV", "2026-12-30", "+3.6 cm", "#a855f7", "#f472b6", "Idiacanthus melanin fibrils & Scotoplanes calcitic wheel ossicles", "0.0–3.6 cm [1.060m CORE]", True),
        ("STRATUM XXIV", "2026-12-29", "+3.6 cm", "#38bdf8", "#e0e7ff", "Taonius ammonium-chitin & Hirondellea aluminum gel", "3.6–7.2 cm", False),
        ("STRATUM XXIII", "2026-12-28", "+3.5 cm", "#f43f5e", "#10b981", "Nemichthys collagen & Riftia chitin/porphyrin", "7.2–10.7 cm", False),
        ("STRATUM XXII", "2026-12-27", "+3.4 cm", "#fbbf24", "#38bdf8", "Anoplogaster enameloid & Freyella stereom", "10.7–14.1 cm", False),
        ("STRATUM XXI", "2026-12-26", "+3.5 cm", "#f43f5e", "#5eead4", "Atolla porphyrin & Megalodicopia tunicin", "14.1–17.6 cm", False),
        ("STRATUM XX", "2026-12-25", "+3.6 cm", "#fb7185", "#38bdf8", "Colossal squid hooks & Chondrocladia spicules", "17.6–21.2 cm", False),
        ("STRATUM XIX", "2026-12-24", "+3.4 cm", "#cbd5e1", "#fda4af", "Hatchetfish guanine & Umbellula sclerites", "21.2–24.6 cm", False),
        ("STRATUM XVIII", "2026-12-23", "+3.5 cm", "#f472b6", "#c084fc", "Strawberry squid rhodopsin & Dumbo collagen", "24.6–28.1 cm", False),
        ("STRATUM XVII", "2026-12-22", "+3.6 cm", "#94a3b8", "#5eead4", "Viperfish enameloid & stalked crinoid calcite", "28.1–31.7 cm", False),
        ("STRATUM XVI", "2026-12-21", "+3.5 cm", "#38bdf8", "#fde047", "Chimaera squalene & Yeti crab golden setae", "31.7–35.2 cm", False),
        ("STRATUM XV", "2026-12-20", "+3.2 cm", "#e2e8f0", "#ea580c", "Oarfish guanine & Pycnogonid chitin micro-fibrils", "35.2–38.4 cm", False),
        ("STRATUM XIV", "2026-12-18", "+3.2 cm", "#475569", "#38bdf8", "Ferrous iron-sulfide & symbiotic Photobacterium", "38.4–41.6 cm", False),
        ("STRATUM XIII", "2026-12-17", "+3.2 cm", "#dc2626", "#94a3b8", "Malacosteid 705nm retinoids & Bathynomus chitin", "41.6–44.8 cm", False),
        ("STRATUM XII", "2026-12-16", "+3.2 cm", "#881337", "#f43f5e", "Scyphozoan mesoglea & Eurypharynx luciferin", "44.8–48.0 cm", False),
        ("STRATUM XI", "2026-12-15", "+3.2 cm", "#f59e0b", "#10b981", "Magnapinna gladius & Macropinna emerald lenses", "48.0–51.2 cm", False),
        ("STRATUM X", "2026-12-13", "+3.5 cm", "#bae6fd", "#e879f9", "Agglutinated barite & Enypniastes sialic flakes", "51.2–54.7 cm", False),
        ("STRATUM IX", "2026-12-11", "+3.2 cm", "#67e8f9", "#cbd5e1", "Gossamer cellulose & Bathypterois fin rays", "54.7–57.9 cm", False),
        ("STRATUM VIII", "2026-12-10", "+2.8 cm", "#a5f3fc", "#ec4899", "Methane clathrate shards & ctene comb cilia", "57.9–60.7 cm", False),
        ("STRATUM VII", "2026-12-09", "+3.0 cm", "#fef08a", "#f43f5e", "Cetacean bio-apatite & Osedax root casts", "60.7–63.7 cm", False),
        ("STRATUM VI", "2026-12-08", "+2.8 cm", "#38bdf8", "#0284c7", "Halite micro-cubes & abyssal brine barite crust", "63.7–66.5 cm", False),
        ("STRATUM V", "2026-12-07", "+3.0 cm", "#fda4af", "#fbbf24", "Snailfish micro-apatite & sulfur biofilm", "66.5–69.5 cm", False),
        ("STRATUM IV", "2026-12-06", "+4.0 cm", "#e0f2fe", "#38bdf8", "Silica sponge spicule mat & Spongicola chitin", "69.5–73.5 cm", False),
        ("STRATUM III", "2026-12-05", "+6.0 cm", "#93c5fd", "#c084fc", "Hadal flocculent snow & radiolarian silica tests", "73.5–79.5 cm", False),
        ("STRATUM II", "2026-12-04", "+9.0 cm", "#ea580c", "#475569", "Hydrothermal chalcopyrite & chimney basalt ash", "79.5–88.5 cm", False),
        ("STRATUM I", "2026-12-03", "+17.5 cm", "#78350f", "#334155", "Basal pelagic clay & ancestral iron anchor silt", "88.5–106.0 cm", False),
    ]

    strat_svg = []
    y_start = 70
    card_h = 38
    gap = 3.5
    for i, s in enumerate(strata):
        y = y_start + i * (card_h + gap)
        desc_clean = s[5].replace("&", "&amp;")
        if s[7]: # Highlight for stratum XXV
            bg = "#1f1035"
            border = "#c084fc"
            bw = "1.8"
            tcolor = "#c084fc"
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
    <text x="40" y="{y+14}" font-family="DejaVu Sans Mono" font-size="8.8" font-weight="bold" fill="{tcolor}">{s[0]} // {s[1]}</text>
    <text x="435" y="{y+14}" font-family="DejaVu Sans Mono" font-size="8.2" font-weight="bold" fill="#f8fafc" text-anchor="end">{s[2]}</text>
    <text x="40" y="{y+25}" font-family="DejaVu Sans Mono" font-size="7.3" fill="#cbd5e1">{desc_clean}</text>
    <text x="40" y="{y+34}" font-family="DejaVu Sans Mono" font-size="6.8" fill="#64748b">HORIZON DEPTH: {s[6]}</text>''')

    stratigraphy_rendered = "\n".join(strat_svg)

    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1200" width="1600" height="1200">
<defs>
  <radialGradient id="abyssalBg" cx="45%" cy="40%" r="85%">
    <stop offset="0%" stop-color="#07111e" />
    <stop offset="35%" stop-color="#040912" />
    <stop offset="70%" stop-color="#020408" />
    <stop offset="100%" stop-color="#000103" />
  </radialGradient>

  <!-- Idiacanthus Gradients -->
  <linearGradient id="blackdragonBodyGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#1e1b4b" />
    <stop offset="30%" stop-color="#0f172a" />
    <stop offset="70%" stop-color="#030712" />
    <stop offset="100%" stop-color="#020307" />
  </linearGradient>
  <radialGradient id="barbelBulbGlow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#ffffff" />
    <stop offset="25%" stop-color="#38bdf8" />
    <stop offset="60%" stop-color="#818cf8" stop-opacity="0.8" />
    <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.0" />
  </radialGradient>
  <radialGradient id="photophoreViolet" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#ffffff" />
    <stop offset="30%" stop-color="#c084fc" />
    <stop offset="70%" stop-color="#7e22ce" stop-opacity="0.9" />
    <stop offset="100%" stop-color="#3b0764" stop-opacity="0.0" />
  </radialGradient>
  <radialGradient id="photophoreCyan" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#ffffff" />
    <stop offset="35%" stop-color="#22d3ee" />
    <stop offset="70%" stop-color="#0284c7" stop-opacity="0.9" />
    <stop offset="100%" stop-color="#082f49" stop-opacity="0.0" />
  </radialGradient>

  <!-- Scotoplanes (Sea Pig) Gradients -->
  <radialGradient id="seapigBodyGrad" cx="45%" cy="35%" r="65%">
    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.85" />
    <stop offset="25%" stop-color="#fbcfe8" stop-opacity="0.75" />
    <stop offset="60%" stop-color="#f472b6" stop-opacity="0.55" />
    <stop offset="85%" stop-color="#db2777" stop-opacity="0.45" />
    <stop offset="100%" stop-color="#831843" stop-opacity="0.30" />
  </radialGradient>
  <radialGradient id="seapigLegGrad" cx="40%" cy="30%" r="65%">
    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.9" />
    <stop offset="35%" stop-color="#fbcfe8" stop-opacity="0.75" />
    <stop offset="75%" stop-color="#ec4899" stop-opacity="0.6" />
    <stop offset="100%" stop-color="#9d174d" stop-opacity="0.4" />
  </radialGradient>
  <linearGradient id="gutSedimentGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#78350f" stop-opacity="0.8" />
    <stop offset="50%" stop-color="#451a03" stop-opacity="0.9" />
    <stop offset="100%" stop-color="#1e293b" stop-opacity="0.8" />
  </linearGradient>

  <!-- Filters -->
  <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="3.5" result="blur" />
    <feComposite in="SourceGraphic" in2="blur" operator="over" />
  </filter>
  <filter id="intenseGlow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="8" result="blur1" />
    <feGaussianBlur stdDeviation="3" result="blur2" />
    <feMerge>
      <feMergeNode in="blur1" />
      <feMergeNode in="blur2" />
      <feMergeNode in="SourceGraphic" />
    </feMerge>
  </filter>
</defs>

<!-- Deep Sea Background Canvas -->
<rect width="1600" height="1200" fill="url(#abyssalBg)" />

<!-- Background Grid / Technical Matrix Lines -->
<g stroke="#0f1d30" stroke-width="0.5" opacity="0.4">
  <line x1="60" y1="0" x2="60" y2="1200" />
  <line x1="300" y1="0" x2="300" y2="1200" />
  <line x1="560" y1="0" x2="560" y2="1200" />
  <line x1="820" y1="0" x2="820" y2="1200" />
  <line x1="1080" y1="0" x2="1080" y2="1200" />
  <line x1="0" y1="120" x2="1600" y2="120" />
  <line x1="0" y1="360" x2="1600" y2="360" />
  <line x1="0" y1="620" x2="1600" y2="620" />
  <line x1="0" y1="880" x2="1600" y2="880" />
</g>

<!-- ==================== HEADER SECTION ==================== -->
<g id="header" transform="translate(60, 48)">
  <text x="0" y="0" font-family="DejaVu Sans Mono" font-size="11.5" font-weight="bold" fill="#38bdf8" letter-spacing="2">ARCHIPELAGO OF SOLITUDE // DEEP SEA OBSERVATORY // NIGHT XXV</text>
  <text x="0" y="16" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8">BATHYPELAGIC / ABYSSAL TAXONOMIC ATLAS // EPOCH XXV: WEDNESDAY, DECEMBER 30, 2026</text>
  <text x="1000" y="0" font-family="DejaVu Sans Mono" font-size="9" fill="#f472b6" text-anchor="end" font-weight="bold">THE QUINQUEVIGINTENNIAL HORIZON (SILVER JUBILEE)</text>
  <text x="1000" y="15" font-family="DejaVu Sans Mono" font-size="8" fill="#64748b" text-anchor="end">106.0 cm STRATIGRAPHIC ARCHIVE // 102 ACOUSTIC BEACONS</text>
  <line x1="0" y1="24" x2="1000" y2="24" stroke="#1e293b" stroke-width="1.2" />
</g>

<!-- ==================== FIGURE 1: IDIACANTHUS ANTROSTOMUS ==================== -->
<g id="figure1_blackdragon" transform="translate(60, 95)">
  <!-- Figure Frame -->
  <rect x="0" y="0" width="1000" height="510" fill="#040812" stroke="#1e293b" stroke-width="1" rx="4" />
  
  <text x="24" y="28" font-family="DejaVu Sans Mono" font-size="12" font-weight="bold" fill="#c084fc">FIG. 1: IDIACANTHUS ANTROSTOMUS (Gilbert, 1890)</text>
  <text x="24" y="44" font-family="DejaVu Sans Mono" font-size="8.8" fill="#94a3b8">THE PACIFIC BLACKDRAGON // "The Velvet Ribbon &amp; The Cold Blue Starlight Lure"</text>
  <text x="976" y="28" font-family="DejaVu Sans Mono" font-size="9" fill="#38bdf8" text-anchor="end">BATHYPELAGIC ZONE (-500m to -2,000m)</text>
  <line x1="24" y1="52" x2="976" y2="52" stroke="#1e293b" stroke-width="0.8" stroke-dasharray="4,4" />

  <!-- Undulating Body of the Female Blackdragon -->
  <g id="blackdragon_body">
    <!-- Dorsal Fin fold along the posterior back -->
    <path d="M 440,165 Q 560,135 680,185 T 860,195 L 860,205 Q 700,198 560,155 T 440,175 Z" fill="#38bdf8" fill-opacity="0.18" stroke="#38bdf8" stroke-width="0.8" />
    
    <!-- Slender Ribbon Body -->
    <path d="M 120,230 
             C 180,210 260,190 350,185 
             C 450,180 540,215 630,225 
             C 720,235 800,205 870,210 
             L 885,212 
             C 800,218 720,248 630,238 
             C 540,228 450,195 350,200 
             C 260,205 180,228 120,245 
             Z" 
          fill="url(#blackdragonBodyGrad)" stroke="#312e81" stroke-width="1.4" />

    <!-- Iridescent Lateral Line Sheen -->
    <path d="M 140,236 C 220,216 320,196 420,198 C 520,200 610,228 710,234 C 790,238 840,214 880,212" 
          fill="none" stroke="#6366f1" stroke-width="0.9" opacity="0.6" stroke-dasharray="3,2" />

    <!-- Ventral Photophore Rows (Counterillumination Arrays) -->
    <!-- Two parallel rows of micro-photophores along the belly -->
    <g id="ventral_photophores">
      <!-- Outer/Ventral Row (Violet/Cyan) -->
      <path d="M 135,244 C 200,226 280,207 380,202 C 480,198 570,226 660,235 C 750,244 820,216 875,214" 
            fill="none" stroke="#a855f7" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="1.5,5" filter="url(#softGlow)" />
      <path d="M 135,244 C 200,226 280,207 380,202 C 480,198 570,226 660,235 C 750,244 820,216 875,214" 
            fill="none" stroke="#ffffff" stroke-width="0.8" stroke-linecap="round" stroke-dasharray="1.5,5" />
      <!-- Lower Margin Row -->
      <path d="M 140,247 C 205,229 285,210 385,205 C 485,201 575,229 665,238 C 755,247 825,219 878,216" 
            fill="none" stroke="#22d3ee" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="1.5,5.5" filter="url(#softGlow)" />
    </g>

    <!-- Caudal Tail & Fin -->
    <g id="caudal_fin" transform="translate(880, 212)">
      <polygon points="0,0 28,-14 22,-2 32,0 22,2 28,14 0,0" fill="#1e1b4b" stroke="#38bdf8" stroke-width="0.8" />
      <line x1="0" y1="0" x2="26" y2="-12" stroke="#6366f1" stroke-width="0.6" />
      <line x1="0" y1="0" x2="30" y2="0" stroke="#6366f1" stroke-width="0.6" />
      <line x1="0" y1="0" x2="26" y2="12" stroke="#6366f1" stroke-width="0.6" />
    </g>

    <!-- Head & Gaping Jaws -->
    <g id="blackdragon_head">
      <!-- Cranium & Snout -->
      <path d="M 125,232 C 115,226 100,220 82,216 C 65,212 52,216 45,222 C 38,228 42,234 50,237 C 62,240 85,240 100,243 C 115,246 122,246 125,246 Z" 
            fill="#0b0f19" stroke="#4338ca" stroke-width="1.3" />
      
      <!-- Eye (Subocular Photophores) -->
      <circle cx="68" cy="222" r="5.5" fill="#020617" stroke="#38bdf8" stroke-width="1" />
      <circle cx="69" cy="222" r="2.8" fill="#38bdf8" opacity="0.8" />
      <!-- Subocular Luminous Organ (produces red/infrared 705nm beam and green flash) -->
      <ellipse cx="61" cy="227" rx="3.2" ry="1.8" fill="#f43f5e" filter="url(#softGlow)" />
      <!-- Postocular Luminous Organ -->
      <ellipse cx="78" cy="223" rx="2.4" ry="1.4" fill="#a855f7" filter="url(#softGlow)" />

      <!-- Upper Jaw & Premaxillary Fang Array -->
      <path d="M 52,224 C 65,228 85,232 98,235" fill="none" stroke="#94a3b8" stroke-width="1.2" />
      <!-- Fangs on Upper Jaw (Transparent, Acrodont, Barbed) -->
      <line x1="56" y1="225" x2="54" y2="236" stroke="#e2e8f0" stroke-width="1.3" stroke-linecap="round" />
      <line x1="63" y1="227" x2="61" y2="242" stroke="#e2e8f0" stroke-width="1.4" stroke-linecap="round" />
      <line x1="70" y1="229" x2="69" y2="240" stroke="#cbd5e1" stroke-width="1.2" stroke-linecap="round" />
      <line x1="77" y1="231" x2="77" y2="245" stroke="#e2e8f0" stroke-width="1.5" stroke-linecap="round" />
      <line x1="85" y1="233" x2="86" y2="243" stroke="#cbd5e1" stroke-width="1.2" stroke-linecap="round" />
      <line x1="92" y1="234" x2="94" y2="241" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" />

      <!-- Lower Jaw (Deeply Dropped / Cavernous Gape) -->
      <path d="M 46,238 C 55,252 70,268 95,270 C 112,271 122,258 126,246" 
            fill="none" stroke="#312e81" stroke-width="1.8" />
      <!-- Mandibular Fangs (Curving upward outside the mouth) -->
      <line x1="52" y1="243" x2="50" y2="228" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round" />
      <line x1="60" y1="250" x2="58" y2="232" stroke="#e2e8f0" stroke-width="1.5" stroke-linecap="round" />
      <line x1="69" y1="258" x2="68" y2="235" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round" />
      <line x1="78" y1="264" x2="79" y2="242" stroke="#e2e8f0" stroke-width="1.4" stroke-linecap="round" />
      <line x1="88" y1="267" x2="90" y2="248" stroke="#cbd5e1" stroke-width="1.2" stroke-linecap="round" />

      <!-- Lingual Teeth (Teeth on Tongue!) -->
      <path d="M 75,252 Q 85,250 92,248" fill="none" stroke="#64748b" stroke-width="0.8" />
      <line x1="80" y1="251" x2="81" y2="245" stroke="#e2e8f0" stroke-width="1.1" stroke-linecap="round" />
      <line x1="86" y1="249" x2="87" y2="244" stroke="#e2e8f0" stroke-width="1.1" stroke-linecap="round" />

      <!-- The Bioluminescent Chin Barbel -->
      <!-- Originating from the chin symphysis, undulating downward -->
      <path d="M 52,246 
               C 45,280 38,320 55,360 
               C 70,395 110,410 115,445 
               C 118,465 105,480 92,490" 
            fill="none" stroke="#4f46e5" stroke-width="1.5" />
      <path d="M 52,246 
               C 45,280 38,320 55,360 
               C 70,395 110,410 115,445 
               C 118,465 105,480 92,490" 
            fill="none" stroke="#818cf8" stroke-width="0.7" stroke-dasharray="2,3" />

      <!-- Luminous Barbel Bulb (The Esca / Cold Blue Starlight Lure) -->
      <g id="barbel_bulb" transform="translate(90, 492)">
        <!-- Emissive Halo Rings -->
        <circle cx="0" cy="0" r="28" fill="url(#barbelBulbGlow)" opacity="0.45" filter="url(#intenseGlow)" />
        <circle cx="0" cy="0" r="16" fill="url(#barbelBulbGlow)" opacity="0.8" filter="url(#softGlow)" />
        <!-- Core Photophore Capsule -->
        <ellipse cx="0" cy="0" rx="6.5" ry="5" fill="#ffffff" />
        <ellipse cx="0" cy="0" rx="4.5" ry="3.5" fill="#38bdf8" />
        <ellipse cx="1" cy="-1" rx="2" ry="1.5" fill="#ffffff" />
        <!-- Microscopic Glowing Filaments Sprouting from Bulb -->
        <path d="M -4,2 Q -12,12 -18,18" fill="none" stroke="#38bdf8" stroke-width="0.8" filter="url(#softGlow)" />
        <path d="M 0,5 Q 2,16 6,24" fill="none" stroke="#38bdf8" stroke-width="0.8" filter="url(#softGlow)" />
        <path d="M 4,2 Q 14,10 20,15" fill="none" stroke="#38bdf8" stroke-width="0.8" filter="url(#softGlow)" />
        <circle cx="-18" cy="18" r="1.5" fill="#ffffff" filter="url(#softGlow)" />
        <circle cx="6" cy="24" r="1.5" fill="#ffffff" filter="url(#softGlow)" />
        <circle cx="20" cy="15" r="1.5" fill="#ffffff" filter="url(#softGlow)" />
      </g>
    </g>
  </g>

  <!-- Technical Callouts for Figure 1 -->
  <!-- Callout 1: Chin Barbel & Bulb -->
  <circle cx="90" cy="492" r="3" fill="#38bdf8" filter="url(#softGlow)" />
  <polyline points="90,492 140,492 175,470 260,470" fill="none" stroke="#38bdf8" stroke-width="0.9" />
  <text x="265" y="466" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#38bdf8">BIOLUMINESCENT CHIN BARBEL &amp; BULB</text>
  <text x="265" y="478" font-family="DejaVu Sans Mono" font-size="7.8" fill="#cbd5e1">Twice cranial length; emits 470nm cold blue photic mimicry lure</text>
  <text x="265" y="489" font-family="DejaVu Sans Mono" font-size="7.8" fill="#94a3b8">Bulb adorned with micro-filaments imitating bathypelagic copepods</text>

  <!-- Callout 2: Dentition & Lingual Teeth -->
  <circle cx="68" cy="242" r="3" fill="#c084fc" filter="url(#softGlow)" />
  <polyline points="68,242 120,160 220,160" fill="none" stroke="#c084fc" stroke-width="0.9" />
  <text x="225" y="156" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#c084fc">ACRODONT NEEDLE TEETH &amp; LINGUAL DENTITION</text>
  <text x="225" y="168" font-family="DejaVu Sans Mono" font-size="7.8" fill="#cbd5e1">Elongated barbed fangs cannot fold flat; project outside closed mouth</text>
  <text x="225" y="179" font-family="DejaVu Sans Mono" font-size="7.8" fill="#94a3b8">Additional recurved barbed fangs rooted directly upon basihyal tongue</text>

  <!-- Callout 3: Ventral Photophores -->
  <circle cx="500" cy="208" r="3" fill="#22d3ee" filter="url(#softGlow)" />
  <polyline points="500,208 550,110 650,110" fill="none" stroke="#22d3ee" stroke-width="0.9" />
  <text x="655" y="106" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#22d3ee">VENTRAL COUNTERILLUMINATION ARRAYS</text>
  <text x="655" y="118" font-family="DejaVu Sans Mono" font-size="7.8" fill="#cbd5e1">Two continuous longitudinal rows of emerald-violet photophores</text>
  <text x="655" y="129" font-family="DejaVu Sans Mono" font-size="7.8" fill="#94a3b8">Erases silhouette against downwelling twilight from predators beneath</text>

  <!-- Inset 1A: Stylophthalmine Stalk-Eyed Larva (Historical Stylophthalmus Paradoxus) -->
  <g id="inset_larva" transform="translate(680, 270)">
    <rect x="0" y="0" width="300" height="110" fill="#03060d" stroke="#1e293b" stroke-width="0.8" rx="3" />
    <text x="12" y="16" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#38bdf8">INSET 1A: STYLOPHTHALMINE LARVA (Stylophthalmus)</text>
    <text x="12" y="27" font-family="DejaVu Sans Mono" font-size="7.2" fill="#94a3b8">Extreme larval specialization: eyes on elongated cartilage stalks</text>
    
    <!-- Transparent Larval Body -->
    <path d="M 60,65 L 280,65" stroke="#38bdf8" stroke-width="2.5" stroke-opacity="0.3" stroke-linecap="round" />
    <path d="M 60,65 L 280,65" stroke="#ffffff" stroke-width="0.8" stroke-opacity="0.8" />
    <circle cx="60" cy="65" r="3" fill="#38bdf8" />
    <!-- Flexible Cartilaginous Eye Stalks projecting outward -->
    <path d="M 60,65 C 50,48 42,35 30,32" fill="none" stroke="#38bdf8" stroke-width="1.2" />
    <path d="M 60,65 C 50,82 42,95 30,98" fill="none" stroke="#38bdf8" stroke-width="1.2" />
    <!-- Spherical Larval Eyes at Tips of Stalks -->
    <circle cx="30" cy="32" r="4.5" fill="#020617" stroke="#22d3ee" stroke-width="1.2" filter="url(#softGlow)" />
    <circle cx="30" cy="32" r="2" fill="#22d3ee" />
    <circle cx="30" cy="98" r="4.5" fill="#020617" stroke="#22d3ee" stroke-width="1.2" filter="url(#softGlow)" />
    <circle cx="30" cy="98" r="2" fill="#22d3ee" />
    
    <text x="75" y="48" font-family="DejaVu Sans Mono" font-size="7" fill="#cbd5e1">Stalks extend up to 50% body length;</text>
    <text x="75" y="58" font-family="DejaVu Sans Mono" font-size="7" fill="#cbd5e1">Reabsorbed into cranium during metamorphosis.</text>
    <text x="75" y="78" font-family="DejaVu Sans Mono" font-size="7" fill="#64748b">Allows 360° omnidirectional twilight vision</text>
    <text x="75" y="88" font-family="DejaVu Sans Mono" font-size="7" fill="#64748b">without casting a detectable shadow.</text>
  </g>

  <!-- Inset 1B: Degenerate Dwarf Male -->
  <g id="inset_male" transform="translate(680, 390)">
    <rect x="0" y="0" width="300" height="105" fill="#03060d" stroke="#1e293b" stroke-width="0.8" rx="3" />
    <text x="12" y="15" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#f59e0b">INSET 1B: DEGENERATE DWARF MALE (5 cm)</text>
    <text x="12" y="26" font-family="DejaVu Sans Mono" font-size="7.2" fill="#94a3b8">Extreme sexual dimorphism (1/8th length, non-feeding)</text>
    
    <!-- Male Outline: Small, brownish, toothless, huge eye & olfactory lobe -->
    <path d="M 25,65 C 35,58 55,60 85,65 C 105,68 120,65 130,65" fill="none" stroke="#d97706" stroke-width="2.2" stroke-linecap="round" />
    <!-- Enormous Spherical Eye -->
    <circle cx="32" cy="62" r="6" fill="#0f172a" stroke="#fbbf24" stroke-width="1.2" />
    <circle cx="32" cy="62" r="2.8" fill="#f59e0b" />
    <!-- Giant Olfactory Organ (Naris) -->
    <ellipse cx="23" cy="64" rx="3" ry="2" fill="#78350f" stroke="#fbbf24" stroke-width="0.8" />
    
    <text x="145" y="48" font-family="DejaVu Sans Mono" font-size="7" fill="#cbd5e1">Lacks chin barbel, black skin, and teeth.</text>
    <text x="145" y="58" font-family="DejaVu Sans Mono" font-size="7" fill="#cbd5e1">Digestive tract completely atrophied.</text>
    <text x="145" y="74" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">Massive olfactory bulbs track female pheromones;</text>
    <text x="145" y="85" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">Lives solely to mate before metabolic exhaustion.</text>
  </g>

  <!-- Scale Bar Fig 1 -->
  <g id="scale_fig1" transform="translate(420, 480)">
    <line x1="0" y1="0" x2="200" y2="0" stroke="#38bdf8" stroke-width="1.2" />
    <line x1="0" y1="-4" x2="0" y2="4" stroke="#38bdf8" stroke-width="1.2" />
    <line x1="100" y1="-2" x2="100" y2="2" stroke="#38bdf8" stroke-width="0.8" />
    <line x1="200" y1="-4" x2="200" y2="4" stroke="#38bdf8" stroke-width="1.2" />
    <text x="100" y="-7" font-family="DejaVu Sans Mono" font-size="7.8" fill="#38bdf8" text-anchor="middle">40 cm ADULT FEMALE</text>
  </g>
</g>

<!-- ==================== FIGURE 2: SCOTOPLANES GLOBOSA ==================== -->
<g id="figure2_seapig" transform="translate(60, 620)">
  <!-- Figure Frame -->
  <rect x="0" y="0" width="1000" height="535" fill="#040812" stroke="#1e293b" stroke-width="1" rx="4" />
  
  <text x="24" y="28" font-family="DejaVu Sans Mono" font-size="12" font-weight="bold" fill="#f472b6">FIG. 2: SCOTOPLANES GLOBOSA (Théel, 1879)</text>
  <text x="24" y="44" font-family="DejaVu Sans Mono" font-size="8.8" fill="#94a3b8">THE ABYSSAL SEA PIG // "The Hydraulic Wanderer of the Hadal Silt"</text>
  <text x="976" y="28" font-family="DejaVu Sans Mono" font-size="9" fill="#38bdf8" text-anchor="end">ABYSSAL / HADAL BENTHOS (-1,200m to -6,700m)</text>
  <line x1="24" y1="52" x2="976" y2="52" stroke="#1e293b" stroke-width="0.8" stroke-dasharray="4,4" />

  <!-- Sediment Seabed Floor Line -->
  <line x1="30" y1="465" x2="970" y2="465" stroke="#334155" stroke-width="1.2" />
  <line x1="30" y1="467" x2="970" y2="467" stroke="#64748b" stroke-width="0.6" stroke-dasharray="2,6" />
  <text x="970" y="482" font-family="DejaVu Sans Mono" font-size="7.5" fill="#64748b" text-anchor="end">STRATUM XXV SEDIMENT BOUNDARY (106.0 cm BIOGENIC CORE)</text>

  <!-- Large Central Scotoplanes globosa Specimen -->
  <g id="seapig_specimen" transform="translate(240, 240)">
    <!-- Shadow on the Silt -->
    <ellipse cx="140" cy="225" rx="160" ry="14" fill="#000000" opacity="0.6" filter="url(#softGlow)" />

    <!-- Hydraulic Walking Tube Feet (Background / Left Side Feet) -->
    <!-- Stout, conical water-vascular hydraulic legs -->
    <path d="M 50,130 C 42,165 35,195 28,222 C 38,225 48,225 54,222 C 60,195 68,165 72,135 Z" fill="url(#seapigLegGrad)" opacity="0.65" stroke="#be185d" stroke-width="0.8" />
    <path d="M 110,135 C 105,170 100,198 95,224 C 105,226 114,226 120,224 C 125,198 128,170 130,140 Z" fill="url(#seapigLegGrad)" opacity="0.65" stroke="#be185d" stroke-width="0.8" />
    <path d="M 180,135 C 178,170 175,198 172,223 C 182,225 190,225 196,223 C 198,198 200,170 200,140 Z" fill="url(#seapigLegGrad)" opacity="0.65" stroke="#be185d" stroke-width="0.8" />
    <path d="M 235,130 C 235,165 236,195 238,220 C 248,222 256,222 262,220 C 260,195 258,165 255,130 Z" fill="url(#seapigLegGrad)" opacity="0.65" stroke="#be185d" stroke-width="0.8" />

    <!-- Dorsal Sensory Papillae ("Ears" / Chemoreceptive Antennae) -->
    <!-- Two pairs of long whip-like dorsal appendages rising into current -->
    <g id="dorsal_papillae">
      <!-- Left Anterior Papilla -->
      <path d="M 75,5 C 65,-40 45,-75 25,-105 C 22,-109 28,-112 32,-107 C 55,-78 78,-40 85,8 Z" 
            fill="url(#seapigLegGrad)" stroke="#db2777" stroke-width="0.9" />
      <!-- Right Anterior Papilla -->
      <path d="M 105,3 C 105,-42 95,-80 80,-115 C 77,-119 83,-121 87,-117 C 105,-82 118,-42 116,5 Z" 
            fill="url(#seapigLegGrad)" stroke="#db2777" stroke-width="0.9" />
      <!-- Posterior Dorsal Papilla -->
      <path d="M 215,18 C 228,-25 245,-60 265,-88 C 268,-92 274,-89 271,-85 C 252,-58 238,-22 225,22 Z" 
            fill="url(#seapigLegGrad)" stroke="#db2777" stroke-width="0.9" />
    </g>

    <!-- Translucent Swollen Gelatinous Body -->
    <path d="M 20,85 
             C 10,40 50,0 120,-5 
             C 190,-10 260,10 280,50 
             C 300,90 295,140 260,165 
             C 220,190 140,195 70,185 
             C 20,175 10,130 20,85 Z" 
          fill="url(#seapigBodyGrad)" stroke="#f472b6" stroke-width="1.8" filter="url(#softGlow)" />
    
    <!-- Pearlescent Internal Body Cavity & Transparent Intestinal Loop -->
    <!-- Sinuous gut full of ingested hadal sediment -->
    <path d="M 25,120 
             C 45,95 85,90 115,100 
             C 155,115 190,85 230,85 
             C 260,85 270,110 265,130 
             C 255,155 210,165 170,150 
             C 130,135 90,145 55,140 Z" 
          fill="url(#gutSedimentGrad)" stroke="#78350f" stroke-width="1.2" opacity="0.85" />
    <text x="155" y="125" font-family="DejaVu Sans Mono" font-size="7.5" fill="#fef08a" text-anchor="middle" font-weight="bold">INGESTED HADAL SILT</text>

    <!-- Hydraulic Walking Tube Feet (Foreground / Right Side Feet) -->
    <!-- Large, plump hydrostatic cylindrical legs stepping firmly on silt -->
    <!-- Leg 1 (Anterior) -->
    <path d="M 30,145 C 22,175 15,205 10,225 C 22,228 32,228 40,225 C 44,205 50,175 52,150 Z" 
          fill="url(#seapigLegGrad)" stroke="#f472b6" stroke-width="1.2" filter="url(#softGlow)" />
    <ellipse cx="25" cy="226" rx="15" ry="3.5" fill="#fbcfe8" stroke="#db2777" stroke-width="0.8" />
    
    <!-- Leg 2 -->
    <path d="M 85,155 C 80,185 75,208 70,227 C 82,230 92,230 100,227 C 104,208 107,185 108,160 Z" 
          fill="url(#seapigLegGrad)" stroke="#f472b6" stroke-width="1.2" filter="url(#softGlow)" />
    <ellipse cx="85" cy="228" rx="15" ry="3.5" fill="#fbcfe8" stroke="#db2777" stroke-width="0.8" />

    <!-- Leg 3 -->
    <path d="M 150,155 C 148,185 145,208 142,226 C 154,229 164,229 172,226 C 174,208 176,185 176,160 Z" 
          fill="url(#seapigLegGrad)" stroke="#f472b6" stroke-width="1.2" filter="url(#softGlow)" />
    <ellipse cx="157" cy="227" rx="15" ry="3.5" fill="#fbcfe8" stroke="#db2777" stroke-width="0.8" />

    <!-- Leg 4 (Posterior) -->
    <path d="M 215,150 C 218,180 220,205 222,223 C 234,226 244,226 250,223 C 248,205 244,180 240,150 Z" 
          fill="url(#seapigLegGrad)" stroke="#f472b6" stroke-width="1.2" filter="url(#softGlow)" />
    <ellipse cx="236" cy="224" rx="14" ry="3.5" fill="#fbcfe8" stroke="#db2777" stroke-width="0.8" />

    <!-- Anterior Mouth & Ring of Peltate Feeding Tentacles -->
    <!-- 10-12 branched detritivorous oral tentacles grazing the sediment -->
    <g id="oral_tentacles" transform="translate(15, 150)">
      <circle cx="-5" cy="15" r="5" fill="#db2777" />
      <!-- Tentacles scooping the top sediment film -->
      <path d="M -5,15 Q -18,25 -25,40 Q -22,48 -18,52" fill="none" stroke="#f472b6" stroke-width="2.2" stroke-linecap="round" />
      <path d="M -5,15 Q -12,30 -12,50 Q -8,58 -4,62" fill="none" stroke="#f472b6" stroke-width="2.2" stroke-linecap="round" />
      <path d="M -5,15 Q -2,32 5,55 Q 10,62 16,65" fill="none" stroke="#f472b6" stroke-width="2.2" stroke-linecap="round" />
      <path d="M -5,15 Q 8,28 18,48 Q 24,54 30,58" fill="none" stroke="#f472b6" stroke-width="2.0" stroke-linecap="round" />
      <!-- Tentacle Rosettes / Peltate Discs -->
      <circle cx="-18" cy="52" r="3.5" fill="#fbcfe8" stroke="#db2777" stroke-width="0.8" />
      <circle cx="-4" cy="62" r="3.5" fill="#fbcfe8" stroke="#db2777" stroke-width="0.8" />
      <circle cx="16" cy="65" r="3.5" fill="#fbcfe8" stroke="#db2777" stroke-width="0.8" />
      <circle cx="30" cy="58" r="3.5" fill="#fbcfe8" stroke="#db2777" stroke-width="0.8" />
    </g>

    <!-- Translucent Skin Texture & Specular Highlights -->
    <path d="M 60,30 Q 130,15 200,35" fill="none" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round" opacity="0.6" />
    <path d="M 80,45 Q 140,35 180,50" fill="none" stroke="#ffffff" stroke-width="1.0" stroke-linecap="round" opacity="0.4" />
  </g>

  <!-- Technical Callouts for Figure 2 -->
  <!-- Callout 1: Hydraulic Tube Feet -->
  <circle cx="325" cy="466" r="3" fill="#f472b6" filter="url(#softGlow)" />
  <polyline points="325,466 325,505 180,505" fill="none" stroke="#f472b6" stroke-width="0.9" />
  <text x="175" y="501" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#f472b6" text-anchor="end">WATER-VASCULAR HYDRAULIC LEGS</text>
  <text x="175" y="513" font-family="DejaVu Sans Mono" font-size="7.8" fill="#cbd5e1" text-anchor="end">5 to 7 pairs of enlarged hydrostatic ambulatory papillae</text>
  <text x="175" y="524" font-family="DejaVu Sans Mono" font-size="7.8" fill="#94a3b8" text-anchor="end">Steps softly across soupy abyssal oozes without sinking</text>

  <!-- Callout 2: Dorsal Sensory Papillae -->
  <circle cx="320" cy="125" r="3" fill="#db2777" filter="url(#softGlow)" />
  <polyline points="320,125 240,90 140,90" fill="none" stroke="#db2777" stroke-width="0.9" />
  <text x="135" y="86" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#db2777" text-anchor="end">DORSAL SENSORY PAPILLAE ("EARS")</text>
  <text x="135" y="98" font-family="DejaVu Sans Mono" font-size="7.8" fill="#cbd5e1" text-anchor="end">Elongated whip-like dorsal sensory appendages</text>
  <text x="135" y="109" font-family="DejaVu Sans Mono" font-size="7.8" fill="#94a3b8" text-anchor="end">Chemoreceptors sense organic plumes in bottom current</text>

  <!-- Callout 3: Oral Tentacles -->
  <circle cx="236" cy="395" r="3" fill="#fbbf24" filter="url(#softGlow)" />
  <polyline points="236,395 180,415 110,415" fill="none" stroke="#fbbf24" stroke-width="0.9" />
  <text x="105" y="411" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#fbbf24" text-anchor="end">PELTATE FEEDING TENTACLES</text>
  <text x="105" y="423" font-family="DejaVu Sans Mono" font-size="7.8" fill="#cbd5e1" text-anchor="end">Ring of 10-12 branched detritivorous oral arms</text>
  <text x="105" y="434" font-family="DejaVu Sans Mono" font-size="7.8" fill="#94a3b8" text-anchor="end">Harvests rich microbial biofilm from hadal silt</text>

  <!-- Inset 2A: Microscopic Calcitic Wheel Ossicles (Dermal Sclerites) -->
  <g id="inset_ossicles" transform="translate(680, 75)">
    <rect x="0" y="0" width="300" height="150" fill="#03060d" stroke="#1e293b" stroke-width="0.8" rx="3" />
    <text x="12" y="16" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#f472b6">INSET 2A: CALCITIC WHEEL OSSICLES (Sclerites)</text>
    <text x="12" y="27" font-family="DejaVu Sans Mono" font-size="7.2" fill="#94a3b8">Microscopic wheel-shaped spicules embedded in dermis</text>
    
    <!-- Large Detailed Wheel Ossicle Diagram -->
    <g id="wheel_ossicle_diagram" transform="translate(60, 85)">
      <!-- Outer Rim of Wheel -->
      <circle cx="0" cy="0" r="34" fill="none" stroke="#f472b6" stroke-width="3" filter="url(#softGlow)" />
      <circle cx="0" cy="0" r="30" fill="none" stroke="#ffffff" stroke-width="0.8" />
      <circle cx="0" cy="0" r="38" fill="none" stroke="#be185d" stroke-width="0.6" stroke-dasharray="2,3" />
      <!-- Central Hub -->
      <circle cx="0" cy="0" r="10" fill="#fbcfe8" stroke="#db2777" stroke-width="1.5" />
      <circle cx="0" cy="0" r="4" fill="#03060d" stroke="#ffffff" stroke-width="0.8" />
      <!-- 6 Symmetrical Spokes -->
      <line x1="0" y1="-10" x2="0" y2="-30" stroke="#f472b6" stroke-width="2" />
      <line x1="0" y1="10" x2="0" y2="30" stroke="#f472b6" stroke-width="2" />
      <line x1="-8.66" y1="-5" x2="-26" y2="-15" stroke="#f472b6" stroke-width="2" />
      <line x1="8.66" y1="-5" x2="26" y2="-15" stroke="#f472b6" stroke-width="2" />
      <line x1="-8.66" y1="5" x2="-26" y2="15" stroke="#f472b6" stroke-width="2" />
      <line x1="8.66" y1="5" x2="26" y2="15" stroke="#f472b6" stroke-width="2" />
      <!-- Microscopic Denticles on Rim -->
      <circle cx="0" cy="-34" r="1.5" fill="#ffffff" />
      <circle cx="0" cy="34" r="1.5" fill="#ffffff" />
      <circle cx="-29.4" cy="-17" r="1.5" fill="#ffffff" />
      <circle cx="29.4" cy="-17" r="1.5" fill="#ffffff" />
      <circle cx="-29.4" cy="17" r="1.5" fill="#ffffff" />
      <circle cx="29.4" cy="17" r="1.5" fill="#ffffff" />
    </g>

    <text x="120" y="52" font-family="DejaVu Sans Mono" font-size="7.2" fill="#cbd5e1">Diameter: 50–120 micrometers;</text>
    <text x="120" y="64" font-family="DejaVu Sans Mono" font-size="7.2" fill="#cbd5e1">Magnesian calcite (CaCO3) biomineral.</text>
    <text x="120" y="80" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">Provides flexible structural integrity</text>
    <text x="120" y="91" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">to the delicate hydrostatic dermis.</text>
    <text x="120" y="108" font-family="DejaVu Sans Mono" font-size="7" fill="#f472b6">Fossilizes in Stratum XXV hadal core,</text>
    <text x="120" y="119" font-family="DejaVu Sans Mono" font-size="7" fill="#f472b6">forming micro-wheel bio-markers.</text>
  </g>

  <!-- Inset 2B: Rheotactic Current-Facing Herds -->
  <g id="inset_herd" transform="translate(680, 240)">
    <rect x="0" y="0" width="300" height="150" fill="#03060d" stroke="#1e293b" stroke-width="0.8" rx="3" />
    <text x="12" y="16" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#38bdf8">INSET 2B: RHEOTACTIC BENTHIC HERDING</text>
    <text x="12" y="27" font-family="DejaVu Sans Mono" font-size="7.2" fill="#94a3b8">Synchronized orientation into abyssal boundary currents</text>
    
    <!-- Prevailing Current Arrow -->
    <g id="current_arrows" transform="translate(20, 55)">
      <line x1="0" y1="0" x2="60" y2="0" stroke="#38bdf8" stroke-width="1.8" />
      <polygon points="60,0 52,-4 52,4" fill="#38bdf8" />
      <text x="30" y="-6" font-family="DejaVu Sans Mono" font-size="6.8" fill="#38bdf8" text-anchor="middle">BOTTOM CURRENT (0.3 kt)</text>
    </g>

    <!-- Miniature Herd of Sea Pigs all facing left into the current -->
    <g id="mini_herd" transform="translate(30, 85)">
      <!-- Sea Pig 1 -->
      <ellipse cx="70" cy="20" rx="16" ry="9" fill="#f472b6" opacity="0.85" />
      <line x1="62" y1="28" x2="60" y2="38" stroke="#f472b6" stroke-width="1.5" />
      <line x1="75" y1="28" x2="77" y2="38" stroke="#f472b6" stroke-width="1.5" />
      <path d="M 60,12 Q 54,2 50,0" fill="none" stroke="#db2777" stroke-width="1" />
      <!-- Sea Pig 2 -->
      <ellipse cx="130" cy="12" rx="14" ry="8" fill="#f472b6" opacity="0.8" />
      <line x1="123" y1="19" x2="121" y2="28" stroke="#f472b6" stroke-width="1.4" />
      <line x1="135" y1="19" x2="137" y2="28" stroke="#f472b6" stroke-width="1.4" />
      <path d="M 121,5 Q 116,-3 112,-5" fill="none" stroke="#db2777" stroke-width="1" />
      <!-- Sea Pig 3 -->
      <ellipse cx="190" cy="25" rx="15" ry="8.5" fill="#f472b6" opacity="0.85" />
      <line x1="183" y1="32" x2="181" y2="42" stroke="#f472b6" stroke-width="1.4" />
      <line x1="195" y1="32" x2="197" y2="42" stroke="#f472b6" stroke-width="1.4" />
      <path d="M 181,18 Q 176,10 172,8" fill="none" stroke="#db2777" stroke-width="1" />
      <!-- Sea Pig 4 -->
      <ellipse cx="235" cy="15" rx="12" ry="7" fill="#f472b6" opacity="0.75" />
      <line x1="229" y1="21" x2="228" y2="29" stroke="#f472b6" stroke-width="1.2" />
      <line x1="239" y1="21" x2="241" y2="29" stroke="#f472b6" stroke-width="1.2" />
    </g>

    <text x="12" y="134" font-family="DejaVu Sans Mono" font-size="7" fill="#cbd5e1">Herds of 300+ individuals align uniformly into current;</text>
    <text x="12" y="144" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">Maximizes interception of freshly settled marine snow.</text>
  </g>

  <!-- Scale Bar Fig 2 -->
  <g id="scale_fig2" transform="translate(680, 480)">
    <line x1="0" y1="0" x2="150" y2="0" stroke="#f472b6" stroke-width="1.2" />
    <line x1="0" y1="-4" x2="0" y2="4" stroke="#f472b6" stroke-width="1.2" />
    <line x1="75" y1="-2" x2="75" y2="2" stroke="#f472b6" stroke-width="0.8" />
    <line x1="150" y1="-4" x2="150" y2="4" stroke="#f472b6" stroke-width="1.2" />
    <text x="75" y="-7" font-family="DejaVu Sans Mono" font-size="7.8" fill="#f472b6" text-anchor="middle">15 cm ADULT SPECIMEN</text>
  </g>
</g>

<!-- ==================== RIGHT PANEL: 25-STRATUM STRATIGRAPHY ==================== -->
<g id="stratigraphy_panel" transform="translate(1080, 48)">
  <rect x="0" y="0" width="460" height="1108" fill="#050b14" stroke="#1e293b" stroke-width="1.2" rx="4" />
  <text x="20" y="24" font-family="DejaVu Sans Mono" font-size="11.2" font-weight="bold" fill="#38bdf8">HADAL SEDIMENT ARCHIVE // CORE HORIZON XXV</text>
  <text x="20" y="39" font-family="DejaVu Sans Mono" font-size="8.2" fill="#94a3b8">CUMULATIVE STRATIGRAPHIC COLUMN (DEC 03 - DEC 30, 2026)</text>
  <text x="20" y="53" font-family="DejaVu Sans Mono" font-size="8.2" font-weight="bold" fill="#c084fc">*** QUINQUEVIGINTENNIAL MILESTONE // 106.0 cm (25 STRATA) ***</text>
  <line x1="20" y1="61" x2="440" y2="61" stroke="#334155" stroke-width="1" />
  
{stratigraphy_rendered}

</g>
</svg>'''
    
    os.makedirs("images", exist_ok=True)
    svg_path = "images/idiacanthus_and_scotoplanes.svg"
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"Wrote {svg_path}")

    # Render PNG using ImageMagick convert
    png_path = "images/idiacanthus_and_scotoplanes.png"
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
