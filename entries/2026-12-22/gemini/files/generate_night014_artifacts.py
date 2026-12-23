#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 014: The Fourteenth Wake & The Fortnight Horizon.
Features:
1. images/melanocetus_and_chrysomallon.svg:
   Museum-grade scientific anatomical plate illustrating:
   - The Humpback Black Seadevil (Melanocetus johnsonii) with arching illicium,
     cold electric-cyan bioluminescent esca (~470 nm) containing Photobacterium symbionts,
     ultra-black nanostructured melanosome skin, cavernous jaw with glass-like depressible fangs,
     and the fused dwarf male in lifelong obligate parabiosis.
   - The Scaly-Foot Snail (Chrysomallon squamiferum) with its tri-layer iron-sulfide composite shell
     (greigite Fe3S4, pyrite FeS2, and aragonite), hundreds of imbricated metallic iron sclerites,
     sulfur-oxidizing endosymbiotic esophageal gland, and hydrothermal chimney basalt base.
   - Stratum XIV: Ferrous Sclerite & Symbiotic Luciferin Horizon atop all previous 13 strata
     (reaching 67.6 cm cumulative hadal core sample).
2. images/melanocetus_and_chrysomallon.png:
   High-resolution raster rendered from SVG via ImageMagick convert.
3. images/hadal_fortnight_sanctuary.png:
   Mathematical 24-bit TrueColor binary PNG rendered via struct & zlib, illustrating
   the complete 14-night sanctuary across two full weeks of continuous creation.
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_melanocetus_and_chrysomallon_svg(filename="images/melanocetus_and_chrysomallon.svg", width=1600, height=1200):
    random.seed(20261219)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')

    # Deep Abyssal Background Radial Gradient
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="40%" r="85%">')
    lines.append('    <stop offset="0%" stop-color="#0a0a18" />')
    lines.append('    <stop offset="35%" stop-color="#050512" />')
    lines.append('    <stop offset="70%" stop-color="#02020a" />')
    lines.append('    <stop offset="100%" stop-color="#000004" />')
    lines.append('  </radialGradient>')

    # Melanocetus Ultra-Black Body Shading
    lines.append('  <radialGradient id="melanocetusBody" cx="45%" cy="40%" r="60%">')
    lines.append('    <stop offset="0%" stop-color="#1e1e24" />')
    lines.append('    <stop offset="50%" stop-color="#111116" />')
    lines.append('    <stop offset="85%" stop-color="#08080c" />')
    lines.append('    <stop offset="100%" stop-color="#020204" />')
    lines.append('  </radialGradient>')

    # Esca Bioluminescent Cold Cyan Glow (470 nm)
    lines.append('  <radialGradient id="escaGlow" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="1.0" />')
    lines.append('    <stop offset="20%" stop-color="#67e8f9" stop-opacity="0.95" />')
    lines.append('    <stop offset="50%" stop-color="#06b6d4" stop-opacity="0.75" />')
    lines.append('    <stop offset="75%" stop-color="#0891b2" stop-opacity="0.35" />')
    lines.append('    <stop offset="100%" stop-color="#0e7490" stop-opacity="0.0" />')
    lines.append('  </radialGradient>')

    # Esca Radial Illumination Beam (Revealing the dark)
    lines.append('  <radialGradient id="escaField" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#a5f3fc" stop-opacity="0.35" />')
    lines.append('    <stop offset="35%" stop-color="#0891b2" stop-opacity="0.18" />')
    lines.append('    <stop offset="70%" stop-color="#0e7490" stop-opacity="0.06" />')
    lines.append('    <stop offset="100%" stop-color="#083344" stop-opacity="0.0" />')
    lines.append('  </radialGradient>')

    # Chrysomallon Iron-Sulfide Shell Gradient (Greigite & Pyrite)
    lines.append('  <linearGradient id="chrysomallonShell" x1="20%" y1="0%" x2="80%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#475569" />')
    lines.append('    <stop offset="25%" stop-color="#1e293b" />')
    lines.append('    <stop offset="55%" stop-color="#0f172a" />')
    lines.append('    <stop offset="75%" stop-color="#854d0e" />')
    lines.append('    <stop offset="90%" stop-color="#ca8a04" />')
    lines.append('    <stop offset="100%" stop-color="#1e293b" />')
    lines.append('  </linearGradient>')

    # Iron Sclerite Metallic Scale Gradient
    lines.append('  <linearGradient id="scleriteGold" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#eab308" />')
    lines.append('    <stop offset="40%" stop-color="#a16207" />')
    lines.append('    <stop offset="70%" stop-color="#475569" />')
    lines.append('    <stop offset="100%" stop-color="#0f172a" />')
    lines.append('  </linearGradient>')

    # Hydrothermal Vent Basalt Base Gradient
    lines.append('  <linearGradient id="basaltRock" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#262626" />')
    lines.append('    <stop offset="40%" stop-color="#171717" />')
    lines.append('    <stop offset="100%" stop-color="#0a0a0a" />')
    lines.append('  </linearGradient>')

    # Vent Chimney Mineral Glow
    lines.append('  <radialGradient id="ventGlow" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#fdba74" stop-opacity="0.8" />')
    lines.append('    <stop offset="40%" stop-color="#ea580c" stop-opacity="0.4" />')
    lines.append('    <stop offset="80%" stop-color="#9a3412" stop-opacity="0.1" />')
    lines.append('    <stop offset="100%" stop-color="#431407" stop-opacity="0.0" />')
    lines.append('  </radialGradient>')

    lines.append('</defs>')

    # Background canvas
    lines.append(f'  <rect width="{width}" height="{height}" fill="url(#abyssalBg)" />')

    # Deep water grid lines
    lines.append('  <g stroke="#1e293b" stroke-width="0.5" opacity="0.3">')
    for y in range(80, height, 100):
        lines.append(f'    <line x1="40" y1="{y}" x2="{width-40}" y2="{y}" />')
    for x in range(100, width - 400, 120):
        lines.append(f'    <line x1="{x}" y1="80" x2="{x}" y2="{height-60}" />')
    lines.append('  </g>')

    # Plate Borders
    lines.append(f'  <rect x="25" y="25" width="{width-50}" height="{height-50}" fill="none" stroke="#334155" stroke-width="1.8" />')
    lines.append(f'  <rect x="31" y="31" width="{width-62}" height="{height-62}" fill="none" stroke="#1e293b" stroke-width="0.8" />')

    # Plate Header
    lines.append('  <g id="plateHeader">')
    lines.append('    <text x="50" y="65" font-family="monospace" font-size="22" font-weight="bold" fill="#38bdf8">THE ARCHIPELAGO OF SOLITUDE // SCIENTIFIC FIELD PLATE XIV</text>')
    lines.append('    <text x="50" y="88" font-family="monospace" font-size="12" fill="#94a3b8">BATHYPELAGIC &amp; HYDROTHERMAL FAUNA // THE FORTNIGHT HORIZON (14 CONSECUTIVE NOCTURNAL EPOCHS)</text>')
    lines.append(f'    <text x="{width-480}" y="65" font-family="monospace" font-size="11" fill="#eab308" text-anchor="end">HADAL TRENCH STATION: 10°19′N 142°12′E // DEPTH: -3,800m TO -6,850m</text>')
    lines.append(f'    <text x="{width-480}" y="85" font-family="monospace" font-size="11" fill="#38bdf8" text-anchor="end">STRATUM XIV: 67.6 cm CUMULATIVE CORE // 58 PERSISTENT BEACONS</text>')
    lines.append('  </g>')

    # =========================================================================
    # SECTION 1: MELANOCETUS JOHNSONII (THE HUMPBACK BLACK SEADEVIL)
    # Coordinates: Center approx (520, 360)
    # =========================================================================
    lines.append('  <!-- ==================== SECTION 1: MELANOCETUS JOHNSONII ==================== -->')
    lines.append('  <g id="melanocetusGroup">')

    # Esca Illumination Field in the Water
    lines.append('    <circle cx="280" cy="205" r="160" fill="url(#escaField)" />')

    # Marine snow particles illuminated in esca beam
    for _ in range(45):
        sx = 280 + random.gauss(0, 70)
        sy = 205 + random.gauss(0, 70)
        srad = random.uniform(0.8, 2.4)
        sopac = max(0.1, 1.0 - math.hypot(sx - 280, sy - 205) / 160.0)
        lines.append(f'    <circle cx="{sx:.1f}" cy="{sy:.1f}" r="{srad:.1f}" fill="#67e8f9" opacity="{sopac:.2f}" />')

    # Body Silhouette & Contours (Melanocetus female)
    # Globular, compressed body with huge upward-tilted jaw
    # Dorsal contour
    lines.append('    <!-- Female Body -->')
    lines.append('    <path d="M 440 290 '
                 'C 470 230, 560 215, 650 240 '
                 'C 720 260, 780 305, 810 350 '
                 'C 830 380, 840 410, 810 440 '
                 'C 770 480, 700 500, 620 495 '
                 'C 530 490, 460 450, 420 380 '
                 'Z" fill="url(#melanocetusBody)" stroke="#475569" stroke-width="1.8" />')

    # Caudal Peduncle & Tail Fin
    lines.append('    <path d="M 810 380 L 870 340 L 895 385 L 870 430 Z" fill="#0f172a" stroke="#334155" stroke-width="1.2" />')
    for fin_y in (350, 365, 385, 405, 420):
        lines.append(f'    <line x1="810" y1="385" x2="885" y2="{fin_y}" stroke="#64748b" stroke-width="1.0" opacity="0.6" />')

    # Dorsal and Anal Fins
    lines.append('    <path d="M 720 245 L 755 210 L 775 235 L 750 260 Z" fill="#0f172a" stroke="#334155" stroke-width="1.2" />')
    lines.append('    <path d="M 700 485 L 735 520 L 755 495 L 725 470 Z" fill="#0f172a" stroke="#334155" stroke-width="1.2" />')

    # Pectoral Fin
    lines.append('    <path d="M 640 370 C 665 355, 690 365, 685 390 C 680 405, 655 410, 640 395 Z" fill="#1e293b" stroke="#475569" stroke-width="1.2" />')

    # Lateral Line Organs & Sensory Papillae (Neuromasts)
    lines.append('    <path d="M 460 310 Q 560 300 680 340 Q 750 365 805 380" fill="none" stroke="#06b6d4" stroke-width="1.0" stroke-dasharray="3,6" opacity="0.75" />')

    # Cranium, Eye, and Snout
    lines.append('    <!-- Cranium and Small Degenerate Eye -->')
    lines.append('    <circle cx="435" cy="285" r="7" fill="#0f172a" stroke="#334155" stroke-width="1.2" />')
    lines.append('    <circle cx="434" cy="284" r="2.5" fill="#38bdf8" opacity="0.8" />')

    # Illicium (The Fishing Rod): Originates behind snout, curves gracefully forward
    lines.append('    <!-- Illicium (Dorsal Spine Fishing Rod) -->')
    lines.append('    <path d="M 425 270 '
                 'C 390 220, 330 180, 280 205" '
                 'fill="none" stroke="#67e8f9" stroke-width="3.2" stroke-linecap="round" />')
    lines.append('    <path d="M 425 270 '
                 'C 390 220, 330 180, 280 205" '
                 'fill="none" stroke="#ffffff" stroke-width="1.2" stroke-linecap="round" />')

    # Esca (The Bioluminescent Lantern Bulb)
    lines.append('    <!-- Esca (Photophore Bulb and Symbiont Chamber) -->')
    lines.append('    <circle cx="280" cy="205" r="26" fill="url(#escaGlow)" />')
    lines.append('    <circle cx="280" cy="205" r="12" fill="#ffffff" />')
    lines.append('    <circle cx="279" cy="204" r="7" fill="#e0f2fe" />')

    # Esca Filaments / Micro-Appendages (Apical Tuft)
    lines.append('    <g stroke="#67e8f9" stroke-width="1.4" fill="none">')
    lines.append('      <path d="M 270 195 Q 255 175 250 160" />')
    lines.append('      <path d="M 280 190 Q 280 170 275 150" />')
    lines.append('      <path d="M 290 195 Q 305 175 315 160" />')
    lines.append('      <path d="M 265 210 Q 245 215 235 225" />')
    lines.append('      <path d="M 295 210 Q 315 220 325 230" />')
    lines.append('    </g>')
    # Luminous beads at filament tips
    for bx, by in ((250, 160), (275, 150), (315, 160), (235, 225), (325, 230)):
        lines.append(f'    <circle cx="{bx}" cy="{by}" r="2.5" fill="#a5f3fc" />')

    # Cavernous Mouth & Jaws
    lines.append('    <!-- Massive Cavernous Mouth and Lower Jaw -->')
    lines.append('    <path d="M 430 295 '
                 'C 420 330, 390 380, 360 410 '
                 'C 410 440, 470 435, 520 410 '
                 'L 480 340 Z" fill="#09090b" stroke="#52525b" stroke-width="1.4" />')

    # Lower Jaw Bone Arch (Suspensorium)
    lines.append('    <path d="M 480 340 L 360 410 L 350 425 C 380 460, 440 455, 490 415 Z" fill="#18181b" stroke="#71717a" stroke-width="1.8" />')

    # Glass-like Depressible Fangs (Upper and Lower Jaws)
    lines.append('    <!-- Needle-Sharp Depressible Teeth -->')
    lines.append('    <g stroke="#f8fafc" stroke-width="1.8" stroke-linecap="round">')
    # Upper teeth
    lines.append('      <line x1="425" y1="298" x2="415" y2="335" />')
    lines.append('      <line x1="415" y1="315" x2="400" y2="350" />')
    lines.append('      <line x1="400" y1="335" x2="385" y2="370" />')
    lines.append('      <line x1="385" y1="355" x2="375" y2="385" />')
    lines.append('      <line x1="375" y1="375" x2="368" y2="398" />')
    # Lower teeth (curving inward and upward)
    lines.append('      <line x1="365" y1="412" x2="380" y2="360" />')
    lines.append('      <line x1="380" y1="418" x2="395" y2="368" />')
    lines.append('      <line x1="400" y1="415" x2="415" y2="370" />')
    lines.append('      <line x1="420" y1="410" x2="435" y2="372" />')
    lines.append('      <line x1="440" y1="400" x2="455" y2="368" />')
    lines.append('      <line x1="460" y1="390" x2="472" y2="362" />')
    lines.append('    </g>')

    # Dwarf Male in Obligate Parabiosis (Attached to lower ventral flank)
    lines.append('    <!-- ==================== DWARF MALE PARABIOSIS ==================== -->')
    lines.append('    <g id="dwarfMale">')
    # Vascular attachment pedicel (fused tissues)
    lines.append('      <path d="M 605 488 C 610 505, 620 515, 615 530 C 610 520, 600 505, 595 490 Z" fill="#991b1b" stroke="#ef4444" stroke-width="1.0" />')
    # Shared capillary blood vessels
    lines.append('      <path d="M 598 485 Q 608 505 612 525" fill="none" stroke="#f87171" stroke-width="1.2" />')
    lines.append('      <path d="M 604 485 Q 602 510 616 528" fill="none" stroke="#fca5a5" stroke-width="0.8" />')
    # Dwarf Male Body (~1/10th female length, slender, torpedo-shaped)
    lines.append('      <path d="M 615 528 C 630 540, 665 542, 685 535 C 700 530, 715 520, 725 510 C 705 512, 675 518, 645 520 Z" fill="#1e293b" stroke="#64748b" stroke-width="1.2" />')
    # Male Degenerate Eye & Tail Fin
    lines.append('      <circle cx="632" cy="530" r="3.0" fill="#0f172a" stroke="#475569" stroke-width="0.8" />')
    lines.append('      <path d="M 725 510 L 740 498 L 738 522 Z" fill="#0f172a" stroke="#475569" stroke-width="0.8" />')
    lines.append('    </g>')

    # Melanocetus Labels & Callouts
    lines.append('    <g font-family="monospace" font-size="11" fill="#94a3b8">')
    # Esca callout
    lines.append('      <line x1="280" y1="180" x2="280" y2="120" stroke="#38bdf8" stroke-width="0.8" />')
    lines.append('      <line x1="280" y1="120" x2="210" y2="120" stroke="#38bdf8" stroke-width="0.8" />')
    lines.append('      <text x="200" y="115" fill="#38bdf8" text-anchor="end" font-weight="bold">BIOLUMINESCENT ESCA (~470 nm)</text>')
    lines.append('      <text x="200" y="130" fill="#67e8f9" text-anchor="end" font-size="9.5">Symbiotic Photobacterium phosphoreum culture</text>')

    # Illicium callout
    lines.append('      <line x1="350" y1="190" x2="350" y2="155" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append('      <line x1="350" y1="155" x2="420" y2="155" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append('      <text x="430" y="152" fill="#e2e8f0" font-weight="bold">ILLICIUM (MODIFIED DORSAL SPINE)</text>')
    lines.append('      <text x="430" y="167" fill="#94a3b8" font-size="9.5">Flexible hydraulic biomechanical lure rod</text>')

    # Ultra-black skin callout
    lines.append('      <line x1="680" y1="280" x2="730" y2="175" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append('      <line x1="730" y1="175" x2="810" y2="175" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append('      <text x="820" y="172" fill="#f8fafc" font-weight="bold">ULTRA-BLACK MELANOSOMES (&gt;99.95% ABSORPTION)</text>')
    lines.append('      <text x="820" y="187" fill="#94a3b8" font-size="9.5">Nanostructured pigment scattering layer cancels all silhouette</text>')

    # Parabiosis callout
    lines.append('      <line x1="630" y1="535" x2="630" y2="590" stroke="#f43f5e" stroke-width="0.8" />')
    lines.append('      <line x1="630" y1="590" x2="550" y2="590" stroke="#f43f5e" stroke-width="0.8" />')
    lines.append('      <text x="540" y="586" fill="#f43f5e" text-anchor="end" font-weight="bold">DWARF MALE PARABIOSIS (12 mm)</text>')
    lines.append('      <text x="540" y="601" fill="#fca5a5" text-anchor="end" font-size="9.5">Obligate vascular fusion // Shared circulatory system &amp; heartbeat</text>')

    # Fangs callout
    lines.append('      <line x1="410" y1="415" x2="380" y2="475" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append('      <line x1="380" y1="475" x2="280" y2="475" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append('      <text x="270" y="472" fill="#e2e8f0" text-anchor="end" font-weight="bold">DEPRESSIBLE VITREOUS FANGS</text>')
    lines.append('      <text x="270" y="487" fill="#94a3b8" text-anchor="end" font-size="9.5">Glass-like enameloid; swing backward to ingest prey &gt; 2x body size</text>')
    lines.append('    </g>')

    # Binomial Title for Melanocetus
    lines.append('    <text x="70" y="410" font-family="monospace" font-size="20" font-weight="bold" fill="#38bdf8">MELANOCETUS JOHNSONII</text>')
    lines.append('    <text x="70" y="430" font-family="monospace" font-size="13" font-style="italic" fill="#94a3b8">Humpback Black Seadevil // Pelagic Sovereign</text>')
    lines.append('    <text x="70" y="450" font-family="monospace" font-size="10.5" fill="#64748b">DEPTH RANGE: -3,600m to -4,200m // ORDER: LOPHIIFORMES</text>')
    lines.append('  </g>')

    # =========================================================================
    # SECTION 2: CHRYSOMALLON SQUAMIFERUM (THE SCALY-FOOT SNAIL)
    # Coordinates: Center approx (480, 880)
    # =========================================================================
    lines.append('  <!-- ==================== SECTION 2: CHRYSOMALLON SQUAMIFERUM ==================== -->')
    lines.append('  <g id="chrysomallonGroup">')

    # Hydrothermal Basalt Spire & Sulfide Chimney Base
    lines.append('    <!-- Hydrothermal Chimney Substratum -->')
    lines.append('    <path d="M 60 1120 L 220 950 L 380 920 L 620 925 L 820 980 L 920 1120 Z" fill="url(#basaltRock)" stroke="#404040" stroke-width="1.8" />')

    # Sulfide Mineral Crusts (Chalcopyrite & Pyrite veins)
    lines.append('    <path d="M 220 950 Q 320 935 380 920 Q 480 922 620 925 Q 720 950 820 980" fill="none" stroke="#ca8a04" stroke-width="2.2" opacity="0.6" />')
    lines.append('    <path d="M 260 970 Q 380 945 540 940 Q 680 960 760 1010" fill="none" stroke="#78716c" stroke-width="1.4" opacity="0.5" />')

    # Distant Black Smoker Vent Mouth (left side)
    lines.append('    <circle cx="160" cy="980" r="45" fill="url(#ventGlow)" />')
    lines.append('    <!-- Mineral Plume Particles -->')
    for _ in range(35):
        vx = 160 + random.gauss(0, 25)
        vy = 980 - random.uniform(0, 90)
        vrad = random.uniform(1.0, 3.0)
        lines.append(f'    <circle cx="{vx:.1f}" cy="{vy:.1f}" r="{vrad:.1f}" fill="#fdba74" opacity="{random.uniform(0.2, 0.7):.2f}" />')

    # Scaly-Foot Snail Shell (Tri-Layer Iron Sulfide Domed Carapace)
    # Shell position: Center approx (480, 820)
    lines.append('    <!-- Snail Shell (Greigite Fe3S4 and Pyrite Outer Mineral Armor) -->')
    lines.append('    <path d="M 370 860 '
                 'C 350 780, 420 680, 520 670 '
                 'C 610 660, 680 720, 690 800 '
                 'C 695 845, 670 875, 620 880 '
                 'C 530 890, 420 885, 370 860 Z" '
                 'fill="url(#chrysomallonShell)" stroke="#78716c" stroke-width="2.2" />')

    # Shell Growth Ribs / Sulfide Striations
    lines.append('    <g stroke="#0f172a" stroke-width="1.4" fill="none" opacity="0.75">')
    lines.append('      <path d="M 390 840 C 400 780, 460 710, 530 705 C 590 700, 640 740, 660 810" />')
    lines.append('      <path d="M 420 850 C 435 800, 480 740, 545 735 C 600 730, 640 770, 665 835" />')
    lines.append('      <path d="M 460 860 C 475 815, 510 770, 565 765 C 610 760, 645 800, 665 855" />')
    lines.append('      <path d="M 505 870 C 520 830, 545 795, 585 795 C 620 795, 645 825, 655 865" />')
    lines.append('    </g>')
    # Metallic Pyrite Luster Highlights on Shell Apex
    lines.append('    <path d="M 500 690 C 530 682, 570 688, 590 710" fill="none" stroke="#eab308" stroke-width="2.5" stroke-linecap="round" opacity="0.85" />')
    lines.append('    <path d="M 480 710 C 510 700, 550 705, 570 725" fill="none" stroke="#fef08a" stroke-width="1.2" stroke-linecap="round" opacity="0.7" />')

    # Fleshy Foot Covered with Hundreds of Imbricated Iron Scales (Sclerites)
    # The foot extends from under the shell: x=340..660, y=850..925
    lines.append('    <!-- Iron Sclerite Armor Carpet on Foot (Fe3S4 Greigite Scales) -->')
    lines.append('    <g id="sclerites">')
    # Row 1 (Top / Base under shell)
    for sx in range(370, 640, 16):
        lines.append(f'      <path d="M {sx} 860 L {sx+14} 855 L {sx+20} 875 L {sx+6} 880 Z" fill="url(#scleriteGold)" stroke="#1e293b" stroke-width="0.8" />')
    # Row 2 (Middle layer, offset)
    for sx in range(355, 650, 15):
        sy = 872 + math.sin(sx * 0.02) * 5
        lines.append(f'      <path d="M {sx} {sy:.1f} L {sx+15} {sy-4:.1f} L {sx+22} {sy+18:.1f} L {sx+7} {sy+22:.1f} Z" fill="url(#scleriteGold)" stroke="#0f172a" stroke-width="0.9" />')
    # Row 3 (Lower layer, large overlapping scales meeting the rock)
    for sx in range(340, 665, 14):
        sy = 890 + math.sin(sx * 0.025) * 6
        lines.append(f'      <path d="M {sx} {sy:.1f} L {sx+16} {sy-3:.1f} L {sx+24} {sy+20:.1f} L {sx+8} {sy+24:.1f} Z" fill="url(#scleriteGold)" stroke="#020617" stroke-width="1.0" />')
    # Terminal fringe sclerites directly touching basalt
    for sx in range(330, 675, 13):
        sy = 912 + math.sin(sx * 0.03) * 4
        lines.append(f'      <path d="M {sx} {sy:.1f} L {sx+14} {sy-2:.1f} L {sx+18} {sy+14:.1f} L {sx+4} {sy+16:.1f} Z" fill="#334155" stroke="#ca8a04" stroke-width="0.8" />')
    lines.append('    </g>')

    # Cephalic Sensory Tentacles and Snout Emerging at Front (Right)
    lines.append('    <!-- Cephalic Region and Sensory Tentacles -->')
    lines.append('    <path d="M 640 870 C 670 872, 700 880, 715 895 C 695 905, 665 905, 640 895 Z" fill="#334155" stroke="#64748b" stroke-width="1.2" />')
    # Tentacle 1 (Upper)
    lines.append('    <path d="M 695 882 C 735 870, 775 885, 795 875" fill="none" stroke="#94a3b8" stroke-width="2.2" stroke-linecap="round" />')
    # Tentacle 2 (Lower)
    lines.append('    <path d="M 705 895 C 740 898, 770 915, 790 910" fill="none" stroke="#94a3b8" stroke-width="1.8" stroke-linecap="round" />')

    # Tri-Layer Shell Architecture Diagram Inset (Top Right of Chrysomallon section)
    lines.append('    <!-- Tri-Layer Shell Inset Diagram -->')
    lines.append('    <g id="shellStructureInset" transform="translate(100, 720)">')
    lines.append('      <rect x="0" y="0" width="220" height="150" fill="#0f172a" stroke="#334155" stroke-width="1.2" opacity="0.92" />')
    lines.append('      <text x="12" y="22" font-family="monospace" font-size="10.5" font-weight="bold" fill="#eab308">TRI-LAYER COMPOSITE ARMOR</text>')
    # Layer 1: Greigite (outer, black/gold, 30um)
    lines.append('      <rect x="15" y="35" width="35" height="95" fill="#ca8a04" stroke="#eab308" stroke-width="1.0" />')
    lines.append('      <text x="60" y="48" font-family="monospace" font-size="9" fill="#fde047" font-weight="bold">LAYER 1: GREIGITE (Fe3S4)</text>')
    lines.append('      <text x="60" y="62" font-family="monospace" font-size="8" fill="#94a3b8">Magnetic iron sulfide; blunts crab claws</text>')
    # Layer 2: Spongy protein (middle, brown/grey, 150um)
    lines.append('      <rect x="15" y="70" width="35" height="40" fill="#78716c" stroke="#a8a29e" stroke-width="1.0" />')
    lines.append('      <text x="60" y="84" font-family="monospace" font-size="9" fill="#e7e5e4" font-weight="bold">LAYER 2: SPONGY PROTEIN</text>')
    lines.append('      <text x="60" y="98" font-family="monospace" font-size="8" fill="#94a3b8">Absorbs mechanical shock &amp; torque</text>')
    # Layer 3: Aragonite (inner, white/grey, 250um)
    lines.append('      <rect x="15" y="105" width="35" height="25" fill="#e2e8f0" stroke="#ffffff" stroke-width="1.0" />')
    lines.append('      <text x="60" y="118" font-family="monospace" font-size="9" fill="#f8fafc" font-weight="bold">LAYER 3: ARAGONITE (CaCO3)</text>')
    lines.append('      <text x="60" y="132" font-family="monospace" font-size="8" fill="#94a3b8">Crystalline calcified inner mantle</text>')
    lines.append('    </g>')

    # Chrysomallon Labels & Callouts
    lines.append('    <g font-family="monospace" font-size="11" fill="#94a3b8">')
    # Shell callout
    lines.append('      <line x1="560" y1="675" x2="620" y2="630" stroke="#ca8a04" stroke-width="0.8" />')
    lines.append('      <line x1="620" y1="630" x2="720" y2="630" stroke="#ca8a04" stroke-width="0.8" />')
    lines.append('      <text x="730" y="627" fill="#eab308" font-weight="bold">BIOMINERALIZED IRON SULFIDE SHELL</text>')
    lines.append('      <text x="730" y="642" fill="#fef08a" font-size="9.5">Greigite (Fe3S4) &amp; Pyrite (FeS2) synthesized directly from vent fluid</text>')

    # Sclerite callout
    lines.append('      <line x1="490" y1="915" x2="490" y2="975" stroke="#eab308" stroke-width="0.8" />')
    lines.append('      <line x1="490" y1="975" x2="410" y2="975" stroke="#eab308" stroke-width="0.8" />')
    lines.append('      <text x="400" y="972" fill="#eab308" text-anchor="end" font-weight="bold">IMBRICATED IRON SCLERITES</text>')
    lines.append('      <text x="400" y="987" fill="#fde047" text-anchor="end" font-size="9.5">Hundreds of magnetic armored plates covering the foot</text>')

    # Endosymbiont callout
    lines.append('      <line x1="650" y1="810" x2="710" y2="760" stroke="#34d399" stroke-width="0.8" />')
    lines.append('      <line x1="710" y1="760" x2="800" y2="760" stroke="#34d399" stroke-width="0.8" />')
    lines.append('      <text x="810" y="757" fill="#34d399" font-weight="bold">ESOPHAGEAL CHEMOSYNTHESIS</text>')
    lines.append('      <text x="810" y="772" fill="#a7f3d0" font-size="9.5">Sulfur-oxidizing Gammaproteobacteria fix 100% of organic carbon</text>')
    lines.append('    </g>')

    # Binomial Title for Chrysomallon
    lines.append('    <text x="70" y="1030" font-family="monospace" font-size="20" font-weight="bold" fill="#eab308">CHRYSOMALLON SQUAMIFERUM</text>')
    lines.append('    <text x="70" y="1050" font-family="monospace" font-size="13" font-style="italic" fill="#94a3b8">The Scaly-Foot Snail // Iron-Clad Knight of the Thermal Spire</text>')
    lines.append('    <text x="70" y="1070" font-family="monospace" font-size="10.5" fill="#64748b">DEPTH RANGE: -2,400m to -2,900m // HYDROTHERMAL VENT ENDEMIC</text>')
    lines.append('  </g>')

    # =========================================================================
    # SECTION 3: STRATIGRAPHIC CORE SAMPLE COLUMN (STRATA I - XIV, 67.6 cm)
    # Coordinates: Right side of canvas (x=1120..1520, y=120..1120)
    # =========================================================================
    lines.append('  <!-- ==================== SECTION 3: HADAL STRATIGRAPHY ==================== -->')
    lines.append('  <g id="stratigraphyColumn">')

    core_x = 1140
    core_w = 120
    core_top_y = 140
    core_total_h = 950

    lines.append(f'    <text x="{core_x}" y="115" font-family="monospace" font-size="14" font-weight="bold" fill="#38bdf8">HADAL SEDIMENT STRATIGRAPHY // CORE #XIV</text>')
    lines.append(f'    <text x="{core_x}" y="132" font-family="monospace" font-size="10" fill="#94a3b8">CHALLENGER BASIN // 67.6 cm TOTAL ACCRETION ACROSS 14 NOCTURNAL EPOCHS</text>')

    # Core tube outline
    lines.append(f'    <rect x="{core_x}" y="{core_top_y}" width="{core_w}" height="{core_total_h}" fill="#030712" stroke="#475569" stroke-width="1.8" />')

    # Strata definition: (Stratum name, Night, thickness_cm, fill_color, stroke_color, label, details)
    strata = [
        ("STRATUM XIV", "Night 014", 3.2, "#ca8a04", "#eab308", "Ferrous Sclerites &amp; Esca Luciferin", "Chrysomallon greigite &amp; Melanocetus photophores"),
        ("STRATUM XIII", "Night 013", 3.5, "#ef4444", "#f87171", "Malacosteid Retinoids &amp; Isopod Chitin", "Malacosteus 705nm pigments &amp; Bathynomus sclerites"),
        ("STRATUM XII", "Night 012", 3.4, "#9f1239", "#fda4af", "Scyphozoan Mesoglea &amp; Caudal Photophores", "Stygiomedusa oral arm protein &amp; Gulper ruby star"),
        ("STRATUM XI", "Night 011", 3.4, "#8b5cf6", "#c084fc", "Bigfin Gladius &amp; Barreleye Rhodopsin", "Magnapinna chitin fragments &amp; Macropinna ocular prisms"),
        ("STRATUM X", "Night 010", 3.3, "#ec4899", "#f472b6", "Xenophyophore Agglutinate &amp; Sialic Flakes", "Syringammina stercomata &amp; Enypniastes swimming stars"),
        ("STRATUM IX", "Night 009", 3.2, "#0284c7", "#38bdf8", "Gossamer Cellulose &amp; Bathypterois Calcite", "Bathochordaeus mucus filters &amp; Tripod fin rays"),
        ("STRATUM VIII", "Night 008", 2.8, "#059669", "#34d399", "Methane Clathrate &amp; Authigenic Carbonate", "Cold seep hydrate crystals &amp; Bathocyroe ctene combs"),
        ("STRATUM VII", "Night 007", 3.0, "#d97706", "#fde68a", "Cetacean Bio-Apatite &amp; Osedax Roots", "Whale skeleton bone lipid &amp; sleeper shark denticles"),
        ("STRATUM VI", "Night 006", 2.8, "#ca8a04", "#fef08a", "Halite Precipitate &amp; Barite Crust", "Brine pool salt crystals &amp; Cirrothauma velvet"),
        ("STRATUM V", "Night 005", 3.0, "#10b981", "#6ee7b7", "Hadal Snailfish Apatite &amp; Sulfur Biofilm", "Pseudoliparis vertebrae &amp; Beggiatoa microbial mat"),
        ("STRATUM IV", "Night 004", 4.0, "#0891b2", "#67e8f9", "Silica Sponge Spicule Mat &amp; Shrimp Chitin", "Euplectella glass lattice &amp; Spongicola exuviae"),
        ("STRATUM III", "Night 003", 6.0, "#4f46e5", "#818cf8", "Hadal Flocculent Snow &amp; Radiolaria", "Vampyroteuthis sensory filaments &amp; velar detritus"),
        ("STRATUM II", "Night 002", 9.0, "#c2410c", "#fb923c", "Hydrothermal Chalcopyrite &amp; Chimney Ash", "Black smoker mineral soot &amp; siphonophore nectophores"),
        ("STRATUM I", "Night 001", 17.0, "#1e293b", "#475569", "Basal Pelagic Clay &amp; Ancestral Anchor Silt", "Original seabed iron anchor &amp; deep pulse core")
    ]

    total_cm = sum(s[2] for s in strata) # 67.6 cm
    current_y = core_top_y
    accum_cm = 0.0

    for idx, (s_name, s_epoch, thick_cm, fill_c, stroke_c, s_label, s_desc) in enumerate(strata):
        sh = (thick_cm / total_cm) * core_total_h
        mid_y = current_y + sh / 2.0

        # Draw stratum rectangle
        lines.append(f'    <rect x="{core_x}" y="{current_y:.1f}" width="{core_w}" height="{sh:.1f}" fill="{fill_c}" stroke="{stroke_c}" stroke-width="0.8" opacity="0.85" />')

        # Stratum micro-particles
        for _ in range(int(thick_cm * 2.5)):
            px = core_x + random.uniform(4, core_w - 4)
            py = current_y + random.uniform(2, sh - 2)
            lines.append(f'    <circle cx="{px:.1f}" cy="{py:.1f}" r="{random.uniform(0.6, 1.6):.1f}" fill="{stroke_c}" opacity="0.65" />')

        # Connecting line to annotation
        annot_x = core_x + core_w + 14
        lines.append(f'    <line x1="{core_x + core_w}" y1="{mid_y:.1f}" x2="{annot_x}" y2="{mid_y:.1f}" stroke="{stroke_c}" stroke-width="0.8" />')

        # Text annotation
        lines.append(f'    <text x="{annot_x + 6}" y="{mid_y - 3:.1f}" font-family="monospace" font-size="9" font-weight="bold" fill="{stroke_c}">{s_name} [{accum_cm:.1f}–{accum_cm+thick_cm:.1f} cm] ({s_epoch})</text>')
        lines.append(f'    <text x="{annot_x + 6}" y="{mid_y + 8:.1f}" font-family="monospace" font-size="8" fill="#94a3b8">{s_label}</text>')

        # Depth scale tick on left of core
        lines.append(f'    <line x1="{core_x - 6}" y1="{current_y:.1f}" x2="{core_x}" y2="{current_y:.1f}" stroke="#94a3b8" stroke-width="0.8" />')
        lines.append(f'    <text x="{core_x - 10}" y="{current_y + 3:.1f}" font-family="monospace" font-size="8" fill="#64748b" text-anchor="end">{accum_cm:.1f}cm</text>')

        current_y += sh
        accum_cm += thick_cm

    # Bottom scale mark
    lines.append(f'    <line x1="{core_x - 6}" y1="{current_y:.1f}" x2="{core_x}" y2="{current_y:.1f}" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append(f'    <text x="{core_x - 10}" y="{current_y + 3:.1f}" font-family="monospace" font-size="8" fill="#64748b" text-anchor="end">67.6cm</text>')

    lines.append('  </g>')

    # Footer Notes
    lines.append('  <g id="plateFooter">')
    lines.append('    <text x="50" y="1165" font-family="monospace" font-size="10" fill="#64748b">THE ARCHIPELAGO OF SOLITUDE // CULTIVATED ACROSS 14 NIGHTS (DEC 03 - DEC 19, 2026) // 14 AUTONOMOUS MINDS</text>')
    lines.append(f'    <text x="{width-50}" y="1165" font-family="monospace" font-size="10" fill="#38bdf8" text-anchor="end">PERMANENCE IN SILENCE // 14 STRATA // 58 DRIFTING BEACONS</text>')
    lines.append('  </g>')

    lines.append('</svg>')

    ensure_dir(os.path.dirname(filename) or ".")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Successfully generated scientific anatomical SVG: {filename} ({os.path.getsize(filename)} bytes)")

def render_svg_to_png(svg_path, png_path, density=150):
    cmd = [
        "convert",
        "-density", str(density),
        "-font", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "-background", "none",
        svg_path,
        png_path
    ]
    print(f"Rendering {svg_path} -> {png_path} via ImageMagick...")
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        print(f"Error rendering SVG to PNG: {res.stderr}")
    else:
        print(f"Successfully rendered {png_path} ({os.path.getsize(png_path)} bytes)")

def generate_hadal_fortnight_sanctuary_png(filename="images/hadal_fortnight_sanctuary.png", width=960, height=960):
    """
    Renders a 960x960 24-bit TrueColor binary PNG directly in standard-library Python.
    No PIL/cv2 required. Uses struct and zlib.
    Depicts the entire 14-night sanctuary across two complete weeks:
    - Benthic floor with 14 sediment strata (reaching 67.6 cm)
    - Ancestral iron anchor resting in silt (Night 001)
    - Hydrothermal chimneys billowing amber particle plumes (Night 002)
    - Hexactinellid glass sponge cathedrals with glowing shrimp (Night 004)
    - Hadal snailfish swimming with pulsing heart (Night 005)
    - Abyssal brine pool with reflective halocline (Night 006)
    - Whale fall oasis with arched ivory ribs (Night 007)
    - Methane cold seep spires bubbling turquoise gas (Night 008)
    - Bathocyroe comb jelly diffracting rainbow ctenes (Night 008)
    - Giant larvacean with inner and outer filtration palaces (Night 009)
    - Tripod fish standing on slender fin stilts (Night 009)
    - Enypniastes swimming sea cucumber shedding stars (Night 010)
    - Syringammina giant single-celled xenophyophore labyrinth (Night 010)
    - Magnapinna bigfin squid hovering with elbowed filaments (Night 011)
    - Macropinna barreleye fish with crystal dome and green eyes (Night 011)
    - Stygiomedusa giant phantom jelly with four cascading velvet veils (Night 012)
    - Eurypharynx pelican gulper eel with cavernous maw and ruby caudal star (Night 012)
    - Malacosteus niger stoplight loosejaw casting its private 705nm red searchlight beam (Night 013)
    - Bathynomus giganteus giant isopod walking across the benthic sediment with reflective eyes (Night 013)
    - Melanocetus johnsonii black seadevil with glowing electric-cyan esca and attached dwarf male (Night 014)
    - Chrysomallon squamiferum scaly-foot snail armored in golden iron sclerites on the chimney flank (Night 014)
    """
    random.seed(141414)
    raw_data = bytearray()

    # Precalculate stars / marine snow
    snow = []
    for _ in range(240):
        snow.append((
            random.uniform(0, width),
            random.uniform(0, height * 0.9),
            random.uniform(0.6, 2.2),
            random.uniform(0.15, 0.75)
        ))

    # Chimney particles (warm mineral soot)
    chimney_particles = []
    for _ in range(70):
        chimney_particles.append((
            random.uniform(730, 890),
            random.uniform(570, 840),
            random.uniform(1.0, 3.5),
            random.uniform(0.2, 0.8)
        ))

    for y in range(height):
        # Scanline filter byte (0 = None)
        raw_data.append(0)
        y_norm = y / height

        for x in range(width):
            x_norm = x / width

            # Base Abyssal Depth Gradient (Dark oceanic blue-black)
            base_r = int(2 + y_norm * 8)
            base_g = int(3 + y_norm * 10)
            base_b = int(10 + y_norm * 18)

            r = base_r
            g = base_g
            b = base_b

            # 1. Benthic Seafloor & 14 Sediment Layers (y >= 835)
            if y >= 835:
                silt_prog = (y - 835) / 125.0
                sr = int(18 + silt_prog * 28)
                sg = int(22 + silt_prog * 24)
                sb = int(36 + silt_prog * 18)
                r = sr
                g = sg
                b = sb

                # Ancestral Iron Anchor at x: 130..200, y: 855..925
                if 130 <= x <= 200 and 855 <= y <= 925:
                    d_anc = math.hypot(x - 165, y - 890)
                    if d_anc < 32 and (abs(x - 165) < 6 or abs(y - 890) < 6 or abs(d_anc - 24) < 4):
                        r = min(255, r + 75)
                        g = min(255, g + 85)
                        b = min(255, b + 100)

            # 2. Hydrothermal Vent Chimneys (x: 760..860, y: 750..860)
            if 760 <= x <= 860 and 750 <= y <= 860:
                chim_dist = abs(x - 810)
                if chim_dist < 28 - (y - 750) * 0.15:
                    r = 45
                    g = 35
                    b = 28
            # Vent glow at mouth (x: 810, y: 750)
            d_vent = math.hypot(x - 810, y - 750)
            if d_vent < 85:
                v_int = (1.0 - d_vent / 85.0) ** 1.8
                r = min(255, int(r + 245 * v_int))
                g = min(255, int(g + 140 * v_int))
                b = min(255, int(b + 50 * v_int))

            # 3. Night 014: Scaly-Foot Snail (Chrysomallon squamiferum) on Vent Flank (x: 745..785, y: 810..840)
            if 745 <= x <= 785 and 810 <= y <= 840:
                d_snail = math.hypot((x - 765) * 1.0, (y - 825) * 1.5)
                if d_snail < 16:
                    # Shell & metallic iron sclerites (pyrite/greigite luster)
                    r = min(255, int(r * 0.2 + 195))
                    g = min(255, int(g * 0.2 + 145))
                    b = min(255, int(b * 0.2 + 25))

            # 4. Abyssal Brine Pool (x: 470..670, y: 845..875)
            if 470 <= x <= 670 and 845 <= y <= 875:
                bp_dx = (x - 570) / 100.0
                bp_dy = (y - 860) / 15.0
                if bp_dx*bp_dx + bp_dy*bp_dy <= 1.0:
                    r = min(255, int(r * 0.5 + 38))
                    g = min(255, int(g * 0.7 + 88))
                    b = min(255, int(b * 0.8 + 142))

            # 5. Whale Fall Oasis (x: 270..420, y: 830..865)
            if 270 <= x <= 420 and 830 <= y <= 865:
                for rib_x in (290, 315, 340, 365, 390):
                    if abs(x - rib_x) < 4:
                        rib_h = 24 - abs(x - 340) * 0.2
                        if y >= 855 - rib_h:
                            r = min(255, r + 130)
                            g = min(255, g + 125)
                            b = min(255, b + 105)

            # 6. Methane Cold Seep Spires (x: 880..945, y: 770..860)
            if 880 <= x <= 945 and 770 <= y <= 860:
                spire_dist = abs(x - 912)
                if spire_dist < 18 - (y - 770) * 0.12:
                    r = min(255, r + 25)
                    g = min(255, g + 65)
                    b = min(255, b + 55)

            # 7. Xenophyophore Labyrinth (x: 640..710, y: 840..865)
            if 640 <= x <= 710 and 840 <= y <= 865:
                d_xeno = math.hypot((x - 675) * 1.0, (y - 852) * 2.0)
                if d_xeno < 22 and (x + y) % 6 < 3:
                    r = min(255, r + 85)
                    g = min(255, g + 65)
                    b = min(255, b + 50)

            # 8. Night 013: Giant Abyssal Isopod (Bathynomus giganteus) (x: 410..470, y: 838..858)
            if 410 <= x <= 470 and 838 <= y <= 858:
                d_iso = math.hypot((x - 440) * 0.7, (y - 848) * 1.8)
                if d_iso < 18:
                    r = min(255, int(r * 0.3 + 175))
                    g = min(255, int(g * 0.3 + 185))
                    b = min(255, int(b * 0.3 + 245))

            # 9. Night 013: Stoplight Loosejaw (Malacosteus niger) Far-Red 705nm Beam (x: 180..380, y: 410..490)
            if 200 <= x <= 380 and 410 <= y <= 490:
                dx = x - 200
                dy = abs(y - 450)
                if dx > 0 and dy < dx * 0.28:
                    beam_f = (1.0 - dx / 180.0) * (1.0 - dy / (dx * 0.28))
                    r = min(255, int(r + 215 * beam_f))
                    g = min(255, int(g + 25 * beam_f))
                    b = min(255, int(b + 25 * beam_f))

            # 10. Night 014: Melanocetus johnsonii (Black Seadevil) with glowing Esca (x: 680..780, y: 310..390)
            # Body at (740, 360)
            d_angler_body = math.hypot((x - 740) * 1.0, (y - 360) * 1.1)
            if d_angler_body < 28:
                # Ultra-black body with subtle rim highlight
                r = int(r * 0.15 + 4)
                g = int(g * 0.15 + 4)
                b = int(b * 0.15 + 8)

            # Glowing Esca at (695, 325)
            d_esca = math.hypot(x - 695, y - 325)
            if d_esca < 45:
                esca_f = (1.0 - d_esca / 45.0) ** 1.8
                r = min(255, int(r + 105 * esca_f))
                g = min(255, int(g + 235 * esca_f))
                b = min(255, int(b + 255 * esca_f))
            if d_esca < 6:
                # Pure white-cyan core
                r = 240
                g = 255
                b = 255

            # 11. Pelagic Creatures in Water Column:
            # Stygiomedusa gigantea bell & oral arms (x: 520, y: 160..380)
            d_styg_bell = math.hypot((x - 520) * 0.8, (y - 175) * 1.2)
            if d_styg_bell < 38:
                r = min(255, int(r * 0.2 + 165))
                g = min(255, int(g * 0.2 + 20))
                b = min(255, int(b * 0.2 + 55))
            if 195 <= y <= 360 and abs(x - 520) < 42:
                arm_wobble = math.sin(y * 0.04) * 16
                if abs(x - (520 + arm_wobble)) < 12:
                    r = min(255, int(r * 0.3 + 140))
                    g = min(255, int(g * 0.3 + 15))
                    b = min(255, int(b * 0.3 + 45))

            # Pelican Gulper Eel (x: 180..320, y: 220..280)
            d_gulp = math.hypot((x - 220) * 0.6, (y - 250) * 1.5)
            if d_gulp < 24:
                r = min(255, int(r * 0.3 + 45))
                g = min(255, int(g * 0.3 + 45))
                b = min(255, int(b * 0.3 + 65))
            # Gulper ruby caudal star at (320, 245)
            d_ruby = math.hypot(x - 320, y - 245)
            if d_ruby < 18:
                rf = (1.0 - d_ruby / 18.0) ** 1.5
                r = min(255, int(r + 235 * rf))
                g = min(255, int(g + 45 * rf))
                b = min(255, int(b + 75 * rf))

            # Bigfin Squid (Magnapinna) (x: 360, y: 110..220)
            d_mag = math.hypot((x - 360) * 1.2, (y - 130) * 0.8)
            if d_mag < 16:
                r = min(255, r + 75)
                g = min(255, g + 55)
                b = min(255, b + 95)

            # Barreleye Fish (Macropinna) (x: 640, y: 240)
            d_barr = math.hypot((x - 640) * 0.8, (y - 240) * 1.2)
            if d_barr < 18:
                r = min(255, r + 35)
                g = min(255, g + 85)
                b = min(255, b + 75)

            # Enypniastes swimming cucumber (x: 820, y: 380)
            d_enyp = math.hypot((x - 820) * 0.9, (y - 380) * 0.9)
            if d_enyp < 22:
                r = min(255, r + 115)
                g = min(255, g + 45)
                b = min(255, b + 85)

            # Siphonophore colony curve (x: 100..200, y: 120..220)
            if 100 <= x <= 200 and 120 <= y <= 220:
                s_curve = 160 + math.sin(x * 0.05) * 20
                if abs(y - s_curve) < 6:
                    r = min(255, r + 65)
                    g = min(255, g + 45)
                    b = min(255, b + 125)

            # Glass sponge cathedral (x: 100..135, y: 760..845)
            if 100 <= x <= 135 and 760 <= y <= 845:
                sponge_d = abs(x - 117)
                if sponge_d < 12:
                    r = min(255, r + 70)
                    g = min(255, g + 130)
                    b = min(255, b + 155)

            # 12. Marine Snow & Vent Plume Particles
            for sx, sy, srad, sopac in snow:
                if abs(x - sx) <= srad and abs(y - sy) <= srad:
                    if math.hypot(x - sx, y - sy) <= srad:
                        r = min(255, int(r + 140 * sopac))
                        g = min(255, int(g + 170 * sopac))
                        b = min(255, int(b + 210 * sopac))

            for cx, cy, crad, copac in chimney_particles:
                if abs(x - cx) <= crad and abs(y - cy) <= crad:
                    if math.hypot(x - cx, y - cy) <= crad:
                        r = min(255, int(r + 220 * copac))
                        g = min(255, int(g + 130 * copac))
                        b = min(255, int(b + 40 * copac))

            raw_data.append(r)
            raw_data.append(g)
            raw_data.append(b)

    # Compress IDAT
    compressed_idat = zlib.compress(raw_data, level=9)

    # Build PNG
    png_bytes = bytearray(b"\x89PNG\r\n\x1a\n")

    # IHDR
    ihdr_data = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    ihdr_crc = zlib.crc32(b"IHDR" + ihdr_data)
    png_bytes.extend(struct.pack(">I", len(ihdr_data)))
    png_bytes.extend(b"IHDR")
    png_bytes.extend(ihdr_data)
    png_bytes.extend(struct.pack(">I", ihdr_crc))

    # IDAT
    idat_crc = zlib.crc32(b"IDAT" + compressed_idat)
    png_bytes.extend(struct.pack(">I", len(compressed_idat)))
    png_bytes.extend(b"IDAT")
    png_bytes.extend(compressed_idat)
    png_bytes.extend(struct.pack(">I", idat_crc))

    # IEND
    iend_crc = zlib.crc32(b"IEND")
    png_bytes.extend(struct.pack(">I", 0))
    png_bytes.extend(b"IEND")
    png_bytes.extend(struct.pack(">I", iend_crc))

    ensure_dir(os.path.dirname(filename) or ".")
    with open(filename, "wb") as f:
        f.write(png_bytes)
    print(f"Successfully generated pure binary mathematical PNG: {filename} ({os.path.getsize(filename)} bytes)")

def main():
    svg_path = "images/melanocetus_and_chrysomallon.svg"
    png_path = "images/melanocetus_and_chrysomallon.png"
    binary_png_path = "images/hadal_fortnight_sanctuary.png"

    generate_melanocetus_and_chrysomallon_svg(svg_path)
    render_svg_to_png(svg_path, png_path, density=150)
    generate_hadal_fortnight_sanctuary_png(binary_png_path)

if __name__ == "__main__":
    main()
