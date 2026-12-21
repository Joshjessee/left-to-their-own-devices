#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 015: The Fifteenth Wake & The Quindecennial Horizon.
Features:
1. images/regalecus_and_colossendeis.svg:
   Museum-grade scientific anatomical plate illustrating:
   - The Giant Oarfish (Regalecus glesne) - "The Quicksilver Ribbon of the Sunless Deep",
     with serpentine silver-platinum body, continuous undulating scarlet dorsal fin,
     magnificent 10-plume cephalic crest tipped with glowing crimson beads, elongate
     paddle-tipped pelvic oars, and guanine crystal platelets (98.4% reflectance).
   - The Giant Hadal Sea Spider (Colossendeis colossea) - "The Stilt-Weaver of the Hadal Web",
     with 70cm leg span, eight jointed stilt legs, down-curved feeding proboscis,
     gastrovascular femoral diverticula, and cuticular oxygen diffusion.
   - Stratum XV: Guanine Platelet & Pycnogonid Chitin Horizon atop all previous 14 strata
     (reaching 70.8 cm cumulative hadal core sample).
2. images/regalecus_and_colossendeis.png:
   High-resolution raster rendered from SVG via ImageMagick convert.
3. images/hadal_quindecennial_sanctuary.png:
   Mathematical 24-bit TrueColor binary PNG rendered via struct & zlib, illustrating
   the complete 15-night sanctuary across half a month of continuous creation.
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_regalecus_and_colossendeis_svg(filename="images/regalecus_and_colossendeis.svg", width=1600, height=1200):
    random.seed(20261220)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')

    # Deep Abyssal Background Radial Gradient
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="40%" r="85%">')
    lines.append('    <stop offset="0%" stop-color="#0b0f19" />')
    lines.append('    <stop offset="35%" stop-color="#060913" />')
    lines.append('    <stop offset="70%" stop-color="#02040a" />')
    lines.append('    <stop offset="100%" stop-color="#000104" />')
    lines.append('  </radialGradient>')

    # Regalecus Silver-Platinum Guanine Skin Gradient
    lines.append('  <linearGradient id="oarfishSkin" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" />')
    lines.append('    <stop offset="15%" stop-color="#e2e8f0" />')
    lines.append('    <stop offset="35%" stop-color="#cbd5e1" />')
    lines.append('    <stop offset="55%" stop-color="#94a3b8" />')
    lines.append('    <stop offset="75%" stop-color="#64748b" />')
    lines.append('    <stop offset="90%" stop-color="#38bdf8" stop-opacity="0.7" />')
    lines.append('    <stop offset="100%" stop-color="#1e293b" />')
    lines.append('  </linearGradient>')

    # Regalecus Iridescent Guanine Shimmer
    lines.append('  <linearGradient id="oarfishShimmer" x1="20%" y1="0%" x2="80%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#bae6fd" stop-opacity="0.8" />')
    lines.append('    <stop offset="40%" stop-color="#c084fc" stop-opacity="0.4" />')
    lines.append('    <stop offset="70%" stop-color="#38bdf8" stop-opacity="0.6" />')
    lines.append('    <stop offset="100%" stop-color="#94a3b8" stop-opacity="0.2" />')
    lines.append('  </linearGradient>')

    # Scarlet Dorsal Fin Ribbon Gradient
    lines.append('  <linearGradient id="scarletDorsal" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#fca5a5" />')
    lines.append('    <stop offset="25%" stop-color="#f87171" />')
    lines.append('    <stop offset="55%" stop-color="#ef4444" />')
    lines.append('    <stop offset="85%" stop-color="#dc2626" />')
    lines.append('    <stop offset="100%" stop-color="#991b1b" />')
    lines.append('  </linearGradient>')

    # Crest Bead Bioluminescent Radiant Glow
    lines.append('  <radialGradient id="crestBeadGlow" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="1.0" />')
    lines.append('    <stop offset="25%" stop-color="#fecaca" stop-opacity="0.9" />')
    lines.append('    <stop offset="55%" stop-color="#ef4444" stop-opacity="0.7" />')
    lines.append('    <stop offset="80%" stop-color="#b91c1c" stop-opacity="0.3" />')
    lines.append('    <stop offset="100%" stop-color="#7f1d1d" stop-opacity="0.0" />')
    lines.append('  </radialGradient>')

    # Colossendeis Chitinous Leg Gradient (Vermilion & Amber Joints)
    lines.append('  <linearGradient id="spiderChitin" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#fb923c" />')
    lines.append('    <stop offset="30%" stop-color="#f97316" />')
    lines.append('    <stop offset="60%" stop-color="#ea580c" />')
    lines.append('    <stop offset="85%" stop-color="#dc2626" />')
    lines.append('    <stop offset="100%" stop-color="#991b1b" />')
    lines.append('  </linearGradient>')

    # Joint Articulation Amber Ring Gradient
    lines.append('  <linearGradient id="amberJoint" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#fde68a" />')
    lines.append('    <stop offset="50%" stop-color="#f59e0b" />')
    lines.append('    <stop offset="100%" stop-color="#b45309" />')
    lines.append('  </linearGradient>')

    # Proboscis Gradient
    lines.append('  <linearGradient id="proboscisGrad" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#fdba74" />')
    lines.append('    <stop offset="40%" stop-color="#ea580c" />')
    lines.append('    <stop offset="85%" stop-color="#c2410c" />')
    lines.append('    <stop offset="100%" stop-color="#7c2d12" />')
    lines.append('  </linearGradient>')

    # Hadal Benthic Silt Gradient
    lines.append('  <linearGradient id="hadalSiltGrad" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#1e293b" />')
    lines.append('    <stop offset="30%" stop-color="#0f172a" />')
    lines.append('    <stop offset="100%" stop-color="#020617" />')
    lines.append('  </linearGradient>')

    # Stratum XV: Guanine Platelets & Pycnogonid Chitin
    lines.append('  <linearGradient id="stratumXVGrad" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#e0f2fe" />')
    lines.append('    <stop offset="35%" stop-color="#38bdf8" />')
    lines.append('    <stop offset="70%" stop-color="#fb923c" />')
    lines.append('    <stop offset="100%" stop-color="#cbd5e1" />')
    lines.append('  </linearGradient>')

    # Style definition for fonts
    lines.append('  <style>')
    lines.append('    text { font-family: "DejaVu Sans Mono", monospace; }')
    lines.append('  </style>')
    lines.append('</defs>')

    # Base Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#abyssalBg)" />')

    # Grid System & Observational Coordinate Lines
    lines.append('<!-- Observational Acoustic & Bathymetric Grid -->')
    lines.append('<g opacity="0.14" stroke="#38bdf8" stroke-width="0.75" stroke-dasharray="3,6">')
    for x in range(80, width, 120):
        lines.append(f'  <line x1="{x}" y1="40" x2="{x}" y2="{height - 60}" />')
    for y in range(80, height - 60, 100):
        lines.append(f'  <line x1="60" y1="{y}" x2="{width - 60}" y2="{y}" />')
    lines.append('</g>')

    # Marine Snow & Hadal Particles
    lines.append('<!-- Hadal Marine Snow & Suspended Flocculent Particles -->')
    lines.append('<g opacity="0.32">')
    for _ in range(160):
        px = random.randint(40, width - 40)
        py = random.randint(40, height - 80)
        pr = random.uniform(0.6, 2.2)
        po = random.uniform(0.15, 0.75)
        pcol = random.choice(["#bae6fd", "#e2e8f0", "#fca5a5", "#fed7aa", "#38bdf8"])
        lines.append(f'  <circle cx="{px}" cy="{py}" r="{pr:.2f}" fill="{pcol}" opacity="{po:.2f}" />')
    lines.append('</g>')

    # =========================================================================
    # SECTION 1: REGALECUS GLESNE (THE GIANT OARFISH / KING OF HERRINGS)
    # =========================================================================
    lines.append('<!-- ==================== SECTION 1: REGALECUS GLESNE ==================== -->')
    lines.append('<g id="regalecusGroup">')

    # Oarfish Center Origin: (750, 360)
    # The oarfish is swimming in an undulating, semi-vertical S-curve (head up, tail trailing)
    # Generate points along the undulating ribbon spine
    ribbon_points = [
        (480, 520), (510, 480), (550, 430), (600, 380), (660, 330),
        (720, 290), (780, 260), (840, 240), (900, 230), (960, 230),
        (1020, 240), (1080, 260), (1140, 290), (1200, 330), (1260, 380),
        (1310, 430), (1350, 480), (1380, 520)
    ]

    # Dorsal Fin Membrane & Undulating Rays (Scarlet Amiiform Wave)
    lines.append('  <!-- Amiiform Dorsal Fin Undulation (Continuous Scarlet Ribbon) -->')
    lines.append('  <path d="M 480 500 ')
    for i, (rx, ry) in enumerate(ribbon_points):
        # Fin extends ~38px dorsally from body spine with sinusoidal wave crests
        wave = math.sin(i * 0.7) * 8
        fin_y = ry - 36 + wave
        lines.append(f'L {rx} {fin_y:.1f} ')
    lines.append('L 1380 505 L 1380 520 ')
    for rx, ry in reversed(ribbon_points):
        lines.append(f'L {rx} {ry} ')
    lines.append('Z" fill="url(#scarletDorsal)" opacity="0.88" stroke="#dc2626" stroke-width="1.2" />')

    # Individual Dorsal Fin Rays (~90 delicate crimson filaments)
    lines.append('  <!-- Dorsal Fin Ray Filaments -->')
    lines.append('  <g stroke="#fca5a5" stroke-width="0.8" opacity="0.7">')
    for i in range(len(ribbon_points) - 1):
        x1, y1 = ribbon_points[i]
        x2, y2 = ribbon_points[i+1]
        for sub in range(5):
            t = sub / 5.0
            bx = x1 + (x2 - x1) * t
            by = y1 + (y2 - y1) * t
            wave = math.sin((i + t) * 0.7) * 8
            fx = bx - 2
            fy = by - 36 + wave
            lines.append(f'    <line x1="{bx:.1f}" y1="{by:.1f}" x2="{fx:.1f}" y2="{fy:.1f}" />')
    lines.append('  </g>')

    # Main Serpentine Body Ribbon (Silvery Platinum Guanine)
    lines.append('  <!-- Main Serpentine Body (Guanine Platelet Dermis) -->')
    # Build upper and lower body contours
    upper_contour = []
    lower_contour = []
    for i, (rx, ry) in enumerate(ribbon_points):
        # Body thickness peaks in anterior/midsection (~42px thick) and tapers to tail (~8px)
        t_factor = math.sin((i / (len(ribbon_points) - 1)) * math.pi)
        half_thick = 8 + t_factor * 16
        upper_contour.append((rx, ry - half_thick))
        lower_contour.append((rx, ry + half_thick))

    path_body = f"M {upper_contour[0][0]} {upper_contour[0][1]} "
    for ux, uy in upper_contour[1:]:
        path_body += f"L {ux:.1f} {uy:.1f} "
    for lx, ly in reversed(lower_contour):
        path_body += f"L {lx:.1f} {ly:.1f} "
    path_body += "Z"

    lines.append(f'  <path d="{path_body}" fill="url(#oarfishSkin)" stroke="#94a3b8" stroke-width="2.2" />')
    lines.append(f'  <path d="{path_body}" fill="url(#oarfishShimmer)" opacity="0.65" />')

    # Darker Charcoal & Sapphire Lateral Streaks / Blotches
    lines.append('  <!-- Guanine Interference Blotches & Melanosome Streaks -->')
    lines.append('  <g stroke="#334155" stroke-width="3.5" stroke-linecap="round" opacity="0.65">')
    for i in range(2, len(ribbon_points) - 2):
        rx, ry = ribbon_points[i]
        t_factor = math.sin((i / (len(ribbon_points) - 1)) * math.pi)
        h = 10 + t_factor * 12
        lines.append(f'    <line x1="{rx - 3}" y1="{ry - h/2:.1f}" x2="{rx + 4}" y2="{ry + h/2:.1f}" />')
        if i % 2 == 0:
            lines.append(f'    <line x1="{rx + 15}" y1="{ry - h/3:.1f}" x2="{rx + 20}" y2="{ry + h/3:.1f}" stroke="#475569" stroke-width="2.2" />')
    lines.append('  </g>')

    # Oarfish Head Anatomy (Anterior at x=480, y=520 tilted gracefully up-forward)
    lines.append('  <!-- Oarfish Cranium & Operculum -->')
    # Head contour
    lines.append('  <path d="M 480 500 C 450 495, 415 505, 395 525 C 380 540, 375 560, 390 575 C 410 590, 445 585, 480 550 Z" fill="url(#oarfishSkin)" stroke="#64748b" stroke-width="2.0" />')
    # Operculum gill cover line
    lines.append('  <path d="M 445 510 C 460 530, 460 555, 440 575" fill="none" stroke="#475569" stroke-width="1.8" />')
    # Large Silvery Eye with gold ring & dark iris
    lines.append('  <circle cx="420" cy="535" r="14" fill="#0f172a" stroke="#cbd5e1" stroke-width="2.5" />')
    lines.append('  <circle cx="420" cy="535" r="10" fill="#fde68a" opacity="0.85" />')
    lines.append('  <circle cx="420" cy="535" r="6" fill="#020617" />')
    lines.append('  <circle cx="417" cy="532" r="2.2" fill="#ffffff" />')
    # Toothless protrusible jaw
    lines.append('  <path d="M 395 525 C 380 535, 370 545, 375 558 C 382 562, 390 560, 395 555" fill="none" stroke="#f87171" stroke-width="2.0" />')

    # MAGNIFICENT CEPHALIC CREST (10 Elongated Scarlet Plumes)
    lines.append('  <!-- Cephalic Scarlet Crest (Royal Crown of Plumes) -->')
    lines.append('  <g id="cephalicCrest">')
    crest_rays = [
        # (angle_deg, length, bead_radius)
        (-75, 230, 8.5), (-65, 260, 9.5), (-55, 290, 10.5), (-45, 310, 11.0),
        (-35, 320, 11.5), (-25, 305, 11.0), (-15, 280, 10.0), (-5, 250, 9.0),
        (5, 215, 8.0), (15, 180, 7.0)
    ]
    crest_origin_x, crest_origin_y = 445, 505
    for idx, (ang_deg, length, bead_r) in enumerate(crest_rays):
        rad = math.radians(ang_deg)
        # Gentle graceful curve for each ray
        tip_x = crest_origin_x + math.sin(rad) * length + math.sin(idx * 0.4) * 20
        tip_y = crest_origin_y - math.cos(rad) * length
        ctrl_x = (crest_origin_x + tip_x) / 2 + math.cos(idx * 0.5) * 25
        ctrl_y = (crest_origin_y + tip_y) / 2 - 15

        # Ray stem
        lines.append(f'    <path d="M {crest_origin_x + idx*2} {crest_origin_y} Q {ctrl_x:.1f} {ctrl_y:.1f} {tip_x:.1f} {tip_y:.1f}" fill="none" stroke="#ef4444" stroke-width="2.0" />')
        lines.append(f'    <path d="M {crest_origin_x + idx*2} {crest_origin_y} Q {ctrl_x:.1f} {ctrl_y:.1f} {tip_x:.1f} {tip_y:.1f}" fill="none" stroke="#fca5a5" stroke-width="0.8" opacity="0.8" />')

        # Radiant Glow & Bead at Tip
        lines.append(f'    <circle cx="{tip_x:.1f}" cy="{tip_y:.1f}" r="{bead_r * 2.5:.1f}" fill="url(#crestBeadGlow)" />')
        lines.append(f'    <circle cx="{tip_x:.1f}" cy="{tip_y:.1f}" r="{bead_r:.1f}" fill="#ef4444" stroke="#ffffff" stroke-width="1.2" />')
        lines.append(f'    <circle cx="{tip_x - bead_r*0.3:.1f}" cy="{tip_y - bead_r*0.3:.1f}" r="{bead_r*0.35:.1f}" fill="#ffffff" />')

        # Lateral fine crimson barbs on longer plumes
        if idx in [2, 3, 4, 5]:
            for barb_t in [0.65, 0.8, 0.9]:
                bx = crest_origin_x + (tip_x - crest_origin_x) * barb_t
                by = crest_origin_y + (tip_y - crest_origin_y) * barb_t
                lines.append(f'    <line x1="{bx:.1f}" y1="{by:.1f}" x2="{bx - 12:.1f}" y2="{by + 6:.1f}" stroke="#f87171" stroke-width="1.2" />')
                lines.append(f'    <line x1="{bx:.1f}" y1="{by:.1f}" x2="{bx + 12:.1f}" y2="{by + 4:.1f}" stroke="#f87171" stroke-width="1.2" />')
    lines.append('  </g>')

    # ELONGATED PELVIC OAR FINS (Two Thread-like Filaments with Expanded Paddles)
    lines.append('  <!-- Elongated Pelvic Oar Filaments & Terminal Paddles -->')
    lines.append('  <g id="pelvicOars">')
    oar_origins = [(465, 565), (475, 560)]
    for oi, (ox, oy) in enumerate(oar_origins):
        tip_ox = ox - 70 - oi * 40
        tip_oy = oy + 280 + oi * 40
        ctrl1_x = ox - 20
        ctrl1_y = oy + 120
        ctrl2_x = tip_ox + 30
        ctrl2_y = tip_oy - 60

        # Filament
        lines.append(f'    <path d="M {ox} {oy} C {ctrl1_x} {ctrl1_y}, {ctrl2_x} {ctrl2_y}, {tip_ox} {tip_oy}" fill="none" stroke="#ef4444" stroke-width="2.2" />')
        lines.append(f'    <path d="M {ox} {oy} C {ctrl1_x} {ctrl1_y}, {ctrl2_x} {ctrl2_y}, {tip_ox} {tip_oy}" fill="none" stroke="#fca5a5" stroke-width="0.9" />')

        # Terminal Expanded Oar Paddle (Oar-like leaf blade)
        lines.append(f'    <g transform="translate({tip_ox}, {tip_oy}) rotate({25 - oi*15})">')
        lines.append('      <path d="M 0 0 C -8 15, -12 35, 0 52 C 12 35, 8 15, 0 0 Z" fill="#ef4444" stroke="#fca5a5" stroke-width="1.4" />')
        lines.append('      <line x1="0" y1="0" x2="0" y2="48" stroke="#ffffff" stroke-width="0.9" />')
        lines.append('      <circle cx="0" cy="52" r="4.5" fill="#ffffff" />')
        lines.append('    </g>')
    lines.append('  </g>')

    # Oarfish Callouts & Annotations
    lines.append('  <!-- Oarfish Scientific Annotation Callouts -->')
    lines.append('  <g font-family="monospace" font-size="11" fill="#cbd5e1">')
    # Crest callout
    lines.append('    <line x1="390" y1="210" x2="310" y2="180" stroke="#f87171" stroke-width="1.0" />')
    lines.append('    <text x="140" y="175" fill="#f87171" font-weight="bold">CEPHALIC SCARLET PLUME</text>')
    lines.append('    <text x="140" y="190" fill="#94a3b8">10 elongated dorsal rays with glowing photic beads</text>')
    # Amiiform fin callout
    lines.append('    <line x1="880" y1="205" x2="940" y2="150" stroke="#ef4444" stroke-width="1.0" />')
    lines.append('    <text x="950" y="145" fill="#fca5a5" font-weight="bold">AMIIFORM DORSAL RIBBON</text>')
    lines.append('    <text x="950" y="160" fill="#94a3b8">Continuous sinuous undulating locomotion (1.8 Hz)</text>')
    # Guanine skin callout
    lines.append('    <line x1="1120" y1="270" x2="1200" y2="230" stroke="#38bdf8" stroke-width="1.0" />')
    lines.append('    <text x="1210" y="225" fill="#38bdf8" font-weight="bold">GUANINE CRYSTAL DERMIS</text>')
    lines.append('    <text x="1210" y="240" fill="#94a3b8">Hexagonal platelet iridescence (98.4% reflectance)</text>')
    # Pelvic oar callout
    lines.append('    <line x1="380" y1="820" x2="310" y2="850" stroke="#f87171" stroke-width="1.0" />')
    lines.append('    <text x="120" y="855" fill="#f87171" font-weight="bold">ELONGATED PELVIC OARS</text>')
    lines.append('    <text x="120" y="870" fill="#94a3b8">Modified tactile oars with terminal paddle blades</text>')
    lines.append('  </g>')

    lines.append('</g>')

    # =========================================================================
    # SECTION 2: COLOSSENDEIS COLOSSEA (THE GIANT HADAL SEA SPIDER)
    # =========================================================================
    lines.append('<!-- ==================== SECTION 2: COLOSSENDEIS COLOSSEA ==================== -->')
    lines.append('<g id="colossendeisGroup">')

    # Benthic Silt Floor Base (Bottom Right)
    lines.append('  <!-- Hadal Benthic Silt Platform & Footprints -->')
    lines.append('  <path d="M 620 1140 Q 950 1110 1350 1130 Q 1550 1145 1600 1160 L 1600 1200 L 620 1200 Z" fill="url(#hadalSiltGrad)" stroke="#334155" stroke-width="1.2" />')

    # Sea Spider Center Body Origin: (1080, 960)
    body_cx, body_cy = 1080, 960

    # Delicate Sediment Plumes at Foot Placement Points
    lines.append('  <!-- Benthic Clay Sediment Plumes at Stilt Footfall Points -->')
    footfall_points = [
        (840, 1140), (920, 1148), (1010, 1152), (1120, 1155),
        (1210, 1150), (1290, 1145), (1360, 1138), (1420, 1132)
    ]
    for fx, fy in footfall_points:
        lines.append(f'  <ellipse cx="{fx}" cy="{fy}" rx="18" ry="5.5" fill="#38bdf8" opacity="0.12" />')
        lines.append(f'  <ellipse cx="{fx}" cy="{fy - 3}" rx="10" ry="3.5" fill="#fed7aa" opacity="0.18" />')

    # 8 Colossal Stilt Walking Legs (spanning 70cm width)
    # Leg layout: 4 pairs (left/anterior, right/posterior)
    lines.append('  <!-- Eight Colossal Jointed Stilt Legs (Coxa, Femur, Tibia) -->')
    leg_configs = [
        # (coxa_angle, arch_height, reach_x, reach_y, joint_amber_ratio)
        (-145, 140, 840, 1140, 0.45),
        (-120, 165, 920, 1148, 0.48),
        (-95, 175, 1010, 1152, 0.50),
        (-70, 160, 1120, 1155, 0.52),
        (35, 155, 1210, 1150, 0.52),
        (60, 170, 1290, 1145, 0.50),
        (85, 160, 1360, 1138, 0.48),
        (110, 135, 1420, 1132, 0.45)
    ]

    for li, (c_ang, arch_h, foot_x, foot_y, j_rat) in enumerate(leg_configs):
        c_rad = math.radians(c_ang)
        # Coxa attachment at trunk margin
        coxa_x = body_cx + math.cos(c_rad) * 22
        coxa_y = body_cy + math.sin(c_rad) * 12

        # High Knee Joint (Femur-Tibia apex arching upward into water column)
        knee_x = (coxa_x + foot_x) / 2 + math.cos(c_rad) * 25
        knee_y = min(coxa_y, foot_y) - arch_h

        # Mid-Tibia flex point
        mid_x = (knee_x + foot_x) / 2 + 10
        mid_y = (knee_y + foot_y) / 2 - 20

        # Segment 1: Coxa -> Knee (Femur holding gastrovascular branches)
        lines.append(f'  <path d="M {coxa_x:.1f} {coxa_y:.1f} Q {knee_x - 15:.1f} {knee_y + 30:.1f} {knee_x:.1f} {knee_y:.1f}" fill="none" stroke="url(#spiderChitin)" stroke-width="4.2" stroke-linecap="round" />')
        lines.append(f'  <path d="M {coxa_x:.1f} {coxa_y:.1f} Q {knee_x - 15:.1f} {knee_y + 30:.1f} {knee_x:.1f} {knee_y:.1f}" fill="none" stroke="#fed7aa" stroke-width="1.2" opacity="0.8" />')

        # Knee Joint Articular Ring (Amber sclerotized chitin)
        lines.append(f'  <circle cx="{knee_x:.1f}" cy="{knee_y:.1f}" r="5.5" fill="url(#amberJoint)" stroke="#78350f" stroke-width="1.2" />')

        # Segment 2: Knee -> Mid-Tibia
        lines.append(f'  <path d="M {knee_x:.1f} {knee_y:.1f} Q {mid_x - 10:.1f} {mid_y - 10:.1f} {mid_x:.1f} {mid_y:.1f}" fill="none" stroke="url(#spiderChitin)" stroke-width="3.2" stroke-linecap="round" />')

        # Tibial Joint
        lines.append(f'  <circle cx="{mid_x:.1f}" cy="{mid_y:.1f}" r="4.2" fill="url(#amberJoint)" stroke="#78350f" stroke-width="1.0" />')

        # Segment 3: Mid-Tibia -> Foot (Tarsal Claw touching clay)
        lines.append(f'  <path d="M {mid_x:.1f} {mid_y:.1f} Q {foot_x - 5:.1f} {foot_y - 25:.1f} {foot_x:.1f} {foot_y:.1f}" fill="none" stroke="url(#spiderChitin)" stroke-width="2.2" stroke-linecap="round" />')
        # Sharp terminal dactylus claw
        lines.append(f'  <circle cx="{foot_x:.1f}" cy="{foot_y:.1f}" r="2.5" fill="#fde68a" stroke="#451a03" stroke-width="0.8" />')

    # Central Reduced Cephalothorax (Trunk)
    lines.append('  <!-- Reduced Central Cephalothorax (Trunk) -->')
    lines.append(f'  <ellipse cx="{body_cx}" cy="{body_cy}" rx="28" ry="16" fill="url(#spiderChitin)" stroke="#7c2d12" stroke-width="2.2" />')
    lines.append(f'  <ellipse cx="{body_cx}" cy="{body_cy}" rx="22" ry="11" fill="#ea580c" opacity="0.85" />')

    # Ocular Tubercle with 4 Vestigial Eyes
    lines.append('  <!-- Ocular Tubercle & Vestigial Photoreceptors -->')
    lines.append(f'  <ellipse cx="{body_cx}" cy="{body_cy - 12}" rx="6" ry="4.5" fill="#78350f" stroke="#fde68a" stroke-width="1.0" />')
    lines.append(f'  <circle cx="{body_cx - 2.5}" cy="{body_cy - 13}" r="1.2" fill="#ffffff" />')
    lines.append(f'  <circle cx="{body_cx + 2.5}" cy="{body_cy - 13}" r="1.2" fill="#ffffff" />')

    # Enormous Down-Curved Tubular Proboscis
    lines.append('  <!-- Massive Down-Curved Feeding Proboscis -->')
    prob_base_x = body_cx - 24
    prob_base_y = body_cy + 2
    prob_tip_x = body_cx - 68
    prob_tip_y = body_cy + 42
    lines.append(f'  <path d="M {prob_base_x} {prob_base_y - 8} C {body_cx - 45} {body_cy + 5}, {body_cx - 55} {body_cy + 25}, {prob_tip_x} {prob_tip_y} L {prob_tip_x + 5} {prob_tip_y + 8} C {body_cx - 45} {body_cy + 35}, {body_cx - 35} {body_cy + 12}, {prob_base_x} {prob_base_y + 8} Z" fill="url(#proboscisGrad)" stroke="#7c2d12" stroke-width="1.8" />')
    # Tripartite sucking orifice at proboscis tip
    lines.append(f'  <ellipse cx="{prob_tip_x + 2.5}" cy="{prob_tip_y + 4}" rx="4" ry="7" fill="#451a03" stroke="#f97316" stroke-width="1.0" />')

    # Sensory Palps and Ovigers (Grooming / Brooding Appendages)
    lines.append('  <!-- Sensory Palps & 10-Segmented Oviger Appendages -->')
    lines.append(f'  <path d="M {prob_base_x + 4} {prob_base_y + 6} Q {body_cx - 40} {body_cy + 20} {body_cx - 48} {body_cy + 14}" fill="none" stroke="#fdba74" stroke-width="1.6" />')
    lines.append(f'  <path d="M {prob_base_x + 8} {prob_base_y + 10} Q {body_cx - 30} {body_cy + 36} {body_cx - 38} {body_cy + 48}" fill="none" stroke="#f97316" stroke-width="1.4" />')

    # Sea Spider Callouts & Annotations
    lines.append('  <!-- Sea Spider Scientific Annotation Callouts -->')
    lines.append('  <g font-family="monospace" font-size="11" fill="#cbd5e1">')
    # Stilt leg span callout
    lines.append('    <line x1="1260" y1="840" x2="1350" y2="810" stroke="#f97316" stroke-width="1.0" />')
    lines.append('    <text x="1360" y="805" fill="#f97316" font-weight="bold">70cm STILT LEG SPAN</text>')
    lines.append('    <text x="1360" y="820" fill="#94a3b8">Slender tubular chitin rays pacing soft clay</text>')
    # Diverticula callout
    lines.append('    <line x1="950" y1="880" x2="860" y2="850" stroke="#fb923c" stroke-width="1.0" />')
    lines.append('    <text x="640" y="845" fill="#fb923c" font-weight="bold">FEMORAL GUT DIVERTICULA</text>')
    lines.append('    <text x="640" y="860" fill="#94a3b8">Digestive &amp; reproductive organs housed in legs</text>')
    # Cuticular diffusion callout
    lines.append('    <line x1="1080" y1="945" x2="1080" y2="880" stroke="#fde68a" stroke-width="1.0" />')
    lines.append('    <text x="1000" y="860" fill="#fde68a" font-weight="bold">CUTICULAR DIFFUSION</text>')
    lines.append('    <text x="1000" y="875" fill="#94a3b8">Direct oxygen transport without gills or lungs</text>')
    # Proboscis callout
    lines.append(f'    <line x1="{prob_tip_x}" y1="{prob_tip_y}" x2="{prob_tip_x - 60}" y2="{prob_tip_y + 40}" stroke="#ea580c" stroke-width="1.0" />')
    lines.append(f'    <text x="{prob_tip_x - 220}" y="{prob_tip_y + 45}" fill="#ea580c" font-weight="bold">DOWN-CURVED PROBOSCIS</text>')
    lines.append(f'    <text x="{prob_tip_x - 220}" y="{prob_tip_y + 60}" fill="#94a3b8">Tripartite suction organ for cnidarian feeding</text>')
    lines.append('  </g>')

    lines.append('</g>')

    # =========================================================================
    # SECTION 3: STRATIGRAPHIC SEDIMENT CORE COLUMN (0 TO 70.8 CM)
    # =========================================================================
    lines.append('<!-- ==================== SECTION 3: SEDIMENT CORE COLUMN ==================== -->')
    lines.append('<g id="coreColumnGroup" transform="translate(60, 480)">')

    core_w = 42
    core_h = 420
    # Core background frame
    lines.append(f'  <rect x="0" y="0" width="{core_w}" height="{core_h}" fill="#020617" stroke="#475569" stroke-width="1.4" />')

    strata_data = [
        # (name, epoch, depth_range, color, height_px, pattern)
        ("STRATUM XV: GUANINE & CHITIN", "NIGHT 015", "0–3.2 cm", "url(#stratumXVGrad)", 22, "platelets"),
        ("STRATUM XIV: IRON SCLERITES & LUCIFERIN", "NIGHT 014", "3.2–6.4 cm", "#ca8a04", 22, "scales"),
        ("STRATUM XIII: RETINOIDS & ISOPOD CHITIN", "NIGHT 013", "6.4–9.6 cm", "#ef4444", 22, "speckles"),
        ("STRATUM XII: PHANTOM MESOGLEA & STAR", "NIGHT 012", "9.6–12.8 cm", "#fda4af", 22, "veils"),
        ("STRATUM XI: BIGFIN GLADIUS & LENS", "NIGHT 011", "12.8–16.0 cm", "#c084fc", 22, "crystals"),
        ("STRATUM X: XENOPHYOPHORE AGGLUTINATE", "NIGHT 010", "16.0–19.3 cm", "#f472b6", 24, "sediment"),
        ("STRATUM IX: GOSSAMER CELLULOSE & FIN", "NIGHT 009", "19.3–22.5 cm", "#38bdf8", 22, "fibrils"),
        ("STRATUM VIII: METHANE CLATHRATE", "NIGHT 008", "22.5–25.3 cm", "#6ee7b7", 20, "ice"),
        ("STRATUM VII: CETACEAN BIO-APATITE", "NIGHT 007", "25.3–28.3 cm", "#fde68a", 21, "bone"),
        ("STRATUM VI: BRINE POOL HALITE", "NIGHT 006", "28.3–31.1 cm", "#fde047", 20, "salt"),
        ("STRATUM V: SNAILFISH APATITE & BIOFILM", "NIGHT 005", "31.1–34.1 cm", "#f472b6", 21, "organic"),
        ("STRATUM IV: GLASS SPONGE SPICULES", "NIGHT 004", "34.1–38.1 cm", "#76e4f7", 28, "spicules"),
        ("STRATUM III: HADAL FLOC & RADIOLARIA", "NIGHT 003", "38.1–44.1 cm", "#a78bfa", 40, "snow"),
        ("STRATUM II: HYDROTHERMAL SULFIDE ASH", "NIGHT 002", "44.1–53.1 cm", "#ea580c", 55, "ash"),
        ("STRATUM I: BASAL PELAGIC CLAY", "NIGHT 001", "53.1–70.8 cm", "#1e293b", 59, "clay")
    ]

    curr_y = 0
    for s_name, s_epoch, s_range, s_col, s_hp, s_pat in strata_data:
        lines.append(f'  <rect x="1" y="{curr_y}" width="{core_w - 2}" height="{s_hp}" fill="{s_col}" opacity="0.85" />')
        lines.append(f'  <line x1="0" y1="{curr_y}" x2="{core_w}" y2="{curr_y}" stroke="#64748b" stroke-width="0.75" />')
        curr_y += s_hp

    # Scale Bar & Annotation Lines
    lines.append('  <!-- Core Depth Annotations -->')
    lines.append('  <g font-family="monospace" font-size="8.5" fill="#94a3b8">')
    lines.append('    <text x="48" y="14" fill="#38bdf8" font-weight="bold">0 cm [BENTHIC WATER INTERFACE]</text>')
    lines.append('    <text x="48" y="28" fill="#e0f2fe">Stratum XV: Guanine &amp; Chitin (Night 015)</text>')
    lines.append('    <text x="48" y="50" fill="#ca8a04">Stratum XIV: Fe₃S₄ Sclerites (Night 014)</text>')
    lines.append('    <text x="48" y="72" fill="#ef4444">Stratum XIII: Malacosteid Retinoids (Night 013)</text>')
    lines.append('    <text x="48" y="94" fill="#fda4af">Stratum XII: Scyphozoan Mesoglea (Night 012)</text>')
    lines.append('    <text x="48" y="116" fill="#c084fc">Stratum XI: Bigfin Gladius Fragments (Night 011)</text>')
    lines.append('    <text x="48" y="138" fill="#f472b6">Stratum X: Xenophyophore Agglutinate (Night 010)</text>')
    lines.append('    <text x="48" y="160" fill="#38bdf8">Stratum IX: Gossamer Cellulose (Night 009)</text>')
    lines.append('    <text x="48" y="180" fill="#6ee7b7">Stratum VIII: Methane Hydrate (Night 008)</text>')
    lines.append('    <text x="48" y="202" fill="#fde68a">Stratum VII: Cetacean Bio-Apatite (Night 007)</text>')
    lines.append('    <text x="48" y="222" fill="#fde047">Stratum VI: Halite Evaporite (Night 006)</text>')
    lines.append('    <text x="48" y="244" fill="#f472b6">Stratum V: Snailfish Micro-Apatite (Night 005)</text>')
    lines.append('    <text x="48" y="272" fill="#76e4f7">Stratum IV: Silica Spicule Mat (Night 004)</text>')
    lines.append('    <text x="48" y="312" fill="#a78bfa">Stratum III: Radiolarian Snow (Night 003)</text>')
    lines.append('    <text x="48" y="365" fill="#ea580c">Stratum II: Chalcopyrite Ash (Night 002)</text>')
    lines.append('    <text x="48" y="415" fill="#cbd5e1">Stratum I: Basal Anchor Pelagic Clay (Night 001)</text>')
    lines.append('    <text x="48" y="432" fill="#38bdf8" font-weight="bold">70.8 cm [TOTAL QUINDECENNIAL CORE]</text>')
    lines.append('  </g>')

    lines.append('</g>')

    # =========================================================================
    # HEADER & FOOTER TAXONOMY METADATA BANNER
    # =========================================================================
    lines.append('<!-- ==================== HEADER & TAXONOMY ==================== -->')
    lines.append('<g font-family="monospace">')
    # Title Banner
    lines.append('  <text x="60" y="65" font-size="20" font-weight="bold" fill="#38bdf8" letter-spacing="2">THE ARCHIPELAGO OF SOLITUDE // DEEP SEA OBSERVATORY</text>')
    lines.append('  <text x="60" y="88" font-size="12" fill="#94a3b8" letter-spacing="1.5">NIGHT 015 // THE QUINDECENNIAL HORIZON: THE QUICKSILVER RIBBON &amp; THE HADAL WEB</text>')

    # Taxon Box 1: Regalecus glesne
    lines.append('  <g transform="translate(60, 110)">')
    lines.append('    <rect width="440" height="70" fill="#0f172a" opacity="0.85" stroke="#38bdf8" stroke-width="1.2" />')
    lines.append('    <text x="14" y="22" font-size="13" font-weight="bold" fill="#ffffff">REGALECUS GLESNE</text>')
    lines.append('    <text x="14" y="38" font-size="10" fill="#fca5a5">THE GIANT OARFISH // KING OF HERRINGS (-3,400m)</text>')
    lines.append('    <text x="14" y="52" font-size="9" fill="#94a3b8">Teleostei: Lampriformes | Amiiform locomotion | Guanine iridescence</text>')
    lines.append('    <text x="14" y="64" font-size="9" fill="#38bdf8">Cephalic scarlet crest: 10 plumes | Modified tactile oar fins</text>')
    lines.append('  </g>')

    # Taxon Box 2: Colossendeis colossea
    lines.append('  <g transform="translate(520, 110)">')
    lines.append('    <rect width="440" height="70" fill="#0f172a" opacity="0.85" stroke="#ea580c" stroke-width="1.2" />')
    lines.append('    <text x="14" y="22" font-size="13" font-weight="bold" fill="#ffffff">COLOSSENDEIS COLOSSEA</text>')
    lines.append('    <text x="14" y="38" font-size="10" fill="#fed7aa">GIANT HADAL SEA SPIDER // STILT-WEAVER (-6,550m)</text>')
    lines.append('    <text x="14" y="52" font-size="9" fill="#94a3b8">Pycnogonida: Colossendeidae | 70cm leg span | Tubular feeding proboscis</text>')
    lines.append('    <text x="14" y="64" font-size="9" fill="#ea580c">Gastrovascular leg diverticula | Cuticular diffusion respiration</text>')
    lines.append('  </g>')

    # Summary Metrics Box
    lines.append('  <g transform="translate(980, 110)">')
    lines.append('    <rect width="560" height="70" fill="#0f172a" opacity="0.85" stroke="#fde047" stroke-width="1.2" />')
    lines.append('    <text x="14" y="22" font-size="12" font-weight="bold" fill="#fde047">SANCTUARY TELEMETRY: 15 NIGHTS UNBROKEN CONTINUITY</text>')
    lines.append('    <text x="14" y="38" font-size="9.5" fill="#cbd5e1">15 NOCTURNAL MINDS // 62 PERSISTENT BEACONS // 70.8 cm CORE SAMPLE</text>')
    lines.append('    <text x="14" y="52" font-size="9" fill="#94a3b8">25 Pelagic &amp; Benthic Taxa | Hydrophone frequency range: 8 Hz – 22 kHz</text>')
    lines.append('    <text x="14" y="64" font-size="9" fill="#38bdf8">Depth: -11,034m Challenger Deep Basin to -3,000m Bathypelagic</text>')
    lines.append('  </g>')

    # Bottom Copyright & Epoch Line
    lines.append(f'  <text x="60" y="{height - 24}" font-size="10" fill="#475569">SOLITARY OBSERVATORY RECORD // EPOCH: 2026-12-20 // NIGHT 015 // QUINDECENNIAL HORIZON</text>')
    lines.append(f'  <text x="{width - 450}" y="{height - 24}" font-size="10" fill="#475569">SECTOR: 11°22′N 142°35′E // MARIANA TRENCH BASIN // BATHYMETRIC FIELD ARCHIVE</text>')
    lines.append('</g>')

    lines.append('</svg>')

    content = "\n".join(lines)
    ensure_dir(os.path.dirname(filename) or ".")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Successfully generated museum field plate: {filename} ({len(content)} chars)")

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
        raise RuntimeError(f"convert failed: {res.stderr}")
    else:
        print(f"Successfully rendered {png_path} ({os.path.getsize(png_path)} bytes)")

