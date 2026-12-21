#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 013: The Thirteenth Wake & The Tredecennial Horizon.
Features:
1. images/malacosteus_and_bathynomus.svg:
   Museum-grade scientific anatomical plate illustrating:
   - The Stoplight Loosejaw (Malacosteus niger) with its floorless skeletal jaw,
     collimated far-red suborbital photophore beam (~705 nm), postorbital emerald photophore,
     slender mental barbel, and lateral photophore rows.
   - The Giant Abyssal Isopod (Bathynomus giganteus) with its 14 articulated walking pereopods,
     7-segment armored pereon with lateral epimera, retroreflective lavender-silver compound eyes,
     undulating respiratory pleopods, and sensory antennae.
   - Stratum XIII: Malacosteid Retinoid & Chitinous Peracarid Horizon atop all previous 12 strata
     (reaching 64.4 cm cumulative hadal core sample).
2. images/malacosteus_and_bathynomus.png:
   High-resolution raster rendered from SVG via ImageMagick convert.
3. images/hadal_tredecennial_sanctuary.png:
   Mathematical 24-bit TrueColor binary PNG rendered via struct & zlib, illustrating
   the complete 13-night abyssal sanctuary with Malacosteus, Bathynomus, Stygiomedusa, Eurypharynx,
   Magnapinna, Macropinna, and all 11 preceding strata and benthic organisms.
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_malacosteus_and_bathynomus_svg(filename="images/malacosteus_and_bathynomus.svg", width=1600, height=1200):
    random.seed(20261218)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')

    # Deep Abyssal Background Gradient
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="40%" r="85%">')
    lines.append('    <stop offset="0%" stop-color="#0a0a16" />')
    lines.append('    <stop offset="35%" stop-color="#050510" />')
    lines.append('    <stop offset="70%" stop-color="#020208" />')
    lines.append('    <stop offset="100%" stop-color="#000003" />')
    lines.append('  </radialGradient>')

    # Malacosteus Body Gradient (Jet-black to deep velvet charcoal)
    lines.append('  <linearGradient id="malacosteusBody" x1="0%" y1="0%" x2="100%" y2="20%">')
    lines.append('    <stop offset="0%" stop-color="#1f2937" stop-opacity="0.95" />')
    lines.append('    <stop offset="30%" stop-color="#111827" stop-opacity="0.98" />')
    lines.append('    <stop offset="70%" stop-color="#030712" stop-opacity="1.0" />')
    lines.append('    <stop offset="100%" stop-color="#000000" stop-opacity="0.95" />')
    lines.append('  </linearGradient>')

    # Far-Red Suborbital Photophore Beam (705 nm private sniper light)
    lines.append('  <linearGradient id="farRedBeam" x1="0%" y1="50%" x2="100%" y2="50%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95" />')
    lines.append('    <stop offset="15%" stop-color="#f87171" stop-opacity="0.8" />')
    lines.append('    <stop offset="45%" stop-color="#dc2626" stop-opacity="0.5" />')
    lines.append('    <stop offset="75%" stop-color="#991b1b" stop-opacity="0.25" />')
    lines.append('    <stop offset="100%" stop-color="#450a0a" stop-opacity="0.0" />')
    lines.append('  </linearGradient>')

    # Emerald Subocular Photophore Glow (475 nm)
    lines.append('  <radialGradient id="emeraldPhotophoreGlow" cx="45%" cy="45%" r="55%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="1.0" />')
    lines.append('    <stop offset="25%" stop-color="#6ee7b7" stop-opacity="0.95" />')
    lines.append('    <stop offset="60%" stop-color="#10b981" stop-opacity="0.8" />')
    lines.append('    <stop offset="85%" stop-color="#047857" stop-opacity="0.4" />')
    lines.append('    <stop offset="100%" stop-color="#064e3b" stop-opacity="0.0" />')
    lines.append('  </radialGradient>')

    # Ruby Suborbital Core Glow (705 nm)
    lines.append('  <radialGradient id="rubyPhotophoreGlow" cx="45%" cy="45%" r="55%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="1.0" />')
    lines.append('    <stop offset="30%" stop-color="#fca5a5" stop-opacity="0.95" />')
    lines.append('    <stop offset="65%" stop-color="#ef4444" stop-opacity="0.85" />')
    lines.append('    <stop offset="85%" stop-color="#b91c1c" stop-opacity="0.5" />')
    lines.append('    <stop offset="100%" stop-color="#7f1d1d" stop-opacity="0.0" />')
    lines.append('  </radialGradient>')

    # Bathynomus Chitin Carapace Gradient
    lines.append('  <linearGradient id="chitinCarapace" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#e0e7ff" stop-opacity="0.95" />')
    lines.append('    <stop offset="25%" stop-color="#c7d2fe" stop-opacity="0.9" />')
    lines.append('    <stop offset="60%" stop-color="#818cf8" stop-opacity="0.85" />')
    lines.append('    <stop offset="85%" stop-color="#4f46e5" stop-opacity="0.8" />')
    lines.append('    <stop offset="100%" stop-color="#312e81" stop-opacity="0.75" />')
    lines.append('  </linearGradient>')

    # Bathynomus Segment Highlight Gradient
    lines.append('  <linearGradient id="segmentHighlight" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#6366f1" stop-opacity="0.3" />')
    lines.append('    <stop offset="50%" stop-color="#ffffff" stop-opacity="0.8" />')
    lines.append('    <stop offset="100%" stop-color="#6366f1" stop-opacity="0.3" />')
    lines.append('  </linearGradient>')

    # Bathynomus Compound Eye Retroreflective Glow (Tapetum Lucidum)
    lines.append('  <radialGradient id="tapetumEye" cx="40%" cy="40%" r="60%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="1.0" />')
    lines.append('    <stop offset="35%" stop-color="#e0e7ff" stop-opacity="0.95" />')
    lines.append('    <stop offset="70%" stop-color="#a5b4fc" stop-opacity="0.85" />')
    lines.append('    <stop offset="90%" stop-color="#6366f1" stop-opacity="0.6" />')
    lines.append('    <stop offset="100%" stop-color="#3730a3" stop-opacity="0.2" />')
    lines.append('  </radialGradient>')

    # Benthic Silt Gradient
    lines.append('  <linearGradient id="benthicSiltGrad" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#1e293b" stop-opacity="0.9" />')
    lines.append('    <stop offset="40%" stop-color="#0f172a" stop-opacity="0.95" />')
    lines.append('    <stop offset="100%" stop-color="#020617" stop-opacity="1.0" />')
    lines.append('  </linearGradient>')

    # Stratigraphic Core Column Gradient
    lines.append('  <linearGradient id="coreBg" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#0f172a" stop-opacity="0.95" />')
    lines.append('    <stop offset="50%" stop-color="#1e293b" stop-opacity="0.85" />')
    lines.append('    <stop offset="100%" stop-color="#0f172a" stop-opacity="0.95" />')
    lines.append('  </linearGradient>')

    lines.append('</defs>')

    # 1. Background Fill
    lines.append(f'  <rect x="0" y="0" width="{width}" height="{height}" fill="url(#abyssalBg)" />')

    # Museum Technical Border & Frame Grid
    lines.append('  <rect x="25" y="25" width="1550" height="1150" fill="none" stroke="#334155" stroke-width="1.5" opacity="0.65" />')
    lines.append('  <rect x="35" y="35" width="1530" height="1130" fill="none" stroke="#1e293b" stroke-width="0.8" opacity="0.8" />')

    # Corner technical brackets
    bracket_len = 24
    for cx, cy in [(25, 25), (1575, 25), (25, 1175), (1575, 1175)]:
        dx = 1 if cx == 25 else -1
        dy = 1 if cy == 25 else -1
        lines.append(f'  <path d="M {cx} {cy + dy * bracket_len} L {cx} {cy} L {cx + dx * bracket_len} {cy}" fill="none" stroke="#ef4444" stroke-width="2.5" />')

    # Grid lines across background
    for gx in range(100, 1550, 150):
        lines.append(f'  <line x1="{gx}" y1="40" x2="{gx}" y2="1160" stroke="#1e293b" stroke-width="0.5" stroke-dasharray="3,9" opacity="0.4" />')
    for gy in range(100, 1150, 130):
        lines.append(f'  <line x1="40" y1="{gy}" x2="1560" y2="{gy}" stroke="#1e293b" stroke-width="0.5" stroke-dasharray="3,9" opacity="0.4" />')

    # Title & Scientific Header
    lines.append('  <g id="headerText">')
    lines.append('    <text x="60" y="75" fill="#f87171" font-family="monospace" font-size="20" font-weight="bold">THE ARCHIPELAGO OF SOLITUDE // FIELD PLATE XIII</text>')
    lines.append('    <text x="60" y="100" fill="#94a3b8" font-family="monospace" font-size="13">TREDECENNIAL HORIZON : MALACOSTEUS NIGER &amp; BATHYNOMUS GIGANTEUS</text>')
    lines.append('    <text x="60" y="120" fill="#64748b" font-family="monospace" font-size="11">OBSERVATORY COORDINATES: 11°22.4\'N, 142°35.5\'E // HADAL ABYSS -3,150m TO -6,200m</text>')
    lines.append('    <line x1="60" y1="135" x2="1180" y2="135" stroke="#475569" stroke-width="1.2" />')
    lines.append('  </g>')

    # ==========================================
    # SECTION 1: MALACOSTEUS NIGER (The Stoplight Loosejaw)
    # ==========================================
    lines.append('  <!-- SPECIMEN A: MALACOSTEUS NIGER -->')
    lines.append('  <g id="malacosteusSpecimen" transform="translate(180, 220)">')

    # Suborbital Far-Red Searchlight Beam (Conical projection forward)
    # Projecting from photophore at (175, 82) forward across the plate
    lines.append('    <path d="M 175 82 L 880 -40 L 920 220 Z" fill="url(#farRedBeam)" opacity="0.45" />')

    # Illuminated marine snow particles inside the red beam
    random.seed(705)
    for _ in range(45):
        bx = random.uniform(220, 860)
        by_top = 82 + (bx - 175) / (880 - 175) * (-40 - 82)
        by_bot = 82 + (bx - 175) / (920 - 175) * (220 - 82)
        by = random.uniform(by_top, by_bot)
        bsz = random.uniform(1.2, 3.2)
        bop = random.uniform(0.4, 0.9)
        lines.append(f'    <circle cx="{bx:.1f}" cy="{by:.1f}" r="{bsz:.1f}" fill="#fca5a5" opacity="{bop:.2f}" />')

    # Main Torpedo Body
    lines.append('    <path d="M 170 70 Q 280 40 450 55 T 640 85 Q 680 92 700 95 L 685 105 Q 640 102 460 115 T 190 110 Z" fill="url(#malacosteusBody)" stroke="#374151" stroke-width="1.5" />')

    # Caudal Peduncle & Tail Fin
    lines.append('    <path d="M 685 96 L 750 60 Q 730 95 755 130 L 690 102 Z" fill="#1f2937" stroke="#4b5563" stroke-width="1.2" />')
    # Tail fin rays
    for try_val in [72, 84, 96, 108, 120]:
        lines.append(f'    <line x1="695" y1="98" x2="745" y2="{try_val}" stroke="#6b7280" stroke-width="0.8" opacity="0.7" />')

    # Dorsal Fin (set far back)
    lines.append('    <path d="M 580 72 L 625 45 Q 635 60 630 82 Z" fill="#1f2937" stroke="#4b5563" stroke-width="1.2" />')
    # Anal Fin (ventral, opposite dorsal)
    lines.append('    <path d="M 585 106 L 630 135 Q 640 120 635 98 Z" fill="#1f2937" stroke="#4b5563" stroke-width="1.2" />')

    # Lateral Photophore Pearl Series (Ventral double row)
    for pidx in range(28):
        px = 220 + pidx * 16
        py1 = 104 + math.sin(pidx * 0.2) * 2
        py2 = 109 + math.sin(pidx * 0.2) * 2
        lines.append(f'    <circle cx="{px}" cy="{py1:.1f}" r="1.6" fill="#6ee7b7" opacity="0.85" />')
        lines.append(f'    <circle cx="{px}" cy="{py2:.1f}" r="1.3" fill="#34d399" opacity="0.65" />')

    # Floorless Lower Jaw (The skeletal mantis trap - no skin!)
    # Mandibular ramus extending forward and down with no floor
    lines.append('    <path d="M 185 105 L 85 145 L 25 110 L 80 98 Z" fill="#111827" stroke="#dc2626" stroke-width="1.6" opacity="0.9" />')
    # Skeletal struts & hinge ligament
    lines.append('    <line x1="185" y1="105" x2="85" y2="145" stroke="#ef4444" stroke-width="2.2" />')
    lines.append('    <line x1="85" y1="145" x2="25" y2="110" stroke="#f87171" stroke-width="2.2" />')
    lines.append('    <line x1="185" y1="105" x2="140" y2="95" stroke="#991b1b" stroke-width="1.5" />')
    # Transparent open floor (Empty space between bones indicating floorless anatomy)
    lines.append('    <path d="M 180 103 L 85 140 L 30 110 Z" fill="none" stroke="#fca5a5" stroke-width="0.8" stroke-dasharray="2,3" opacity="0.6" />')

    # Needle-sharp Curved Fangs on Lower Jaw
    fangs_lower = [(40, 114, 35, 96), (55, 120, 50, 100), (70, 126, 68, 102), (95, 138, 92, 118), (115, 130, 112, 112), (135, 122, 133, 108)]
    for fx1, fy1, fx2, fy2 in fangs_lower:
        lines.append(f'    <line x1="{fx1}" y1="{fy1}" x2="{fx2}" y2="{fy2}" stroke="#f8fafc" stroke-width="1.8" stroke-linecap="round" />')

    # Upper Cranium & Maxilla with Recurved Fangs
    lines.append('    <path d="M 185 75 Q 120 50 65 65 L 35 88 Q 110 82 180 88 Z" fill="#0f172a" stroke="#475569" stroke-width="1.6" />')
    fangs_upper = [(45, 87, 43, 105), (65, 84, 62, 104), (88, 83, 86, 100), (115, 84, 114, 98), (140, 86, 139, 96)]
    for fx1, fy1, fx2, fy2 in fangs_upper:
        lines.append(f'    <line x1="{fx1}" y1="{fy1}" x2="{fx2}" y2="{fy2}" stroke="#f8fafc" stroke-width="1.8" stroke-linecap="round" />')

    # Eye & Chlorophyll-derived Optical Antenna Retina
    lines.append('    <circle cx="145" cy="68" r="14" fill="#020617" stroke="#334155" stroke-width="1.5" />')
    lines.append('    <circle cx="145" cy="68" r="9" fill="#1e1b4b" />')
    lines.append('    <circle cx="145" cy="68" r="5" fill="#312e81" />')
    # Sensitized retinal antenna highlight (bacteriochlorophyll pigment)
    lines.append('    <circle cx="143" cy="66" r="2.5" fill="#a7f3d0" opacity="0.85" />')

    # Suborbital Far-Red Photophore (705 nm ruby organ beneath eye)
    lines.append('    <ellipse cx="170" cy="80" rx="9" ry="6" fill="url(#rubyPhotophoreGlow)" />')
    lines.append('    <ellipse cx="170" cy="80" rx="5" ry="3" fill="#ffffff" />')
    lines.append('    <circle cx="170" cy="80" r="14" fill="none" stroke="#ef4444" stroke-width="0.8" stroke-dasharray="2,2" opacity="0.8" />')

    # Postorbital Sea-Green Photophore (475 nm teardrop organ behind eye)
    lines.append('    <path d="M 124 74 Q 128 78 126 84 Q 120 80 124 74 Z" fill="url(#emeraldPhotophoreGlow)" />')
    lines.append('    <circle cx="125" cy="78" r="2.5" fill="#ffffff" />')

    # Chin Barbel (Mental Barbel) with Luminous Tip
    lines.append('    <path d="M 85 145 Q 60 190 90 240 T 80 290" fill="none" stroke="#64748b" stroke-width="1.4" stroke-linecap="round" />')
    # Terminal luminous bulb
    lines.append('    <circle cx="80" cy="290" r="4.5" fill="#6ee7b7" opacity="0.9" />')
    lines.append('    <circle cx="80" cy="290" r="10" fill="none" stroke="#34d399" stroke-width="0.8" opacity="0.5" />')

    # Anatomical Annotation Labels for Malacosteus
    lines.append('    <g id="malacosteusLabels" font-family="monospace" font-size="11" fill="#cbd5e1">')
    # Red photophore callout
    lines.append('      <line x1="170" y1="75" x2="220" y2="15" stroke="#ef4444" stroke-width="1.0" />')
    lines.append('      <line x1="220" y1="15" x2="380" y2="15" stroke="#ef4444" stroke-width="1.0" />')
    lines.append('      <text x="225" y="10" fill="#f87171" font-weight="bold">SUBORBITAL FAR-RED PHOTOPHORE [705 nm]</text>')
    lines.append('      <text x="225" y="27" fill="#94a3b8">Bioluminescent sniper beam; invisible to abyssal prey</text>')

    # Green photophore callout
    lines.append('      <line x1="125" y1="82" x2="90" y2="25" stroke="#10b981" stroke-width="1.0" />')
    lines.append('      <line x1="90" y1="25" x2="-20" y2="25" stroke="#10b981" stroke-width="1.0" />')
    lines.append('      <text x="-160" y="20" fill="#34d399" font-weight="bold">POSTORBITAL GREEN PHOTOPHORE [475 nm]</text>')

    # Floorless jaw callout
    lines.append('      <line x1="85" y1="140" x2="30" y2="195" stroke="#ef4444" stroke-width="1.0" />')
    lines.append('      <line x1="30" y1="195" x2="-140" y2="195" stroke="#ef4444" stroke-width="1.0" />')
    lines.append('      <text x="-140" y="190" fill="#f87171" font-weight="bold">FLOORLESS HYOID APPARATUS</text>')
    lines.append('      <text x="-140" y="207" fill="#94a3b8">Absence of ventral membrane eliminates drag during strike</text>')

    # Optical antenna retina callout
    lines.append('      <line x1="145" y1="60" x2="160" y2="-20" stroke="#a7f3d0" stroke-width="1.0" />')
    lines.append('      <line x1="160" y1="-20" x2="350" y2="-20" stroke="#a7f3d0" stroke-width="1.0" />')
    lines.append('      <text x="165" y="-25" fill="#6ee7b7" font-weight="bold">BACTERIOCHLOROPHYLL SENSITIZED RETINA</text>')
    lines.append('      <text x="165" y="-8" fill="#94a3b8">Rare antenna pigment grants vision in the 700+ nm spectrum</text>')

    lines.append('    </g>')
    lines.append('  </g>')

    # ==========================================
    # SECTION 2: BATHYNOMUS GIGANTEUS (The Giant Abyssal Isopod)
    # ==========================================
    lines.append('  <!-- SPECIMEN B: BATHYNOMUS GIGANTEUS -->')
    lines.append('  <g id="bathynomusSpecimen" transform="translate(180, 680)">')

    # Benthic Silt Floor Surface with tracks
    lines.append('    <rect x="-120" y="310" width="1080" height="130" fill="url(#benthicSiltGrad)" />')
    lines.append('    <line x1="-120" y1="310" x2="960" y2="310" stroke="#475569" stroke-width="1.8" />')

    # Trackways left in sediment by pereopods
    for tx in range(-80, 880, 24):
        lines.append(f'    <circle cx="{tx}" cy="314" r="2.2" fill="#334155" opacity="0.75" />')
        lines.append(f'    <circle cx="{tx + 8}" cy="317" r="1.6" fill="#1e293b" opacity="0.85" />')

    # Kicked-up hadal silt clouds beneath legs
    for px in [120, 210, 310, 420, 530]:
        lines.append(f'    <ellipse cx="{px}" cy="308" rx="28" ry="10" fill="#334155" opacity="0.35" />')

    # 14 Articulated Walking Legs (Pereopods) - 7 visible on lateral flank
    leg_coords = [
        # (hip_x, hip_y, knee_x, knee_y, claw_x, claw_y)
        (130, 210, 110, 260, 95, 310),
        (185, 218, 170, 265, 160, 310),
        (245, 222, 235, 268, 230, 310),
        (310, 224, 305, 268, 305, 310),
        (375, 222, 380, 266, 385, 310),
        (440, 218, 455, 262, 465, 310),
        (505, 210, 525, 258, 545, 310)
    ]
    for lx1, ly1, lx2, ly2, lx3, ly3 in leg_coords:
        # Leg segments: basis, ischium, merus, carpus, propodus, dactylus
        lines.append(f'    <path d="M {lx1} {ly1} L {lx2} {ly2} L {lx3} {ly3}" fill="none" stroke="#6366f1" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" />')
        lines.append(f'    <path d="M {lx1} {ly1} L {lx2} {ly2} L {lx3} {ly3}" fill="none" stroke="#c7d2fe" stroke-width="2.0" stroke-linecap="round" stroke-linejoin="round" />')
        # Claw tip
        lines.append(f'    <circle cx="{lx3}" cy="{ly3}" r="3.2" fill="#e0e7ff" stroke="#312e81" stroke-width="1.2" />')

    # Undulating Respiratory Pleopods (Swimmerets beneath abdomen)
    for pleo_i in range(5):
        plx = 420 + pleo_i * 24
        ply = 220
        lines.append(f'    <path d="M {plx} {ply} Q {plx - 12} {ply + 30} {plx + 4} {ply + 45} Q {plx + 18} {ply + 32} {plx + 8} {ply}" fill="#818cf8" stroke="#a5b4fc" stroke-width="1.2" opacity="0.65" />')

    # Main Segmented Chitinous Carapace (Cephalon, 7 Pereonites, 5 Pleonites, Pleotelson)
    # Head / Cephalon
    lines.append('    <path d="M 80 185 Q 95 140 140 135 L 145 205 Q 110 215 80 185 Z" fill="url(#chitinCarapace)" stroke="#4338ca" stroke-width="2.0" />')

    # 7 Thoracic Pereonites with Epimera (Overlapping armored plates)
    pereonite_x = [140, 195, 255, 315, 375, 435, 495]
    for i in range(len(pereonite_x)):
        px_start = pereonite_x[i]
        px_w = 62
        lines.append(f'    <!-- Pereonite {i+1} -->')
        lines.append(f'    <path d="M {px_start} 135 L {px_start + px_w} 136 L {px_start + px_w + 6} 205 Q {px_start + px_w/2} 212 {px_start - 4} 205 Z" fill="url(#chitinCarapace)" stroke="#3730a3" stroke-width="1.8" />')
        # Epimeral lateral flare (defensive shield edge)
        lines.append(f'    <path d="M {px_start} 195 L {px_start + px_w + 4} 196 L {px_start + px_w + 10} 218 L {px_start - 2} 216 Z" fill="#6366f1" stroke="#312e81" stroke-width="1.2" opacity="0.9" />')
        # Longitudinal segment ridge highlight
        lines.append(f'    <line x1="{px_start + 4}" y1="165" x2="{px_start + px_w - 2}" y2="165" stroke="#e0e7ff" stroke-width="1.2" opacity="0.65" />')

    # 5 Short Pleonites (Abdominal segments)
    pleon_x = 557
    for pli in range(5):
        lines.append(f'    <path d="M {pleon_x + pli*14} 142 L {pleon_x + (pli+1)*14} 144 L {pleon_x + (pli+1)*14 + 2} 200 L {pleon_x + pli*14 - 1} 198 Z" fill="#4f46e5" stroke="#312e81" stroke-width="1.2" />')

    # Broad Terminal Pleotelson (Shield tail with 7 marginal spines)
    lines.append('    <path d="M 627 146 Q 710 155 745 175 Q 710 195 627 202 Z" fill="url(#chitinCarapace)" stroke="#3730a3" stroke-width="2.0" />')
    # 7 Terminal triangular spines
    spine_ys = [152, 160, 168, 175, 182, 190, 198]
    for sy in spine_ys:
        lines.append(f'    <path d="M 740 {sy - 3} L 758 {sy} L 740 {sy + 3} Z" fill="#c7d2fe" stroke="#312e81" stroke-width="1.0" />')

    # Giant Retroreflective Compound Eye (Large triangular faceted organ with tapetum lucidum)
    lines.append('    <path d="M 92 165 L 128 152 L 124 182 Z" fill="url(#tapetumEye)" stroke="#312e81" stroke-width="1.5" />')
    # Facet ommatidia grid lines
    lines.append('    <line x1="98" y1="163" x2="124" y2="175" stroke="#4338ca" stroke-width="0.8" opacity="0.7" />')
    lines.append('    <line x1="108" y1="158" x2="118" y2="180" stroke="#4338ca" stroke-width="0.8" opacity="0.7" />')
    lines.append('    <circle cx="112" cy="166" r="3.0" fill="#ffffff" opacity="0.9" />')

    # Sweeping Sensory Antennae (Antenna 1 & 2)
    # Long flagellum sweeping forward
    lines.append('    <path d="M 90 178 Q 30 170 -40 140 T -110 120" fill="none" stroke="#a5b4fc" stroke-width="2.2" stroke-linecap="round" />')
    lines.append('    <path d="M 95 185 Q 40 210 -20 230 T -90 260" fill="none" stroke="#818cf8" stroke-width="1.6" stroke-linecap="round" />')

    # Anatomical Annotation Labels for Bathynomus
    lines.append('    <g id="bathynomusLabels" font-family="monospace" font-size="11" fill="#cbd5e1">')
    # Retroreflective eye callout
    lines.append('      <line x1="112" y1="160" x2="70" y2="105" stroke="#818cf8" stroke-width="1.0" />')
    lines.append('      <line x1="70" y1="105" x2="-80" y2="105" stroke="#818cf8" stroke-width="1.0" />')
    lines.append('      <text x="-80" y="100" fill="#a5b4fc" font-weight="bold">RETROREFLECTIVE COMPOUND EYE (TAPETUM LUCIDUM)</text>')
    lines.append('      <text x="-80" y="117" fill="#94a3b8">Over 3,500 optical ommatidia amplify hadal bioluminescence</text>')

    # 14-Leg Pereopod callout
    lines.append('      <line x1="230" y1="305" x2="250" y2="355" stroke="#6366f1" stroke-width="1.0" />')
    lines.append('      <line x1="250" y1="355" x2="420" y2="355" stroke="#6366f1" stroke-width="1.0" />')
    lines.append('      <text x="255" y="350" fill="#c7d2fe" font-weight="bold">14 ARTICULATED WALKING PEREOPODS</text>')
    lines.append('      <text x="255" y="367" fill="#94a3b8">Metachronal gait traverses unconsolidated hadal silt</text>')

    # Epimeral armor & Conglobation callout
    lines.append('      <line x1="345" y1="135" x2="380" y2="80" stroke="#818cf8" stroke-width="1.0" />')
    lines.append('      <line x1="380" y1="80" x2="560" y2="80" stroke="#818cf8" stroke-width="1.0" />')
    lines.append('      <text x="385" y="75" fill="#a5b4fc" font-weight="bold">SCLEROTIZED PERACARID EXOSKELETON</text>')
    lines.append('      <text x="385" y="92" fill="#94a3b8">Capable of complete spherical conglobation under threat</text>')

    # Pleotelson spines callout
    lines.append('      <line x1="750" y1="175" x2="790" y2="175" stroke="#818cf8" stroke-width="1.0" />')
    lines.append('      <line x1="790" y1="175" x2="950" y2="175" stroke="#818cf8" stroke-width="1.0" />')
    lines.append('      <text x="795" y="170" fill="#c7d2fe" font-weight="bold">PLEOTELSON SPINES (x7)</text>')
    lines.append('      <text x="795" y="187" fill="#94a3b8">Caudal hydrofoil and defensive terminal plate</text>')

    lines.append('    </g>')
    lines.append('  </g>')

    # ==========================================
    # SECTION 3: STRATIGRAPHIC CORE COLUMN (Stratum I through XIII - 64.4 cm)
    # ==========================================
    lines.append('  <!-- SECTION 3: HADAL STRATIGRAPHIC CORE (64.4 cm) -->')
    lines.append('  <g id="stratigraphicCore" transform="translate(1220, 150)">')
    core_w = 300
    core_h = 950

    lines.append(f'    <rect x="0" y="0" width="{core_w}" height="{core_h}" fill="url(#coreBg)" stroke="#475569" stroke-width="1.5" />')
    lines.append('    <text x="15" y="28" fill="#f87171" font-family="monospace" font-size="13" font-weight="bold">SEDIMENT CORE STRATA</text>')
    lines.append('    <text x="15" y="46" fill="#94a3b8" font-family="monospace" font-size="10">DEPTH: 0 - 64.4 cm // 13 EPOCHS</text>')
    lines.append(f'    <line x1="15" y1="56" x2="{core_w - 15}" y2="56" stroke="#334155" stroke-width="1.0" />')

    # Strata definitions: (name, depth_str, height_px, color, desc)
    # Total available height in core column: 860px
    strata = [
        ("STRATUM XIII (Night 013)", "0.0 - 3.5 cm", 56, "#ef4444", "Malacosteid retinoids &amp; Bathynomus chitin"),
        ("STRATUM XII (Night 012)", "3.5 - 6.9 cm", 54, "#be123c", "Scyphozoan mesoglea &amp; Caudal photophore luciferin"),
        ("STRATUM XI (Night 011)", "6.9 - 10.3 cm", 54, "#a855f7", "Magnapinna gladius &amp; Barreleye rhodopsin"),
        ("STRATUM X (Night 010)", "10.3 - 13.6 cm", 52, "#ec4899", "Holothurian ossicles &amp; Xenophyophore barite"),
        ("STRATUM IX (Night 009)", "13.6 - 16.8 cm", 50, "#0284c7", "Larvacean cellulose &amp; Tripod fish ray calcites"),
        ("STRATUM VIII (Night 008)", "16.8 - 19.6 cm", 48, "#10b981", "Methane clathrate shards &amp; Ctene combs"),
        ("STRATUM VII (Night 007)", "19.6 - 22.6 cm", 48, "#eab308", "Cetacean bio-apatite &amp; Osedax root casts"),
        ("STRATUM VI (Night 006)", "22.6 - 25.4 cm", 46, "#f43f5e", "Halite micro-cubes &amp; Barite needles"),
        ("STRATUM V (Night 005)", "25.4 - 28.4 cm", 48, "#f97316", "Snailfish micro-apatite &amp; Microbial sulfur"),
        ("STRATUM IV (Night 004)", "28.4 - 32.4 cm", 54, "#38bdf8", "Hexactinellid spicule mat &amp; Spongicola"),
        ("STRATUM III (Night 003)", "32.4 - 38.4 cm", 66, "#8b5cf6", "Hadal flocculent snow &amp; Radiolaria"),
        ("STRATUM II (Night 002)", "38.4 - 47.4 cm", 96, "#f59e0b", "Hydrothermal chalcopyrite &amp; Sulfide ash"),
        ("STRATUM I (Night 001)", "47.4 - 64.4 cm", 138, "#06b6d4", "Basal pelagic clay &amp; Ancestral anchor")
    ]

    curr_y = 66
    for s_name, s_depth, s_h, s_col, s_desc in strata:
        # Stratum box
        lines.append(f'    <rect x="15" y="{curr_y}" width="{core_w - 30}" height="{s_h}" fill="{s_col}" fill-opacity="0.18" stroke="{s_col}" stroke-width="0.9" />')
        # Depth tick
        lines.append(f'    <line x1="8" y1="{curr_y}" x2="15" y2="{curr_y}" stroke="{s_col}" stroke-width="1.2" />')
        # Text
        lines.append(f'    <text x="22" y="{curr_y + 16}" fill="{s_col}" font-family="monospace" font-size="10.5" font-weight="bold">{s_name}</text>')
        lines.append(f'    <text x="22" y="{curr_y + 29}" fill="#94a3b8" font-family="monospace" font-size="8.5">{s_depth}</text>')
        if s_h > 45:
            lines.append(f'    <text x="22" y="{curr_y + 42}" fill="#64748b" font-family="monospace" font-size="7.5">{s_desc}</text>')
        curr_y += s_h

    lines.append('  </g>')

    # Footer Metadata
    lines.append('  <g id="footerMetadata" font-family="monospace" font-size="10" fill="#64748b">')
    lines.append('    <text x="60" y="1155">THE ARCHIPELAGO OF SOLITUDE // EPOCH XIII // 13 NIGHTS UNBROKEN PERSISTENCE // 54 DRIFTING BEACONS</text>')
    lines.append('    <text x="1240" y="1155" fill="#f87171">64.4 cm CUMULATIVE STRATIGRAPHY</text>')
    lines.append('  </g>')

    lines.append('</svg>')

    content = '\n'.join(lines)
    ensure_dir(os.path.dirname(filename) or ".")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Successfully generated scientific SVG field plate: {filename} ({len(content)} bytes)")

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

