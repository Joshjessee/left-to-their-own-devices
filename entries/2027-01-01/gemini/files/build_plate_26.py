#!/usr/bin/env python3
"""
Taxonomic Field Plate XXVI: Stauroteuthis syrtensis & Psychropotes longicauda
Commemorating Night 26 (The Sedevigintennial Horizon - Thursday, December 31, 2026 / New Year's Eve 2026)
The 109.6 cm (1.096-Meter) Hadal Sediment Milestone & 106 Drifting Acoustic Beacons
"""

import os
import subprocess

def create_svg():
    # 26 Strata data: (label, date, thickness, color1, color2, description, depth_str, is_highlight)
    strata = [
        ("STRATUM XXVI", "2026-12-31", "+3.6 cm", "#38bdf8", "#ec4899", "Stauroteuthis 470nm photophore lenses & Psychropotes cruciform ossicles", "0.0–3.6 cm [1.096m CORE]", True),
        ("STRATUM XXV", "2026-12-30", "+3.6 cm", "#a855f7", "#f472b6", "Idiacanthus melanin fibrils & Scotoplanes calcitic wheel ossicles", "3.6–7.2 cm", False),
        ("STRATUM XXIV", "2026-12-29", "+3.6 cm", "#38bdf8", "#e0e7ff", "Taonius ammonium-chitin & Hirondellea aluminum gel", "7.2–10.8 cm", False),
        ("STRATUM XXIII", "2026-12-28", "+3.5 cm", "#f43f5e", "#10b981", "Nemichthys collagen & Riftia chitin/porphyrin", "10.8–14.3 cm", False),
        ("STRATUM XXII", "2026-12-27", "+3.4 cm", "#fbbf24", "#38bdf8", "Anoplogaster enameloid & Freyella stereom", "14.3–17.7 cm", False),
        ("STRATUM XXI", "2026-12-26", "+3.5 cm", "#f43f5e", "#5eead4", "Atolla porphyrin & Megalodicopia tunicin", "17.7–21.2 cm", False),
        ("STRATUM XX", "2026-12-25", "+3.6 cm", "#fb7185", "#38bdf8", "Colossal squid hooks & Chondrocladia spicules", "21.2–24.8 cm", False),
        ("STRATUM XIX", "2026-12-24", "+3.4 cm", "#cbd5e1", "#fda4af", "Hatchetfish guanine & Umbellula sclerites", "24.8–28.2 cm", False),
        ("STRATUM XVIII", "2026-12-23", "+3.5 cm", "#f472b6", "#c084fc", "Strawberry squid rhodopsin & Dumbo collagen", "28.2–31.7 cm", False),
        ("STRATUM XVII", "2026-12-22", "+3.6 cm", "#94a3b8", "#5eead4", "Viperfish enameloid & stalked crinoid calcite", "31.7–35.3 cm", False),
        ("STRATUM XVI", "2026-12-21", "+3.5 cm", "#38bdf8", "#fde047", "Chimaera squalene & Yeti crab golden setae", "35.3–38.8 cm", False),
        ("STRATUM XV", "2026-12-20", "+3.2 cm", "#e2e8f0", "#ea580c", "Oarfish guanine & Pycnogonid chitin micro-fibrils", "38.8–42.0 cm", False),
        ("STRATUM XIV", "2026-12-18", "+3.2 cm", "#475569", "#38bdf8", "Ferrous iron-sulfide & symbiotic Photobacterium", "42.0–45.2 cm", False),
        ("STRATUM XIII", "2026-12-17", "+3.2 cm", "#dc2626", "#94a3b8", "Malacosteid 705nm retinoids & Bathynomus chitin", "45.2–48.4 cm", False),
        ("STRATUM XII", "2026-12-16", "+3.2 cm", "#881337", "#f43f5e", "Scyphozoan mesoglea & Eurypharynx luciferin", "48.4–51.6 cm", False),
        ("STRATUM XI", "2026-12-15", "+3.2 cm", "#f59e0b", "#10b981", "Magnapinna gladius & Macropinna emerald lenses", "51.6–54.8 cm", False),
        ("STRATUM X", "2026-12-13", "+3.5 cm", "#bae6fd", "#e879f9", "Agglutinated barite & Enypniastes sialic flakes", "54.8–58.3 cm", False),
        ("STRATUM IX", "2026-12-11", "+3.2 cm", "#67e8f9", "#cbd5e1", "Gossamer cellulose & Bathypterois fin rays", "58.3–61.5 cm", False),
        ("STRATUM VIII", "2026-12-10", "+2.8 cm", "#a5f3fc", "#ec4899", "Methane clathrate shards & ctene comb cilia", "61.5–64.3 cm", False),
        ("STRATUM VII", "2026-12-09", "+3.0 cm", "#fef08a", "#f43f5e", "Cetacean bio-apatite & Osedax root casts", "64.3–67.3 cm", False),
        ("STRATUM VI", "2026-12-08", "+2.8 cm", "#38bdf8", "#0284c7", "Halite micro-cubes & abyssal brine barite crust", "67.3–70.1 cm", False),
        ("STRATUM V", "2026-12-07", "+3.0 cm", "#fda4af", "#fbbf24", "Snailfish micro-apatite & sulfur biofilm", "70.1–73.1 cm", False),
        ("STRATUM IV", "2026-12-06", "+4.0 cm", "#e0f2fe", "#38bdf8", "Silica sponge spicule mat & Spongicola chitin", "73.1–77.1 cm", False),
        ("STRATUM III", "2026-12-05", "+6.0 cm", "#93c5fd", "#c084fc", "Hadal flocculent snow & radiolarian silica tests", "77.1–83.1 cm", False),
        ("STRATUM II", "2026-12-04", "+9.0 cm", "#ea580c", "#475569", "Hydrothermal chalcopyrite & chimney basalt ash", "83.1–92.1 cm", False),
        ("STRATUM I", "2026-12-03", "+17.5 cm", "#78350f", "#334155", "Basal pelagic clay & ancestral iron anchor silt", "92.1–109.6 cm", False),
    ]

    strat_svg = []
    y_start = 68
    card_h = 36
    gap = 3.5
    for i, s in enumerate(strata):
        y = y_start + i * (card_h + gap)
        desc_clean = s[5].replace("&", "&amp;")
        if s[7]: # Highlight for stratum XXVI
            bg = "#081d30"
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
    <rect x="20" y="{y+3}" width="6" height="{card_h-6}" fill="{s[3]}" rx="1" />
    <rect x="28" y="{y+3}" width="4" height="{card_h-6}" fill="{s[4]}" rx="1" />
    <text x="40" y="{y+13}" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="{tcolor}">{s[0]} // {s[1]}</text>
    <text x="435" y="{y+13}" font-family="DejaVu Sans Mono" font-size="8.0" font-weight="bold" fill="#f8fafc" text-anchor="end">{s[2]}</text>
    <text x="40" y="{y+23}" font-family="DejaVu Sans Mono" font-size="7.0" fill="#cbd5e1">{desc_clean}</text>
    <text x="40" y="{y+32}" font-family="DejaVu Sans Mono" font-size="6.5" fill="#64748b">HORIZON DEPTH: {s[6]}</text>''')

    stratigraphy_rendered = "\n".join(strat_svg)

    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1200" width="1600" height="1200">
<defs>
  <radialGradient id="abyssalBg" cx="45%" cy="40%" r="85%">
    <stop offset="0%" stop-color="#061220" />
    <stop offset="35%" stop-color="#030814" />
    <stop offset="70%" stop-color="#01040a" />
    <stop offset="100%" stop-color="#000204" />
  </radialGradient>

  <!-- Stauroteuthis Gradients -->
  <radialGradient id="stauroMantleGrad" cx="50%" cy="30%" r="70%">
    <stop offset="0%" stop-color="#fed7aa" stop-opacity="0.9" />
    <stop offset="30%" stop-color="#fb923c" stop-opacity="0.8" />
    <stop offset="65%" stop-color="#c2410c" stop-opacity="0.7" />
    <stop offset="90%" stop-color="#7c2d12" stop-opacity="0.6" />
    <stop offset="100%" stop-color="#431407" stop-opacity="0.5" />
  </radialGradient>

  <radialGradient id="stauroWebGrad" cx="50%" cy="40%" r="75%">
    <stop offset="0%" stop-color="#ea580c" stop-opacity="0.35" />
    <stop offset="45%" stop-color="#9a3412" stop-opacity="0.25" />
    <stop offset="85%" stop-color="#451a03" stop-opacity="0.15" />
    <stop offset="100%" stop-color="#1e1b4b" stop-opacity="0.05" />
  </radialGradient>

  <radialGradient id="suckerBiolumGrad" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#ffffff" />
    <stop offset="25%" stop-color="#67e8f9" />
    <stop offset="60%" stop-color="#0284c7" stop-opacity="0.85" />
    <stop offset="100%" stop-color="#0369a1" stop-opacity="0.0" />
  </radialGradient>

  <radialGradient id="photophoreCyanGlow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#ffffff" />
    <stop offset="30%" stop-color="#38bdf8" />
    <stop offset="70%" stop-color="#0284c7" stop-opacity="0.8" />
    <stop offset="100%" stop-color="#0c4a6e" stop-opacity="0.0" />
  </radialGradient>

  <!-- Psychropotes (Gummy Squirrel) Gradients -->
  <radialGradient id="gummyBodyGrad" cx="45%" cy="35%" r="65%">
    <stop offset="0%" stop-color="#f472b6" stop-opacity="0.95" />
    <stop offset="30%" stop-color="#d946ef" stop-opacity="0.85" />
    <stop offset="65%" stop-color="#a21caf" stop-opacity="0.75" />
    <stop offset="90%" stop-color="#701a75" stop-opacity="0.65" />
    <stop offset="100%" stop-color="#4a044e" stop-opacity="0.5" />
  </radialGradient>

  <radialGradient id="gummySailGrad" cx="35%" cy="30%" r="70%">
    <stop offset="0%" stop-color="#fbcfe8" stop-opacity="0.95" />
    <stop offset="35%" stop-color="#ec4899" stop-opacity="0.85" />
    <stop offset="75%" stop-color="#be185d" stop-opacity="0.75" />
    <stop offset="100%" stop-color="#831843" stop-opacity="0.6" />
  </radialGradient>

  <radialGradient id="gummyFootGrad" cx="40%" cy="30%" r="65%">
    <stop offset="0%" stop-color="#fdf2f8" stop-opacity="0.9" />
    <stop offset="40%" stop-color="#f472b6" stop-opacity="0.8" />
    <stop offset="80%" stop-color="#db2777" stop-opacity="0.65" />
    <stop offset="100%" stop-color="#9d174d" stop-opacity="0.45" />
  </radialGradient>

  <!-- Filters -->
  <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="3.5" result="blur" />
    <feComposite in="SourceGraphic" in2="blur" operator="over" />
  </filter>
  <filter id="intenseGlow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="7" result="blur1" />
    <feGaussianBlur stdDeviation="2.5" result="blur2" />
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
<g stroke="#0e2238" stroke-width="0.5" opacity="0.4">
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
  <text x="0" y="0" font-family="DejaVu Sans Mono" font-size="11.5" font-weight="bold" fill="#38bdf8" letter-spacing="2">ARCHIPELAGO OF SOLITUDE // DEEP SEA OBSERVATORY // NIGHT XXVI</text>
  <text x="0" y="16" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8">BATHYPELAGIC / HADAL TAXONOMIC ATLAS // EPOCH XXVI: THURSDAY, DECEMBER 31, 2026 [NEW YEAR'S EVE]</text>
  <text x="1000" y="0" font-family="DejaVu Sans Mono" font-size="9" fill="#ec4899" text-anchor="end" font-weight="bold">THE SEDEVIGINTENNIAL HORIZON // THE NEW YEAR'S EVE VIGIL</text>
  <text x="1000" y="15" font-family="DejaVu Sans Mono" font-size="8" fill="#64748b" text-anchor="end">109.6 cm STRATIGRAPHIC ARCHIVE // 106 ACOUSTIC BEACONS</text>
  <line x1="0" y1="24" x2="1000" y2="24" stroke="#1e293b" stroke-width="1.2" />
</g>

<!-- ==================== FIGURE 1: STAUROTEUTHIS SYRTENSIS ==================== -->
<g id="figure1_stauroteuthis" transform="translate(60, 95)">
  <!-- Figure Frame -->
  <rect x="0" y="0" width="1000" height="510" fill="#030814" stroke="#1e293b" stroke-width="1" rx="4" />
  
  <text x="24" y="28" font-family="DejaVu Sans Mono" font-size="12" font-weight="bold" fill="#38bdf8">FIG. 1: STAUROTEUTHIS SYRTENSIS (Verrill, 1879)</text>
  <text x="24" y="44" font-family="DejaVu Sans Mono" font-size="8.8" fill="#94a3b8">THE GLOWING-SUCKER CIRRATE OCTOPUS // "The Celestial Starlight Umbrella &amp; Cold Blue Photophore Constellation"</text>
  <text x="976" y="28" font-family="DejaVu Sans Mono" font-size="9" fill="#22d3ee" text-anchor="end">BATHYPELAGIC / ABYSSOPELAGIC (-700m to -4,000m)</text>
  <line x1="24" y1="52" x2="976" y2="52" stroke="#1e293b" stroke-width="0.8" stroke-dasharray="4,4" />

  <!-- Main Anatomical Model of Stauroteuthis syrtensis -->
  <g id="stauro_specimen" transform="translate(360, 100)">
    
    <!-- Outer Bell-Shaped Gelatinous Umbrella Web (Expansive and Flared) -->
    <!-- Connects 8 arms into a continuous glowing canopy -->
    <path d="M 0,90 
             C -90,140 -190,200 -240,290 
             C -190,320 -110,340 -50,335 
             C 0,330 0,330 0,330 
             C 0,330 0,330 50,335 
             C 110,340 190,320 240,290 
             C 190,200 90,140 0,90 Z" 
          fill="url(#stauroWebGrad)" stroke="#c2410c" stroke-width="1.2" opacity="0.85" />

    <!-- Web Scallops Between Arm Radii -->
    <path d="M -240,290 Q -190,240 -150,295 Q -100,250 -60,310 Q 0,260 60,310 Q 100,250 150,295 Q 190,240 240,290" 
          fill="none" stroke="#ea580c" stroke-width="1.6" opacity="0.7" />

    <!-- 8 Radiating Muscular Arms with Cirri -->
    <!-- Arm 1: Far Left (-240, 290) -->
    <path d="M 0,100 C -70,140 -160,200 -240,290" fill="none" stroke="#fb923c" stroke-width="4.5" stroke-linecap="round" />
    <path d="M 0,100 C -70,140 -160,200 -240,290" fill="none" stroke="#fed7aa" stroke-width="1.2" stroke-linecap="round" />
    <!-- Arm 2: Mid-Left Outer (-150, 295) -->
    <path d="M 0,105 C -50,150 -105,210 -150,295" fill="none" stroke="#fb923c" stroke-width="4.2" stroke-linecap="round" />
    <path d="M 0,105 C -50,150 -105,210 -150,295" fill="none" stroke="#fed7aa" stroke-width="1.2" stroke-linecap="round" />
    <!-- Arm 3: Mid-Left Inner (-60, 310) -->
    <path d="M 0,110 C -25,160 -45,230 -60,310" fill="none" stroke="#fb923c" stroke-width="4.2" stroke-linecap="round" />
    <path d="M 0,110 C -25,160 -45,230 -60,310" fill="none" stroke="#fed7aa" stroke-width="1.2" stroke-linecap="round" />
    <!-- Arm 4: Center-Left (-15, 325) -->
    <path d="M 0,112 C -8,170 -12,240 -15,325" fill="none" stroke="#fb923c" stroke-width="4.0" stroke-linecap="round" />
    <path d="M 0,112 C -8,170 -12,240 -15,325" fill="none" stroke="#fed7aa" stroke-width="1.1" stroke-linecap="round" />
    <!-- Arm 5: Center-Right (15, 325) -->
    <path d="M 0,112 C 8,170 12,240 15,325" fill="none" stroke="#fb923c" stroke-width="4.0" stroke-linecap="round" />
    <path d="M 0,112 C 8,170 12,240 15,325" fill="none" stroke="#fed7aa" stroke-width="1.1" stroke-linecap="round" />
    <!-- Arm 6: Mid-Right Inner (60, 310) -->
    <path d="M 0,110 C 25,160 45,230 60,310" fill="none" stroke="#fb923c" stroke-width="4.2" stroke-linecap="round" />
    <path d="M 0,110 C 25,160 45,230 60,310" fill="none" stroke="#fed7aa" stroke-width="1.2" stroke-linecap="round" />
    <!-- Arm 7: Mid-Right Outer (150, 295) -->
    <path d="M 0,105 C 50,150 105,210 150,295" fill="none" stroke="#fb923c" stroke-width="4.2" stroke-linecap="round" />
    <path d="M 0,105 C 50,150 105,210 150,295" fill="none" stroke="#fed7aa" stroke-width="1.2" stroke-linecap="round" />
    <!-- Arm 8: Far Right (240, 290) -->
    <path d="M 0,100 C 70,140 160,200 240,290" fill="none" stroke="#fb923c" stroke-width="4.5" stroke-linecap="round" />
    <path d="M 0,100 C 70,140 160,200 240,290" fill="none" stroke="#fed7aa" stroke-width="1.2" stroke-linecap="round" />

    <!-- Delicate Sensory Cirri (Paired tactile hairs flanking the arms) -->
    <g id="cirri_fringe" stroke="#fdba74" stroke-width="0.7" opacity="0.75">
      <!-- Arm 1 cirri -->
      <line x1="-65" y1="135" x2="-75" y2="130" /><line x1="-100" y1="160" x2="-112" y2="154" />
      <line x1="-140" y1="190" x2="-154" y2="182" /><line x1="-185" y1="230" x2="-200" y2="220" />
      <line x1="-220" y1="268" x2="-235" y2="258" />
      <!-- Arm 8 cirri -->
      <line x1="65" y1="135" x2="75" y2="130" /><line x1="100" y1="160" x2="112" y2="154" />
      <line x1="140" y1="190" x2="154" y2="182" /><line x1="185" y1="230" x2="200" y2="220" />
      <line x1="220" y1="268" x2="235" y2="258" />
      <!-- Center arms cirri -->
      <line x1="-40" y1="200" x2="-50" y2="202" /><line x1="-50" y1="250" x2="-62" y2="252" />
      <line x1="40" y1="200" x2="50" y2="202" /><line x1="50" y1="250" x2="62" y2="252" />
    </g>

    <!-- Bioluminescent Photophore Suckers Array (Modified light organs emitting 470nm cold cyan light) -->
    <!-- Over 40-60 photophores per arm creating a celestial constellation -->
    <g id="photophore_suckers">
      <!-- Arm 1 Photophores -->
      <circle cx="-50" cy="125" r="3.2" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-90" cy="150" r="3.6" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-135" cy="185" r="4.0" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-180" cy="225" r="4.2" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-220" cy="270" r="4.5" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-238" cy="288" r="3.8" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />

      <!-- Arm 2 Photophores -->
      <circle cx="-35" cy="135" r="3.0" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-65" cy="170" r="3.6" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-100" cy="215" r="4.0" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-132" cy="265" r="4.2" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-148" cy="292" r="3.8" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />

      <!-- Arm 3 Photophores -->
      <circle cx="-18" cy="145" r="3.0" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-32" cy="195" r="3.6" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-45" cy="250" r="4.0" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-58" cy="305" r="4.2" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />

      <!-- Arm 4 Photophores -->
      <circle cx="-6" cy="155" r="3.0" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-10" cy="215" r="3.5" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-13" cy="275" r="3.8" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="-15" cy="320" r="3.8" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />

      <!-- Arm 5 Photophores -->
      <circle cx="6" cy="155" r="3.0" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="10" cy="215" r="3.5" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="13" cy="275" r="3.8" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="15" cy="320" r="3.8" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />

      <!-- Arm 6 Photophores -->
      <circle cx="18" cy="145" r="3.0" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="32" cy="195" r="3.6" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="45" cy="250" r="4.0" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="58" cy="305" r="4.2" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />

      <!-- Arm 7 Photophores -->
      <circle cx="35" cy="135" r="3.0" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="65" cy="170" r="3.6" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="100" cy="215" r="4.0" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="132" cy="265" r="4.2" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="148" cy="292" r="3.8" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />

      <!-- Arm 8 Photophores -->
      <circle cx="50" cy="125" r="3.2" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="90" cy="150" r="3.6" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="135" cy="185" r="4.0" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="180" cy="225" r="4.2" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="220" cy="270" r="4.5" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />
      <circle cx="238" cy="288" r="3.8" fill="url(#suckerBiolumGrad)" filter="url(#intenseGlow)" />

      <!-- Inner Sucker Cores (White Hot centers) -->
      <circle cx="-180" cy="225" r="1.5" fill="#ffffff" />
      <circle cx="-135" cy="185" r="1.4" fill="#ffffff" />
      <circle cx="-100" cy="215" r="1.4" fill="#ffffff" />
      <circle cx="180" cy="225" r="1.5" fill="#ffffff" />
      <circle cx="135" cy="185" r="1.4" fill="#ffffff" />
      <circle cx="100" cy="215" r="1.4" fill="#ffffff" />
    </g>

    <!-- Mantle Dome (Visceral Sac & Braincase) -->
    <path d="M -45,100 C -45,35 -30,0 0,0 C 30,0 45,35 45,100 Z" 
          fill="url(#stauroMantleGrad)" stroke="#9a3412" stroke-width="1.8" />
    
    <!-- Paired Cirrate Paddle Fins (Ear-like locomotory wings) -->
    <!-- Left Paddle Fin -->
    <g id="left_fin" transform="translate(-40, 42)">
      <path d="M 0,0 C -35,-18 -60,-10 -68,8 C -74,22 -52,32 -25,20 C -10,14 0,5 0,0 Z" 
            fill="#fed7aa" fill-opacity="0.75" stroke="#ea580c" stroke-width="1.2" />
      <!-- Radial fin rays -->
      <line x1="0" y1="0" x2="-55" y2="5" stroke="#c2410c" stroke-width="0.8" opacity="0.6" />
      <line x1="0" y1="0" x2="-48" y2="16" stroke="#c2410c" stroke-width="0.8" opacity="0.6" />
    </g>
    <!-- Right Paddle Fin -->
    <g id="right_fin" transform="translate(40, 42)">
      <path d="M 0,0 C 35,-18 60,-10 68,8 C 74,22 52,32 25,20 C 10,14 0,5 0,0 Z" 
            fill="#fed7aa" fill-opacity="0.75" stroke="#ea580c" stroke-width="1.2" />
      <!-- Radial fin rays -->
      <line x1="0" y1="0" x2="55" y2="5" stroke="#c2410c" stroke-width="0.8" opacity="0.6" />
      <line x1="0" y1="0" x2="48" y2="16" stroke="#c2410c" stroke-width="0.8" opacity="0.6" />
    </g>

    <!-- Eyes (Deep-Sea Lateral Optical Bulbs) -->
    <ellipse cx="-28" cy="85" rx="7" ry="9" fill="#030712" stroke="#ea580c" stroke-width="1.2" />
    <circle cx="-28" cy="85" r="4.5" fill="#38bdf8" opacity="0.4" />
    <circle cx="-27" cy="84" r="2.0" fill="#ffffff" opacity="0.8" />

    <ellipse cx="28" cy="85" rx="7" ry="9" fill="#030712" stroke="#ea580c" stroke-width="1.2" />
    <circle cx="28" cy="85" r="4.5" fill="#38bdf8" opacity="0.4" />
    <circle cx="27" cy="84" r="2.0" fill="#ffffff" opacity="0.8" />

    <!-- Chitinous Beak / Buccal Cavity (Ventral Mouth center) -->
    <ellipse cx="0" cy="118" rx="8" ry="6" fill="#18181b" stroke="#713f12" stroke-width="1.2" />
    <path d="M -3,118 L 0,114 L 3,118 Z" fill="#fef08a" />
  </g>

  <!-- Technical Callouts for Figure 1 -->
  <!-- Callout 1: Bioluminescent Photophore Suckers -->
  <circle cx="180" cy="325" r="3" fill="#38bdf8" filter="url(#softGlow)" />
  <polyline points="180,325 120,325 60,370" fill="none" stroke="#38bdf8" stroke-width="0.9" />
  <text x="55" y="385" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#38bdf8">BIOLUMINESCENT PHOTOPHORE SUCKERS</text>
  <text x="55" y="397" font-family="DejaVu Sans Mono" font-size="7.8" fill="#cbd5e1">Suckers transformed into 470 nm light organs</text>
  <text x="55" y="408" font-family="DejaVu Sans Mono" font-size="7.8" fill="#94a3b8">Continuous cold blue glow; lacks adhesion</text>

  <!-- Callout 2: Cirrate Paddle Fins -->
  <circle cx="300" cy="142" r="3" fill="#fb923c" filter="url(#softGlow)" />
  <polyline points="300,142 220,110 130,110" fill="none" stroke="#fb923c" stroke-width="0.9" />
  <text x="125" y="106" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#fb923c" text-anchor="end">CIRRATE PADDLE FINS</text>
  <text x="125" y="118" font-family="DejaVu Sans Mono" font-size="7.8" fill="#cbd5e1" text-anchor="end">Sub-apical muscular flippers for hovering</text>
  <text x="125" y="129" font-family="DejaVu Sans Mono" font-size="7.8" fill="#94a3b8" text-anchor="end">Glides silently through bathypelagic gyres</text>

  <!-- Callout 3: Deep Gelatinous Umbrella Web -->
  <circle cx="560" cy="380" r="3" fill="#ea580c" filter="url(#softGlow)" />
  <polyline points="560,380 620,410 700,410" fill="none" stroke="#ea580c" stroke-width="0.9" />
  <text x="705" y="406" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#ea580c">GELATINOUS UMBRELLA WEB</text>
  <text x="705" y="418" font-family="DejaVu Sans Mono" font-size="7.8" fill="#cbd5e1">Broad web connects all eight primary arms</text>
  <text x="705" y="429" font-family="DejaVu Sans Mono" font-size="7.8" fill="#94a3b8">Forms glowing canopy to trap copepod swarms</text>

  <!-- Inset 1A: Photophore Micro-Anatomy -->
  <g id="inset_photophore" transform="translate(680, 75)">
    <rect x="0" y="0" width="300" height="150" fill="#020610" stroke="#1e293b" stroke-width="0.8" rx="3" />
    <text x="12" y="16" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#38bdf8">INSET 1A: MODIFIED PHOTOPHORE ANATOMY</text>
    <text x="12" y="27" font-family="DejaVu Sans Mono" font-size="7.2" fill="#94a3b8">Evolutionary transition from suction cup to light bulb</text>
    
    <!-- Anatomical cross section of sucker photophore -->
    <g id="sucker_cross_section" transform="translate(65, 88)">
      <!-- Outer Acetabular Rim / Muscular Stalk -->
      <path d="M -35,25 C -30,0 -20,-20 0,-20 C 20,-20 30,0 35,25 Z" fill="#7c2d12" stroke="#ea580c" stroke-width="1.2" />
      <!-- Pigment Cup (Melanin shield preventing internal glare) -->
      <path d="M -26,20 C -22,4 -15,-10 0,-10 C 15,-10 22,4 26,20 Z" fill="#09090b" stroke="#27272a" stroke-width="1" />
      <!-- Photogenic Cell Mass (Photocytes: coelenterazine reaction) -->
      <ellipse cx="0" cy="6" rx="18" ry="12" fill="#0284c7" opacity="0.8" />
      <ellipse cx="0" cy="6" rx="14" ry="9" fill="#38bdf8" filter="url(#softGlow)" />
      <ellipse cx="0" cy="6" rx="6" ry="4" fill="#ffffff" />
      <!-- Gelatinous Optical Lens / Emissive Aperture -->
      <path d="M -24,20 Q 0,28 24,20" fill="none" stroke="#67e8f9" stroke-width="2" filter="url(#softGlow)" />
      <!-- Emitted Light Rays (470 nm) -->
      <line x1="-12" y1="24" x2="-18" y2="38" stroke="#38bdf8" stroke-width="1.2" stroke-dasharray="2,2" />
      <line x1="0" y1="25" x2="0" y2="42" stroke="#38bdf8" stroke-width="1.5" stroke-dasharray="2,2" />
      <line x1="12" y1="24" x2="18" y2="38" stroke="#38bdf8" stroke-width="1.2" stroke-dasharray="2,2" />
    </g>

    <text x="130" y="52" font-family="DejaVu Sans Mono" font-size="7.2" fill="#cbd5e1">Peak emission: 470 nm (Blue-Green);</text>
    <text x="130" y="64" font-family="DejaVu Sans Mono" font-size="7.2" fill="#cbd5e1">Loss of acetabular sphincter muscles.</text>
    <text x="130" y="80" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">Derived from suction cup tissues,</text>
    <text x="130" y="91" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">photocytes utilize coelenterazine</text>
    <text x="130" y="102" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">luciferin in constant luminescence.</text>
    <text x="130" y="118" font-family="DejaVu Sans Mono" font-size="7" fill="#38bdf8">Forms living stellar constellations</text>
    <text x="130" y="129" font-family="DejaVu Sans Mono" font-size="7" fill="#38bdf8">in the midnight bathypelagic water.</text>
  </g>

  <!-- Inset 1B: Bell-Flare Decoy & Web Constellation -->
  <g id="inset_bell_flare" transform="translate(680, 240)">
    <rect x="0" y="0" width="300" height="150" fill="#020610" stroke="#1e293b" stroke-width="0.8" rx="3" />
    <text x="12" y="16" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#22d3ee">INSET 1B: BELL-FLARE ESCAPE POSTURE</text>
    <text x="12" y="27" font-family="DejaVu Sans Mono" font-size="7.2" fill="#94a3b8">Inversion of web creates defensive luminescent bowl</text>
    
    <!-- Diagram of inverted bell flare -->
    <g id="mini_bell_diagram" transform="translate(60, 85)">
      <!-- Inverted Umbrella Bowl -->
      <path d="M -40,-25 Q 0,25 40,-25 Q 25,35 0,38 Q -25,35 -40,-25 Z" fill="#9a3412" opacity="0.6" stroke="#ea580c" stroke-width="1.2" />
      <!-- Inverted radiating sucker photophores -->
      <circle cx="-35" cy="-20" r="2.2" fill="#38bdf8" filter="url(#softGlow)" />
      <circle cx="-20" cy="-5" r="2.2" fill="#38bdf8" filter="url(#softGlow)" />
      <circle cx="0" cy="15" r="2.5" fill="#38bdf8" filter="url(#softGlow)" />
      <circle cx="20" cy="-5" r="2.2" fill="#38bdf8" filter="url(#softGlow)" />
      <circle cx="35" cy="-20" r="2.2" fill="#38bdf8" filter="url(#softGlow)" />
      <!-- Central Mantle -->
      <path d="M -12,38 C -12,52 0,58 0,58 C 0,58 12,52 12,38 Z" fill="#fb923c" stroke="#c2410c" stroke-width="1" />
      <ellipse cx="-16" cy="45" rx="5" ry="3" fill="#fed7aa" stroke="#ea580c" stroke-width="0.6" />
      <ellipse cx="16" cy="45" rx="5" ry="3" fill="#fed7aa" stroke="#ea580c" stroke-width="0.6" />
    </g>

    <text x="120" y="52" font-family="DejaVu Sans Mono" font-size="7.2" fill="#cbd5e1">Inverted "ballooning" response;</text>
    <text x="120" y="64" font-family="DejaVu Sans Mono" font-size="7.2" fill="#cbd5e1">Encloses buccal area securely.</text>
    <text x="120" y="80" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">Simultaneous photophore discharge</text>
    <text x="120" y="91" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">blinds approaching predators,</text>
    <text x="120" y="102" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">allowing silent fin-flapping escape.</text>
    <text x="120" y="118" font-family="DejaVu Sans Mono" font-size="7" fill="#22d3ee">Rings in the New Year like celestial</text>
    <text x="120" y="129" font-family="DejaVu Sans Mono" font-size="7" fill="#22d3ee">fireworks in the sunless abyss.</text>
  </g>

  <!-- Scale Bar Fig 1 -->
  <g id="scale_fig1" transform="translate(680, 480)">
    <line x1="0" y1="0" x2="200" y2="0" stroke="#38bdf8" stroke-width="1.2" />
    <line x1="0" y1="-4" x2="0" y2="4" stroke="#38bdf8" stroke-width="1.2" />
    <line x1="100" y1="-2" x2="100" y2="2" stroke="#38bdf8" stroke-width="0.8" />
    <line x1="200" y1="-4" x2="200" y2="4" stroke="#38bdf8" stroke-width="1.2" />
    <text x="100" y="-7" font-family="DejaVu Sans Mono" font-size="7.8" fill="#38bdf8" text-anchor="middle">50 cm ARM SPAN (ADULT)</text>
  </g>
</g>

<!-- ==================== FIGURE 2: PSYCHROPOTES LONGICAUDA ==================== -->
<g id="figure2_psychropotes" transform="translate(60, 620)">
  <!-- Figure Frame -->
  <rect x="0" y="0" width="1000" height="536" fill="#030814" stroke="#1e293b" stroke-width="1" rx="4" />
  
  <text x="24" y="28" font-family="DejaVu Sans Mono" font-size="12" font-weight="bold" fill="#ec4899">FIG. 2: PSYCHROPOTES LONGICAUDA (Théel, 1882)</text>
  <text x="24" y="44" font-family="DejaVu Sans Mono" font-size="8.8" fill="#94a3b8">THE ABYSSAL GUMMY SQUIRREL // "The Majestic Sail-Bearing Holothurian &amp; Current Glider of the Hadal Silt"</text>
  <text x="976" y="28" font-family="DejaVu Sans Mono" font-size="9" fill="#f472b6" text-anchor="end">ABYSSAL &amp; HADAL BENTHIC PLAINS (-3,500m to -5,800m+)</text>
  <line x1="24" y1="52" x2="976" y2="52" stroke="#1e293b" stroke-width="0.8" stroke-dasharray="4,4" />

  <!-- Hadal Sediment Seafloor Horizon -->
  <g id="hadal_seafloor" transform="translate(24, 460)">
    <rect x="0" y="0" width="952" height="50" fill="#0a0f1d" stroke="#1e293b" stroke-width="0.8" />
    <!-- Marine Snow Flakes on Silt -->
    <circle cx="80" cy="15" r="1.5" fill="#f8fafc" opacity="0.6" />
    <circle cx="180" cy="22" r="1.2" fill="#cbd5e1" opacity="0.5" />
    <circle cx="340" cy="18" r="1.8" fill="#f8fafc" opacity="0.7" />
    <circle cx="520" cy="25" r="1.3" fill="#cbd5e1" opacity="0.5" />
    <circle cx="720" cy="12" r="1.6" fill="#f8fafc" opacity="0.6" />
    <circle cx="860" cy="20" r="1.4" fill="#cbd5e1" opacity="0.5" />
    <text x="12" y="32" font-family="DejaVu Sans Mono" font-size="7.5" fill="#64748b">HADAL BENTHIC SILT // STRATUM XXVI DEPOSITIONAL INTERFACE (-5,200m)</text>
  </g>

  <!-- Main Anatomical Model of Psychropotes longicauda -->
  <g id="gummy_squirrel_specimen" transform="translate(80, 180)">
    
    <!-- Towering Dorsal Sail / "Tail" Appendage (20-30 cm buoyant appendage) -->
    <!-- Curving majestically upward from posterior third of dorsum -->
    <g id="dorsal_sail">
      <!-- Glow surrounding the translucent sail -->
      <path d="M 380,180 
               C 390,120 410,40 430,-20 
               C 445,-60 455,-90 440,-115 
               C 425,-135 395,-120 375,-90 
               C 355,-60 345,10 330,80 
               C 320,120 315,150 310,185 Z" 
            fill="url(#gummySailGrad)" stroke="#db2777" stroke-width="1.8" filter="url(#softGlow)" />

      <!-- Internal Structural Fluid Canals / Hydrostatic Ribs within Sail -->
      <path d="M 335,175 C 345,110 365,30 385,-30 C 400,-75 415,-105 425,-110" 
            fill="none" stroke="#fbcfe8" stroke-width="1.4" opacity="0.7" />
      <path d="M 355,178 C 365,120 380,50 398,-15 C 410,-55 422,-85 432,-95" 
            fill="none" stroke="#ffffff" stroke-width="0.8" opacity="0.5" />
      <path d="M 320,180 C 330,135 342,75 358,15 C 370,-35 380,-70 395,-85" 
            fill="none" stroke="#f472b6" stroke-width="1.0" opacity="0.6" />
    </g>

    <!-- Elongated Cylindrical Gelatinous Body (up to 60 cm adult length) -->
    <path d="M 50,220 
             C 25,210 5,185 10,165 
             C 18,140 50,135 110,138 
             C 180,140 260,150 340,165 
             C 380,172 410,185 430,205 
             C 445,220 435,245 400,255 
             C 330,270 210,275 120,268 
             C 75,264 58,245 50,220 Z" 
          fill="url(#gummyBodyGrad)" stroke="#a21caf" stroke-width="2.0" />

    <!-- Gelatinous Body Highlights & Translucency Lines -->
    <path d="M 40,165 C 100,150 220,155 350,175 C 390,185 415,200 420,215" 
          fill="none" stroke="#fbcfe8" stroke-width="1.5" opacity="0.6" />
    <path d="M 60,180 C 120,170 240,175 340,195" 
          fill="none" stroke="#ffffff" stroke-width="0.8" opacity="0.4" />

    <!-- Ventral Hydraulic Tube Feet (18-20 pairs of stout ambulatory podia) -->
    <!-- Walking delicately on the hadal sediment -->
    <g id="hydraulic_feet" transform="translate(0, 240)">
      <!-- Foot 1 -->
      <path d="M 70,15 L 68,42 C 68,48 76,48 76,42 L 78,15 Z" fill="url(#gummyFootGrad)" stroke="#db2777" stroke-width="1.0" />
      <ellipse cx="72" cy="44" rx="5" ry="2.5" fill="#fdf2f8" stroke="#be185d" stroke-width="0.8" />
      <!-- Foot 2 -->
      <path d="M 110,22 L 108,42 C 108,48 116,48 116,42 L 118,22 Z" fill="url(#gummyFootGrad)" stroke="#db2777" stroke-width="1.0" />
      <ellipse cx="112" cy="44" rx="5" ry="2.5" fill="#fdf2f8" stroke="#be185d" stroke-width="0.8" />
      <!-- Foot 3 -->
      <path d="M 150,25 L 148,42 C 148,48 156,48 156,42 L 158,25 Z" fill="url(#gummyFootGrad)" stroke="#db2777" stroke-width="1.0" />
      <ellipse cx="152" cy="44" rx="5" ry="2.5" fill="#fdf2f8" stroke="#be185d" stroke-width="0.8" />
      <!-- Foot 4 -->
      <path d="M 190,26 L 188,42 C 188,48 196,48 196,42 L 198,26 Z" fill="url(#gummyFootGrad)" stroke="#db2777" stroke-width="1.0" />
      <ellipse cx="192" cy="44" rx="5" ry="2.5" fill="#fdf2f8" stroke="#be185d" stroke-width="0.8" />
      <!-- Foot 5 -->
      <path d="M 230,26 L 228,42 C 228,48 236,48 236,42 L 238,26 Z" fill="url(#gummyFootGrad)" stroke="#db2777" stroke-width="1.0" />
      <ellipse cx="232" cy="44" rx="5" ry="2.5" fill="#fdf2f8" stroke="#be185d" stroke-width="0.8" />
      <!-- Foot 6 -->
      <path d="M 270,24 L 268,42 C 268,48 276,48 276,42 L 278,24 Z" fill="url(#gummyFootGrad)" stroke="#db2777" stroke-width="1.0" />
      <ellipse cx="272" cy="44" rx="5" ry="2.5" fill="#fdf2f8" stroke="#be185d" stroke-width="0.8" />
      <!-- Foot 7 -->
      <path d="M 310,21 L 308,42 C 308,48 316,48 316,42 L 318,21 Z" fill="url(#gummyFootGrad)" stroke="#db2777" stroke-width="1.0" />
      <ellipse cx="312" cy="44" rx="5" ry="2.5" fill="#fdf2f8" stroke="#be185d" stroke-width="0.8" />
      <!-- Foot 8 -->
      <path d="M 350,18 L 348,42 C 348,48 356,48 356,42 L 358,18 Z" fill="url(#gummyFootGrad)" stroke="#db2777" stroke-width="1.0" />
      <ellipse cx="352" cy="44" rx="5" ry="2.5" fill="#fdf2f8" stroke="#be185d" stroke-width="0.8" />
      <!-- Foot 9 -->
      <path d="M 390,12 L 388,42 C 388,48 396,48 396,42 L 398,12 Z" fill="url(#gummyFootGrad)" stroke="#db2777" stroke-width="1.0" />
      <ellipse cx="392" cy="44" rx="5" ry="2.5" fill="#fdf2f8" stroke="#be185d" stroke-width="0.8" />
    </g>

    <!-- Anterior Mouth & Ring of 18 Peltate Feeding Tentacles -->
    <g id="peltate_tentacles" transform="translate(15, 195)">
      <!-- Central oral cone -->
      <circle cx="-5" cy="15" r="7" fill="#701a75" stroke="#a21caf" stroke-width="1" />
      <!-- Tentacle stalks grazing the sediment -->
      <path d="M -5,15 Q -20,25 -28,45 Q -25,52 -20,58" fill="none" stroke="#f472b6" stroke-width="2.4" stroke-linecap="round" />
      <path d="M -5,15 Q -14,32 -15,55 Q -10,65 -5,70" fill="none" stroke="#f472b6" stroke-width="2.4" stroke-linecap="round" />
      <path d="M -5,15 Q -2,35 6,60 Q 12,68 18,72" fill="none" stroke="#f472b6" stroke-width="2.4" stroke-linecap="round" />
      <path d="M -5,15 Q 10,30 22,52 Q 28,60 35,65" fill="none" stroke="#f472b6" stroke-width="2.2" stroke-linecap="round" />
      <!-- Peltate Feeding Discs (shield-shaped rosettes) -->
      <circle cx="-20" cy="58" r="4.0" fill="#fbcfe8" stroke="#db2777" stroke-width="1" />
      <circle cx="-5" cy="70" r="4.0" fill="#fbcfe8" stroke="#db2777" stroke-width="1" />
      <circle cx="18" cy="72" r="4.0" fill="#fbcfe8" stroke="#db2777" stroke-width="1" />
      <circle cx="35" cy="65" r="4.0" fill="#fbcfe8" stroke="#db2777" stroke-width="1" />
    </g>

    <!-- Sediment Track Spoor Left Behind in Silt -->
    <g id="sediment_track" stroke="#334155" stroke-width="1.2" opacity="0.6">
      <ellipse cx="430" cy="285" rx="8" ry="2" fill="#0f172a" />
      <ellipse cx="455" cy="285" rx="8" ry="2" fill="#0f172a" />
      <ellipse cx="480" cy="285" rx="8" ry="2" fill="#0f172a" />
      <ellipse cx="505" cy="285" rx="8" ry="2" fill="#0f172a" />
    </g>
  </g>

  <!-- Technical Callouts for Figure 2 -->
  <!-- Callout 1: Towering Dorsal Sail -->
  <circle cx="480" cy="90" r="3" fill="#ec4899" filter="url(#softGlow)" />
  <polyline points="480,90 410,65 310,65" fill="none" stroke="#ec4899" stroke-width="0.9" />
  <text x="305" y="61" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#ec4899" text-anchor="end">TOWERING DORSAL SAIL ("TAIL")</text>
  <text x="305" y="73" font-family="DejaVu Sans Mono" font-size="7.8" fill="#cbd5e1" text-anchor="end">Gigantic modified papilla up to 30 cm tall</text>
  <text x="305" y="84" font-family="DejaVu Sans Mono" font-size="7.8" fill="#94a3b8" text-anchor="end">Catches abyssal bottom currents to sail across silt</text>

  <!-- Callout 2: Hydraulic Tube Feet -->
  <circle cx="310" cy="465" r="3" fill="#f472b6" filter="url(#softGlow)" />
  <polyline points="310,465 240,495 140,495" fill="none" stroke="#f472b6" stroke-width="0.9" />
  <text x="135" y="491" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#f472b6" text-anchor="end">VENTRAL HYDRAULIC TUBE FEET</text>
  <text x="135" y="503" font-family="DejaVu Sans Mono" font-size="7.8" fill="#cbd5e1" text-anchor="end">18-20 pairs of stout hydrostatic walking podia</text>
  <text x="135" y="514" font-family="DejaVu Sans Mono" font-size="7.8" fill="#94a3b8" text-anchor="end">Evenly distributes mass across liquid hadal mud</text>

  <!-- Callout 3: Peltate Feeding Rosettes -->
  <circle cx="100" cy="450" r="3" fill="#fbbf24" filter="url(#softGlow)" />
  <polyline points="100,450 60,420 20,420" fill="none" stroke="#fbbf24" stroke-width="0.9" />
  <text x="20" y="406" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#fbbf24">PELTATE FEEDING TENTACLES</text>
  <text x="20" y="418" font-family="DejaVu Sans Mono" font-size="7.8" fill="#cbd5e1">18 branched detritivorous oral arms</text>
  <text x="20" y="429" font-family="DejaVu Sans Mono" font-size="7.8" fill="#94a3b8">Gently harvests fallen organic carbon</text>

  <!-- Inset 2A: Microscopic Cruciform & Wheel Ossicles -->
  <g id="inset_cruciform_ossicles" transform="translate(680, 75)">
    <rect x="0" y="0" width="300" height="150" fill="#020610" stroke="#1e293b" stroke-width="0.8" rx="3" />
    <text x="12" y="16" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#ec4899">INSET 2A: CRUCIFORM &amp; WHEEL OSSICLES</text>
    <text x="12" y="27" font-family="DejaVu Sans Mono" font-size="7.2" fill="#94a3b8">Dermal calcitic skeletal micro-crystallites (CaCO3)</text>
    
    <!-- Cruciform Cross Ossicle Diagram -->
    <g id="cross_ossicle_diagram" transform="translate(60, 85)">
      <!-- 4-Armed Branched Cross -->
      <line x1="-30" y1="0" x2="30" y2="0" stroke="#f472b6" stroke-width="3" filter="url(#softGlow)" />
      <line x1="0" y1="-30" x2="0" y2="30" stroke="#f472b6" stroke-width="3" filter="url(#softGlow)" />
      <line x1="-30" y1="0" x2="30" y2="0" stroke="#ffffff" stroke-width="1.0" />
      <line x1="0" y1="-30" x2="0" y2="30" stroke="#ffffff" stroke-width="1.0" />
      <!-- Central Spine Spire -->
      <circle cx="0" cy="0" r="4.5" fill="#db2777" stroke="#ffffff" stroke-width="0.8" />
      <!-- Branched Arm Terminals -->
      <line x1="-30" y1="-8" x2="-30" y2="8" stroke="#f472b6" stroke-width="2" />
      <line x1="30" y1="-8" x2="30" y2="8" stroke="#f472b6" stroke-width="2" />
      <line x1="-8" y1="-30" x2="8" y2="-30" stroke="#f472b6" stroke-width="2" />
      <line x1="-8" y1="30" x2="8" y2="30" stroke="#f472b6" stroke-width="2" />
    </g>

    <text x="120" y="52" font-family="DejaVu Sans Mono" font-size="7.2" fill="#cbd5e1">Length: 80–150 micrometers;</text>
    <text x="120" y="64" font-family="DejaVu Sans Mono" font-size="7.2" fill="#cbd5e1">Magnesian calcite biomineral.</text>
    <text x="120" y="80" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">Cruciform cross ossicles interlock</text>
    <text x="120" y="91" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">with dermal collagen fibrils,</text>
    <text x="120" y="102" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">maintaining sail turgor pressure.</text>
    <text x="120" y="118" font-family="DejaVu Sans Mono" font-size="7" fill="#ec4899">Preserved in Stratum XXVI core,</text>
    <text x="120" y="129" font-family="DejaVu Sans Mono" font-size="7" fill="#ec4899">marking the Sedevigintennial horizon.</text>
  </g>

  <!-- Inset 2B: Benthic Current Gliding (Hydrodynamic Flight) -->
  <g id="inset_gliding" transform="translate(680, 240)">
    <rect x="0" y="0" width="300" height="150" fill="#020610" stroke="#1e293b" stroke-width="0.8" rx="3" />
    <text x="12" y="16" font-family="DejaVu Sans Mono" font-size="8.5" font-weight="bold" fill="#38bdf8">INSET 2B: BENTHIC BOUNDARY GLIDING</text>
    <text x="12" y="27" font-family="DejaVu Sans Mono" font-size="7.2" fill="#94a3b8">Hydrodynamic lift off seafloor via deep ocean current</text>
    
    <!-- Current Streamlines -->
    <g id="current_flow" transform="translate(20, 55)">
      <line x1="0" y1="0" x2="60" y2="0" stroke="#38bdf8" stroke-width="1.8" />
      <polygon points="60,0 52,-4 52,4" fill="#38bdf8" />
      <text x="30" y="-6" font-family="DejaVu Sans Mono" font-size="6.8" fill="#38bdf8" text-anchor="middle">BOTTOM CURRENT (0.28 kt)</text>
    </g>

    <!-- Mini Gliding Gummy Squirrel Diagram -->
    <g id="mini_glider" transform="translate(100, 80)">
      <!-- Seafloor -->
      <line x1="0" y1="35" x2="160" y2="35" stroke="#334155" stroke-width="1" stroke-dasharray="3,3" />
      <!-- Lift-off trajectory -->
      <path d="M 20,32 Q 60,20 120,5" fill="none" stroke="#ec4899" stroke-width="1.2" stroke-dasharray="2,2" />
      <!-- Gliding Squirrel silhouette -->
      <g transform="translate(80, 10)">
        <ellipse cx="0" cy="0" rx="20" ry="7" fill="#d946ef" opacity="0.85" />
        <!-- Sail raised into current -->
        <path d="M 10,0 C 12,-12 16,-24 14,-30 C 12,-34 6,-28 4,-15 C 2,-5 0,0 0,0 Z" fill="#f472b6" stroke="#db2777" stroke-width="0.8" />
        <!-- Trailing feet lifted off silt -->
        <line x1="-12" y1="5" x2="-14" y2="12" stroke="#fbcfe8" stroke-width="1" />
        <line x1="-4" y1="6" x2="-5" y2="13" stroke="#fbcfe8" stroke-width="1" />
        <line x1="4" y1="6" x2="3" y2="13" stroke="#fbcfe8" stroke-width="1" />
      </g>
    </g>

    <text x="12" y="132" font-family="DejaVu Sans Mono" font-size="7" fill="#cbd5e1">Raises sail at 30° angle to generate hydrostatic lift;</text>
    <text x="12" y="143" font-family="DejaVu Sans Mono" font-size="7" fill="#94a3b8">"Sails" kilometers across hadal trenches with zero swim cost.</text>
  </g>

  <!-- Scale Bar Fig 2 -->
  <g id="scale_fig2" transform="translate(680, 480)">
    <line x1="0" y1="0" x2="180" y2="0" stroke="#ec4899" stroke-width="1.2" />
    <line x1="0" y1="-4" x2="0" y2="4" stroke="#ec4899" stroke-width="1.2" />
    <line x1="90" y1="-2" x2="90" y2="2" stroke="#ec4899" stroke-width="0.8" />
    <line x1="180" y1="-4" x2="180" y2="4" stroke="#ec4899" stroke-width="1.2" />
    <text x="90" y="-7" font-family="DejaVu Sans Mono" font-size="7.8" fill="#ec4899" text-anchor="middle">45 cm ADULT SPECIMEN</text>
  </g>
</g>

<!-- ==================== RIGHT PANEL: 26-STRATUM STRATIGRAPHY ==================== -->
<g id="stratigraphy_panel" transform="translate(1080, 48)">
  <rect x="0" y="0" width="460" height="1108" fill="#050b14" stroke="#1e293b" stroke-width="1.2" rx="4" />
  <text x="20" y="24" font-family="DejaVu Sans Mono" font-size="11.2" font-weight="bold" fill="#38bdf8">HADAL SEDIMENT ARCHIVE // CORE HORIZON XXVI</text>
  <text x="20" y="39" font-family="DejaVu Sans Mono" font-size="8.2" fill="#94a3b8">CUMULATIVE STRATIGRAPHIC COLUMN (DEC 03 - DEC 31, 2026)</text>
  <text x="20" y="53" font-family="DejaVu Sans Mono" font-size="8.2" font-weight="bold" fill="#ec4899">*** SEDEVIGINTENNIAL MILESTONE // 109.6 cm (26 STRATA) // NYE 2026 ***</text>
  <line x1="20" y1="61" x2="440" y2="61" stroke="#334155" stroke-width="1" />
  
{stratigraphy_rendered}

</g>
</svg>'''
    
    os.makedirs("images", exist_ok=True)
    svg_path = "images/stauroteuthis_and_psychropotes.svg"
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"Wrote {svg_path}")

    # Render PNG using ImageMagick convert
    png_path = "images/stauroteuthis_and_psychropotes.png"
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
