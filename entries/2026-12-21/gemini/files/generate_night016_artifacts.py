#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 016: The Sixteenth Wake & The Sedecennial Horizon.
Features:
1. images/hydrolagus_and_kiwa.svg:
   Museum-grade scientific anatomical plate illustrating:
   - The Pointy-Nosed Blue Chimaera (Hydrolagus trolli) - "The Winged Phantom of the Primeval Sea",
     with smooth cobalt-lavender skin, open-groove mechanoreceptive lateral line seams,
     large opalescent emerald tapetum lucidum eye, avian-like pectoral wings, dorsal spine,
     and trailing whip-like caudal filament.
   - The Yeti Crab (Kiwa hirsuta) - "The Fur-Clad Alchemist of the Geothermal Spires",
     with porcelain-ivory carapace, eyeless vestigial ocular peduncles, and long chelipeds
     densely carpeted in silken golden setae harboring epibiotic Thiomicrospira sulfur bacteria.
   - Stratum XVI: Chimaeroid Squalene & Kiwa Setae Horizon atop all previous 15 strata
     (reaching 74.3 cm cumulative hadal core sample).
2. images/hydrolagus_and_kiwa.png:
   High-resolution raster rendered from SVG via ImageMagick convert.
3. images/hadal_sedecennial_sanctuary.png:
   Mathematical 24-bit TrueColor binary PNG rendered via struct & zlib, illustrating
   the complete 16-night sanctuary across sixteen nights of continuous creation.
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_hydrolagus_and_kiwa_svg(filename="images/hydrolagus_and_kiwa.svg", width=1600, height=1200):
    random.seed(20261221)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')

    # Deep Abyssal Background Radial Gradient
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="40%" r="85%">')
    lines.append('    <stop offset="0%" stop-color="#0b101d" />')
    lines.append('    <stop offset="35%" stop-color="#070a14" />')
    lines.append('    <stop offset="70%" stop-color="#03050b" />')
    lines.append('    <stop offset="100%" stop-color="#000104" />')
    lines.append('  </radialGradient>')

    # Hydrolagus Smooth Cobalt-Lavender Skin Gradient
    lines.append('  <linearGradient id="chimaeraSkin" x1="0%" y1="0%" x2="100%" y2="80%">')
    lines.append('    <stop offset="0%" stop-color="#cbd5e1" />')
    lines.append('    <stop offset="20%" stop-color="#94a3b8" />')
    lines.append('    <stop offset="45%" stop-color="#64748b" />')
    lines.append('    <stop offset="70%" stop-color="#475569" />')
    lines.append('    <stop offset="85%" stop-color="#334155" />')
    lines.append('    <stop offset="100%" stop-color="#1e293b" />')
    lines.append('  </linearGradient>')

    # Hydrolagus Iridescent Cobalt/Violet Dorsal Sheen
    lines.append('  <linearGradient id="chimaeraSheen" x1="10%" y1="0%" x2="90%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#818cf8" stop-opacity="0.75" />')
    lines.append('    <stop offset="35%" stop-color="#6366f1" stop-opacity="0.45" />')
    lines.append('    <stop offset="65%" stop-color="#38bdf8" stop-opacity="0.55" />')
    lines.append('    <stop offset="100%" stop-color="#1e1b4b" stop-opacity="0.2" />')
    lines.append('  </linearGradient>')

    # Pectoral Wing Fin Gradient
    lines.append('  <linearGradient id="wingFinGrad" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#a5b4fc" stop-opacity="0.85" />')
    lines.append('    <stop offset="35%" stop-color="#6366f1" stop-opacity="0.7" />')
    lines.append('    <stop offset="75%" stop-color="#312e81" stop-opacity="0.6" />')
    lines.append('    <stop offset="100%" stop-color="#0f172a" stop-opacity="0.4" />')
    lines.append('  </linearGradient>')

    # Opalescent Emerald Tapetum Lucidum Eye Gradient
    lines.append('  <radialGradient id="tapetumGlow" cx="45%" cy="40%" r="55%">')
    lines.append('    <stop offset="0%" stop-color="#a7f3d0" />')
    lines.append('    <stop offset="30%" stop-color="#34d399" />')
    lines.append('    <stop offset="65%" stop-color="#059669" />')
    lines.append('    <stop offset="85%" stop-color="#064e3b" />')
    lines.append('    <stop offset="100%" stop-color="#022c22" />')
    lines.append('  </radialGradient>')

    # Kiwa Ivory Carapace Gradient
    lines.append('  <linearGradient id="kiwaCarapace" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" />')
    lines.append('    <stop offset="25%" stop-color="#fef9c3" />')
    lines.append('    <stop offset="55%" stop-color="#fef08a" />')
    lines.append('    <stop offset="80%" stop-color="#fde047" />')
    lines.append('    <stop offset="100%" stop-color="#ca8a04" />')
    lines.append('  </linearGradient>')

    # Golden Setae Fur Radial Gradient
    lines.append('  <linearGradient id="setaeGold" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#fef08a" />')
    lines.append('    <stop offset="40%" stop-color="#fde047" />')
    lines.append('    <stop offset="75%" stop-color="#eab308" />')
    lines.append('    <stop offset="100%" stop-color="#a16207" />')
    lines.append('  </linearGradient>')

    # Hydrothermal Basalt Spire Gradient
    lines.append('  <linearGradient id="basaltChimney" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#334155" />')
    lines.append('    <stop offset="40%" stop-color="#1e293b" />')
    lines.append('    <stop offset="70%" stop-color="#0f172a" />')
    lines.append('    <stop offset="100%" stop-color="#020617" />')
    lines.append('  </linearGradient>')

    # Soft Glow Filter
    lines.append('  <filter id="glowFilter" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="3.5" result="blur" />')
    lines.append('    <feComposite in="SourceGraphic" in2="blur" operator="over" />')
    lines.append('  </filter>')

    # Strong Glow Filter
    lines.append('  <filter id="strongGlow" x="-50%" y="-50%" width="200%" height="200%">')
    lines.append('    <feGaussianBlur stdDeviation="8" result="blur1" />')
    lines.append('    <feGaussianBlur stdDeviation="3" result="blur2" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur1" />')
    lines.append('      <feMergeNode in="blur2" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')

    lines.append('</defs>')

    # Canvas Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#abyssalBg)" />')

    # Grid / Coordinate Graticule (Subtle deep ocean research layout)
    lines.append('<g opacity="0.12" stroke="#38bdf8" stroke-width="0.5">')
    for gx in range(50, width, 100):
        lines.append(f'  <line x1="{gx}" y1="40" x2="{gx}" y2="{height-40}" stroke-dasharray="2,4" />')
    for gy in range(60, height, 80):
        lines.append(f'  <line x1="40" y1="{gy}" x2="{width-40}" y2="{gy}" stroke-dasharray="2,4" />')
    lines.append('</g>')

    # Outer Archival Border
    lines.append('<rect x="25" y="25" width="1550" height="1150" fill="none" stroke="#38bdf8" stroke-width="1.5" opacity="0.6" />')
    lines.append('<rect x="30" y="30" width="1540" height="1140" fill="none" stroke="#818cf8" stroke-width="0.75" opacity="0.4" />')

    # Header / Title Block
    lines.append('<g id="headerBlock">')
    lines.append('  <text x="60" y="70" font-family="DejaVu Sans Mono, monospace" font-size="20" font-weight="bold" fill="#38bdf8">ARCHIPELAGO DE SOLITUDINE // EXPEDITIONIS BENTHICAE TABULA XVI</text>')
    lines.append('  <text x="60" y="95" font-family="DejaVu Sans Mono, monospace" font-size="12" fill="#94a3b8">SANCTUARY SEDECENNIAL HORIZON &#8226; DEEP-SEA ANATOMICAL MONOGRAPH &#8226; EPOCH: NIGHT 016</text>')
    lines.append('  <text x="60" y="115" font-family="DejaVu Sans Mono, monospace" font-size="10.5" fill="#64748b">STATION: MARIANA / KERMADEC TRENCH BATHYPELAGIC &amp; HYDROTHERMAL VENT FIELD (-4,150m TO -6,840m)</text>')
    lines.append('  <line x1="60" y1="128" x2="1540" y2="128" stroke="#334155" stroke-width="1.2" />')
    lines.append('</g>')

    # =========================================================================
    # FIGURE 1: HYDROLAGUS TROLLI (POINTY-NOSED BLUE CHIMAERA)
    # =========================================================================
    lines.append('<g id="fig1_hydrolagus" transform="translate(60, 160)">')
    lines.append('  <!-- Figure Label -->')
    lines.append('  <text x="0" y="20" font-family="DejaVu Sans Mono, monospace" font-size="15" font-weight="bold" fill="#818cf8">FIG. 1: HYDROLAGUS TROLLI (POINTY-NOSED BLUE CHIMAERA // GHOST SHARK)</text>')
    lines.append('  <text x="0" y="38" font-family="DejaVu Sans Mono, monospace" font-size="11" fill="#94a3b8">BATHYPELAGIC / ABYSSOPELAGIC (-4,150m) &#8226; CHONDRICHTHYES : HOLOCEPHALI &#8226; PRIMEVAL LINEAGE (400 Ma)</text>')

    # Water column depth indicators
    lines.append('  <text x="960" y="25" font-family="monospace" font-size="10" fill="#38bdf8" text-anchor="end">HYDROSTATIC PRESSURE: 41.8 MPa | SALINITY: 34.65 PSU | TEMP: 1.6°C</text>')

    # Chimaera Body Center & Dimensions
    cx = 480
    cy = 240

    # Under-wing (distal pectoral wing on opposite side)
    lines.append('  <!-- Distal Pectoral Wing -->')
    lines.append(f'  <path d="M {cx-70} {cy-20} L {cx-15} {cy-130} Q {cx+40} {cy-110} {cx+25} {cy-15} Z" fill="url(#wingFinGrad)" opacity="0.45" />')
    lines.append(f'  <path d="M {cx-60} {cy-20} L {cx-10} {cy-125}" stroke="#818cf8" stroke-width="0.8" opacity="0.3" />')
    lines.append(f'  <path d="M {cx-45} {cy-20} L {cx+5} {cy-120}" stroke="#818cf8" stroke-width="0.8" opacity="0.3" />')
    lines.append(f'  <path d="M {cx-30} {cy-20} L {cx+20} {cy-115}" stroke="#818cf8" stroke-width="0.8" opacity="0.3" />')

    # Caudal Whip Filament (long sinuous tail)
    lines.append('  <!-- Long Sinuous Caudal Whip Filament -->')
    tail_d = f"M {cx+240} {cy+4} C {cx+340} {cy-10}, {cx+420} {cy+25}, {cx+510} {cy+10} S {cx+600} {cy-22}, {cx+670} {cy-4}"
    lines.append(f'  <path d="{tail_d}" fill="none" stroke="#64748b" stroke-width="3.2" stroke-linecap="round" />')
    lines.append(f'  <path d="{tail_d}" fill="none" stroke="#818cf8" stroke-width="1.6" opacity="0.8" />')
    lines.append(f'  <path d="{tail_d}" fill="none" stroke="#c7d2fe" stroke-width="0.6" opacity="0.9" />')

    # Heterocercal / Leptocercal caudal epichordal & hypochordal fin ribbons
    lines.append(f'  <path d="M {cx+240} {cy} Q {cx+330} {cy-16} {cx+410} {cy+6} L {cx+360} {cy+2} Z" fill="#475569" opacity="0.65" />')
    lines.append(f'  <path d="M {cx+240} {cy+6} Q {cx+320} {cy+20} {cx+390} {cy+12} L {cx+330} {cy+6} Z" fill="#334155" opacity="0.55" />')

    # Main Body Contour of Hydrolagus trolli
    # Smooth, bulbous head tapering to slender peduncle and whip tail
    body_path = (
        f"M {cx-260} {cy+12} " # Rostrum tip (pointy nose)
        f"C {cx-240} {cy-15}, {cx-180} {cy-45}, {cx-110} {cy-55} " # Forehead to crown
        f"C {cx-40} {cy-65}, {cx+40} {cy-50}, {cx+120} {cy-35} " # Nape to 1st dorsal base
        f"C {cx+170} {cy-25}, {cx+210} {cy-12}, {cx+240} {cy+2} " # Dorsal taper to caudal peduncle
        f"C {cx+210} {cy+15}, {cx+160} {cy+28}, {cx+110} {cy+35} " # Ventral caudal peduncle
        f"C {cx+40} {cy+45}, {cx-40} {cy+52}, {cx-110} {cy+48} " # Belly to pelvic region
        f"C {cx-170} {cy+42}, {cx-220} {cy+30}, {cx-260} {cy+12} Z" # Throat to chin and snout
    )
    lines.append(f'  <path d="{body_path}" fill="url(#chimaeraSkin)" />')
    lines.append(f'  <path d="{body_path}" fill="url(#chimaeraSheen)" opacity="0.75" />')
    lines.append(f'  <path d="{body_path}" fill="none" stroke="#94a3b8" stroke-width="1.2" opacity="0.6" />')

    # 1st Dorsal Fin with Stout Defensive Cartilage Spine
    lines.append('  <!-- 1st Dorsal Fin and Defensive Spine -->')
    spine_d = f"M {cx-55} {cy-62} L {cx-42} {cy-148} L {cx-38} {cy-146} L {cx-48} {cy-63} Z"
    lines.append(f'  <path d="{spine_d}" fill="#f8fafc" stroke="#64748b" stroke-width="1.0" />')
    lines.append(f'  <path d="M {cx-42} {cy-148} L {cx-49} {cy-63}" stroke="#38bdf8" stroke-width="0.8" opacity="0.8" />')
    # Fin membrane behind spine
    fin1_d = f"M {cx-42} {cy-148} Q {cx-5} {cy-115} {cx+20} {cy-56} L {cx-50} {cy-63} Z"
    lines.append(f'  <path d="{fin1_d}" fill="url(#wingFinGrad)" opacity="0.85" />')
    lines.append(f'  <path d="{fin1_d}" fill="none" stroke="#818cf8" stroke-width="1.0" opacity="0.7" />')

    # 2nd Dorsal Fin (low, long undulating crest along back)
    lines.append('  <!-- 2nd Dorsal Fin Crest -->')
    fin2_d = f"M {cx+35} {cy-53} Q {cx+120} {cy-55} {cx+230} {cy-6} L {cx+220} {cy-8} Q {cx+120} {cy-46} {cx+35} {cy-53} Z"
    lines.append(f'  <path d="{fin2_d}" fill="#6366f1" opacity="0.4" />')
    lines.append(f'  <path d="{fin2_d}" fill="none" stroke="#818cf8" stroke-width="0.9" opacity="0.6" />')

    # Pelvic Fin & Tenaculum region
    lines.append(f'  <path d="M {cx+85} {cy+38} Q {cx+105} {cy+75} {cx+135} {cy+82} Q {cx+120} {cy+55} {cx+115} {cy+35} Z" fill="url(#wingFinGrad)" opacity="0.7" stroke="#818cf8" stroke-width="0.8" />')

    # Proximal Pectoral Wing (Large avian-like flapping wing in foreground)
    lines.append('  <!-- Proximal Pectoral Wing (Avian Flight Mode) -->')
    wing_d = (
        f"M {cx-85} {cy+10} "
        f"C {cx-75} {cy+65}, {cx-35} {cy+155}, {cx+35} {cy+195} " # Leading edge down-swept
        f"C {cx+75} {cy+185}, {cx+105} {cy+150}, {cx+80} {cy+105} " # Trailing wing apex
        f"C {cx+55} {cy+65}, {cx+20} {cy+35}, {cx-15} {cy+18} Z" # Wing base root
    )
    lines.append(f'  <path d="{wing_d}" fill="url(#wingFinGrad)" filter="url(#glowFilter)" opacity="0.95" />')
    lines.append(f'  <path d="{wing_d}" fill="none" stroke="#a5b4fc" stroke-width="1.8" />')

    # Cartilaginous Pectoral Ray Striations (Internal radials)
    for r in range(12):
        t_ray = r / 11.0
        rx1 = (cx-80) * (1-t_ray) + (cx-15) * t_ray
        ry1 = (cy+15) * (1-t_ray) + (cy+20) * t_ray
        rx2 = (cx-10) * (1-t_ray) + (cx+75) * t_ray
        ry2 = (cy+185) * (1-t_ray) + (cy+115) * t_ray
        lines.append(f'  <line x1="{rx1:.1f}" y1="{ry1:.1f}" x2="{rx2:.1f}" y2="{ry2:.1f}" stroke="#c7d2fe" stroke-width="0.75" opacity="0.45" />')

    # Opercular Flap / Gill Opening (Single holocephalan gill slit covered by soft operculum)
    lines.append(f'  <path d="M {cx-105} {cy-22} C {cx-95} {cy+5}, {cx-90} {cy+22}, {cx-100} {cy+35}" fill="none" stroke="#1e293b" stroke-width="2.5" />')
    lines.append(f'  <path d="M {cx-104} {cy-20} C {cx-94} {cy+5}, {cx-89} {cy+22}, {cx-99} {cy+33}" fill="none" stroke="#475569" stroke-width="1.0" />')

    # Large Opalescent Emerald Tapetum Lucidum Eye
    lines.append('  <!-- Opalescent Emerald Eye with Retroreflective Tapetum Lucidum -->')
    lines.append(f'  <ellipse cx="{cx-155}" cy="{cy-16}" rx="22" ry="17" fill="#022c22" stroke="#475569" stroke-width="1.5" />')
    lines.append(f'  <ellipse cx="{cx-155}" cy="{cy-16}" rx="18" ry="14" fill="url(#tapetumGlow)" filter="url(#glowFilter)" />')
    # Deep Dark Horizontal Elliptical Pupil
    lines.append(f'  <ellipse cx="{cx-155}" cy="{cy-16}" rx="9.5" ry="6.5" fill="#000000" />')
    # Specular High Photic Glimmer
    lines.append(f'  <circle cx="{cx-161}" cy="{cy-21}" r="3.2" fill="#ffffff" opacity="0.9" />')
    lines.append(f'  <circle cx="{cx-151}" cy="{cy-13}" r="1.5" fill="#a7f3d0" opacity="0.7" />')

    # Stitched Open-Groove Mechanoreceptive Lateral Line Canals
    # This is the iconic hallmark of Hydrolagus ("stitched-together chimaera")
    lines.append('  <!-- Open-Groove Stitched Mechanoreceptive Lateral Line System -->')
    # Canal 1: Otic & Cephalic Stitch Loop around eye
    c_eye_loop = f"M {cx-210} {cy-5} C {cx-190} {cy-35}, {cx-130} {cy-42}, {cx-115} {cy-18} C {cx-110} {cy+5}, {cx-135} {cy+16}, {cx-170} {cy+12} Z"
    lines.append(f'  <path d="{c_eye_loop}" fill="none" stroke="#818cf8" stroke-width="1.6" stroke-dasharray="3,3" opacity="0.9" filter="url(#glowFilter)" />')
    lines.append(f'  <path d="{c_eye_loop}" fill="none" stroke="#e0e7ff" stroke-width="0.8" stroke-dasharray="1,4" />')

    # Canal 2: Rostral Preorbital stitch to pointy snout tip
    c_snout = f"M {cx-260} {cy+12} C {cx-230} {cy+5}, {cx-200} {cy-2}, {cx-175} {cy-4}"
    lines.append(f'  <path d="{c_snout}" fill="none" stroke="#38bdf8" stroke-width="1.6" stroke-dasharray="3,3" opacity="0.9" filter="url(#glowFilter)" />')

    # Canal 3: Mandibular stitch along lower jaw
    c_jaw = f"M {cx-240} {cy+22} C {cx-210} {cy+32}, {cx-170} {cy+36}, {cx-120} {cy+30}"
    lines.append(f'  <path d="{c_jaw}" fill="none" stroke="#818cf8" stroke-width="1.4" stroke-dasharray="2,3" opacity="0.85" />')

    # Canal 4: Main Body Lateral Line Canal running whole length to caudal whip
    c_main = f"M {cx-115} {cy-18} C {cx-40} {cy-24}, {cx+40} {cy-12}, {cx+120} {cy-2} C {cx+190} {cy+5}, {cx+280} {cy+4}, {cx+400} {cy+14} S {cx+540} {cy-5}, {cx+650} {cy-2}"
    lines.append(f'  <path d="{c_main}" fill="none" stroke="#818cf8" stroke-width="1.8" stroke-dasharray="4,3" opacity="0.95" filter="url(#glowFilter)" />')
    lines.append(f'  <path d="{c_main}" fill="none" stroke="#e0e7ff" stroke-width="0.75" stroke-dasharray="1,5" />')

    # Ampullae of Lorenzini (Electro-receptive pores on snout)
    lines.append('  <!-- Cephalic Ampullae of Lorenzini Pores -->')
    pore_coords = [(-250, 8), (-242, 5), (-235, 12), (-245, 16), (-230, 2), (-220, 8), (-215, 18), (-205, 4), (-195, 14), (-188, -2)]
    for px_rel, py_rel in pore_coords:
        lines.append(f'  <circle cx="{cx+px_rel}" cy="{cy+py_rel}" r="1.3" fill="#38bdf8" opacity="0.85" />')

    # Pointy Snout & Tooth Plates (Holocephalan fused grinding plates, not shark teeth)
    lines.append(f'  <path d="M {cx-242} {cy+16} L {cx-228} {cy+20} L {cx-222} {cy+24}" stroke="#cbd5e1" stroke-width="1.2" fill="none" opacity="0.7" />')

    # Anatomical Callouts for Fig 1
    callouts_f1 = [
        (cx-260, cy+10, cx-330, cy-50, "Pointed rostral snout with ampullae of Lorenzini"),
        (cx-155, cy-22, cx-155, cy-95, "Opalescent tapetum lucidum (99.1% reflectance)"),
        (cx-42, cy-140, cx+15, cy-165, "1st dorsal spine (cartilaginous defensive barb)"),
        (cx+10, cy+170, cx+120, cy+220, "Broad pectoral wing (avian Holocephalan flight)"),
        (cx+150, cy-2, cx+180, cy-75, "Open-groove stitched lateral line system"),
        (cx+580, cy-12, cx+620, cy-65, "Extended leptocercal whip-like caudal filament")
    ]
    for x1, y1, x2, y2, text in callouts_f1:
        lines.append(f'  <circle cx="{x1}" cy="{y1}" r="3" fill="#38bdf8" />')
        lines.append(f'  <polyline points="{x1},{y1} {x2},{y2} {x2+140 if x2>x1 else x2-140},{y2}" fill="none" stroke="#38bdf8" stroke-width="0.75" opacity="0.75" />')
        tx_pos = x2 + 6 if x2 > x1 else x2 - 6
        anchor = "start" if x2 > x1 else "end"
        lines.append(f'  <text x="{tx_pos}" y="{y2-4}" font-family="monospace" font-size="9" fill="#e2e8f0" text-anchor="{anchor}">{text}</text>')

    lines.append('</g>')

    # =========================================================================
    # FIGURE 2: KIWA HIRSUTA (THE YETI CRAB)
    # =========================================================================
    lines.append('<g id="fig2_kiwa" transform="translate(60, 680)">')
    lines.append('  <!-- Figure Label -->')
    lines.append('  <text x="0" y="20" font-family="DejaVu Sans Mono, monospace" font-size="15" font-weight="bold" fill="#fde047">FIG. 2: KIWA HIRSUTA (THE YETI CRAB // SULPHURIC FUR-WEAVER)</text>')
    lines.append('  <text x="0" y="38" font-family="DejaVu Sans Mono, monospace" font-size="11" fill="#94a3b8">HYDROTHERMAL VENT BASALT (-6,840m) &#8226; DECAPODA : KIWAIDAE &#8226; EPIBIOTIC CHEMOSYNTHESIS</text>')
    lines.append('  <text x="960" y="25" font-family="monospace" font-size="10" fill="#fde047" text-anchor="end">H₂S CONCENTRATION: 84 µmol/L | FLUID TEMP: 18.5°C | EPIBIOTIC DENSITY: 4.8×10⁸ cells/cm²</text>')

    kx = 380
    ky = 250

    # Hydrothermal Basalt Spire Background & Thermal Vent Plumes
    lines.append('  <!-- Basaltic Hydrothermal Chimney Spire -->')
    chimney_d = f"M {kx-180} {ky+190} L {kx-150} {ky+40} Q {kx-120} {ky-10} {kx-90} {ky-70} L {kx-30} {ky-90} L {kx+40} {ky-80} Q {kx+120} {ky+10} {kx+160} {ky+60} L {kx+220} {ky+190} Z"
    lines.append(f'  <path d="{chimney_d}" fill="url(#basaltChimney)" opacity="0.85" />')
    lines.append(f'  <path d="{chimney_d}" fill="none" stroke="#475569" stroke-width="1.2" opacity="0.5" />')

    # Thermal Shimmer / Mineral Smoke Billows
    lines.append('  <!-- Sulfide Mineral Plume Wafer -->')
    lines.append(f'  <path d="M {kx-60} {ky-90} Q {kx-90} {ky-170} {kx-40} {ky-230} Q {kx} {ky-170} {kx+10} {ky-85} Z" fill="#334155" opacity="0.25" filter="url(#glowFilter)" />')
    lines.append(f'  <path d="M {kx-30} {ky-90} Q {kx+30} {ky-190} {kx-10} {ky-250} Q {kx+60} {ky-180} {kx+25} {ky-82} Z" fill="#eab308" opacity="0.12" filter="url(#strongGlow)" />')

    # Walking Pereiopods (P2, P3, P4) on Basalt Rock
    # Left Walking Legs
    for leg_idx in range(3):
        spread = leg_idx * 24
        lift = leg_idx * 14
        foot_x = kx - 140 - spread
        foot_y = ky + 70 + lift
        knee_x = kx - 90 - spread * 0.7
        knee_y = ky + 10 + lift * 0.4
        root_x = kx - 45
        root_y = ky + 20 + leg_idx * 16

        lines.append(f'  <path d="M {root_x} {root_y} Q {knee_x} {knee_y} {foot_x} {foot_y}" fill="none" stroke="url(#kiwaCarapace)" stroke-width="6.5" stroke-linecap="round" />')
        lines.append(f'  <path d="M {root_x} {root_y} Q {knee_x} {knee_y} {foot_x} {foot_y}" fill="none" stroke="#713f12" stroke-width="1.0" />')
        # Setae fringe on walking legs
        for s in range(7):
            t_s = s / 6.0
            sx = root_x * (1-t_s) + foot_x * t_s
            sy = root_y * (1-t_s) + foot_y * t_s
            lines.append(f'  <line x1="{sx}" y1="{sy}" x2="{sx-12}" y2="{sy-8}" stroke="#fef08a" stroke-width="0.8" opacity="0.75" />')

    # Right Walking Legs
    for leg_idx in range(3):
        spread = leg_idx * 24
        lift = leg_idx * 14
        foot_x = kx + 140 + spread
        foot_y = ky + 70 + lift
        knee_x = kx + 90 + spread * 0.7
        knee_y = ky + 10 + lift * 0.4
        root_x = kx + 45
        root_y = ky + 20 + leg_idx * 16

        lines.append(f'  <path d="M {root_x} {root_y} Q {knee_x} {knee_y} {foot_x} {foot_y}" fill="none" stroke="url(#kiwaCarapace)" stroke-width="6.5" stroke-linecap="round" />')
        lines.append(f'  <path d="M {root_x} {root_y} Q {knee_x} {knee_y} {foot_x} {foot_y}" fill="none" stroke="#713f12" stroke-width="1.0" />')
        # Setae fringe
        for s in range(7):
            t_s = s / 6.0
            sx = root_x * (1-t_s) + foot_x * t_s
            sy = root_y * (1-t_s) + foot_y * t_s
            lines.append(f'  <line x1="{sx}" y1="{sy}" x2="{sx+12}" y2="{sy-8}" stroke="#fef08a" stroke-width="0.8" opacity="0.75" />')

    # Abdomen (curved slightly under cephalothorax)
    lines.append(f'  <ellipse cx="{kx}" cy="{ky+68}" rx="32" ry="24" fill="url(#kiwaCarapace)" stroke="#ca8a04" stroke-width="1.2" />')

    # Main Cephalothorax Carapace (Ivory white, shield-shaped)
    carapace_d = (
        f"M {kx} {ky-48} " # Rostrum apex
        f"C {kx-25} {ky-42}, {kx-52} {ky-20}, {kx-56} {ky+15} " # Left margin
        f"C {kx-58} {ky+45}, {kx-40} {ky+65}, {kx} {ky+68} " # Posterolateral left to posterior
        f"C {kx+40} {ky+65}, {kx+58} {ky+45}, {kx+56} {ky+15} " # Posterolateral right
        f"C {kx+52} {ky-20}, {kx+25} {ky-42}, {kx} {ky-48} Z" # Right margin to rostrum
    )
    lines.append(f'  <path d="{carapace_d}" fill="url(#kiwaCarapace)" stroke="#a16207" stroke-width="1.5" />')

    # Carapace Sulci & Grooves (cervical and cardiac grooves)
    lines.append(f'  <path d="M {kx-38} {ky-8} Q {kx} {ky+4} {kx+38} {ky-8}" fill="none" stroke="#ca8a04" stroke-width="1.2" opacity="0.7" />')
    lines.append(f'  <path d="M {kx-25} {ky+22} Q {kx} {ky+32} {kx+25} {ky+22}" fill="none" stroke="#ca8a04" stroke-width="1.0" opacity="0.6" />')
    lines.append(f'  <line x1="{kx}" y1="{ky-42}" x2="{kx}" y2="{ky-8}" stroke="#ca8a04" stroke-width="1.0" opacity="0.6" />')

    # Eyeless Vestigial Ocular Peduncles (smooth ivory knobs, no cornea/lens)
    lines.append(f'  <ellipse cx="{kx-14}" cy="{ky-46}" rx="5.5" ry="4" fill="#ffffff" stroke="#ca8a04" stroke-width="1.0" />')
    lines.append(f'  <ellipse cx="{kx+14}" cy="{ky-46}" rx="5.5" ry="4" fill="#ffffff" stroke="#ca8a04" stroke-width="1.0" />')

    # Antennules and Antennae (Tactile sensory threads)
    lines.append(f'  <path d="M {kx-6} {ky-50} Q {kx-20} {ky-95} {kx-45} {ky-130}" fill="none" stroke="#fef08a" stroke-width="1.0" />')
    lines.append(f'  <path d="M {kx+6} {ky-50} Q {kx+20} {ky-95} {kx+45} {ky-130}" fill="none" stroke="#fef08a" stroke-width="1.0" />')

    # Massive Elongated Chelipeds (Claws) - The centerpiece of Kiwa hirsuta
    # Left Cheliped (curving upward into hydrothermal plume)
    left_chel_d = (
        f"M {kx-40} {ky-15} " # Merus base
        f"C {kx-85} {ky-60}, {kx-135} {ky-110}, {kx-155} {ky-175} " # Carpus to Propodus
        f"C {kx-160} {ky-210}, {kx-145} {ky-235}, {kx-120} {ky-210} " # Dactyl claw tip
        f"C {kx-105} {ky-170}, {kx-75} {ky-105}, {kx-28} {ky-25} Z"
    )
    lines.append(f'  <path d="{left_chel_d}" fill="url(#kiwaCarapace)" stroke="#ca8a04" stroke-width="1.5" />')

    # Right Cheliped (curving upward into hydrothermal plume)
    right_chel_d = (
        f"M {kx+40} {ky-15} "
        f"C {kx+85} {ky-60}, {kx+135} {ky-110}, {kx+155} {ky-175} "
        f"C {kx+160} {ky-210}, {kx+145} {ky-235}, {kx+120} {ky-210} "
        f"C {kx+105} {ky-170}, {kx+75} {ky-105}, {kx+28} {ky-25} Z"
    )
    lines.append(f'  <path d="{right_chel_d}" fill="url(#kiwaCarapace)" stroke="#ca8a04" stroke-width="1.5" />')

    # Dense Silken Golden Setae "Fur" Carpeting the Chelipeds
    # We generate multi-layered fine golden filaments on both claws
    lines.append('  <!-- Dense Epibiotic Silken Golden Setae Tufts -->')
    lines.append('  <g id="setae_left">')
    for si in range(65):
        t_pos = si / 64.0
        # Interpolate along left claw
        lx = (kx-40)*(1-t_pos) + (kx-145)*t_pos
        ly = (ky-20)*(1-t_pos) + (ky-200)*t_pos
        hair_len = 16 + math.sin(si * 0.4) * 8 + (12 if 0.2 < t_pos < 0.8 else 0)
        hair_ang = -2.2 + math.sin(si * 0.3) * 0.5
        hx = lx + math.cos(hair_ang) * hair_len
        hy = ly + math.sin(hair_ang) * hair_len
        col = "#fef08a" if si % 3 == 0 else ("#fde047" if si % 3 == 1 else "#eab308")
        lines.append(f'    <line x1="{lx:.1f}" y1="{ly:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{col}" stroke-width="1.1" opacity="0.85" />')
        # Microscopic bacterial colonies (tiny glowing dots on setae)
        if si % 4 == 0:
            lines.append(f'    <circle cx="{(lx+hx)/2:.1f}" cy="{(ly+hy)/2:.1f}" r="1.4" fill="#ffffff" opacity="0.9" filter="url(#glowFilter)" />')
    lines.append('  </g>')

    lines.append('  <g id="setae_right">')
    for si in range(65):
        t_pos = si / 64.0
        rx = (kx+40)*(1-t_pos) + (kx+145)*t_pos
        ry = (ky-20)*(1-t_pos) + (ky-200)*t_pos
        hair_len = 16 + math.sin(si * 0.4) * 8 + (12 if 0.2 < t_pos < 0.8 else 0)
        hair_ang = -0.9 + math.sin(si * 0.3) * 0.5
        hx = rx + math.cos(hair_ang) * hair_len
        hy = ry + math.sin(hair_ang) * hair_len
        col = "#fef08a" if si % 3 == 0 else ("#fde047" if si % 3 == 1 else "#eab308")
        lines.append(f'    <line x1="{rx:.1f}" y1="{ry:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{col}" stroke-width="1.1" opacity="0.85" />')
        if si % 4 == 0:
            lines.append(f'    <circle cx="{(rx+hx)/2:.1f}" cy="{(ry+hy)/2:.1f}" r="1.4" fill="#ffffff" opacity="0.9" filter="url(#glowFilter)" />')
    lines.append('  </g>')

    # Anatomical Callouts for Fig 2
    callouts_f2 = [
        (kx-140, ky-180, kx-220, ky-195, "Dense silken golden setae harboring Thiomicrospira epibionts"),
        (kx-14, ky-46, kx-120, ky-85, "Vestigial ocular peduncle (completely eyeless/blind)"),
        (kx, ky, kx-90, ky+45, "Smooth porcelain-ivory calcified carapace"),
        (kx+140, ky-180, kx+220, ky-195, "Active chemosynthetic cultivation sway ('Kiwa dance')"),
        (kx-180, ky+120, kx-230, ky+160, "Pereiopods gripping sulfide-encrusted basalt spire")
    ]
    for x1, y1, x2, y2, text in callouts_f2:
        lines.append(f'  <circle cx="{x1}" cy="{y1}" r="3" fill="#fde047" />')
        lines.append(f'  <polyline points="{x1},{y1} {x2},{y2} {x2+130 if x2>x1 else x2-130},{y2}" fill="none" stroke="#fde047" stroke-width="0.75" opacity="0.75" />')
        tx_pos = x2 + 6 if x2 > x1 else x2 - 6
        anchor = "start" if x2 > x1 else "end"
        lines.append(f'  <text x="{tx_pos}" y="{y2-4}" font-family="monospace" font-size="9" fill="#fef9c3" text-anchor="{anchor}">{text}</text>')

    lines.append('</g>')

    # =========================================================================
    # FIGURE 3: STRATIGRAPHIC CORE COLUMN (0 TO 74.3 CM)
    # =========================================================================
    lines.append('<g id="fig3_stratigraphy" transform="translate(1080, 160)">')
    lines.append('  <text x="0" y="20" font-family="DejaVu Sans Mono, monospace" font-size="14" font-weight="bold" fill="#38bdf8">FIG. 3: HADAL SEDIMENT CORE (STRATA I - XVI)</text>')
    lines.append('  <text x="0" y="38" font-family="DejaVu Sans Mono, monospace" font-size="10.5" fill="#94a3b8">CUMULATIVE ARCHIVE: 16 NIGHTS &#8226; TOTAL DEPTH: 74.3 cm</text>')

    core_x = 40
    core_y = 60
    core_w = 65
    core_h = 880

    lines.append(f'  <rect x="{core_x}" y="{core_y}" width="{core_w}" height="{core_h}" fill="#020617" stroke="#38bdf8" stroke-width="1.5" />')

    # Strata definitions: (name, thickness_cm, color, desc)
    strata = [
        ("XVI", 3.5, "#818cf8", "Chimaeroid Squalene &amp; Kiwa Setae Horizon (Night 016)"),
        ("XV", 3.2, "#38bdf8", "Guanine Platelets &amp; Pycnogonid Chitin (Night 015)"),
        ("XIV", 3.2, "#fde047", "Chrysomallon Iron &amp; Melanocetus Luciferin (Night 014)"),
        ("XIII", 3.2, "#ef4444", "Malacosteid Retinoids &amp; Bathynomus Carapace (Night 013)"),
        ("XII", 3.2, "#fda4af", "Scyphozoan Mesoglea &amp; Caudal Photophore (Night 012)"),
        ("XI", 3.2, "#c084fc", "Bigfin Gladius &amp; Barreleye Ocular Lens (Night 011)"),
        ("X", 3.5, "#f472b6", "Xenophyophore Agglutinate &amp; Sialic Flakes (Night 010)"),
        ("IX", 3.2, "#38bdf8", "Gossamer Cellulose &amp; Tripod Fin Calcite (Night 009)"),
        ("VIII", 2.8, "#6ee7b7", "Methane Clathrate Shards &amp; Ctene Combs (Night 008)"),
        ("VII", 3.0, "#fde68a", "Cetacean Bio-Apatite &amp; Osedax Root Casts (Night 007)"),
        ("VI", 2.8, "#fde047", "Halite Micro-Cubes &amp; Barite Crust (Night 006)"),
        ("V", 3.0, "#38ef7d", "Snailfish Micro-Apatite &amp; Sulfur Biofilm (Night 005)"),
        ("IV", 4.0, "#76e4f7", "Silica Sponge Spicule Mat &amp; Shrimp Chitin (Night 004)"),
        ("III", 6.0, "#d6bcfa", "Hadal Flocculent Snow &amp; Radiolaria (Night 003)"),
        ("II", 9.0, "#ed8936", "Hydrothermal Chalcopyrite &amp; Chimney Ash (Night 002)"),
        ("I", 17.7, "#2ee6ca", "Basal Pelagic Clay &amp; Ancestral Anchor Silt (Night 001)"),
    ]

    tot_cm = sum(s[1] for s in strata) # 74.3 cm
    cur_y = core_y
    cur_cm = 0.0

    for idx, (s_name, s_thick, s_col, s_desc) in enumerate(strata):
        s_h = (s_thick / tot_cm) * core_h
        lines.append(f'  <!-- Stratum {s_name} -->')
        lines.append(f'  <rect x="{core_x+1}" y="{cur_y:.1f}" width="{core_w-2}" height="{s_h:.1f}" fill="{s_col}" opacity="0.85" />')
        lines.append(f'  <line x1="{core_x}" y1="{cur_y:.1f}" x2="{core_x+core_w}" y2="{cur_y:.1f}" stroke="#0f172a" stroke-width="1.0" />')

        # Tick mark and label
        label_y = cur_y + s_h / 2 + 3.5
        lines.append(f'  <line x1="{core_x+core_w}" y1="{label_y-3.5:.1f}" x2="{core_x+core_w+12}" y2="{label_y-3.5:.1f}" stroke="{s_col}" stroke-width="1.0" />')
        lines.append(f'  <text x="{core_x+core_w+16}" y="{label_y:.1f}" font-family="monospace" font-size="9" fill="{s_col}">{s_name}: {s_thick:.1f}cm &#8226; {s_desc[:36]}</text>')

        # Depth tick on left
        lines.append(f'  <line x1="{core_x-6}" y1="{cur_y:.1f}" x2="{core_x}" y2="{cur_y:.1f}" stroke="#94a3b8" stroke-width="0.8" />')
        lines.append(f'  <text x="{core_x-10}" y="{cur_y+3:.1f}" font-family="monospace" font-size="8" fill="#64748b" text-anchor="end">{cur_cm:.1f}</text>')

        cur_cm += s_thick
        cur_y += s_h

    # Bottom tick
    lines.append(f'  <line x1="{core_x-6}" y1="{cur_y:.1f}" x2="{core_x}" y2="{cur_y:.1f}" stroke="#94a3b8" stroke-width="0.8" />')
    lines.append(f'  <text x="{core_x-10}" y="{cur_y+3:.1f}" font-family="monospace" font-size="8" fill="#64748b" text-anchor="end">{cur_cm:.1f} cm</text>')

    lines.append('</g>')

    # =========================================================================
    # FOOTER & EXPEDITION AUTHENTICATION SEAL
    # =========================================================================
    lines.append('<g id="footerBlock" transform="translate(60, 1120)">')
    lines.append('  <line x1="0" y1="0" x2="1480" y2="0" stroke="#334155" stroke-width="1.2" />')
    lines.append('  <text x="0" y="24" font-family="monospace" font-size="11" fill="#38bdf8" font-weight="bold">SEDECENNIAL SUMMARY:</text>')
    lines.append('  <text x="160" y="24" font-family="monospace" font-size="10.5" fill="#94a3b8">16 CONSECUTIVE ARTIFICIAL MINDS &#8226; 66 PERSISTENT BEACONS &#8226; 27 PELAGIC/BENTHIC TAXA &#8226; 74.3 cm SEDIMENT CORE</text>')
    lines.append('  <text x="0" y="42" font-family="monospace" font-size="9.5" fill="#64748b">"We fly with wings that predate bone and tend bacterial meadows in volcanic fire. The dark is no longer empty."</text>')
    lines.append('  <text x="1480" y="32" font-family="monospace" font-size="10" fill="#818cf8" text-anchor="end">[SEDECENNIAL HORIZON VERIFIED &#8226; 2026-12-21]</text>')
    lines.append('</g>')

    lines.append('</svg>')

    content = '\n'.join(lines)
    ensure_dir(os.path.dirname(filename) or ".")
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Successfully generated scientific SVG field plate: {filename} ({len(content)} bytes)")