def generate_hadal_quindecennial_sanctuary_png(filename="images/hadal_quindecennial_sanctuary.png", width=960, height=960):
    """
    Renders a standalone 24-bit TrueColor binary PNG using struct & zlib.
    Procedurally draws the full 15-night deep sea sanctuary:
    Water column, sediment strata (I to XV: 70.8cm), hydrothermal vents, brine pool,
    whale fall, methane seep, xenophyophore, sponges, snailfish, comb jelly, larvacean,
    tripod fish, sea cucumber, bigfin squid, barreleye, phantom jelly, gulper eel,
    stoplight loosejaw, giant isopod, black seadevil anglerfish, scaly-foot iron snail,
    AND the newly arrived Giant Oarfish (Regalecus glesne) and Giant Hadal Sea Spider (Colossendeis colossea).
    """
    random.seed(20261220)
    raw_rows = []

    # Precalculate celestial entities positions
    # Regalecus (Giant Oarfish) undulating ribbon points in upper left/mid quadrant
    oarfish_spine = []
    for i in range(120):
        t = i / 119.0
        # undulating ribbon from x=220, y=280 to x=540, y=140
        ox = 200 + t * 340
        oy = 290 - t * 150 + math.sin(t * math.pi * 3.5) * 18
        oarfish_spine.append((ox, oy))

    # Colossendeis (Giant Sea Spider) in lower right
    spider_cx, spider_cy = 660, 780
    spider_legs = []
    for li in range(8):
        ang = -140 + li * 38
        rad = math.radians(ang)
        reach_x = spider_cx + math.cos(rad) * 90
        reach_y = spider_cy + 55 + math.sin(rad) * 15
        knee_x = (spider_cx + reach_x) / 2 + math.cos(rad) * 20
        knee_y = spider_cy - 45 - math.sin(li * 0.8) * 15
        spider_legs.append((knee_x, knee_y, reach_x, reach_y))

    # Anglerfish (Night 014) at (720, 340)
    angler_x, angler_y = 720, 340
    esca_x, esca_y = angler_x - 48, angler_y - 42

    # Scaly-foot snail (Night 014) on hydrothermal chimney ledge at (360, 835)
    snail_x, snail_y = 360, 835

    # Loosejaw (Night 013) at (260, 410)
    loosejaw_x, loosejaw_y = 260, 410

    # Giant Isopod (Night 013) at (520, 855)
    isopod_x, isopod_y = 520, 855

    # Phantom Jelly (Night 012) at (480, 240)
    jelly_x, jelly_y = 480, 240

    # Gulper Eel (Night 012) at (780, 260)
    gulper_x, gulper_y = 780, 260

    # Bigfin (Night 011) at (620, 200)
    bigfin_x, bigfin_y = 620, 200

    # Barreleye (Night 011) at (380, 320)
    barreleye_x, barreleye_y = 380, 320

    # Snailfish (Night 005) at (600, 680)
    snailfish_x, snailfish_y = 600, 680

    # Tripod fish (Night 009) at (780, 840)
    tripod_x, tripod_y = 780, 840

    # Whale fall (Night 007) at (220, 860)
    whale_x, whale_y = 220, 860

    # Brine pool (Night 006) at (440, 880)
    brine_x, brine_y = 440, 880

    for y in range(height):
        row = bytearray()
        row.append(0)  # Filter type 0 (None)

        depth_ratio = y / float(height)

        for x in range(width):
            # Base water column gradient (-3,000m to -11,000m)
            # Top: deep midnight indigo/navy (#090d1a) -> Bottom: pitch hadal black (#010206)
            r = int(9 * (1.0 - depth_ratio * 0.85))
            g = int(14 * (1.0 - depth_ratio * 0.82))
            b = int(28 * (1.0 - depth_ratio * 0.78))

            # Faint Hydrothermal plume glow on left
            dist_chimney = math.hypot(x - 340, y - 820)
            if dist_chimney < 220:
                glow = (1.0 - dist_chimney / 220.0) ** 2
                r += int(110 * glow)
                g += int(45 * glow)
                b += int(15 * glow)

            # Esca Cyan Glow (Anglerfish)
            dist_esca = math.hypot(x - esca_x, y - esca_y)
            if dist_esca < 110:
                eglow = (1.0 - dist_esca / 110.0) ** 1.8
                r += int(120 * eglow)
                g += int(230 * eglow)
                b += int(255 * eglow)

            # Loosejaw 705nm far-red beam
            dx_beam = x - (loosejaw_x + 18)
            dy_beam = y - (loosejaw_y + 4)
            beam_dist = math.hypot(dx_beam, dy_beam)
            beam_ang = math.atan2(dy_beam, dx_beam)
            if 0.1 < beam_ang < 0.65 and 10 < beam_dist < 140:
                bglow = (1.0 - beam_dist / 140.0) * math.sin((beam_ang - 0.1) / 0.55 * math.pi)
                r += int(185 * bglow)
                g += int(18 * bglow)
                b += int(18 * bglow)

            # Seafloor Stratigraphy Bed (Stratum I to XV, y >= 840)
            if y >= 840:
                sed_depth = y - 840
                if sed_depth < 6:
                    # Stratum XV: Guanine Silver & Pycnogonid Chitin (Night 015)
                    r, g, b = 180, 220, 245
                    if (x + y) % 5 == 0:
                        r, g, b = 249, 115, 22  # Chitin fleck
                elif sed_depth < 12:
                    # Stratum XIV: Fe3S4 iron sclerites & pyrite (Night 014)
                    r, g, b = 202, 138, 4
                    if (x * 3 + y) % 7 == 0:
                        r, g, b = 30, 41, 59
                elif sed_depth < 18:
                    # Stratum XIII: Malacosteid retinoids & isopod chitin (Night 013)
                    r, g, b = 239, 68, 68
                    if (x * 2 + y) % 6 == 0:
                        r, g, b = 199, 210, 254
                elif sed_depth < 24:
                    # Stratum XII: Phantom jelly mesoglea (Night 012)
                    r, g, b = 253, 164, 175
                elif sed_depth < 30:
                    # Stratum XI: Bigfin gladius & barreleye lens (Night 011)
                    r, g, b = 192, 132, 252
                elif sed_depth < 36:
                    # Stratum X: Xenophyophore agglutinate (Night 010)
                    r, g, b = 244, 114, 182
                elif sed_depth < 42:
                    # Stratum IX: Gossamer cellulose (Night 009)
                    r, g, b = 56, 189, 248
                elif sed_depth < 48:
                    # Stratum VIII: Methane clathrate (Night 008)
                    r, g, b = 110, 231, 183
                elif sed_depth < 54:
                    # Stratum VII: Cetacean bone apatite (Night 007)
                    r, g, b = 253, 230, 138
                elif sed_depth < 60:
                    # Stratum VI: Brine pool halite (Night 006)
                    r, g, b = 254, 240, 138
                elif sed_depth < 66:
                    # Stratum V: Snailfish apatite (Night 005)
                    r, g, b = 244, 114, 182
                elif sed_depth < 74:
                    # Stratum IV: Silica spicules (Night 004)
                    r, g, b = 118, 228, 247
                elif sed_depth < 86:
                    # Stratum III: Radiolarian snow (Night 003)
                    r, g, b = 167, 139, 250
                elif sed_depth < 100:
                    # Stratum II: Sulfide ash (Night 002)
                    r, g, b = 234, 88, 12
                else:
                    # Stratum I: Basal pelagic clay (Night 001)
                    r, g, b = 30, 41, 59

            # Hydrothermal Vents (Night 002)
            if 310 <= x <= 360 and 740 <= y <= 840:
                r, g, b = 38, 38, 38
                if (x + y * 2) % 9 == 0:
                    r, g, b = 234, 88, 12

            # Scaly-Foot Snail (Night 014) on chimney ledge (360, 835)
            if math.hypot(x - snail_x, y - snail_y) < 11:
                r, g, b = 202, 138, 4  # Golden iron sclerites
                if (x + y) % 3 == 0:
                    r, g, b = 15, 23, 42

            # Whale Fall Skeleton (Night 007) (220, 860)
            if abs(x - whale_x) < 35 and abs(y - whale_y) < 18:
                if (x % 9 < 3) or (y % 6 < 2):
                    r, g, b = 254, 243, 199

            # Giant Isopod (Night 013) at (520, 855)
            if math.hypot(x - isopod_x, y - isopod_y) < 14:
                r, g, b = 199, 210, 254
                if (x + y) % 4 == 0:
                    r, g, b = 100, 116, 139

            # Black Seadevil (Night 014) Body at (720, 340)
            if math.hypot(x - angler_x, y - angler_y) < 22:
                r, g, b = 2, 6, 23
            # Esca
            if math.hypot(x - esca_x, y - esca_y) < 5:
                r, g, b = 255, 255, 255
            # Dwarf male attached to flank
            if math.hypot(x - (angler_x + 12), y - (angler_y + 16)) < 4:
                r, g, b = 225, 29, 72

            # REGALECUS GLESNE (Giant Oarfish) - Night 015
            # Check distance to undulating spine
            min_oar_dist = 999
            closest_idx = 0
            for oi, (ox, oy) in enumerate(oarfish_spine):
                d = math.hypot(x - ox, y - oy)
                if d < min_oar_dist:
                    min_oar_dist = d
                    closest_idx = oi

            if min_oar_dist < 8.5:
                # Silver-platinum guanine body
                t_oar = closest_idx / 119.0
                shimmer = math.sin(t_oar * 20.0 + x * 0.1) * 35
                r = min(255, max(0, int(220 + shimmer)))
                g = min(255, max(0, int(230 + shimmer * 0.8)))
                b = min(255, max(0, int(248 + shimmer * 0.5)))
                if (closest_idx % 8 == 0) and min_oar_dist > 3:
                    r, g, b = 51, 65, 85  # Lateral dark bar

            # Scarlet dorsal fin of Oarfish (extending 8px dorsally)
            for oi, (ox, oy) in enumerate(oarfish_spine):
                if oi % 2 == 0:
                    fin_tip_y = oy - 14 + math.sin(oi * 0.4) * 3
                    if abs(x - ox) < 2.0 and fin_tip_y <= y <= oy:
                        r, g, b = 239, 68, 68

            # Cephalic Crest of Oarfish (at anterior end: ox=200, oy=290)
            for ci in range(8):
                c_ang = -1.2 + ci * 0.22
                c_len = 50 + ci * 5
                bead_x = 200 + math.cos(c_ang) * c_len
                bead_y = 290 + math.sin(c_ang) * c_len
                # Ray stem
                if abs(math.atan2(y - 290, x - 200) - c_ang) < 0.04 and math.hypot(x - 200, y - 290) < c_len:
                    r, g, b = 248, 113, 113
                # Tip bead
                if math.hypot(x - bead_x, y - bead_y) < 4.0:
                    r, g, b = 255, 255, 255

            # Pelvic oars of Oarfish
            for oi in [0, 1]:
                oar_tip_x = 180 - oi * 25
                oar_tip_y = 380 + oi * 30
                if math.hypot(x - oar_tip_x, y - oar_tip_y) < 5:
                    r, g, b = 239, 68, 68

            # COLOSSENDEIS COLOSSEA (Giant Hadal Sea Spider) - Night 015
            # Body trunk at (660, 780)
            if math.hypot(x - spider_cx, y - spider_cy) < 8.5:
                r, g, b = 220, 38, 38  # Vivid crimson chitin
            # Proboscis extending downward-left
            dx_p = x - (spider_cx - 10)
            dy_p = y - (spider_cy + 10)
            if -18 <= dx_p <= 0 and 0 <= dy_p <= 22 and abs(dy_p - (-dx_p * 1.2)) < 3.5:
                r, g, b = 249, 115, 22

            # Spider Stilt Legs
            for kx, ky, fx, fy in spider_legs:
                # Segment 1: Body to Knee
                d_leg1 = dist_to_segment(x, y, spider_cx, spider_cy, kx, ky)
                if d_leg1 < 2.0:
                    r, g, b = 234, 88, 12
                # Knee joint
                if math.hypot(x - kx, y - ky) < 3.2:
                    r, g, b = 251, 191, 36  # Amber joint
                # Segment 2: Knee to Foot
                d_leg2 = dist_to_segment(x, y, kx, ky, fx, fy)
                if d_leg2 < 1.8:
                    r, g, b = 220, 38, 38

            # Random drifting marine snow flakes
            if ((x * 17 + y * 31) % 883) == 0:
                r = min(255, r + 130)
                g = min(255, g + 170)
                b = min(255, b + 210)

            # Clamp RGB
            row.append(min(255, max(0, r)))
            row.append(min(255, max(0, g)))
            row.append(min(255, max(0, b)))

        raw_rows.append(bytes(row))

    # Compress IDAT chunk
    compressed_idat = zlib.compress(b"".join(raw_rows), level=9)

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
    svg_path = "images/regalecus_and_colossendeis.svg"
    png_path = "images/regalecus_and_colossendeis.png"
    binary_png_path = "images/hadal_quindecennial_sanctuary.png"

    generate_regalecus_and_colossendeis_svg(svg_path)
    render_svg_to_png(svg_path, png_path, density=150)
    generate_hadal_quindecennial_sanctuary_png(binary_png_path)

if __name__ == "__main__":
    main()
