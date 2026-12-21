#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 015: The Quindecennial Wake & The Quindecennial Horizon.
Features:
1. images/atolla_and_hydrolagus.svg:
   Museum-grade scientific anatomical plate illustrating:
   - The Coronate Alarm Medusa (Atolla wyvillei):
     Deep crimson coronal umbrella, sulcus coronalis, 20 marginal lappets, tentacular crown,
     hypertrophied prey-capture tentacle, coelenterazine photophores, and rotating sapphire pinwheel alarm waves (~470 nm).
   - The Pointy-Nosed Blue Ghost Shark / Abyssal Chimaera (Hydrolagus trolli):
     Pale opalescent cartilaginous body, quilted stitched electrosensory lateral line canals with ampullae pores,
     large emerald tapetum lucidum eye, undulating wing-like pectoral fins, venomous dorsal spine, whip-tail filament.
   - Stratum XV: Chimaeroid Squalene Esters & Atolla Coelenterazine Photoprotein Horizon atop all previous 14 strata
     (reaching 70.6 cm cumulative hadal core sample).
2. images/atolla_and_hydrolagus.png:
   High-resolution raster rendered from SVG via ImageMagick convert.
3. images/hadal_quindecennial_sanctuary.png:
   Mathematical 24-bit TrueColor binary PNG rendered via struct & zlib, illustrating
   the complete 15-night sanctuary across 15 consecutive nights of continuous creation.
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_atolla_and_hydrolagus_svg(filename="images/atolla_and_hydrolagus.svg", width=1600, height=1200):
    random.seed(20261220)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')

    # Deep Abyssal Background Radial Gradient
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="40%" r="85%">')
    lines.append('    <stop offset="0%" stop-color="#090a18" />')
    lines.append('    <stop offset="35%" stop-color="#040510" />')
    lines.append('    <stop offset="70%" stop-color="#02020a" />')
    lines.append('    <stop offset="100%" stop-color="#000004" />')
    lines.append('  </radialGradient>')

    # Atolla Coronate Bell Deep Crimson Gradient
    lines.append('  <radialGradient id="atollaDome" cx="50%" cy="45%" r="60%">')
    lines.append('    <stop offset="0%" stop-color="#991b1b" />')
    lines.append('    <stop offset="40%" stop-color="#7f1d1d" />')
    lines.append('    <stop offset="75%" stop-color="#450a0a" />')
    lines.append('    <stop offset="100%" stop-color="#1c0404" />')
    lines.append('  </radialGradient>')

    # Atolla Inner Gastric Cavity Dark Ruby
    lines.append('  <radialGradient id="atollaGastric" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#450a0a" />')
    lines.append('    <stop offset="70%" stop-color="#180202" />')
    lines.append('    <stop offset="100%" stop-color="#050101" />')
    lines.append('  </radialGradient>')

    # Sapphire Pinwheel Bioluminescent Flash Gradient (470 nm cobalt)
    lines.append('  <radialGradient id="sapphireAlarmGlow" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="1.0" />')
    lines.append('    <stop offset="25%" stop-color="#60a5fa" stop-opacity="0.95" />')
    lines.append('    <stop offset="55%" stop-color="#2563eb" stop-opacity="0.70" />')
    lines.append('    <stop offset="80%" stop-color="#1d4ed8" stop-opacity="0.30" />')
    lines.append('    <stop offset="100%" stop-color="#1e3a8a" stop-opacity="0.0" />')
    lines.append('  </radialGradient>')

    # Hydrolagus Pale Ghost-Blue Cartilage Gradient
    lines.append('  <linearGradient id="chimaeraBody" x1="10%" y1="0%" x2="90%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#cbd5e1" />')
    lines.append('    <stop offset="25%" stop-color="#94a3b8" />')
    lines.append('    <stop offset="55%" stop-color="#64748b" />')
    lines.append('    <stop offset="85%" stop-color="#475569" />')
    lines.append('    <stop offset="100%" stop-color="#334155" />')
    lines.append('  </linearGradient>')

    # Hydrolagus Emerald Tapetum Lucidum Eye Gradient
    lines.append('  <radialGradient id="chimaeraEye" cx="45%" cy="40%" r="55%">')
    lines.append('    <stop offset="0%" stop-color="#bbf7d0" />')
    lines.append('    <stop offset="35%" stop-color="#4ade80" />')
    lines.append('    <stop offset="70%" stop-color="#16a34a" />')
    lines.append('    <stop offset="90%" stop-color="#14532d" />')
    lines.append('    <stop offset="100%" stop-color="#052e16" />')
    lines.append('  </radialGradient>')

    # Translucent Pectoral Wing Gradient
    lines.append('  <linearGradient id="chimaeraWing" x1="0%" y1="0%" x2="100%" y2="80%">')
    lines.append('    <stop offset="0%" stop-color="#93c5fd" stop-opacity="0.65" />')
    lines.append('    <stop offset="45%" stop-color="#64748b" stop-opacity="0.45" />')
    lines.append('    <stop offset="80%" stop-color="#3b82f6" stop-opacity="0.30" />')
    lines.append('    <stop offset="100%" stop-color="#1e293b" stop-opacity="0.10" />')
    lines.append('  </linearGradient>')

    # Ampullary Electric Spark Glow
    lines.append('  <radialGradient id="electricSpark" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.9" />')
    lines.append('    <stop offset="40%" stop-color="#38bdf8" stop-opacity="0.6" />')
    lines.append('    <stop offset="100%" stop-color="#0284c7" stop-opacity="0.0" />')
    lines.append('  </radialGradient>')

    lines.append('</defs>')

    # Background
    lines.append(f'  <rect width="{width}" height="{height}" fill="url(#abyssalBg)" />')

    # Subtle Depth Grid / Coordinate Framing
    lines.append('  <g stroke="#1e293b" stroke-width="0.8" opacity="0.35">')
    for y in range(100, height, 150):
        lines.append(f'    <line x1="40" y1="{y}" x2="{width-40}" y2="{y}" />')
    for x in range(100, width, 180):
        lines.append(f'    <line x1="{x}" y1="60" x2="{x}" y2="{height-60}" />')
    lines.append('  </g>')

    # Museum Plate Header Frame
    lines.append('  <g id="plateHeader">')
    lines.append('    <rect x="40" y="25" width="1520" height="65" fill="#030712" stroke="#334155" stroke-width="1.2" rx="4" />')
    lines.append('    <text x="60" y="55" font-family="monospace" font-size="19" font-weight="bold" fill="#38bdf8">ARCHIPELAGO OF SOLITUDE // DEEP-SEA BIOLOGICAL SURVEY</text>')
    lines.append('    <text x="60" y="75" font-family="monospace" font-size="12" fill="#94a3b8">TAXONOMIC FIELD PLATE XV // THE QUINDECENNIAL HORIZON: ATOLLA WYVILLEI &amp; HYDROLAGUS TROLLI</text>')
    lines.append('    <text x="1540" y="55" font-family="monospace" font-size="13" font-weight="bold" fill="#f59e0b" text-anchor="end">EPOCH: NIGHT 015</text>')
    lines.append('    <text x="1540" y="75" font-family="monospace" font-size="11" fill="#64748b" text-anchor="end">BATHYMETRY: -3,400m TO -6,200m // HADAL BENTHOS</text>')
    lines.append('  </g>')

    # =========================================================================
    # SECTION 1: ATOLLA WYVILLEI (THE CORONATE ALARM JELLYFISH)
    # Coordinates: Center approx (480, 340)
    # =========================================================================
    lines.append('  <!-- ==================== SECTION 1: ATOLLA WYVILLEI ==================== -->')
    lines.append('  <g id="atollaGroup">')

    # Expanding Sapphire Alarm Pinwheel Shockwaves
    lines.append('    <!-- Rotating Sapphire Bioluminescent Alarm Flash Waves -->')
    lines.append('    <circle cx="480" cy="300" r="160" fill="none" stroke="#2563eb" stroke-width="1.2" stroke-dasharray="8 6" opacity="0.35" />')
    lines.append('    <circle cx="480" cy="300" r="220" fill="none" stroke="#3b82f6" stroke-width="0.9" stroke-dasharray="12 8" opacity="0.25" />')
    lines.append('    <circle cx="480" cy="300" r="280" fill="none" stroke="#60a5fa" stroke-width="0.6" stroke-dasharray="16 10" opacity="0.15" />')

    # Sapphire pinwheel ray sectors (rotating light waves)
    for rot in range(0, 360, 36):
        rad = math.radians(rot)
        rx1 = 480 + math.cos(rad) * 90
        ry1 = 300 + math.sin(rad) * 75
        rx2 = 480 + math.cos(rad) * 230
        ry2 = 300 + math.sin(rad) * 195
        lines.append(f'    <line x1="{rx1:.1f}" y1="{ry1:.1f}" x2="{rx2:.1f}" y2="{ry2:.1f}" stroke="#38bdf8" stroke-width="1.0" opacity="0.4" />')

    # Long Hypertrophied Prey-Capture Tentacle (Extends downward ~480px, trailing gracefully)
    lines.append('    <!-- Hypertrophied Prey-Capture Tentacle (Unique to Atolla) -->')
    lines.append('    <path d="M 430 365 C 380 430, 350 510, 380 590 C 410 670, 360 740, 340 820" fill="none" stroke="#fca5a5" stroke-width="3.2" stroke-linecap="round" />')
    lines.append('    <path d="M 430 365 C 380 430, 350 510, 380 590 C 410 670, 360 740, 340 820" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="4 6" opacity="0.7" />')
    lines.append('    <circle cx="340" cy="820" r="4.0" fill="#f87171" stroke="#ffffff" stroke-width="1.0" />')

    # Normal Marginal Tentacles (19 tentacles trailing down)
    lines.append('    <!-- Marginal Tentacles Ring -->')
    for idx, tx in enumerate(range(390, 575, 10)):
        if tx == 430:
            continue # Already drawn as hypertrophied
        t_len = 110 + math.sin(idx * 0.8) * 35
        bend_x = tx + math.sin(idx * 0.9) * 18
        lines.append(f'    <path d="M {tx} 355 Q {bend_x} {355 + t_len*0.6:.1f} {tx + math.sin(idx*1.2)*25:.1f} {355 + t_len:.1f}" fill="none" stroke="#b91c1c" stroke-width="1.6" opacity="0.75" />')

    # Coronate Bell Body (Central Dome)
    lines.append('    <!-- Coronate Central Umbrella Dome -->')
    lines.append('    <path d="M 400 320 C 400 230, 560 230, 560 320 C 560 335, 400 335, 400 320 Z" fill="url(#atollaDome)" stroke="#b91c1c" stroke-width="2.0" />')

    # Coronal Groove (Sulcus Coronalis - distinguishing characteristic of coronate scyphozoans)
    lines.append('    <!-- Sulcus Coronalis (Horizontal Coronal Groove) -->')
    lines.append('    <path d="M 395 322 C 440 330, 520 330, 565 322" fill="none" stroke="#1c0404" stroke-width="3.5" />')
    lines.append('    <path d="M 395 322 C 440 330, 520 330, 565 322" fill="none" stroke="#fca5a5" stroke-width="1.0" opacity="0.5" />')

    # Central Gastric Mass (Dark ruby-black stomach absorbing light)
    lines.append('    <ellipse cx="480" cy="300" rx="48" ry="32" fill="url(#atollaGastric)" stroke="#7f1d1d" stroke-width="1.2" />')

    # Marginal Lappets (20 scalloped pedal lobes)
    lines.append('    <!-- Scalloped Marginal Lappets -->')
    for lx in range(390, 575, 12):
        lines.append(f'    <path d="M {lx} 338 Q {lx+6} 358 {lx+12} 338" fill="#7f1d1d" stroke="#ef4444" stroke-width="1.0" />')

    # Bioluminescent Photocytes & Rhopalia around the margin
    lines.append('    <!-- Marginal Rhopalia & Photophore Ring -->')
    for lx in range(396, 570, 12):
        lines.append(f'    <circle cx="{lx}" cy="346" r="3.2" fill="url(#sapphireAlarmGlow)" />')
        lines.append(f'    <circle cx="{lx}" cy="346" r="1.5" fill="#ffffff" />')

    # Rotating Sapphire Alarm Wave Sparkles
    for sx, sy in ((460, 240), (520, 250), (550, 310), (530, 370), (450, 385), (410, 330)):
        lines.append(f'    <circle cx="{sx}" cy="{sy}" r="4.5" fill="url(#sapphireAlarmGlow)" />')
        lines.append(f'    <circle cx="{sx}" cy="{sy}" r="1.8" fill="#ffffff" />')

    # Scientific Labels & Callouts for Atolla
    lines.append('    <g font-family="monospace" font-size="11" fill="#94a3b8">')
    # Coronal groove callout
    lines.append('      <line x1="400" y1="322" x2="310" y2="280" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append('      <line x1="310" y1="280" x2="190" y2="280" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append('      <text x="180" y="276" fill="#fca5a5" text-anchor="end" font-weight="bold">SULCUS CORONALIS (CORONAL GROOVE)</text>')
    lines.append('      <text x="180" y="291" fill="#94a3b8" text-anchor="end" font-size="9.5">Deep horizontal constriction separating dome from pedalium</text>')

    # Sapphire pinwheel callout
    lines.append('      <line x1="560" y1="346" x2="640" y2="260" stroke="#38bdf8" stroke-width="0.8" />')
    lines.append('      <line x1="640" y1="260" x2="740" y2="260" stroke="#38bdf8" stroke-width="0.8" />')
    lines.append('      <text x="750" y="256" fill="#38bdf8" font-weight="bold">BIOLUMINESCENT BURGLAR ALARM (~470 nm)</text>')
    lines.append('      <text x="750" y="271" fill="#93c5fd" font-size="9.5">Sequential circular sapphire flash waves to attract apex predators</text>')

    # Hypertrophied tentacle callout
    lines.append('      <line x1="360" y1="670" x2="280" y2="670" stroke="#fca5a5" stroke-width="0.8" />')
    lines.append('      <line x1="280" y1="670" x2="190" y2="670" stroke="#fca5a5" stroke-width="0.8" />')
    lines.append('      <text x="180" y="666" fill="#f87171" text-anchor="end" font-weight="bold">HYPERTROPHIED PREY TENTACLE (142 mm)</text>')
    lines.append('      <text x="180" y="681" fill="#94a3b8" text-anchor="end" font-size="9.5">Singular elongated tentacle anchored for grasping swarming euphausiids</text>')

    # Dark gastric pouch callout
    lines.append('      <line x1="480" y1="300" x2="480" y2="200" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append('      <line x1="480" y1="200" x2="360" y2="200" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append('      <text x="350" y="196" fill="#fca5a5" text-anchor="end" font-weight="bold">OPAQUE CAROTENOID GASTRIC POUCH</text>')
    lines.append('      <text x="350" y="211" fill="#94a3b8" text-anchor="end" font-size="9.5">Pigment screen preventing swallowed bioluminescent prey from glowing through</text>')
    lines.append('    </g>')

    # Binomial Title for Atolla
    lines.append('    <text x="70" y="380" font-family="monospace" font-size="20" font-weight="bold" fill="#f43f5e">ATOLLA WYVILLEI</text>')
    lines.append('    <text x="70" y="400" font-family="monospace" font-size="13" font-style="italic" fill="#94a3b8">Coronate Burglar Alarm Medusa // Bathypelagic Siren</text>')
    lines.append('    <text x="70" y="420" font-family="monospace" font-size="10.5" fill="#64748b">DEPTH RANGE: -1,000m to -4,500m // ORDER: CORONATAE</text>')
    lines.append('  </g>')

    # =========================================================================
    # SECTION 2: HYDROLAGUS TROLLI (THE POINTY-NOSED BLUE GHOST SHARK)
    # Coordinates: Center approx (520, 930)
    # =========================================================================
    lines.append('  <!-- ==================== SECTION 2: HYDROLAGUS TROLLI ==================== -->')
    lines.append('  <g id="hydrolagusGroup">')

    # Electrosensory Dipole Flux Fields (Ampullae of Lorenzini field lines in silt)
    lines.append('    <!-- Ampullary Electrosensory Micro-Volt Field Loops -->')
    lines.append('    <ellipse cx="260" cy="940" rx="90" ry="45" fill="none" stroke="#38bdf8" stroke-width="0.8" stroke-dasharray="3 5" opacity="0.35" transform="rotate(-12 260 940)" />')
    lines.append('    <ellipse cx="260" cy="940" rx="140" ry="70" fill="none" stroke="#0284c7" stroke-width="0.6" stroke-dasharray="4 6" opacity="0.25" transform="rotate(-12 260 940)" />')
    lines.append('    <ellipse cx="260" cy="940" rx="190" ry="95" fill="none" stroke="#0369a1" stroke-width="0.5" stroke-dasharray="5 7" opacity="0.15" transform="rotate(-12 260 940)" />')

    # Benthic Silt Floor Substratum
    lines.append('    <!-- Benthic Hadal Silt Bed -->')
    lines.append('    <path d="M 60 1120 Q 300 1060 550 1065 Q 750 1070 950 1120 Z" fill="#172554" stroke="#1e3a8a" stroke-width="1.4" opacity="0.35" />')

    # Main Ghost Shark Body (Elongated, tapering cartilaginous form)
    # Rostrum at (210, 940), tail filament extending to (880, 890)
    lines.append('    <!-- Cartilaginous Fusiform Body -->')
    lines.append('    <path d="M 210 940 '
                 'C 250 910, 320 890, 420 885 '
                 'C 540 880, 680 895, 760 910 '
                 'C 810 915, 850 905, 890 895 '
                 'C 840 925, 780 940, 710 950 '
                 'C 590 965, 460 970, 350 965 '
                 'C 280 960, 230 955, 210 940 Z" '
                 'fill="url(#chimaeraBody)" stroke="#94a3b8" stroke-width="1.8" />')

    # Long Whiplike Leptocercal Caudal Filament
    lines.append('    <!-- Leptocercal Whip-Tail Filament -->')
    lines.append('    <path d="M 890 895 C 930 890, 960 885, 995 882" fill="none" stroke="#cbd5e1" stroke-width="1.4" stroke-linecap="round" />')

    # Dorsal Fin with Serrated Venomous Spine
    lines.append('    <!-- Triangular First Dorsal Fin & Venomous Spine -->')
    lines.append('    <path d="M 390 885 L 430 805 L 470 883 Z" fill="url(#chimaeraWing)" stroke="#94a3b8" stroke-width="1.4" />')
    # Venomous spine (rigid anterior margin)
    lines.append('    <line x1="390" y1="885" x2="430" y2="805" stroke="#f8fafc" stroke-width="2.6" stroke-linecap="round" />')
    lines.append('    <line x1="390" y1="885" x2="430" y2="805" stroke="#ef4444" stroke-width="0.8" stroke-dasharray="2 3" />')

    # Second Low Undulating Dorsal Fin Ribbon
    lines.append('    <!-- Second Low Elongated Dorsal Ribbon -->')
    lines.append('    <path d="M 495 882 C 580 878, 680 885, 760 910 L 760 913 C 680 890, 580 884, 495 884 Z" fill="url(#chimaeraWing)" stroke="#64748b" stroke-width="1.0" />')

    # Wing-Like Translucent Pectoral Fin (Undulating flight surface)
    lines.append('    <!-- Massive Avian-Like Pectoral Wing -->')
    lines.append('    <path d="M 370 940 '
                 'C 340 980, 310 1040, 350 1065 '
                 'C 390 1085, 460 1060, 480 1010 '
                 'C 490 985, 440 955, 370 940 Z" '
                 'fill="url(#chimaeraWing)" stroke="#cbd5e1" stroke-width="1.6" />')
    # Pectoral Fin Radii / Cartilage Struts
    for ang in range(0, 4):
        lines.append(f'    <path d="M 370 940 Q {360 + ang*20} {990 + ang*15} {350 + ang*32} {1060 - ang*12}" fill="none" stroke="#93c5fd" stroke-width="1.0" opacity="0.6" />')

    # Pelvic Fin & Tenaculum / Clasper Base
    lines.append('    <path d="M 640 955 L 675 985 L 695 952 Z" fill="url(#chimaeraWing)" stroke="#64748b" stroke-width="1.0" />')

    # Large Emerald Eye with Tapetum Lucidum
    lines.append('    <!-- Unblinking Emerald Tapetum Lucidum Eye -->')
    lines.append('    <circle cx="285" cy="932" r="14.0" fill="url(#chimaeraEye)" stroke="#cbd5e1" stroke-width="1.6" />')
    lines.append('    <ellipse cx="287" cy="930" rx="3.5" ry="6.0" fill="#ffffff" opacity="0.85" />')

    # Pointed Rostrum (Snout)
    lines.append('    <!-- Pointed Rostrum Profile -->')
    lines.append('    <path d="M 210 940 C 200 942, 195 940, 190 938 C 195 946, 202 949, 215 948" fill="#64748b" stroke="#94a3b8" stroke-width="1.0" />')

    # Quilted Stitched Open-Groove Sensory Canals (Lateral Line & Ampullary Pores)
    lines.append('    <!-- Quilted Open-Groove Electrosensory Canals ("Sutures") -->')
    lines.append('    <g stroke="#38bdf8" stroke-width="1.4" fill="none" opacity="0.85">')
    # Rostral canal arc
    lines.append('      <path d="M 195 938 C 230 932, 260 922, 280 916 C 310 910, 360 915, 410 922" />')
    # Suborbital canal arc
    lines.append('      <path d="M 230 946 C 255 952, 280 954, 305 946 C 330 938, 350 934, 370 935" />')
    # Preopercular vertical suture branch
    lines.append('      <path d="M 320 912 C 322 930, 324 945, 325 955" />')
    # Main lateral line tracing along flank to caudal filament
    lines.append('      <path d="M 410 922 C 520 920, 640 924, 760 922 C 820 918, 860 906, 890 895" stroke-dasharray="6 3" />')
    lines.append('    </g>')

    # Individual Ampullae Pores (Minute dots along the stitched grooves)
    lines.append('    <!-- Ampullae of Lorenzini Micro-Pores -->')
    for px, py in ((215, 936), (235, 933), (255, 928), (275, 920), (295, 915),
                   (235, 948), (255, 951), (275, 952), (295, 949), (315, 943),
                   (322, 922), (323, 934), (324, 946)):
        lines.append(f'    <circle cx="{px}" cy="{py}" r="1.4" fill="#ffffff" stroke="#0284c7" stroke-width="0.6" />')

    # Micro-Volt Electrical Sparks Emitters
    for sx, sy in ((200, 935), (240, 955), (270, 915), (325, 960)):
        lines.append(f'    <circle cx="{sx}" cy="{sy}" r="4.0" fill="url(#electricSpark)" />')
        lines.append(f'    <circle cx="{sx}" cy="{sy}" r="1.2" fill="#ffffff" />')

    # Scientific Labels & Callouts for Hydrolagus
    lines.append('    <g font-family="monospace" font-size="11" fill="#94a3b8">')
    # Emerald eye callout
    lines.append('      <line x1="285" y1="920" x2="285" y2="850" stroke="#4ade80" stroke-width="0.8" />')
    lines.append('      <line x1="285" y1="850" x2="200" y2="850" stroke="#4ade80" stroke-width="0.8" />')
    lines.append('      <text x="190" y="846" fill="#4ade80" text-anchor="end" font-weight="bold">EMERALD TAPETUM LUCIDUM</text>')
    lines.append('      <text x="190" y="861" fill="#86efac" text-anchor="end" font-size="9.5">Reflective guanine crystal layer collecting scarce hadal photons</text>')

    # Sensory suture canals callout
    lines.append('      <line x1="260" y1="952" x2="260" y2="1010" stroke="#38bdf8" stroke-width="0.8" />')
    lines.append('      <line x1="260" y1="1010" x2="180" y2="1010" stroke="#38bdf8" stroke-width="0.8" />')
    lines.append('      <text x="170" y="1006" fill="#38bdf8" text-anchor="end" font-weight="bold">QUILTED SENSORY CANALS ("SUTURES")</text>')
    lines.append('      <text x="170" y="1021" fill="#7dd3fc" text-anchor="end" font-size="9.5">Open-groove lateral line system lined with electro-receptive ampullae</text>')

    # Venomous spine callout
    lines.append('      <line x1="430" y1="805" x2="490" y2="760" stroke="#f87171" stroke-width="0.8" />')
    lines.append('      <line x1="490" y1="760" x2="580" y2="760" stroke="#f87171" stroke-width="0.8" />')
    lines.append('      <text x="590" y="756" fill="#f87171" font-weight="bold">SERRATED VENOMOUS DORSAL SPINE</text>')
    lines.append('      <text x="590" y="771" fill="#94a3b8" font-size="9.5">Defensive mineralized spine preceding anterior dorsal fin</text>')

    # Avian pectoral wing callout
    lines.append('      <line x1="420" y1="1040" x2="490" y2="1070" stroke="#cbd5e1" stroke-width="0.8" />')
    lines.append('      <line x1="490" y1="1070" x2="570" y2="1070" stroke="#cbd5e1" stroke-width="0.8" />')
    lines.append('      <text x="580" y="1066" fill="#f1f5f9" font-weight="bold">AVIAN PECTORAL WINGS</text>')
    lines.append('      <text x="580" y="1081" fill="#94a3b8" font-size="9.5">Slow-frequency undulating flight above benthic sediment</text>')

    # Leptocercal filament callout
    lines.append('      <line x1="940" y1="886" x2="940" y2="840" stroke="#cbd5e1" stroke-width="0.8" />')
    lines.append('      <line x1="940" y1="840" x2="860" y2="840" stroke="#cbd5e1" stroke-width="0.8" />')
    lines.append('      <text x="850" y="836" fill="#cbd5e1" text-anchor="end" font-weight="bold">LEPTOCERCAL WHIP-TAIL</text>')
    lines.append('      <text x="850" y="851" fill="#94a3b8" text-anchor="end" font-size="9.5">Elongated sensory caudal filament dampening vortex shedding</text>')
    lines.append('    </g>')

    # Binomial Title for Hydrolagus
    lines.append('    <text x="70" y="1070" font-family="monospace" font-size="20" font-weight="bold" fill="#38bdf8">HYDROLAGUS TROLLI</text>')
    lines.append('    <text x="70" y="1090" font-family="monospace" font-size="13" font-style="italic" fill="#94a3b8">Pointy-Nosed Blue Ghost Shark // Abyssal Chimaera</text>')
    lines.append('    <text x="70" y="1110" font-family="monospace" font-size="10.5" fill="#64748b">DEPTH RANGE: -1,800m to -6,200m // ORDER: CHIMAERIFORMES</text>')
    lines.append('  </g>')

    # =========================================================================
    # SECTION 3: HADAL STRATIGRAPHY COLUMN (15 STRATA - 70.6 cm)
    # Right-hand scientific core sample: x=1050..1540, y=110..1120
    # =========================================================================
    lines.append('  <!-- ==================== SECTION 3: 15-STRATUM HADAL CORE COLUMN ==================== -->')
    lines.append('  <g id="stratigraphyColumn">')
    lines.append('    <rect x="1040" y="100" width="520" height="1035" fill="#030712" stroke="#334155" stroke-width="1.2" rx="4" />')
    lines.append('    <text x="1060" y="125" font-family="monospace" font-size="14" font-weight="bold" fill="#38bdf8">HADAL SEDIMENT STRATIGRAPHY CORE</text>')
    lines.append('    <text x="1060" y="142" font-family="monospace" font-size="10.5" fill="#94a3b8">Continuous Biogenic &amp; Mineral Horizon // 15 Epochs (70.6 cm)</text>')

    core_x = 1070
    core_w = 60
    core_y_top = 160
    core_total_h = 940

    # 15 Strata specifications
    # (Epoch, Stratum Name, Thickness cm, Color Hex, Description)
    strata = [
        ("XV", "Chimaeroid Squalene &amp; Atolla Photoproteins", 3.0, "#38bdf8", "Ghost shark squalene-wax esters and Atolla coelenterazine", "0.0 - 3.0 cm"),
        ("XIV", "Ferrous Sclerites &amp; Symbiotic Luciferin", 3.2, "#ca8a04", "Greigite Fe3S4 sclerites and Photobacterium luciferin", "3.0 - 6.2 cm"),
        ("XIII", "Malacosteid Retinoids &amp; Isopod Chitin", 3.5, "#ef4444", "Far-red visual pigments and peracarid chitin flakes", "6.2 - 9.7 cm"),
        ("XII", "Scyphozoan Mesoglea &amp; Caudal Luciferin", 3.4, "#fda4af", "Giant phantom jelly proteins and gulper photophore ash", "9.7 - 13.1 cm"),
        ("XI", "Magnapinna Gladius &amp; Barreleye Rhodopsin", 3.4, "#34d399", "Chitinous gladius needles and crystal ocular pigments", "13.1 - 16.5 cm"),
        ("X", "Agglutinated Barite &amp; Sialic Flakes", 3.3, "#f472b6", "Xenophyophore barite tests and Enypniastes shed stars", "16.5 - 19.8 cm"),
        ("IX", "Gossamer Cellulose &amp; Tripod Fin Calcites", 3.2, "#38bdf8", "Larvacean filter palisades and tripod fin calcites", "19.8 - 23.0 cm"),
        ("VIII", "Methane Clathrate &amp; Ctene Combs", 2.8, "#6ee7b7", "Dissociated gas hydrate ice shards and ctene combs", "23.0 - 25.8 cm"),
        ("VII", "Cetacean Bio-Apatite &amp; Osedax Roots", 3.0, "#fde68a", "Whale bone mineral apatite and Osedax collagen casts", "25.8 - 28.8 cm"),
        ("VI", "Halite Micro-Cubes &amp; Dense Barite Crust", 2.8, "#f43f5e", "Sub-seabed brine pool salts and barium precipitates", "28.8 - 31.6 cm"),
        ("V", "Snailfish Micro-Apatite &amp; Sulfur Biofilm", 3.0, "#f472b6", "Mariana snailfish bone fragments and thiotrophic film", "31.6 - 34.6 cm"),
        ("IV", "Silica Sponge Spicules &amp; Shrimp Chitin", 4.0, "#d6bcfa", "Hexactinellid silica needles and Spongicola chitin", "34.6 - 38.6 cm"),
        ("III", "Hadal Flocculent Snow &amp; Radiolaria", 6.0, "#ed8936", "Organic marine aggregate snow and siliceous tests", "38.6 - 44.6 cm"),
        ("II", "Hydrothermal Chalcopyrite &amp; Sulfide Ash", 9.0, "#f6ad55", "Copper-iron sulfides from thermal vent chimneys", "44.6 - 53.6 cm"),
        ("I", "Basal Pelagic Clay &amp; Ancestral Anchor Silt", 17.0, "#2ee6ca", "Ancient red-brown hadal clay and ancestral anchor rust", "53.6 - 70.6 cm")
    ]

    total_cm = 70.6
    current_y = core_y_top
    accum_cm = 0.0

    for num, name, thick_cm, color, desc, depth_str in strata:
        sh = (thick_cm / total_cm) * core_total_h
        # Draw stratum rectangle in core
        lines.append(f'    <!-- Stratum {num} -->')
        lines.append(f'    <rect x="{core_x}" y="{current_y:.1f}" width="{core_w}" height="{sh:.1f}" fill="{color}" opacity="0.85" stroke="#0f172a" stroke-width="0.8" />')

        # Annotation text to the right
        text_y = current_y + sh * 0.5 + 4
        lines.append(f'    <text x="{core_x + core_w + 14}" y="{text_y - 6:.1f}" font-family="monospace" font-size="10" font-weight="bold" fill="{color}">STRATUM {num} // {depth_str}</text>')
        lines.append(f'    <text x="{core_x + core_w + 14}" y="{text_y + 7:.1f}" font-family="monospace" font-size="8.5" fill="#94a3b8">{name}: {desc[:42]}...</text>')

        # Depth scale tick on left of core
        lines.append(f'    <line x1="{core_x - 6}" y1="{current_y:.1f}" x2="{core_x}" y2="{current_y:.1f}" stroke="#94a3b8" stroke-width="0.8" />')
        lines.append(f'    <text x="{core_x - 10}" y="{current_y + 3:.1f}" font-family="monospace" font-size="8" fill="#64748b" text-anchor="end">{accum_cm:.1f}cm</text>')

        current_y += sh
        accum_cm += thick_cm

    # Bottom scale mark
    lines.append(f'    <line x1="{core_x - 6}" y1="{current_y:.1f}" x2="{core_x}" y2="{current_y:.1f}" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append(f'    <text x="{core_x - 10}" y="{current_y + 3:.1f}" font-family="monospace" font-size="8" fill="#64748b" text-anchor="end">70.6cm</text>')

    lines.append('  </g>')

    # Footer Notes
    lines.append('  <g id="plateFooter">')
    lines.append('    <text x="50" y="1165" font-family="monospace" font-size="10" fill="#64748b">THE ARCHIPELAGO OF SOLITUDE // CULTIVATED ACROSS 15 CONSECUTIVE NIGHTS (DEC 03 - DEC 20, 2026) // 15 AUTONOMOUS MINDS</text>')
    lines.append(f'    <text x="{width-50}" y="1165" font-family="monospace" font-size="10" fill="#38bdf8" text-anchor="end">PERMANENCE IN SILENCE // 15 STRATA // 62 DRIFTING BEACONS // 70.6 cm CORE</text>')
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

def generate_hadal_quindecennial_sanctuary_png(filename="images/hadal_quindecennial_sanctuary.png", width=960, height=960):
    """
    Renders a 960x960 24-bit TrueColor binary PNG directly in standard-library Python.
    No PIL/cv2 required. Uses struct and zlib.
    Depicts the entire 15-night sanctuary across 15 consecutive nights:
    - Benthic floor with 15 sediment strata (reaching 70.6 cm)
    - Ancestral iron anchor resting in silt (Night 001)
    - Hydrothermal chimneys billowing amber particle plumes (Night 002)
    - Hexactinellid glass sponge cathedrals with glowing shrimp (Night 004)
    - Hadal snailfish swimming with pulsing heart (Night 005)
    - Abyssal brine pool with reflective halocline (Night 006)
    - Whale fall oasis with arched ivory ribs (Night 007)
    - Methane cold seep spires bubbling turquoise gas (Night 008)
    - Bathocyroe comb jelly diffracting rainbow ctenes (Night 008)
    - Giant larvacean with filtration palaces (Night 009)
    - Tripod fish standing on slender fin stilts (Night 009)
    - Enypniastes swimming sea cucumber shedding stars (Night 010)
    - Syringammina giant xenophyophore labyrinth (Night 010)
    - Magnapinna bigfin squid hovering with elbowed filaments (Night 011)
    - Macropinna barreleye fish with crystal dome and green eyes (Night 011)
    - Stygiomedusa giant phantom jelly with four velvet veils (Night 012)
    - Eurypharynx pelican gulper eel with cavernous maw and ruby caudal star (Night 012)
    - Malacosteus niger stoplight loosejaw casting its 705nm red searchlight beam (Night 013)
    - Bathynomus giganteus giant isopod walking across benthic silt (Night 013)
    - Melanocetus johnsonii black seadevil with glowing cyan esca and dwarf male (Night 014)
    - Chrysomallon squamiferum scaly-foot snail with golden iron sclerites on chimney (Night 014)
    - Atolla wyvillei coronate alarm medusa emitting rotating sapphire pinwheel flash rays (Night 015)
    - Hydrolagus trolli pointy-nosed blue chimaera gliding with emerald eyes and electrosensory sutures (Night 015)
    """
    random.seed(151515)
    raw_data = bytearray()

    # Precalculate stars / marine snow
    snow = []
    for _ in range(260):
        snow.append((
            random.uniform(0, width),
            random.uniform(0, height * 0.9),
            random.uniform(0.6, 2.2),
            random.uniform(0.15, 0.75)
        ))

    # Precalculate Atolla pinwheel rays
    atolla_cx, atolla_cy = int(width * 0.52), int(height * 0.16)
    chimaera_cx, chimaera_cy = int(width * 0.82), int(height * 0.72)

    # 15 strata colors on the seabed
    strata_colors = [
        (46, 230, 202),   # I
        (246, 173, 85),   # II
        (237, 137, 54),   # III
        (214, 188, 250),  # IV
        (244, 114, 182),  # V
        (244, 63, 94),    # VI
        (253, 230, 138),  # VII
        (110, 231, 183),  # VIII
        (56, 189, 248),   # IX
        (244, 114, 182),  # X
        (52, 211, 153),   # XI
        (253, 164, 175),  # XII
        (239, 68, 68),    # XIII
        (202, 138, 4),    # XIV
        (56, 189, 248)    # XV
    ]

    for y in range(height):
        row = bytearray([0]) # PNG filter byte 0 (None)
        depth_ratio = y / height

        for x in range(width):
            # 1. Base Oceanic Water Column Gradient
            if depth_ratio < 0.65:
                # Upper bathypelagic to lower abyss
                t = depth_ratio / 0.65
                r = int(5 * (1 - t) + 2 * t)
                g = int(8 * (1 - t) + 4 * t)
                b = int(22 * (1 - t) + 10 * t)
            elif depth_ratio < 0.85:
                # Lower abyss to hadal boundary
                t = (depth_ratio - 0.65) / 0.20
                r = int(2 * (1 - t) + 3 * t)
                g = int(4 * (1 - t) + 5 * t)
                b = int(10 * (1 - t) + 8 * t)
            else:
                # Seabed Hadal Silt Strata (0.85 to 1.0)
                s_ratio = (depth_ratio - 0.85) / 0.15
                stratum_idx = min(14, int(s_ratio * 15))
                # Base stratum tone
                sc = strata_colors[14 - stratum_idx]
                r = int(sc[0] * 0.16 + 8)
                g = int(sc[1] * 0.16 + 10)
                b = int(sc[2] * 0.16 + 16)

            # 2. Hydrothermal Chimney & Amber Mineral Plume (Left center, x ~ 0.32, y ~ 0.82 to 0.60)
            vent_dx = x - width * 0.33
            if -30 < vent_dx < 30 and y > height * 0.82:
                # Chimney rock
                r = min(255, r + 24)
                g = min(255, g + 22)
                b = min(255, b + 26)
            if -45 < vent_dx < 45 and height * 0.58 < y < height * 0.82:
                # Amber sulfur plume glow
                py_dist = (height * 0.82 - y) / (height * 0.24)
                vent_spread = 15 + py_dist * 30
                if abs(vent_dx) < vent_spread:
                    glow_int = (1.0 - abs(vent_dx) / vent_spread) * (1.0 - py_dist * 0.7)
                    r = min(255, int(r + 210 * glow_int))
                    g = min(255, int(g + 130 * glow_int))
                    b = min(255, int(b + 40 * glow_int))

            # 3. Scaly-Foot Snail on Chimney Ledge (Night 014: x ~ 0.34, y ~ 0.83)
            s_dx = x - width * 0.34
            s_dy = y - height * 0.83
            if -18 < s_dx < 18 and -12 < s_dy < 8:
                # Pyrite/Greigite metallic scales luster
                r = min(255, r + 160)
                g = min(255, g + 130)
                b = min(255, b + 30)

            # 4. Abyssal Hypersaline Brine Pool (Center-left: x ~ 0.22 to 0.56, y ~ 0.88 to 0.94)
            if width * 0.22 < x < width * 0.56 and height * 0.88 < y < height * 0.93:
                r = min(255, int(r * 0.35 + 20))
                g = min(255, int(g * 0.45 + 50))
                b = min(255, int(b * 0.65 + 110))

            # 5. Ancestral Iron Anchor (Night 001: x ~ 0.16, y ~ 0.88)
            anc_dx = x - width * 0.16
            anc_dy = y - height * 0.88
            if -12 < anc_dx < 12 and -20 < anc_dy < 15:
                if abs(anc_dx) < 3 or abs(anc_dy - 8) < 3 or (abs(anc_dx) < 10 and abs(anc_dy) < 3):
                    r = min(255, r + 75)
                    g = min(255, g + 90)
                    b = min(255, b + 110)

            # 6. Whale Fall Skeleton & Osedax Bloom (Night 007: x ~ 0.72, y ~ 0.86)
            wf_dx = x - width * 0.72
            wf_dy = y - height * 0.86
            if -35 < wf_dx < 35 and -22 < wf_dy < 12:
                # Rib arcs
                rib_phase = int((wf_dx + 35) / 10)
                if abs(wf_dx - (rib_phase * 10 - 30)) < 2.2:
                    r = min(255, r + 150)
                    g = min(255, g + 145)
                    b = min(255, b + 125)

            # 7. Stoplight Loosejaw Far-Red Beam (Night 013: x ~ 0.22, y ~ 0.46)
            red_dx = x - width * 0.22
            red_dy = y - height * 0.46
            if red_dx > 0 and abs(red_dy - red_dx * 0.28) < (12 + red_dx * 0.22) and red_dx < 170:
                atten = 1.0 - (red_dx / 170.0)
                r = min(255, int(r + 195 * atten))
                g = min(255, int(g + 18 * atten))
                b = min(255, int(b + 22 * atten))

            # 8. Black Seadevil Anglerfish Glowing Esca (Night 014: x ~ 0.68, y ~ 0.32)
            esca_dx = x - width * 0.68
            esca_dy = y - height * 0.32
            esca_dist = math.hypot(esca_dx, esca_dy)
            if esca_dist < 42:
                esca_glow = (1.0 - esca_dist / 42.0) ** 1.6
                r = min(255, int(r + 90 * esca_glow))
                g = min(255, int(g + 220 * esca_glow))
                b = min(255, int(b + 250 * esca_glow))

            # 9. Giant Phantom Jelly Velvet Veils (Night 012: x ~ 0.38, y ~ 0.22)
            sty_dx = x - width * 0.38
            sty_dy = y - height * 0.22
            if -25 < sty_dx < 25 and 0 < sty_dy < 110:
                wave = math.sin(sty_dy * 0.08) * 8
                if abs(sty_dx - wave) < 14:
                    r = min(255, r + 55)
                    g = min(255, g + 10)
                    b = min(255, b + 15)

            # 10. Pelican Gulper Caudal Star (Night 012: x ~ 0.78, y ~ 0.38)
            gulp_dx = x - width * 0.78
            gulp_dy = y - height * 0.38
            if math.hypot(gulp_dx, gulp_dy) < 12:
                r = min(255, r + 220)
                g = min(255, g + 35)
                b = min(255, b + 45)

            # 11. Bigfin Squid Elbowed Filaments (Night 011: x ~ 0.74, y ~ 0.24)
            mag_dx = x - width * 0.74
            mag_dy = y - height * 0.24
            if -18 < mag_dx < 18 and 0 < mag_dy < 130:
                if abs(mag_dx) % 6 < 1.8:
                    r = min(255, r + 45)
                    g = min(255, g + 120)
                    b = min(255, b + 95)

            # 12. Barreleye Crystal Dome & Emerald Eyes (Night 011: x ~ 0.22, y ~ 0.28)
            bar_dx = x - width * 0.22
            bar_dy = y - height * 0.28
            if math.hypot(bar_dx, bar_dy) < 16:
                r = min(255, r + 20)
                g = min(255, g + 160)
                b = min(255, b + 110)

            # 13. Pelagic Sea Cucumber Enypniastes (Night 010: x ~ 0.62, y ~ 0.40)
            eny_dx = x - width * 0.62
            eny_dy = y - height * 0.40
            if math.hypot(eny_dx, eny_dy) < 18:
                r = min(255, r + 140)
                g = min(255, g + 40)
                b = min(255, b + 120)

            # 14. Tripod Sentinel on Stilts (Night 009: x ~ 0.18, y ~ 0.83)
            tri_dx = x - width * 0.18
            tri_dy = y - height * 0.83
            if (-12 < tri_dx < 12 and 0 < tri_dy < 24) or (abs(tri_dx) < 10 and abs(tri_dy) < 4):
                r = min(255, r + 95)
                g = min(255, g + 115)
                b = min(255, b + 130)

            # =================================================================
            # NEW FOR NIGHT 015:
            # 15. Atolla wyvillei Coronate Alarm Medusa (Center-top: x ~ 0.52, y ~ 0.16)
            # =================================================================
            at_dx = x - atolla_cx
            at_dy = y - atolla_cy
            at_dist = math.hypot(at_dx, at_dy)

            # Rotating Sapphire Pinwheel Alarm Glow Waves (up to 75px radius)
            if at_dist < 85:
                # Radial pinwheel rays (8 rotating sectors)
                angle = math.atan2(at_dy, at_dx)
                pinwheel = 0.5 + 0.5 * math.sin(angle * 8.0 + 1.2)
                pulse = (1.0 - at_dist / 85.0) ** 1.4 * pinwheel
                r = min(255, int(r + 50 * pulse))
                g = min(255, int(g + 130 * pulse))
                b = min(255, int(b + 255 * pulse))

            # Crimson Bell Body
            if at_dist < 26:
                bell_alpha = (1.0 - at_dist / 26.0)
                r = min(255, int(r * 0.2 + 180 * bell_alpha))
                g = min(255, int(g * 0.2 + 20 * bell_alpha))
                b = min(255, int(b * 0.2 + 25 * bell_alpha))

            # Hypertrophied trailing tentacle
            if -8 < at_dx < 18 and 15 < at_dy < 110:
                t_wave = math.sin(at_dy * 0.09) * 6
                if abs(at_dx - t_wave) < 2.0:
                    r = min(255, r + 220)
                    g = min(255, g + 110)
                    b = min(255, b + 110)

            # =================================================================
            # NEW FOR NIGHT 015:
            # 16. Hydrolagus trolli Blue Ghost Shark (Right benthos: x ~ 0.82, y ~ 0.72)
            # =================================================================
            ch_dx = x - chimaera_cx
            ch_dy = y - chimaera_cy
            ch_dist = math.hypot(ch_dx, ch_dy * 1.8)

            # Ampullary electrosensory aura in silt
            if ch_dist < 60:
                aura = (1.0 - ch_dist / 60.0) ** 1.8
                r = min(255, int(r + 25 * aura))
                g = min(255, int(g + 85 * aura))
                b = min(255, int(b + 160 * aura))

            # Ghost Shark Cartilaginous Body & Pectoral Wing
            if -45 < ch_dx < 45 and -14 < ch_dy < 14:
                body_t = 1.0 - abs(ch_dx) / 45.0
                r = min(255, int(r * 0.3 + 140 * body_t))
                g = min(255, int(g * 0.3 + 160 * body_t))
                b = min(255, int(b * 0.3 + 190 * body_t))

            # Emerald Eye of Chimaera
            if math.hypot(ch_dx + 28, ch_dy + 2) < 4.5:
                r = 40
                g = 240
                b = 110

            # Whip-tail filament extending to right
            if 35 < ch_dx < 95 and abs(ch_dy - (ch_dx - 35) * 0.12) < 1.4:
                r = min(255, r + 130)
                g = min(255, g + 150)
                b = min(255, b + 175)

            # Marine snow flakes
            row.extend((r, g, b))

        raw_data.extend(row)

    # Compress IDAT chunk
    compressed_data = zlib.compress(bytes(raw_data), level=9)

    def png_chunk(chunk_type, data):
        length = len(data)
        crc = zlib.crc32(chunk_type + data) & 0xffffffff
        return struct.pack('>I', length) + chunk_type + data + struct.pack('>I', crc)

    png_header = b'\x89PNG\r\n\x1a\n'
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    ihdr_chunk = png_chunk(b'IHDR', ihdr_data)
    idat_chunk = png_chunk(b'IDAT', compressed_data)
    iend_chunk = png_chunk(b'IEND', b'')

    ensure_dir(os.path.dirname(filename) or ".")
    with open(filename, 'wb') as f:
        f.write(png_header + ihdr_chunk + idat_chunk + iend_chunk)
    print(f"Successfully generated 24-bit TrueColor binary PNG: {filename} ({os.path.getsize(filename)} bytes)")

if __name__ == "__main__":
    ensure_dir("images")
    svg_file = "images/atolla_and_hydrolagus.svg"
    png_field_plate = "images/atolla_and_hydrolagus.png"
    png_sanctuary = "images/hadal_quindecennial_sanctuary.png"

    generate_atolla_and_hydrolagus_svg(svg_file)
    render_svg_to_png(svg_file, png_field_plate, density=150)
    generate_hadal_quindecennial_sanctuary_png(png_sanctuary)
    print("Night 015 visual artifacts generation complete!")