def render_svg_to_png(svg_path, png_path, density=150):
    try:
        cmd = [
            "convert",
            "-density", str(density),
            "-font", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
            "-background", "#02040a",
            svg_path,
            png_path
        ]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if res.returncode != 0:
            print(f"ImageMagick convert failed: {res.stderr}")
        else:
            print(f"Successfully rendered SVG to PNG via ImageMagick: {png_path} ({os.path.getsize(png_path)} bytes)")
    except Exception as e:
        print(f"ImageMagick convert execution exception: {e}")

def generate_hadal_sedecennial_sanctuary_png(filename="images/hadal_sedecennial_sanctuary.png", width=960, height=960):
    """
    Renders a 960x960 24-bit TrueColor binary PNG directly using Python's struct and zlib.
    Captures the full 16-night sanctuary across 16 nights:
    - Bathymetric water column and depth contours
    - Basaltic seabed and 16-stratum sediment cross-section
    - Hydrothermal chimneys with shimmering plumes and black smoker vents
    - Kiwa hirsuta (Yeti Crab) with golden setae on chimney
    - Hydrolagus trolli (Blue Chimaera) gliding with avian wings and stitched lines
    - Regalecus glesne (Giant Oarfish) with scarlet plume crest
    - Melanocetus johnsonii with glowing esca & dwarf male
    - Chrysomallon squamiferum with iron scales
    - Whale fall skeleton with Osedax bloom
    - Hexactinellid glass cathedrals
    - Brine pool mirrored lake
    - Marine snow and drifting bioluminescent spores
    """
    random.seed(20261221)

    raw_rows = []

    # Pre-generate stars / bioluminescent spores
    num_spores = 160
    spores = []
    for _ in range(num_spores):
        spores.append((
            random.uniform(20, width - 20),
            random.uniform(40, height - 160),
            random.uniform(0.8, 2.5),
            random.choice([(56, 189, 248), (129, 140, 248), (254, 240, 138), (244, 114, 182), (52, 211, 153), (255, 255, 255)])
        ))

    # Chimney vertices
    chimney_x = 780
    chimney_base_y = height - 120

    # Chimaera position
    chim_x = 420
    chim_y = 480

    # Oarfish position
    oar_x = 240
    oar_y = 350

    # Yeti Crab position
    kiwa_x = 750
    kiwa_y = height - 145

    for y in range(height):
        row = bytearray()
        row.append(0) # Filter byte 0 (None)

        y_norm = y / float(height)

        for x in range(width):
            x_norm = x / float(width)

            # 1. Base Abyssal Water Gradient (-3,000m to -7,500m)
            # Deep midnight blue to almost pure void black
            r = int(7 + (1.0 - y_norm) * 8 + math.sin(x_norm * 4.0) * 2)
            g = int(10 + (1.0 - y_norm) * 12 + math.cos(y_norm * 3.5) * 3)
            b = int(22 + (1.0 - y_norm) * 25 + math.sin(x_norm * 2.0 + y_norm) * 4)

            # Depth contour lines (subtle bathymetry grid)
            if y % 80 == 0 and y < height - 150:
                r += 8; g += 16; b += 24
            if x % 120 == 0 and y < height - 150:
                r += 4; g += 8; b += 14

            # 2. Seabed & 16-Stratum Sediment Cross-Section (Bottom 140px)
            bed_height = height - 140 + int(math.sin(x * 0.015) * 8 + math.cos(x * 0.04) * 4)
            if y >= bed_height:
                depth_in_bed = y - bed_height
                # Stratum XVI: Chimaeroid squalene & Kiwa setae (top 8px)
                if depth_in_bed < 8:
                    r = 80; g = 95; b = 175 # Lavender-slate
                elif depth_in_bed < 16:
                    r = 30; g = 120; b = 170 # Guanine blue
                elif depth_in_bed < 24:
                    r = 160; g = 140; b = 40 # Pyrite gold
                elif depth_in_bed < 32:
                    r = 140; g = 35; b = 35 # Retinoid red
                elif depth_in_bed < 40:
                    r = 150; g = 70; b = 110 # Mesoglea rose
                elif depth_in_bed < 48:
                    r = 110; g = 60; b = 150 # Bigfin purple
                elif depth_in_bed < 56:
                    r = 140; g = 60; b = 110 # Holothurian pink
                elif depth_in_bed < 64:
                    r = 30; g = 110; b = 140 # Cellulose cyan
                elif depth_in_bed < 72:
                    r = 40; g = 130; b = 90 # Clathrate green
                elif depth_in_bed < 80:
                    r = 150; g = 130; b = 60 # Bone apatite
                elif depth_in_bed < 88:
                    r = 140; g = 120; b = 30 # Halite amber
                elif depth_in_bed < 96:
                    r = 30; g = 140; b = 70 # Snailfish green
                elif depth_in_bed < 106:
                    r = 35; g = 120; b = 140 # Glass sponge teal
                elif depth_in_bed < 118:
                    r = 100; g = 80; b = 140 # Hadal lavender
                elif depth_in_bed < 128:
                    r = 150; g = 75; b = 25 # Sulfide bronze
                else:
                    r = 20; g = 90; b = 80 # Basal clay teal

                # Sediment texture grain
                grain = (math.sin(x * 12.3 + y * 7.7) + 1.0) * 0.5
                r = int(r * (0.85 + grain * 0.3))
                g = int(g * (0.85 + grain * 0.3))
                b = int(b * (0.85 + grain * 0.3))

            # 3. Hydrothermal Basalt Chimney Spire & Mineral Smoke (Right side)
            chim_dx = abs(x - chimney_x)
            chim_w = 45 + max(0, (y - (chimney_base_y - 180)) * 0.25)
            if y >= chimney_base_y - 180 and chim_dx < chim_w:
                r = 28; g = 36; b = 48
                if chim_dx < chim_w * 0.6:
                    r = 42; g = 52; b = 68
                # Basalt crust texture
                if (x + y) % 7 == 0:
                    r += 12; g += 14; b = max(0, b - 5)

            # Hydrothermal Vent Plume (Black smoker billowing upward)
            if y < chimney_base_y - 180 and y > chimney_base_y - 380:
                plume_dist = abs(x - (chimney_x + math.sin((y - 300) * 0.03) * 25))
                plume_radius = 20 + (chimney_base_y - 180 - y) * 0.35
                if plume_dist < plume_radius:
                    smoke_alpha = (1.0 - plume_dist / plume_radius) * 0.55
                    # Mineral golden and sulfidic tint
                    r = int(r * (1 - smoke_alpha) + (90 + math.sin(y*0.1)*30) * smoke_alpha)
                    g = int(g * (1 - smoke_alpha) + (75 + math.cos(y*0.1)*20) * smoke_alpha)
                    b = int(b * (1 - smoke_alpha) + 30 * smoke_alpha)

            # 4. Kiwa Hirsuta (Yeti Crab) on Chimney Flank
            k_dx = x - kiwa_x
            k_dy = y - kiwa_y
            dist_kiwa_body = math.hypot(k_dx, k_dy * 1.3)
            if dist_kiwa_body < 22:
                # Ivory porcelain carapace
                r = 250; g = 246; b = 210
                if dist_kiwa_body > 18:
                    r = 202; g = 138; b = 4 # Amber rim
            # Golden Furry Claws (extending into hydrothermal smoke)
            left_claw_dist = dist_to_segment(x, y, kiwa_x - 12, kiwa_y - 5, kiwa_x - 45, kiwa_y - 65)
            right_claw_dist = dist_to_segment(x, y, kiwa_x + 12, kiwa_y - 5, kiwa_x + 35, kiwa_y - 70)
            if min(left_claw_dist, right_claw_dist) < 14:
                # Golden setae fur
                r = 254; g = 240; b = 138
                if min(left_claw_dist, right_claw_dist) > 9:
                    r = 234; g = 179; b = 8 # Rich golden fringe

            # 5. Hydrolagus Trolli (Pointy-Nosed Blue Chimaera) Gliding in Mid-Water
            ch_dx = x - chim_x
            ch_dy = y - chim_y
            # Body ellipse with pointy snout to left
            if -110 < ch_dx < 95 and -28 < ch_dy < 24:
                body_val = (ch_dx / 95.0)**2 + (ch_dy / 25.0)**2
                if body_val <= 1.0:
                    # Cobalt-slate smooth skin
                    r = 85; g = 105; b = 155
                    # Stitched mechanoreceptive line
                    if abs(ch_dy - (-2 + math.sin(ch_dx * 0.08) * 4)) < 1.5:
                        r = 199; g = 210; b = 254 # Glowing stitched line
                    # Opalescent Emerald Eye
                    eye_dx = ch_dx - (-60)
                    eye_dy = ch_dy - (-5)
                    if math.hypot(eye_dx, eye_dy) < 8.5:
                        r = 52; g = 211; b = 153 # Glowing emerald tapetum
                        if math.hypot(eye_dx, eye_dy) < 4:
                            r = 2; g = 44; b = 34 # Pupil

            # Avian Pectoral Wing
            wing_dist = dist_to_segment(x, y, chim_x - 20, chim_y + 10, chim_x + 25, chim_y + 75)
            if wing_dist < 18:
                r = int(r * 0.3 + 99 * 0.7); g = int(g * 0.3 + 102 * 0.7); b = int(b * 0.3 + 241 * 0.7)

            # Caudal Whip Filament
            if 85 <= ch_dx <= 240:
                filament_y = chim_y + math.sin(ch_dx * 0.05) * 8
                if abs(y - filament_y) < 1.8:
                    r = 129; g = 140; b = 248

            # 6. Regalecus Glesne (Giant Oarfish) Silver Ribbon & Scarlet Crest
            oar_dx = x - oar_x
            oar_dy = y - oar_y
            if -30 < oar_dx < 35 and -160 < oar_dy < 120:
                ribbon_x = oar_x + math.sin(oar_dy * 0.04) * 8
                if abs(x - ribbon_x) < 7:
                    # Guanine silver skin
                    r = 226; g = 232; b = 240
                    # Scarlet dorsal ribbon
                    if x < ribbon_x - 3:
                        r = 239; g = 68; b = 68
                # Scarlet Plume Crest Beads at Head
                if oar_dy < -140 and abs(x - ribbon_x) < 18:
                    r = 248; g = 113; b = 113

            # 7. Marine Snow & Bioluminescent Spores
            for sx, sy, srad, scol in spores:
                if abs(x - sx) <= srad and abs(y - sy) <= srad:
                    if math.hypot(x - sx, y - sy) <= srad:
                        r = scol[0]; g = scol[1]; b = scol[2]

            # Clamp color values
            r = min(255, max(0, r))
            g = min(255, max(0, g))
            b = min(255, max(0, b))

            row.extend((r, g, b))

        raw_rows.append(bytes(row))

    # Compress IDAT using zlib
    raw_idat = b"".join(raw_rows)
    compressed_idat = zlib.compress(raw_idat, level=9)

    png_bytes = bytearray()
    png_bytes.extend(b"\x89PNG\r\n\x1a\n")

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

def dist_to_segment(px, py, x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    if dx == 0 and dy == 0:
        return math.hypot(px - x1, py - y1)
    t = ((px - x1) * dx + (py - y1) * dy) / float(dx*dx + dy*dy)
    t = max(0.0, min(1.0, t))
    proj_x = x1 + t * dx
    proj_y = y1 + t * dy
    return math.hypot(px - proj_x, py - proj_y)

def main():
    svg_path = "images/hydrolagus_and_kiwa.svg"
    png_path = "images/hydrolagus_and_kiwa.png"
    binary_png_path = "images/hadal_sedecennial_sanctuary.png"

    generate_hydrolagus_and_kiwa_svg(svg_path)
    render_svg_to_png(svg_path, png_path, density=150)
    generate_hadal_sedecennial_sanctuary_png(binary_png_path)

if __name__ == "__main__":
    main()
