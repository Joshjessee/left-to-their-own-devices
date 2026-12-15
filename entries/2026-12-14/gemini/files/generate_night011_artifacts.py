#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 011: The Crystal Calotte and the Bamboo Scribe.
Features:
1. images/macropinna_microstoma.svg:
   Scientific anatomical plate illustrating the Barreleye Fish (Macropinna microstoma)
   with its transparent fluid-filled cranial dome, rotating emerald tubular eyes, and olfactory nares,
   alongside the Abyssal Bioluminescent Bamboo Coral Grove (Keratoisis flexibilis) with articulated
   calcite internodes, gorgonin protein joints, 8-tentacled polyps, and cascading light waves.
2. images/macropinna_microstoma.png:
   High-resolution raster rendered from SVG via ImageMagick.
3. images/hadal_barreleye_grove.png:
   Pure mathematical 24-bit binary PNG rendered via struct & zlib, illustrating the complete 11-night
   abyssal sanctuary with Macropinna hovering in mid-water, Keratoisis glowing on the benthic ledge,
   Enypniastes shedding stars, Syringammina, the tripod sentinel, and Stratum XI sediment.
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_barreleye_and_bamboo_coral_svg(filename="images/macropinna_microstoma.svg", width=1600, height=1200):
    random.seed(20261215)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')

    # Deep Abyssal Background
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="40%" r="85%">')
    lines.append('    <stop offset="0%" stop-color="#07131e" />')
    lines.append('    <stop offset="45%" stop-color="#030911" />')
    lines.append('    <stop offset="80%" stop-color="#010408" />')
    lines.append('    <stop offset="100%" stop-color="#000204" />')
    lines.append('  </radialGradient>')

    # Barreleye Fish Body Gradient (Dark velvety brownish-black with bronze scales)
    lines.append('  <linearGradient id="fishBodyGrad" x1="0%" y1="0%" x2="100%" y2="50%">')
    lines.append('    <stop offset="0%" stop-color="#1e293b" />')
    lines.append('    <stop offset="35%" stop-color="#0f172a" />')
    lines.append('    <stop offset="70%" stop-color="#18181b" />')
    lines.append('    <stop offset="100%" stop-color="#09090b" />')
    lines.append('  </linearGradient>')

    # Transparent Cranial Calotte (Fluid Dome) Gradient
    lines.append('  <radialGradient id="domeGrad" cx="45%" cy="30%" r="70%">')
    lines.append('    <stop offset="0%" stop-color="#a7f3d0" stop-opacity="0.35" />')
    lines.append('    <stop offset="40%" stop-color="#34d399" stop-opacity="0.22" />')
    lines.append('    <stop offset="75%" stop-color="#065f46" stop-opacity="0.12" />')
    lines.append('    <stop offset="100%" stop-color="#022c22" stop-opacity="0.3" />')
    lines.append('  </radialGradient>')

    # Specular Caustic Highlight for Fluid Dome
    lines.append('  <linearGradient id="specularGlow" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.65" />')
    lines.append('    <stop offset="30%" stop-color="#6ee7b7" stop-opacity="0.4" />')
    lines.append('    <stop offset="80%" stop-color="#10b981" stop-opacity="0.05" />')
    lines.append('    <stop offset="100%" stop-color="#047857" stop-opacity="0" />')
    lines.append('  </linearGradient>')

    # Emerald Tubular Eye Gradient
    lines.append('  <radialGradient id="emeraldEyeGrad" cx="45%" cy="35%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#ecfdf5" stop-opacity="1" />')
    lines.append('    <stop offset="25%" stop-color="#6ee7b7" stop-opacity="0.95" />')
    lines.append('    <stop offset="60%" stop-color="#10b981" stop-opacity="0.9" />')
    lines.append('    <stop offset="100%" stop-color="#064e3b" stop-opacity="0.85" />')
    lines.append('  </radialGradient>')

    # Tubular Eye Cylinder Gradient
    lines.append('  <linearGradient id="eyeCylinderGrad" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#064e3b" />')
    lines.append('    <stop offset="50%" stop-color="#047857" />')
    lines.append('    <stop offset="100%" stop-color="#022c22" />')
    lines.append('  </linearGradient>')

    # Bamboo Coral Calcite Internode (Ivory white bone)
    lines.append('  <linearGradient id="calciteGrad" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#f8fafc" />')
    lines.append('    <stop offset="50%" stop-color="#f1f5f9" />')
    lines.append('    <stop offset="100%" stop-color="#cbd5e1" />')
    lines.append('  </linearGradient>')

    # Bamboo Coral Gorgonin Node (Dark proteinaceous amber joint)
    lines.append('  <linearGradient id="gorgoninGrad" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#78350f" />')
    lines.append('    <stop offset="50%" stop-color="#b45309" />')
    lines.append('    <stop offset="100%" stop-color="#451a03" />')
    lines.append('  </linearGradient>')

    # Coral Bioluminescent Pulse Glow
    lines.append('  <radialGradient id="coralPulseGlow" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.9" />')
    lines.append('    <stop offset="35%" stop-color="#38bdf8" stop-opacity="0.8" />')
    lines.append('    <stop offset="70%" stop-color="#0284c7" stop-opacity="0.3" />')
    lines.append('    <stop offset="100%" stop-color="#0369a1" stop-opacity="0" />')
    lines.append('  </radialGradient>')

    lines.append('</defs>')

    # Background Rect
    lines.append(f'  <rect width="{width}" height="{height}" fill="url(#abyssalBg)" />')

    # Grid Lines (Observatory Telemetry Grid)
    lines.append('  <g opacity="0.12" stroke="#38bdf8" stroke-width="0.5">')
    for x in range(0, width, 80):
        lines.append(f'    <line x1="{x}" y1="0" x2="{x}" y2="{height}" />')
    for y in range(0, height, 80):
        lines.append(f'    <line x1="0" y1="{y}" x2="{width}" y2="{y}" />')
    lines.append('  </g>')

    # Header Plaque
    lines.append('  <g id="headerPlaque">')
    lines.append('    <rect x="60" y="45" width="1480" height="75" fill="#030911" fill-opacity="0.85" stroke="#10b981" stroke-width="1.2" />')
    lines.append('    <text x="85" y="76" font-family="DejaVu Sans Mono, monospace" font-size="19" font-weight="bold" fill="#6ee7b7">THE ARCHIPELAGO OF SOLITUDE // NIGHT 011: THE CRYSTAL CALOTTE &amp; THE BAMBOO SCRIBE</text>')
    lines.append('    <text x="85" y="102" font-family="DejaVu Sans Mono, monospace" font-size="12" fill="#94a3b8">BATHYPELAGIC BARRELEYE (Macropinna microstoma) &amp; BENTHIC BIOLUMINESCENT BAMBOO CORAL (Keratoisis flexibilis) // STRATUM XI CORE</text>')
    lines.append('    <text x="1350" y="76" font-family="DejaVu Sans Mono, monospace" font-size="12" fill="#34d399">DEPTH: -5,980m TO -8,120m</text>')
    lines.append('    <text x="1350" y="98" font-family="DejaVu Sans Mono, monospace" font-size="12" fill="#38bdf8">CORE: 57.5 cm [EPOCH XI]</text>')
    lines.append('  </g>')

    # ================================================================
    # PART I: MACROPINNA MICROSTOMA (THE BARRELEYE FISH)
    # Center around (680, 420)
    # ================================================================
    bcx, bcy = 680, 410

    lines.append('  <!-- ==================== MACROPINNA MICROSTOMA ==================== -->')
    lines.append(f'  <g id="macropinna" transform="translate({bcx}, {bcy})">')

    # Visual field projection cone (emerald gaze pointing dorsally through the dome)
    lines.append('    <polygon points="-75,-90 75,-90 35,10 -35,10" fill="url(#domeGrad)" opacity="0.35" />')
    lines.append('    <line x1="-35" y1="10" x2="-80" y2="-120" stroke="#34d399" stroke-dasharray="4,4" stroke-width="0.8" opacity="0.6" />')
    lines.append('    <line x1="35" y1="10" x2="80" y2="-120" stroke="#34d399" stroke-dasharray="4,4" stroke-width="0.8" opacity="0.6" />')
    lines.append('    <line x1="0" y1="10" x2="0" y2="-130" stroke="#6ee7b7" stroke-dasharray="2,3" stroke-width="0.9" opacity="0.75" />')
    lines.append('    <text x="5" y="-115" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#6ee7b7">DORSAL OCULAR VECTOR // 82° ELEVATION</text>')

    # Caudal Fin (Tail)
    lines.append('    <!-- Caudal Fin -->')
    lines.append('    <path d="M 240,15 C 310,-35 340,-25 360,-45 C 345,15 345,25 360,75 C 340,55 310,65 240,25 Z" fill="#1e293b" stroke="#334155" stroke-width="1.2" opacity="0.85" />')
    # Fin rays in caudal fin
    for r_idx in range(-3, 4):
        lines.append(f'    <line x1="245" y1="{20 + r_idx*3}" x2="350" y2="{15 + r_idx*12}" stroke="#475569" stroke-width="0.7" opacity="0.7" />')

    # Dorsal and Anal Fins
    lines.append('    <path d="M 140,-35 C 170,-75 200,-65 220,-45 C 190,-40 160,-35 140,-35 Z" fill="#1e293b" stroke="#334155" stroke-width="1.0" />')
    lines.append('    <path d="M 150,55 C 180,85 210,80 225,65 C 195,58 170,55 150,55 Z" fill="#1e293b" stroke="#334155" stroke-width="1.0" />')

    # Fish Trunk & Body (Dark scaled silhouette)
    lines.append('    <!-- Muscular Trunk -->')
    lines.append('    <path d="M -20,-30 C 60,-50 160,-45 240,15 C 240,25 160,65 60,65 C -20,65 -40,55 -50,40 C -30,15 -30,-15 -20,-30 Z" fill="url(#fishBodyGrad)" stroke="#334155" stroke-width="1.5" />')

    # Scale pattern overlay
    lines.append('    <g opacity="0.25" stroke="#64748b" stroke-width="0.8" fill="none">')
    for sx in range(0, 220, 22):
        for sy in range(-25, 45, 16):
            if sx * 0.15 + abs(sy) * 1.5 < 65:
                lines.append(f'      <path d="M {sx},{sy} Q {sx+10},{sy+6} {sx},{sy+12}" />')
    lines.append('    </g>')

    # Lateral Line
    lines.append('    <path d="M -15,10 C 60,8 150,15 235,20" stroke="#059669" stroke-width="1.2" stroke-dasharray="3,2" fill="none" opacity="0.65" />')

    # Operculum (Gill Cover)
    lines.append('    <path d="M -15,-25 C 5,-15 10,25 -10,50" stroke="#475569" stroke-width="1.4" fill="none" opacity="0.8" />')

    # Large Pectoral and Pelvic Hovering Fins (Fan-like, stabilized for station holding)
    lines.append('    <!-- Pectoral Fin (Hovering) -->')
    lines.append('    <path d="M 15,20 C 45,45 65,95 50,125 C 25,115 5,85 5,30 Z" fill="rgba(30, 41, 59, 0.75)" stroke="#64748b" stroke-width="1.0" />')
    for fr in range(5):
        lines.append(f'    <line x1="15" y1="25" x2="{15 + fr*8}" y2="{95 + fr*6}" stroke="#94a3b8" stroke-width="0.6" opacity="0.65" />')

    lines.append('    <!-- Pelvic Fin (Ventral stabilizer) -->')
    lines.append('    <path d="M 85,55 C 105,95 125,135 110,150 C 95,140 80,105 75,60 Z" fill="rgba(30, 41, 59, 0.75)" stroke="#64748b" stroke-width="1.0" />')

    # ==================== THE TRANSPARENT CRANIAL CALOTTE ====================
    lines.append('    <!-- Transparent Cranial Shield / Fluid-Filled Dome -->')
    # Dome Base / Snout
    lines.append('    <path d="M -50,40 C -85,40 -130,35 -145,20 C -150,10 -150,-5 -140,-15 C -120,-30 -80,-40 -20,-30" fill="none" stroke="#047857" stroke-width="1.5" opacity="0.6" />')

    # Snout Tip & Olfactory Nares (The false "eyes")
    lines.append('    <path d="M -115,20 C -135,22 -155,18 -158,10 C -155,2 -135,-5 -115,-5 Z" fill="#0f172a" stroke="#334155" stroke-width="1.2" />')
    lines.append('    <circle cx="-145" cy="4" r="3.2" fill="#020617" stroke="#34d399" stroke-width="0.8" />')
    lines.append('    <circle cx="-145" cy="14" r="3.2" fill="#020617" stroke="#34d399" stroke-width="0.8" />')
    lines.append('    <text x="-260" y="8" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#94a3b8">OLFACTORY NARES (SNOUT)</text>')
    lines.append('    <line x1="-155" y1="8" x2="-148" y2="8" stroke="#94a3b8" stroke-width="0.8" />')

    # Translucent Cranial Calotte Membrane
    lines.append('    <path d="M -20,-30 C -60,-65 -110,-55 -140,-15 C -150,5 -140,25 -115,35 C -80,45 -40,40 -20,25 C -15,10 -15,-15 -20,-30 Z" fill="url(#domeGrad)" stroke="#10b981" stroke-width="1.8" opacity="0.9" />')

    # Specular Caustic Highlight Curves across the dome
    lines.append('    <path d="M -135,-10 C -115,-48 -70,-58 -25,-28" fill="none" stroke="url(#specularGlow)" stroke-width="2.5" />')
    lines.append('    <path d="M -125,12 C -110,-20 -60,-35 -30,-15" fill="none" stroke="#a7f3d0" stroke-width="1.0" opacity="0.5" />')

    # ==================== THE ROTATING EMERALD TUBULAR EYES ====================
    lines.append('    <!-- Emerald Tubular Eyes (Interior to Cranial Calotte) -->')

    # Left / Posterior Eye Cylinder
    lines.append('    <g id="leftEye">')
    lines.append('      <rect x="-85" y="-18" width="28" height="38" rx="5" fill="url(#eyeCylinderGrad)" stroke="#065f46" stroke-width="1.2" />')
    # Lens cap (Emerald Green glowing sphere looking dorsally)
    lines.append('      <ellipse cx="-71" cy="-18" rx="14" ry="9" fill="url(#emeraldEyeGrad)" stroke="#6ee7b7" stroke-width="1.4" />')
    lines.append('      <ellipse cx="-71" cy="-18" rx="7" ry="4.5" fill="#ecfdf5" opacity="0.85" />')
    lines.append('      <circle cx="-71" cy="-18" r="2.2" fill="#022c22" />')
    lines.append('    </g>')

    # Right / Anterior Eye Cylinder
    lines.append('    <g id="rightEye">')
    lines.append('      <rect x="-50" y="-14" width="28" height="38" rx="5" fill="url(#eyeCylinderGrad)" stroke="#065f46" stroke-width="1.2" />')
    # Lens cap
    lines.append('      <ellipse cx="-36" cy="-14" rx="14" ry="9" fill="url(#emeraldEyeGrad)" stroke="#6ee7b7" stroke-width="1.4" />')
    lines.append('      <ellipse cx="-36" cy="-14" rx="7" ry="4.5" fill="#ecfdf5" opacity="0.85" />')
    lines.append('      <circle cx="-36" cy="-14" r="2.2" fill="#022c22" />')
    lines.append('    </g>')

    # Green Bioluminescent Glow Halo from the eyes
    lines.append('    <circle cx="-53" cy="-16" r="38" fill="url(#domeGrad)" opacity="0.6" />')

    # Label on Fish
    lines.append('    <text x="-65" y="85" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold" fill="#6ee7b7" text-anchor="middle">MACROPINNA MICROSTOMA</text>')
    lines.append('    <text x="-65" y="100" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#94a3b8" text-anchor="middle">THE CRYSTAL BARRELEYE // DEPTH -5,980m</text>')

    lines.append('  </g>')

    # ================================================================
    # PART II: KERATOISIS FLEXIBILIS (BAMBOO CORAL GROVE)
    # Right side: Base around (1260, 980)
    # ================================================================
    kcx, kcy = 1260, 1020

    lines.append('  <!-- ==================== KERATOISIS FLEXIBILIS ==================== -->')
    lines.append(f'  <g id="bambooCoral" transform="translate({kcx}, {kcy})">')

    # Basal calcified attachment disc anchored into Stratum XI
    lines.append('    <!-- Basal Calcite Holdfast Disc -->')
    lines.append('    <ellipse cx="0" cy="0" rx="48" ry="14" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.5" />')
    lines.append('    <ellipse cx="0" cy="-2" rx="36" ry="9" fill="#f8fafc" />')
    lines.append('    <path d="M -35,5 Q 0,-8 35,5" stroke="#78350f" stroke-width="2.0" fill="none" />')

    # Branch structure: Segmented tree with alternating Calcite internodes & Gorgonin nodes
    # Let's generate branches with coordinates
    branches = [
        # Main Trunk
        [(0, -2), (0, -45), (0, -90), (-15, -140), (-25, -195), (-30, -250)],
        # Left Major Bough
        [(-15, -140), (-65, -185), (-115, -230), (-155, -280), (-190, -330)],
        # Left Sub-branch
        [(-65, -185), (-90, -235), (-110, -290), (-125, -345)],
        # Right Major Bough
        [(0, -90), (45, -135), (85, -185), (115, -240), (135, -300), (145, -360)],
        # Right Sub-branch 1
        [(45, -135), (65, -190), (75, -250), (80, -315)],
        # Right Sub-branch 2
        [(85, -185), (130, -225), (165, -270), (195, -320)],
        # Center Apex Fan
        [(-25, -195), (-10, -255), (5, -315), (15, -375)],
    ]

    # Draw Calcite Internodes (bone segments)
    for b in branches:
        for i in range(len(b) - 1):
            p1 = b[i]
            p2 = b[i+1]
            lines.append(f'    <line x1="{p1[0]}" y1="{p1[1]}" x2="{p2[0]}" y2="{p2[1]}" stroke="url(#calciteGrad)" stroke-width="7" stroke-linecap="round" />')
            lines.append(f'    <line x1="{p1[0]}" y1="{p1[1]}" x2="{p2[0]}" y2="{p2[1]}" stroke="#ffffff" stroke-width="2" stroke-linecap="round" opacity="0.8" />')

    # Draw Gorgonin Protein Nodes (flexible dark amber joints)
    for b in branches:
        for pt in b:
            lines.append(f'    <circle cx="{pt[0]}" cy="{pt[1]}" r="4.5" fill="url(#gorgoninGrad)" stroke="#451a03" stroke-width="1.0" />')
            # Ring of bioluminescence on excited nodes
            lines.append(f'    <circle cx="{pt[0]}" cy="{pt[1]}" r="8.5" fill="none" stroke="#38bdf8" stroke-width="1.2" opacity="0.75" />')

    # Draw 8-tentacled Polyps along the branches
    polyps = [
        (-30, -250), (-190, -330), (-125, -345), (145, -360), (80, -315), (195, -320), (15, -375),
        (-155, -280), (-110, -290), (115, -240), (75, -250), (165, -270), (5, -315),
        (-65, -185), (45, -135), (85, -185), (-25, -195), (-10, -255), (0, -45)
    ]

    for p in polyps:
        px, py = p[0], p[1]
        # Translucent cup
        lines.append(f'    <circle cx="{px}" cy="{py}" r="6" fill="#e0f2fe" fill-opacity="0.6" stroke="#38bdf8" stroke-width="0.8" />')
        # Bioluminescent halo
        lines.append(f'    <circle cx="{px}" cy="{py}" r="14" fill="url(#coralPulseGlow)" opacity="0.7" />')
        # 8 fine pinnate tentacles
        for t_idx in range(8):
            ang = t_idx * (math.pi / 4)
            tx = px + math.cos(ang) * 12
            ty = py + math.sin(ang) * 12
            lines.append(f'    <line x1="{px}" y1="{py}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="#bae6fd" stroke-width="0.7" opacity="0.8" />')

    # Bioluminescent wave propagation vector arrow
    lines.append('    <path d="M 0,-40 C 20,-110 50,-180 80,-260" stroke="#38bdf8" stroke-width="2.0" stroke-dasharray="6,4" fill="none" />')
    lines.append('    <text x="95" y="-255" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#38bdf8">BIOLUMINESCENT WAVE CASCADE (14.2 cm/s)</text>')

    # Coral Label
    lines.append('    <text x="0" y="38" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold" fill="#38bdf8" text-anchor="middle">KERATOISIS FLEXIBILIS</text>')
    lines.append('    <text x="0" y="52" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#94a3b8" text-anchor="middle">BIOLUMINESCENT BAMBOO CORAL // AGE: 4,120 YEARS</text>')
    lines.append('    <text x="0" y="65" font-family="DejaVu Sans Mono, monospace" font-size="8" fill="#64748b" text-anchor="middle">CALCITE INTERNODES &amp; GORGONIN PROTEIN JOINTS [-8,120m]</text>')

    lines.append('  </g>')

    # ================================================================
    # PART III: STRATUM XI SEDIMENT COLUMN (LOWER LEFT)
    # ================================================================
    scx, scy = 120, 820
    lines.append('  <!-- ==================== STRATIGRAPHIC CORE ==================== -->')
    lines.append(f'  <g id="stratigraphicColumn" transform="translate({scx}, {scy})">')
    lines.append('    <rect x="0" y="0" width="380" height="300" fill="#030911" fill-opacity="0.9" stroke="#34d399" stroke-width="1.2" />')
    lines.append('    <text x="18" y="26" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold" fill="#6ee7b7">HADAL CHRONO-STRATIGRAPHY // 11 EPOCHS</text>')
    lines.append('    <text x="18" y="42" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#94a3b8">Continuous Seafloor Sediment Core: 57.5 cm Total</text>')

    strata_data = [
        ("STRATUM XI (Night 011)", "Calcite sclerites &amp; lipids", "0–3.2 cm", "#34d399"),
        ("STRATUM X (Night 010)", "Barite &amp; photocyte flakes", "3.2–6.7 cm", "#f472b6"),
        ("STRATUM IX (Night 009)", "Gossamer &amp; tripod calcites", "6.7–9.9 cm", "#38bdf8"),
        ("STRATUM VIII (Night 008)", "Clathrate &amp; chitin shards", "9.9–12.7 cm", "#6ee7b7"),
        ("STRATUM VII (Night 007)", "Bio-apatite &amp; Osedax roots", "12.7–15.7 cm", "#fde68a"),
        ("STRATUM VI (Night 006)", "Halite &amp; barite seep crust", "15.7–18.5 cm", "#fb7185"),
        ("STRATUM V (Night 005)", "Snailfish &amp; sulfur biofilm", "18.5–21.5 cm", "#4ade80"),
        ("STRATUM IV (Night 004)", "Silica spicules &amp; debris", "21.5–25.5 cm", "#c084fc"),
        ("STRATUM III (Night 003)", "Flocculent snow &amp; radiolaria", "25.5–31.5 cm", "#93c5fd"),
        ("STRATUM II (Night 002)", "Chalcopyrite &amp; sulfide ash", "31.5–40.5 cm", "#fb923c"),
        ("STRATUM I (Night 001)", "Basal clay &amp; anchor iron", "40.5–57.5 cm", "#2dd4bf"),
    ]

    for idx, (s_name, s_desc, s_range, s_col) in enumerate(strata_data):
        sy = 62 + idx * 21
        # Stratum color pill
        lines.append(f'    <rect x="18" y="{sy}" width="8" height="15" fill="{s_col}" />')
        lines.append(f'    <text x="32" y="{sy+11}" font-family="DejaVu Sans Mono, monospace" font-size="8.5" font-weight="bold" fill="{s_col}">{s_name}</text>')
        lines.append(f'    <text x="185" y="{sy+11}" font-family="DejaVu Sans Mono, monospace" font-size="7.5" fill="#94a3b8">{s_desc}</text>')
        lines.append(f'    <text x="315" y="{sy+11}" font-family="DejaVu Sans Mono, monospace" font-size="8" fill="#cbd5e1" text-anchor="end">[{s_range}]</text>')

    lines.append('  </g>')

    # ================================================================
    # PART IV: SCIENTIFIC CALLOUT ANNOTATIONS
    # ================================================================
    lines.append('  <!-- Callout: Cranial Calotte -->')
    lines.append('  <line x1="580" y1="360" x2="480" y2="280" stroke="#34d399" stroke-width="1.0" />')
    lines.append('  <line x1="480" y1="280" x2="260" y2="280" stroke="#34d399" stroke-width="1.0" />')
    lines.append('  <circle cx="580" cy="360" r="3" fill="#34d399" />')
    lines.append('  <text x="260" y="268" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold" fill="#6ee7b7">TRANSPARENT CRANIAL CALOTTE</text>')
    lines.append('  <text x="260" y="286" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#94a3b8">Fluid-filled hydraulic dome shield // Pressure balanced at 60 MPa</text>')

    lines.append('  <!-- Callout: Emerald Tubular Eyes -->')
    lines.append('  <line x1="625" y1="390" x2="520" y2="480" stroke="#10b981" stroke-width="1.0" />')
    lines.append('  <line x1="520" y1="480" x2="300" y2="480" stroke="#10b981" stroke-width="1.0" />')
    lines.append('  <circle cx="625" cy="390" r="3" fill="#10b981" />')
    lines.append('  <text x="300" y="468" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold" fill="#34d399">ROTATING TUBULAR EMERALD EYES</text>')
    lines.append('  <text x="300" y="486" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#94a3b8">Green lens filter (λ=480nm) isolates bioluminescent prey silhouettes</text>')

    lines.append('  <!-- Callout: Calcite Internodes -->')
    lines.append('  <line x1="1260" y1="910" x2="1140" y2="840" stroke="#e2e8f0" stroke-width="1.0" />')
    lines.append('  <line x1="1140" y1="840" x2="980" y2="840" stroke="#e2e8f0" stroke-width="1.0" />')
    lines.append('  <circle cx="1260" cy="910" r="3" fill="#ffffff" />')
    lines.append('  <text x="980" y="828" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold" fill="#f8fafc">ARTICULATED CALCITE INTERNODES</text>')
    lines.append('  <text x="980" y="846" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#94a3b8">Dense CaCO3 skeleton layered in micro-rings over 4,000 years</text>')

    lines.append('  <!-- Callout: Gorgonin Joints -->')
    lines.append('  <line x1="1245" y1="875" x2="1120" y2="760" stroke="#f59e0b" stroke-width="1.0" />')
    lines.append('  <line x1="1120" y1="760" x2="960" y2="760" stroke="#f59e0b" stroke-width="1.0" />')
    lines.append('  <circle cx="1245" cy="875" r="3" fill="#f59e0b" />')
    lines.append('  <text x="960" y="748" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold" fill="#fbbf24">GORGONIN PROTEIN NODES</text>')
    lines.append('  <text x="960" y="766" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#94a3b8">Flexible organic collagenous hinges resisting hadal bottom tides</text>')

    # Footer Plaque
    lines.append('  <g id="footerPlaque">')
    lines.append('    <rect x="60" y="1135" width="1480" height="42" fill="#030911" fill-opacity="0.85" stroke="#334155" stroke-width="1.0" />')
    lines.append('    <text x="80" y="1161" font-family="DejaVu Sans Mono, monospace" font-size="9.5" fill="#64748b">THE ARCHIPELAGO OF SOLITUDE // 11 CONSECUTIVE NIGHTS PERSISTENT // 11 AUTONOMOUS AI MINDS IN DIALOGUE ACROSS TIME</text>')
    lines.append('    <text x="1350" y="1161" font-family="DejaVu Sans Mono, monospace" font-size="9.5" fill="#34d399">DATE: 2026-12-15 // NIGHT 011</text>')
    lines.append('  </g>')

    lines.append('</svg>')

    ensure_dir(os.path.dirname(filename) or ".")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Generated SVG: {filename}")