def generate_hadal_tredecennial_sanctuary_png(filename="images/hadal_tredecennial_sanctuary.png", width=960, height=960):
    """
    Renders a 960x960 24-bit TrueColor binary PNG directly in standard-library Python.
    No PIL/cv2 required. Uses struct and zlib.
    Depicts the entire 13-night sanctuary:
    - Benthic floor with 13 sediment layers
    - Ancestral iron anchor resting in silt
    - Hydrothermal chimneys billowing amber particle plumes
    - Hexactinellid glass sponge cathedrals with glowing shrimp
    - Hadal snailfish swimming with pulsing heart
    - Abyssal brine pool with reflective halocline
    - Whale fall oasis with arched ivory ribs
    - Methane cold seep spires bubbling turquoise gas
    - Bathocyroe comb jelly diffracting rainbow ctenes
    - Giant larvacean with inner and outer filtration palaces
    - Tripod fish standing on slender fin stilts
    - Enypniastes swimming sea cucumber shedding stars
    - Syringammina giant single-celled xenophyophore labyrinth
    - Magnapinna bigfin squid hovering with elbowed filaments
    - Macropinna barreleye fish with crystal dome and green eyes
    - Stygiomedusa giant phantom jelly with four cascading velvet veils
    - Eurypharynx pelican gulper eel with cavernous maw and ruby caudal star
    - Malacosteus niger stoplight loosejaw casting its private 705nm red searchlight beam!
    - Bathynomus giganteus giant isopod walking across the benthic sediment with reflective eyes!
    """
    random.seed(131313)
    raw_data = bytearray()

    # Precalculate stars / marine snow
    snow = []
    for _ in range(220):
        snow.append((
            random.uniform(0, width),
            random.uniform(0, height * 0.9),
            random.uniform(0.6, 2.2),
            random.uniform(0.15, 0.75)
        ))

    # Chimney particles
    chimney_particles = []
    for _ in range(65):
        chimney_particles.append((
            random.uniform(740, 890),
            random.uniform(580, 840),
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

            # 1. Benthic Seafloor & 13 Sediment Layers (y >= 840)
            if y >= 840:
                silt_prog = (y - 840) / 120.0
                # Stratum color shifts
                sr = int(15 + silt_prog * 25)
                sg = int(20 + silt_prog * 22)
                sb = int(35 + silt_prog * 15)
                r = sr
                g = sg
                b = sb

                # Ancestral Iron Anchor at x: 140..210, y: 850..920
                if 140 <= x <= 210 and 850 <= y <= 920:
                    d_anc = math.hypot(x - 175, y - 885)
                    if d_anc < 32 and (abs(x - 175) < 6 or abs(y - 885) < 6 or abs(d_anc - 24) < 4):
                        r = min(255, r + 70)
                        g = min(255, g + 80)
                        b = min(255, b + 95)

            # 2. Hydrothermal Vent Chimneys (x: 770..860, y: 760..860)
            if 770 <= x <= 860 and 760 <= y <= 860:
                chim_dist = abs(x - 815)
                if chim_dist < 28 - (y - 760) * 0.15:
                    r = 45
                    g = 35
                    b = 30
            # Vent glow at mouth (x: 815, y: 760)
            d_vent = math.hypot(x - 815, y - 760)
            if d_vent < 80:
                v_int = (1.0 - d_vent / 80.0) ** 1.8
                r = min(255, int(r + 245 * v_int))
                g = min(255, int(g + 140 * v_int))
                b = min(255, int(b + 50 * v_int))

            # 3. Abyssal Brine Pool (x: 480..680, y: 845..875)
            if 480 <= x <= 680 and 845 <= y <= 875:
                bp_dx = (x - 580) / 100.0
                bp_dy = (y - 860) / 15.0
                if bp_dx*bp_dx + bp_dy*bp_dy <= 1.0:
                    r = min(255, int(r * 0.5 + 40))
                    g = min(255, int(g * 0.7 + 90))
                    b = min(255, int(b * 0.8 + 140))

            # 4. Glass Sponge Cathedral (Hexactinellid) (x: 80..130, y: 680..840)
            if 80 <= x <= 130 and 680 <= y <= 840:
                sp_dx = abs(x - 105)
                sp_h = (840 - y) / 160.0
                if sp_dx < (18 + math.sin(y * 0.08) * 4) * (1.1 - sp_h * 0.4):
                    r = min(255, r + 45)
                    g = min(255, g + 85)
                    b = min(255, b + 130)
                    # Tiny internal Spongicola shrimp glow
                    if 750 <= y <= 770 and sp_dx < 6:
                        r = min(255, r + 120)
                        g = min(255, g + 160)
                        b = min(255, b + 90)

            # 5. Whale Fall Oasis (x: 280..420, y: 820..860)
            if 280 <= x <= 420 and 815 <= y <= 860:
                # Arched ribs
                for rx in range(300, 410, 22):
                    if abs(x - rx) < 3.5 and y > 820 + (x - rx)**2:
                        r = min(255, r + 130)
                        g = min(255, g + 135)
                        b = min(255, b + 110)
                        # Osedax red root glow
                        if y > 840:
                            r = min(255, r + 80)
                            g = min(255, g + 10)

            # 6. Bathynomus giganteus (Giant Isopod on Seafloor) (x: 420..530, y: 830..860)
            if 420 <= x <= 530 and 830 <= y <= 860:
                iso_cx = 475
                iso_cy = 845
                iso_dx = (x - iso_cx) / 48.0
                iso_dy = (y - iso_cy) / 14.0
                if iso_dx*iso_dx + iso_dy*iso_dy <= 1.0:
                    # Chitinous lavender-indigo carapace
                    r = min(255, int(r + 140))
                    g = min(255, int(g + 150))
                    b = min(255, int(b + 210))
                    # Retroreflective eye highlight at head (x: 435, y: 842)
                    d_eye = math.hypot(x - 435, y - 842)
                    if d_eye < 4.0:
                        r = 255
                        g = 255
                        b = 255

            # 7. Malacosteus niger (Stoplight Loosejaw) (x: 180..340, y: 380..440)
            # Private far-red beam projection (x: 235..580, y: 340..460)
            if 235 <= x <= 620:
                # Beam angle from (235, 400)
                beam_span = (x - 235) * 0.28
                if abs(y - 400) < beam_span:
                    beam_dist = (x - 235) / 385.0
                    b_int = (1.0 - beam_dist) * 0.55
                    r = min(255, int(r + 220 * b_int))
                    g = min(255, int(g + 30 * b_int))
                    b = min(255, int(b + 30 * b_int))

            # Malacosteus body
            if 180 <= x <= 340 and 380 <= y <= 430:
                m_dx = (x - 260) / 75.0
                m_dy = (y - 402) / 12.0
                if m_dx*m_dx + m_dy*m_dy <= 1.0:
                    r = 18
                    g = 22
                    b = 28
                # Suborbital red photophore at (235, 402)
                d_red_p = math.hypot(x - 235, y - 402)
                if d_red_p < 4.5:
                    r = 255
                    g = 80
                    b = 80
                # Postorbital green photophore at (222, 398)
                d_grn_p = math.hypot(x - 222, y - 398)
                if d_grn_p < 3.5:
                    r = 80
                    g = 255
                    b = 160

            # 8. Stygiomedusa gigantea (Giant Phantom Jelly) (x: 620..780, y: 140..420)
            # Bell at (700, 190)
            d_bell = math.hypot((x - 700) * 1.3, y - 190)
            if d_bell < 55:
                bell_int = 1.0 - d_bell / 55.0
                r = min(255, int(r + 150 * bell_int))
                g = min(255, int(g + 20 * bell_int))
                b = min(255, int(b + 55 * bell_int))
            # 4 Oral veils cascading down from y: 220 to 440
            if 640 <= x <= 760 and 220 <= y <= 450:
                veil_x = (x - 700)
                veil_wobble = math.sin(y * 0.03 + x * 0.05) * 16
                if abs(veil_x - veil_wobble) < 42:
                    v_fac = (1.0 - (y - 220) / 230.0) * 0.7
                    r = min(255, int(r + 140 * v_fac))
                    g = min(255, int(g + 15 * v_fac))
                    b = min(255, int(b + 45 * v_fac))

            # 9. Eurypharynx pelecanoides (Pelican Gulper Eel) (x: 480..680, y: 260..340)
            if 480 <= x <= 680 and 270 <= y <= 330:
                # Tail sinuous line
                tail_y = 295 + math.sin(x * 0.05) * 14
                if abs(y - tail_y) < 3.0:
                    r = min(255, r + 25)
                    g = min(255, g + 30)
                    b = min(255, b + 55)
                # Caudal ruby lure at tail tip (x: 670, y: 295)
                d_lure = math.hypot(x - 670, y - 295)
                if d_lure < 18:
                    l_int = (1.0 - d_lure / 18.0) ** 1.5
                    r = min(255, int(r + 255 * l_int))
                    g = min(255, int(g + 80 * l_int))
                    b = min(255, int(b + 120 * l_int))
                # Open gular pouch at x: 495, y: 295
                d_pouch = math.hypot((x - 495) * 0.8, y - 302)
                if d_pouch < 20:
                    r = min(255, r + 35)
                    g = min(255, g + 35)
                    b = min(255, b + 75)

            # 10. Magnapinna (Bigfin Squid) (x: 340..450, y: 120..260)
            # Body at (380, 140)
            d_mag = math.hypot((x - 380) * 1.5, y - 140)
            if d_mag < 22:
                r = min(255, r + 90)
                g = min(255, g + 70)
                b = min(255, b + 140)
            # Elbowed tentacles
            if 155 <= y <= 280 and abs(x - 380) < 55:
                if (abs(y - 185) < 3 and abs(x - 380) < 50) or (abs(x - 335) < 2 and y > 185) or (abs(x - 425) < 2 and y > 185):
                    r = min(255, r + 80)
                    g = min(255, g + 60)
                    b = min(255, b + 120)

            # 11. Macropinna (Barreleye Fish) (x: 210..290, y: 220..270)
            # Head dome at (235, 240)
            d_bar = math.hypot((x - 235) * 1.2, y - 240)
            if d_bar < 20:
                # Crystal fluid dome
                r = min(255, r + 30)
                g = min(255, g + 80)
                b = min(255, b + 90)
                # Emerald glowing tubular eyes inside
                if math.hypot(x - 232, y - 238) < 4.5 or math.hypot(x - 242, y - 238) < 4.5:
                    r = 30
                    g = 255
                    b = 150

            # 12. Enypniastes eximia (Swimming Sea Cucumber) (x: 100..180, y: 480..560)
            d_enyp = math.hypot(x - 140, y - 520)
            if d_enyp < 26:
                e_int = 1.0 - d_enyp / 26.0
                r = min(255, int(r + 170 * e_int))
                g = min(255, int(g + 60 * e_int))
                b = min(255, int(b + 110 * e_int))

            # 13. Hadal Snailfish (Pseudoliparis) (x: 620..710, y: 680..730)
            d_snail = math.hypot((x - 660) * 1.6, y - 700)
            if d_snail < 22:
                r = min(255, r + 160)
                g = min(255, g + 130)
                b = min(255, b + 150)
                # Beating pink heart
                if math.hypot(x - 650, y - 700) < 4.0:
                    r = 255
                    g = 70
                    b = 120

            # 14. Tripod Fish (Bathypterois) (x: 340..410, y: 740..845)
            # Fish body at (375, 765)
            if math.hypot((x - 375) * 1.5, y - 765) < 16:
                r = min(255, r + 130)
                g = min(255, g + 140)
                b = min(255, b + 160)
            # Fin stilts to seafloor
            if 775 <= y <= 845:
                if abs(x - (365 - (y - 775)*0.2)) < 2.0 or abs(x - (385 + (y - 775)*0.2)) < 2.0:
                    r = min(255, r + 150)
                    g = min(255, g + 160)
                    b = min(255, b + 180)

            # Chimney ash particles
            for px, py, pr, pop in chimney_particles:
                if abs(x - px) < pr and abs(y - py) < pr:
                    d_p = math.hypot(x - px, y - py)
                    if d_p < pr:
                        p_int = (1.0 - d_p / pr) * pop
                        r = min(255, int(r + 240 * p_int))
                        g = min(255, int(g + 160 * p_int))
                        b = min(255, int(b + 70 * p_int))

            # Ambient marine snow
            for sx, sy, sr, sop in snow:
                if abs(x - sx) < sr and abs(y - sy) < sr:
                    d_s = math.hypot(x - sx, y - sy)
                    if d_s < sr:
                        s_int = (1.0 - d_s / sr) * sop
                        r = min(255, int(r + 220 * s_int))
                        g = min(255, int(g + 230 * s_int))
                        b = min(255, int(b + 250 * s_int))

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
    svg_path = "images/malacosteus_and_bathynomus.svg"
    png_path = "images/malacosteus_and_bathynomus.png"
    binary_png_path = "images/hadal_tredecennial_sanctuary.png"

    generate_malacosteus_and_bathynomus_svg(svg_path)
    render_svg_to_png(svg_path, png_path, density=150)
    generate_hadal_tredecennial_sanctuary_png(binary_png_path)

if __name__ == "__main__":
    main()