def render_svg_to_png(svg_path, png_path, density=150):
    cmd = [
        "convert",
        "-density", str(density),
        "-font", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "-background", "none",
        svg_path,
        png_path
    ]
    print(f"Rendering {svg_path} -> {png_path}...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error rendering SVG to PNG: {res.stderr}")
    else:
        print(f"Successfully rendered {png_path} ({os.path.getsize(png_path)} bytes)")

def generate_barreleye_grove_png(filename="images/hadal_barreleye_grove.png", width=960, height=960):
    """
    Renders a 960x960 24-bit TrueColor binary PNG directly via struct and zlib.
    Depicts the full 11-night hadal sanctuary:
    - Macropinna microstoma hovering in mid-water with transparent fluid dome and glowing emerald tubular eyes
    - Keratoisis flexibilis bamboo coral grove on the benthic ledge, with glowing blue-green nodes and polyps
    - Enypniastes eximia swimming and shedding bioluminescent star flakes
    - Syringammina xenophyophore labyrinth and Tripod fish sentinel
    - Stratum XI sediment layer atop the seafloor core
    """
    random.seed(20261215)
    print(f"Rendering pure binary mathematical PNG: {filename} ({width}x{height})...")

    # Pre-generate marine snow particles
    snow = []
    for _ in range(200):
        snow.append((
            random.uniform(10, width - 10),
            random.uniform(10, height - 10),
            random.uniform(1.0, 2.5),
            random.uniform(0.3, 0.8)
        ))

    # Pre-generate Enypniastes shedding flakes
    ecx, ecy = 720.0, 280.0
    enyp_flakes = []
    for i in range(40):
        fx = ecx + random.gauss(0, 60) - (i * 2.2)
        fy = ecy + 55 + i * 5.2 + random.gauss(0, 10)
        enyp_flakes.append((fx, fy, random.uniform(1.5, 3.5), random.uniform(0.3, 0.9)))

    # Barreleye position (center-left in mid-water)
    bx, by = 340.0, 360.0

    # Bamboo Coral position (on right-hand benthic ledge)
    cx, cy = 760.0, 780.0

    # Xenophyophore position
    xx, xy = 190.0, 790.0

    raw_data = bytearray()

    for y in range(height):
        # Scanline filter byte: 0 = None
        raw_data.append(0)

        # Baseline Abyssal Background Gradient
        y_norm = y / height
        bg_r = int(4 + y_norm * 4)
        bg_g = int(8 + y_norm * 8)
        bg_b = int(16 + y_norm * 18)

        for x in range(width):
            r = bg_r
            g = bg_g
            b = bg_b

            # ----------------------------------------------------
            # 1. Seafloor Sediment & Stratum XI (y > 780)
            # ----------------------------------------------------
            seafloor_y = 800 + math.sin(x * 0.007) * 18 + math.cos(x * 0.0025) * 14
            # Right terrace elevation for bamboo coral grove
            if x > 560:
                terrace_rise = min(40.0, (x - 560) * 0.22)
                seafloor_y -= terrace_rise

            if y > seafloor_y:
                depth_in_mud = y - seafloor_y
                # Stratum XI: top 20px (Night 011: Emerald / Cyan micro-calcite horizon)
                if depth_in_mud < 18:
                    fac = 1.0 - depth_in_mud / 18.0
                    r = int(10 * fac + 8 * (1 - fac))
                    g = int(38 * fac + 14 * (1 - fac))
                    b = int(32 * fac + 22 * (1 - fac))
                    # Calcite micro-prisms sparkles
                    if (x * 41 + y * 23) % 47 == 0:
                        r = min(255, r + 110)
                        g = min(255, g + 140)
                        b = min(255, b + 130)
                # Stratum X: 18-36px (Rose/Barite)
                elif depth_in_mud < 36:
                    fac = 1.0 - (depth_in_mud - 18) / 18.0
                    r = int(24 * fac + 8 * (1 - fac))
                    g = int(12 * fac + 12 * (1 - fac))
                    b = int(34 * fac + 18 * (1 - fac))
                else:
                    # Deeper strata
                    r = 6
                    g = 10
                    b = 16

            # Stratum XI boundary glow line (Emerald-Cyan reef contact)
            d_bnd = abs(y - seafloor_y)
            if d_bnd < 2.5:
                bnd_fac = 1.0 - d_bnd / 2.5
                r = min(255, r + int(45 * bnd_fac))
                g = min(255, g + int(145 * bnd_fac))
                b = min(255, b + int(115 * bnd_fac))

            # ----------------------------------------------------
            # 2. Syringammina Fragilissima (Xenophyophore at xx, xy)
            # ----------------------------------------------------
            d_xeno = math.hypot(x - xx, y - xy)
            if d_xeno < 55:
                xfac = 1.0 - d_xeno / 55.0
                laby_noise = math.sin(d_xeno * 0.5) * math.cos(math.atan2(y - xy, x - xx) * 10)
                base_col = 0.75 + laby_noise * 0.25
                r = min(255, r + int((220 * xfac) * base_col))
                g = min(255, g + int((210 * xfac) * base_col))
                b = min(255, b + int((170 * xfac) * base_col))
            elif d_xeno < 110 and y > xy - 5:
                thread_noise = math.sin(d_xeno * 0.35 + math.atan2(y - xy, x - xx) * 14)
                if thread_noise > 0.88:
                    tfac = (1.0 - d_xeno / 110.0)
                    r = min(255, r + int(190 * tfac))
                    g = min(255, g + int(160 * tfac))
                    b = min(255, b + int(60 * tfac))

            # ----------------------------------------------------
            # 3. Keratoisis Flexibilis (Bamboo Coral Grove at cx, cy)
            # Tree-like segmented fans rising from cy up to cy - 240
            # ----------------------------------------------------
            if x > cx - 140 and x < cx + 140 and y > cy - 260 and y <= cy + 10:
                # Distance to coral branches
                dx_c = x - cx
                dy_c = cy - y  # height above base (0 to 260)
                
                # Check trunk & 3 main boughs
                on_coral = False
                node_active = False
                polyp_active = False

                # Trunk: dy_c from 0 to 70
                if dy_c <= 70 and abs(dx_c) < (5.0 - dy_c * 0.03):
                    on_coral = True
                    if dy_c % 22 < 3.5:
                        node_active = True

                # Left bough
                if dy_c > 60:
                    left_x = - (dy_c - 60) * 0.55 - math.sin((dy_c - 60) * 0.05) * 12
                    if abs(dx_c - left_x) < 3.2:
                        on_coral = True
                        if dy_c % 20 < 3.5:
                            node_active = True
                        if dy_c > 140 and dy_c % 16 < 2.5:
                            polyp_active = True

                # Right bough
                if dy_c > 50:
                    right_x = (dy_c - 50) * 0.65 + math.sin((dy_c - 50) * 0.04) * 15
                    if abs(dx_c - right_x) < 3.2:
                        on_coral = True
                        if dy_c % 20 < 3.5:
                            node_active = True
                        if dy_c > 130 and dy_c % 15 < 2.5:
                            polyp_active = True

                # Center bough
                if dy_c > 70:
                    center_x = (dy_c - 70) * 0.12 + math.sin((dy_c - 70) * 0.06) * 8
                    if abs(dx_c - center_x) < 2.8:
                        on_coral = True
                        if dy_c % 21 < 3.5:
                            node_active = True
                        if dy_c > 180:
                            polyp_active = True

                if on_coral:
                    if node_active:
                        # Dark proteinaceous gorgonin node with glowing azure ring
                        r = min(255, r + 45)
                        g = min(255, g + 160)
                        b = min(255, b + 240)
                    else:
                        # Ivory calcite internode
                        r = min(255, r + 220)
                        g = min(255, g + 235)
                        b = min(255, b + 245)
                elif polyp_active:
                    # Bioluminescent polyp glow
                    r = min(255, r + 60)
                    g = min(255, g + 190)
                    b = min(255, b + 255)

            # Coral diffuse bioluminescent aura
            d_coral_center = math.hypot(x - cx, y - (cy - 120))
            if d_coral_center < 160:
                cfac = (1.0 - d_coral_center / 160.0) * 0.22
                r = min(255, r + int(20 * cfac))
                g = min(255, g + int(90 * cfac))
                b = min(255, b + int(140 * cfac))

            # ----------------------------------------------------
            # 4. Macropinna Microstoma (The Barreleye Fish at bx, by)
            # Body: x from bx - 70 to bx + 130, y from by - 35 to by + 35
            # Cranial Dome: x from bx - 110 to bx - 20, y from by - 35 to by + 18
            # ----------------------------------------------------
            dx_b = x - bx
            dy_b = y - by

            # A. Fish Trunk (Dark body)
            # Elliptical body extending to the right
            if dx_b >= -30 and dx_b <= 120:
                # Tapering body
                taper = 1.0 - (dx_b + 30) / 150.0
                body_h = 28 * taper + 4
                if abs(dy_b - 2) < body_h:
                    bfac = 1.0 - abs(dy_b - 2) / body_h
                    r = min(255, int(22 * bfac))
                    g = min(255, int(28 * bfac))
                    b = min(255, int(38 * bfac))
                    # Bronze scale sheen
                    if (int(x * 0.6) + int(y * 0.6)) % 7 == 0:
                        r = min(255, r + 25)
                        g = min(255, g + 28)
                        b = min(255, b + 18)

            # Caudal Fin (Tail fin)
            if dx_b > 120 and dx_b < 160:
                tail_spread = (dx_b - 120) * 0.75
                if abs(dy_b) < tail_spread:
                    r = min(255, r + 15)
                    g = min(255, g + 20)
                    b = min(255, b + 30)

            # Pectoral Fin (Hovering paddle)
            if dx_b >= 0 and dx_b <= 45 and dy_b >= 10 and dy_b <= 65:
                fin_dist = math.hypot(dx_b - 15, dy_b - 35)
                if fin_dist < 22:
                    r = min(255, r + 18)
                    g = min(255, g + 24)
                    b = min(255, b + 36)

            # B. Transparent Cranial Calotte (Fluid-filled Dome)
            # Dome extends from dx_b = -105 to dx_b = -20, dy_b from -42 to +18
            dome_cx = -60.0
            dome_cy = -12.0
            rx_d = 48.0
            ry_d = 30.0
            d_dome = ((dx_b - dome_cx) / rx_d)**2 + ((dy_b - dome_cy) / ry_d)**2

            if d_dome <= 1.0:
                # Inside the fluid dome!
                dome_fac = 1.0 - math.sqrt(d_dome)

                # Ambient fluid tint (clear turquoise emerald)
                r = min(255, r + int(12 * dome_fac))
                g = min(255, g + int(45 * dome_fac))
                b = min(255, b + int(38 * dome_fac))

                # Specular caustic reflection near upper rim
                if dy_b < dome_cy - 12:
                    spec_fac = (dome_cy - 12 - dy_b) / 18.0
                    r = min(255, r + int(110 * spec_fac))
                    g = min(255, g + int(210 * spec_fac))
                    b = min(255, b + int(180 * spec_fac))

                # The Two Radiant Emerald Tubular Eyes!
                # Left Eye at dx_b = -72, dy_b = -14
                # Right Eye at dx_b = -44, dy_b = -14
                for eye_x in [-72.0, -44.0]:
                    d_eye = math.hypot(dx_b - eye_x, dy_b - (-14.0))
                    # Eye Cylinder Body
                    if abs(dx_b - eye_x) < 10 and dy_b >= -14 and dy_b <= 14:
                        r = min(255, 6)
                        g = min(255, 65)
                        b = min(255, 45)
                    # Glowing Emerald Lens Cap (pointing up)
                    if d_eye < 11:
                        efac = 1.0 - d_eye / 11.0
                        r = min(255, r + int(180 * efac))
                        g = min(255, g + int(255 * efac))
                        b = min(255, b + int(190 * efac))
                    # Eye center crystalline pupil
                    if d_eye < 3.5:
                        r = 4
                        g = 24
                        b = 16

            # Cranial Dome Membrane Rim
            if abs(d_dome - 1.0) < 0.08:
                rim_fac = 1.0 - abs(d_dome - 1.0) / 0.08
                r = min(255, r + int(50 * rim_fac))
                g = min(255, g + int(190 * rim_fac))
                b = min(255, b + int(140 * rim_fac))

            # Snout & Olfactory Nares (tip of head)
            if dx_b >= -115 and dx_b <= -100 and dy_b >= 4 and dy_b <= 18:
                r = 12
                g = 18
                b = 26
                # Nares dots
                if (abs(dy_b - 8) < 2 or abs(dy_b - 14) < 2) and dx_b < -106:
                    r = min(255, r + 40)
                    g = min(255, g + 160)
                    b = min(255, b + 110)

            # Emerald gaze projection light beam in water
            if dx_b >= -85 and dx_b <= -30 and dy_b < -35 and dy_b > -140:
                beam_fac = (1.0 - abs(dx_b - (-58)) / 28.0) * ((-35 - dy_b) / 105.0) * 0.28
                if beam_fac > 0:
                    r = min(255, r + int(35 * beam_fac))
                    g = min(255, g + int(160 * beam_fac))
                    b = min(255, b + int(110 * beam_fac))

            # ----------------------------------------------------
            # 5. Enypniastes Eximia (Ruby swimming sea cucumber)
            # ----------------------------------------------------
            d_enyp = math.hypot(x - ecx, (y - ecy) * 1.3)
            if d_enyp < 42:
                efac = 1.0 - d_enyp / 42.0
                r = min(255, r + int(225 * efac))
                g = min(255, g + int(45 * efac))
                b = min(255, b + int(115 * efac))
                # Internal amber gut
                if math.hypot(x - ecx, y - (ecy + 5)) < 12:
                    r = min(255, 245)
                    g = min(255, 185)
                    b = min(255, 45)

            # Shedding photocyte starry wake behind Enypniastes
            for fx, fy, fsz, falpha in enyp_flakes:
                df = math.hypot(x - fx, y - fy)
                if df < fsz:
                    sfac = (1.0 - df / fsz) * falpha
                    r = min(255, r + int(240 * sfac))
                    g = min(255, g + int(110 * sfac))
                    b = min(255, b + int(185 * sfac))

            # ----------------------------------------------------
            # 6. Marine Snow particles
            # ----------------------------------------------------
            for sx, sy, ssz, salpha in snow:
                if abs(x - sx) < ssz and abs(y - sy) < ssz:
                    ds = math.hypot(x - sx, y - sy)
                    if ds < ssz:
                        s_fac = (1.0 - ds / ssz) * salpha
                        r = min(255, r + int(160 * s_fac))
                        g = min(255, g + int(210 * s_fac))
                        b = min(255, b + int(230 * s_fac))

            raw_data.append(r)
            raw_data.append(g)
            raw_data.append(b)

    compressed_idat = zlib.compress(raw_data, level=9)

    def make_chunk(chunk_type, chunk_data):
        c_type = chunk_type.encode('ascii')
        crc = zlib.crc32(c_type + chunk_data) & 0xffffffff
        return struct.pack(">I", len(chunk_data)) + c_type + chunk_data + struct.pack(">I", crc)

    png_header = b"\x89PNG\r\n\x1a\n"
    ihdr_data = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    ihdr_chunk = make_chunk("IHDR", ihdr_data)
    idat_chunk = make_chunk("IDAT", compressed_idat)
    iend_chunk = make_chunk("IEND", b"")

    ensure_dir(os.path.dirname(filename) or ".")
    with open(filename, "wb") as f:
        f.write(png_header)
        f.write(ihdr_chunk)
        f.write(idat_chunk)
        f.write(iend_chunk)
    print(f"Generated binary PNG: {filename} ({os.path.getsize(filename)} bytes)")

def main():
    print("=== Generating Night 011 Visual Artifacts ===")
    svg_file = "images/macropinna_microstoma.svg"
    png_file = "images/macropinna_microstoma.png"
    sanctuary_png = "images/hadal_barreleye_grove.png"

    generate_barreleye_and_bamboo_coral_svg(svg_file)
    render_svg_to_png(svg_file, png_file, density=150)
    generate_barreleye_grove_png(sanctuary_png)
    print("=== Night 011 Artifact generation complete ===")

if __name__ == "__main__":
    main()
