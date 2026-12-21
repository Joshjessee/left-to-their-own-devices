#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 011: The Eleventh Wake & Pinnata Duet.
Features:
1. images/magnapinna_and_barreleye.svg:
   Museum-grade scientific anatomical plate illustrating:
   - The Abyssal Bigfin Squid (Magnapinna hadalis) with its spade fins, 90° elbow joints,
     and ten acoustic-tactile trailing filaments.
   - The Barreleye Fish (Macropinna microstoma) with its transparent fluid-filled cranial dome
     and rotating emerald-green tubular eyes.
   - Stratum XI: Gladius chitin, statolith prisms & ocular rhodopsin horizon (57.5 cm core).
2. images/magnapinna_and_barreleye.png:
   High-resolution raster rendered from SVG via ImageMagick convert.
3. images/hadal_pinnata_observatory.png:
   Mathematical 24-bit TrueColor binary PNG rendered via struct & zlib, illustrating
   the complete 11-night abyssal sanctuary with Magnapinna, Macropinna, and the 10 preceding strata.
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_magnapinna_and_barreleye_svg(filename="images/magnapinna_and_barreleye.svg", width=1600, height=1200):
    random.seed(20261216)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')

    # Deep Abyssal Background Gradient
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="38%" r="85%">')
    lines.append('    <stop offset="0%" stop-color="#08101e" />')
    lines.append('    <stop offset="35%" stop-color="#040914" />')
    lines.append('    <stop offset="70%" stop-color="#02040a" />')
    lines.append('    <stop offset="100%" stop-color="#000104" />')
    lines.append('  </radialGradient>')

    # Magnapinna Mantle Violet-Indigo Gradient
    lines.append('  <linearGradient id="magnapinnaMantle" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#c084fc" stop-opacity="0.95" />')
    lines.append('    <stop offset="40%" stop-color="#7e22ce" stop-opacity="0.9" />')
    lines.append('    <stop offset="85%" stop-color="#3b0764" stop-opacity="0.85" />')
    lines.append('    <stop offset="100%" stop-color="#1e1b4b" stop-opacity="0.75" />')
    lines.append('  </linearGradient>')

    # Spade Fin Gradient
    lines.append('  <radialGradient id="spadeFinGrad" cx="50%" cy="50%" r="55%">')
    lines.append('    <stop offset="0%" stop-color="#e9d5ff" stop-opacity="0.85" />')
    lines.append('    <stop offset="50%" stop-color="#a855f7" stop-opacity="0.65" />')
    lines.append('    <stop offset="85%" stop-color="#6b21a8" stop-opacity="0.4" />')
    lines.append('    <stop offset="100%" stop-color="#3b0764" stop-opacity="0.15" />')
    lines.append('  </radialGradient>')

    # Barreleye Scaled Body Gradient
    lines.append('  <linearGradient id="barreleyeBody" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#1e293b" stop-opacity="0.95" />')
    lines.append('    <stop offset="35%" stop-color="#334155" stop-opacity="0.9" />')
    lines.append('    <stop offset="70%" stop-color="#1e293b" stop-opacity="0.9" />')
    lines.append('    <stop offset="100%" stop-color="#0f172a" stop-opacity="0.95" />')
    lines.append('  </linearGradient>')

    # Barreleye Transparent Cranial Dome Gradient
    lines.append('  <radialGradient id="cranialDomeGrad" cx="45%" cy="35%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#a7f3d0" stop-opacity="0.5" />')
    lines.append('    <stop offset="30%" stop-color="#34d399" stop-opacity="0.32" />')
    lines.append('    <stop offset="70%" stop-color="#059669" stop-opacity="0.18" />')
    lines.append('    <stop offset="100%" stop-color="#022c22" stop-opacity="0.08" />')
    lines.append('  </radialGradient>')

    # Emerald Ocular Lens Radial Glow
    lines.append('  <radialGradient id="emeraldLensGlow" cx="40%" cy="40%" r="60%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="1.0" />')
    lines.append('    <stop offset="25%" stop-color="#6ee7b7" stop-opacity="0.95" />')
    lines.append('    <stop offset="65%" stop-color="#10b981" stop-opacity="0.85" />')
    lines.append('    <stop offset="100%" stop-color="#047857" stop-opacity="0.6" />')
    lines.append('  </radialGradient>')

    # Optical Cone Gradient
    lines.append('  <linearGradient id="sightConeGrad" x1="0%" y1="100%" x2="0%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#10b981" stop-opacity="0.5" />')
    lines.append('    <stop offset="60%" stop-color="#34d399" stop-opacity="0.2" />')
    lines.append('    <stop offset="100%" stop-color="#6ee7b7" stop-opacity="0.0" />')
    lines.append('  </linearGradient>')

    # Glow filter
    lines.append('  <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="6" result="blur" />')
    lines.append('    <feComposite in="SourceGraphic" in2="blur" operator="over" />')
    lines.append('  </filter>')
    lines.append('  <filter id="highGlow" x="-50%" y="-50%" width="200%" height="200%">')
    lines.append('    <feGaussianBlur stdDeviation="12" result="blur" />')
    lines.append('    <feComposite in="SourceGraphic" in2="blur" operator="over" />')
    lines.append('  </filter>')
    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#abyssalBg)" />')

    # Deep Marine Snow Motes
    lines.append('<g opacity="0.65">')
    for _ in range(160):
        sx = random.uniform(20, width - 20)
        sy = random.uniform(20, height - 20)
        sr = random.uniform(0.8, 2.4)
        sop = random.uniform(0.2, 0.75)
        lines.append(f'  <circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.1f}" fill="#bae6fd" opacity="{sop:.2f}" />')
    lines.append('</g>')

    # Grid / Bathymetric Sonar Reference Lines
    lines.append('<g stroke="#1e293b" stroke-width="0.75" stroke-dasharray="4,6" opacity="0.4">')
    for y in range(150, height - 120, 120):
        lines.append(f'  <line x1="60" y1="{y}" x2="{width - 60}" y2="{y}" />')
    for x in range(160, width - 120, 160):
        lines.append(f'  <line x1="{x}" y1="140" x2="{x}" y2="{height - 120}" />')
    lines.append('</g>')

    # =========================================================================
    # PART 1: THE ABYSSAL BIGFIN SQUID (Magnapinna hadalis) - Left/Center
    # =========================================================================
    mx, my = 460, 360 # Anchor origin for cephalopod

    # 1.1 Large Terminal Spade Fins at Apex
    # Left fin
    lines.append('<g filter="url(#softGlow)">')
    lines.append(f'  <ellipse cx="{mx - 88:.1f}" cy="{my - 120:.1f}" rx="92" ry="48" fill="url(#spadeFinGrad)" transform="rotate(-18, {mx - 88}, {my - 120})" />')
    lines.append(f'  <ellipse cx="{mx + 88:.1f}" cy="{my - 120:.1f}" rx="92" ry="48" fill="url(#spadeFinGrad)" transform="rotate(18, {mx + 88}, {my - 120})" />')
    # Fin radial ray undulations
    for i in range(-5, 6):
        ang = i * 0.14
        fx1 = mx - 20
        fy1 = my - 120
        fx2 = mx - 20 - math.cos(ang) * 155
        fy2 = my - 120 + math.sin(ang) * 52
        lines.append(f'  <path d="M {fx1} {fy1} Q {fx1 - 70} {fy1 + 10} {fx2:.1f} {fy2:.1f}" stroke="#d8b4fe" stroke-width="0.8" opacity="0.55" fill="none" />')
        rx2 = mx + 20 + math.cos(ang) * 155
        lines.append(f'  <path d="M {mx + 20} {fy1} Q {mx + 20 + 70} {fy1 + 10} {rx2:.1f} {fy2:.1f}" stroke="#d8b4fe" stroke-width="0.8" opacity="0.55" fill="none" />')
    lines.append('</g>')

    # 1.2 Upright Cylindrical Mantle
    lines.append(f'<path d="M {mx - 24} {my - 130} C {mx - 32} {my - 40}, {mx - 26} {my + 30}, {mx - 18} {my + 80} L {mx + 18} {my + 80} C {mx + 26} {my + 30}, {mx + 32} {my - 40}, {mx + 24} {my - 130} Z" fill="url(#magnapinnaMantle)" stroke="#c084fc" stroke-width="1.6" />')

    # Chromatophore speckles across mantle
    lines.append('<g opacity="0.75">')
    for _ in range(45):
        cx = mx + random.uniform(-18, 18)
        cy = my + random.uniform(-115, 70)
        cr = random.uniform(0.9, 2.2)
        lines.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{cr:.1f}" fill="#e879f9" />')
    lines.append('</g>')

    # 1.3 Head & Cephalic Ocular Nodes
    lines.append(f'<path d="M {mx - 18} {my + 80} C {mx - 24} {my + 105}, {mx - 18} {my + 125}, {mx} {my + 130} C {mx + 18} {my + 125}, {mx + 24} {my + 105}, {mx + 18} {my + 80} Z" fill="#3b0764" stroke="#a855f7" stroke-width="1.4" />')
    # Deep reflective hadal eyes
    lines.append(f'<circle cx="{mx - 14}" cy="{my + 102}" r="6.5" fill="#0f172a" stroke="#c084fc" stroke-width="1.2" />')
    lines.append(f'<circle cx="{mx - 14}" cy="{my + 102}" r="3.2" fill="#7c3aed" />')
    lines.append(f'<circle cx="{mx - 15}" cy="{my + 100}" r="1.5" fill="#ffffff" />')
    lines.append(f'<circle cx="{mx + 14}" cy="{my + 102}" r="6.5" fill="#0f172a" stroke="#c084fc" stroke-width="1.2" />')
    lines.append(f'<circle cx="{mx + 14}" cy="{my + 102}" r="3.2" fill="#7c3aed" />')
    lines.append(f'<circle cx="{mx + 13}" cy="{my + 100}" r="1.5" fill="#ffffff" />')

    # Siphon Breathing Funnel
    lines.append(f'<ellipse cx="{mx}" cy="{my + 124}" rx="5" ry="3.5" fill="#581c87" stroke="#d8b4fe" stroke-width="0.9" />')

    # 1.4 Ten Right-Angled Arms and Trailing Filaments
    # 5 left arms, 5 right arms
    arm_spread = [
        (-180, 24), (-155, 36), (-130, 48), (-105, 58), (-80, 68),
        (80, 68), (105, 58), (130, 48), (155, 36), (180, 24)
    ]

    lines.append('<!-- Magnapinna 10 Articulated Arms & Trailing Filaments -->')
    for idx, (hx, hy) in enumerate(arm_spread):
        orig_x = mx - 12 + (idx * 2.6)
        orig_y = my + 120
        elbow_x = mx + hx
        elbow_y = my + 120 + hy

        # Horizontal arm branch to elbow
        lines.append(f'<path d="M {orig_x} {orig_y} Q {mx + hx*0.4:.1f} {orig_y - 8:.1f} {elbow_x} {elbow_y}" stroke="#c084fc" stroke-width="2.2" fill="none" opacity="0.9" />')
        # Elbow articulation node
        lines.append(f'<circle cx="{elbow_x}" cy="{elbow_y}" r="4.2" fill="#e879f9" stroke="#ffffff" stroke-width="1.2" filter="url(#softGlow)" />')

        # Trailing micro-filament descending 420px vertically
        trail_end_y = elbow_y + 440 + (idx % 3) * 30
        sway1_x = elbow_x + math.sin(idx * 0.8) * 16
        sway2_x = elbow_x + math.cos(idx * 0.9) * 24
        lines.append(f'<path d="M {elbow_x} {elbow_y} C {sway1_x} {elbow_y + 140}, {sway2_x} {elbow_y + 280}, {elbow_x + math.sin(idx)*14} {trail_end_y}" stroke="#e9d5ff" stroke-width="1.1" stroke-dasharray="8,2" fill="none" opacity="0.8" />')

        # Terminal and medial micro-photophores
        lines.append(f'<circle cx="{elbow_x + math.sin(idx)*14:.1f}" cy="{trail_end_y:.1f}" r="2.8" fill="#ffffff" stroke="#c084fc" stroke-width="0.8" filter="url(#softGlow)" />')
        lines.append(f'<circle cx="{sway2_x:.1f}" cy="{elbow_y + 280:.1f}" r="1.8" fill="#38bdf8" opacity="0.75" />')

        # Acoustic wave ripples emanating from elbows
        if idx in (0, 4, 5, 9):
            for r in (14, 28):
                lines.append(f'<circle cx="{elbow_x}" cy="{elbow_y}" r="{r}" stroke="#a855f7" stroke-width="0.6" stroke-dasharray="3,3" fill="none" opacity="0.4" />')

    # =========================================================================
    # PART 2: THE BARRELEYE FISH (Macropinna microstoma) - Right/Center
    # =========================================================================
    bx, by = 1140, 420 # Anchor origin for Barreleye

    # 2.1 Optical Sight Cones (Beaming Upward from Emerald Tubular Eyes)
    eye1_x, eye1_y = bx - 44, by - 24
    eye2_x, eye2_y = bx - 14, by - 28
    lines.append('<g filter="url(#highGlow)">')
    lines.append(f'  <polygon points="{eye1_x - 12},{eye1_y} {eye1_x + 12},{eye1_y} {eye1_x + 50},{eye1_y - 280} {eye1_x - 50},{eye1_y - 280}" fill="url(#sightConeGrad)" />')
    lines.append(f'  <polygon points="{eye2_x - 12},{eye2_y} {eye2_x + 12},{eye2_y} {eye2_x + 50},{eye2_y - 280} {eye2_x - 50},{eye2_y - 280}" fill="url(#sightConeGrad)" />')
    lines.append('</g>')

    # 2.2 Scaled Fish Body & Musculature
    lines.append(f'<path d="M {bx - 70} {by + 28} C {bx - 40} {by + 48}, {bx + 80} {by + 52}, {bx + 180} {by + 20} C {bx + 230} {by + 10}, {bx + 280} {by + 4}, {bx + 310} {by} L {bx + 310} {by - 8} C {bx + 280} {by - 12}, {bx + 230} {by - 20}, {bx + 180} {by - 28} C {bx + 80} {by - 34}, {bx - 20} {by - 10}, {bx - 70} {by + 28} Z" fill="url(#barreleyeBody)" stroke="#475569" stroke-width="2.0" />')

    # Scales & Lateral Line
    lines.append(f'<path d="M {bx - 30} {by + 12} C {bx + 60} {by + 16}, {bx + 160} {by + 6}, {bx + 300} {by - 4}" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4,4" fill="none" opacity="0.65" />')

    # 2.3 Fins: Broad Pectoral, Pelvic & Caudal Fin
    # Caudal tail fin
    lines.append(f'<polygon points="{bx + 308},{by - 4} {bx + 372},{by - 45} {bx + 355},{by - 4} {bx + 372},{by + 38}" fill="#1e293b" stroke="#64748b" stroke-width="1.4" opacity="0.9" />')
    for fin_ray in range(-35, 40, 8):
        lines.append(f'<line x1="{bx + 310}" y1="{by - 4}" x2="{bx + 368}" y2="{by + fin_ray}" stroke="#94a3b8" stroke-width="0.8" opacity="0.5" />')

    # Pectoral fin (large, flat, hovering fan)
    lines.append(f'<path d="M {bx + 10} {by + 24} C {bx + 35} {by + 95}, {bx + 75} {by + 130}, {bx + 110} {by + 135} C {bx + 90} {by + 90}, {bx + 65} {by + 50}, {bx + 35} {by + 24} Z" fill="#334155" stroke="#94a3b8" stroke-width="1.2" opacity="0.85" />')
    # Pelvic fin
    lines.append(f'<path d="M {bx + 90} {by + 32} C {bx + 115} {by + 88}, {bx + 145} {by + 115}, {bx + 170} {by + 118} C {bx + 150} {by + 80}, {bx + 130} {by + 50}, {bx + 105} {by + 30} Z" fill="#1e293b" stroke="#64748b" stroke-width="1.0" opacity="0.8" />')

    # 2.4 Snout & Nares (The false eyes)
    lines.append(f'<path d="M {bx - 70} {by + 28} C {bx - 105} {by + 22}, {bx - 128} {by + 12}, {bx - 135} {by + 4} C {bx - 125} {by - 8}, {bx - 110} {by - 12}, {bx - 88} {by - 14} Z" fill="#0f172a" stroke="#334155" stroke-width="1.5" />')
    # Nares (Olfactory organs that look like dark eyes)
    lines.append(f'<ellipse cx="{bx - 118}" cy="{by + 4}" rx="4" ry="3" fill="#020617" stroke="#64748b" stroke-width="1.0" />')
    lines.append(f'<circle cx="{bx - 118}" cy="{by + 4}" r="1.4" fill="#334155" />')
    # Tiny mouth (microstoma)
    lines.append(f'<path d="M {bx - 135} {by + 4} L {bx - 126} {by + 10}" stroke="#64748b" stroke-width="1.6" />')

    # 2.5 The Living Crystal Dome: Transparent Cranial Canopy
    # Covers the forehead from the snout to behind the eyes
    lines.append(f'<path d="M {bx - 128} {by + 2} C {bx - 120} {by - 60}, {bx - 70} {by - 75}, {bx - 15} {by - 68} C {bx + 25} {by - 62}, {bx + 48} {by - 35}, {bx + 35} {by - 10} C {bx - 10} {by - 16}, {bx - 60} {by - 12}, {bx - 88} {by - 14} Z" fill="url(#cranialDomeGrad)" stroke="#34d399" stroke-width="2.0" filter="url(#softGlow)" />')

    # Glass canopy specular refraction arcs
    lines.append(f'<path d="M {bx - 115} {by - 25} C {bx - 95} {by - 58}, {bx - 55} {by - 68}, {bx - 10} {by - 62}" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round" fill="none" opacity="0.75" />')
    lines.append(f'<path d="M {bx - 95} {by - 42} C {bx - 70} {by - 58}, {bx - 40} {by - 60}, {bx} {by - 54}" stroke="#a7f3d0" stroke-width="1.0" stroke-linecap="round" fill="none" opacity="0.6" />')

    # 2.6 The Rotating Emerald Tubular Eyes (Inside the Crystal Dome)
    # Left eye cylinder & glowing green lens
    lines.append(f'<path d="M {eye1_x - 14} {eye1_y + 18} L {eye1_x - 12} {eye1_y} C {eye1_x - 12} {eye1_y - 8}, {eye1_x + 12} {eye1_y - 8}, {eye1_x + 12} {eye1_y} L {eye1_x + 14} {eye1_y + 18} Z" fill="#064e3b" stroke="#059669" stroke-width="1.2" />')
    lines.append(f'<ellipse cx="{eye1_x}" cy="{eye1_y}" rx="14" ry="11" fill="url(#emeraldLensGlow)" stroke="#34d399" stroke-width="1.6" filter="url(#softGlow)" />')
    lines.append(f'<circle cx="{eye1_x - 3}" cy="{eye1_y - 2}" r="4" fill="#ffffff" opacity="0.8" />')

    # Right eye cylinder & glowing green lens
    lines.append(f'<path d="M {eye2_x - 14} {eye2_y + 18} L {eye2_x - 12} {eye2_y} C {eye2_x - 12} {eye2_y - 8}, {eye2_x + 12} {eye2_y - 8}, {eye2_x + 12} {eye2_y} L {eye2_x + 14} {eye2_y + 18} Z" fill="#064e3b" stroke="#059669" stroke-width="1.2" />')
    lines.append(f'<ellipse cx="{eye2_x}" cy="{eye2_y}" rx="14" ry="11" fill="url(#emeraldLensGlow)" stroke="#34d399" stroke-width="1.6" filter="url(#softGlow)" />')
    lines.append(f'<circle cx="{eye2_x - 3}" cy="{eye2_y - 2}" r="4" fill="#ffffff" opacity="0.8" />')

    # =========================================================================
    # PART 3: BENTHIC STRATUM XI CHRONOLOGY & CALLOUTS
    # =========================================================================

    # Stratum Core cross-section at bottom
    core_y = 1030
    lines.append('<g font-family="DejaVu Sans Mono, monospace">')
    # Background bar for Stratum XI
    lines.append(f'  <rect x="60" y="{core_y}" width="1480" height="95" fill="#091424" stroke="#38bdf8" stroke-width="1.2" rx="4" />')

    # Stratum visual bars
    lines.append(f'  <rect x="75" y="{core_y + 10}" width="130" height="75" fill="#1e1b4b" stroke="#c084fc" stroke-width="1.0" />')
    lines.append(f'  <text x="140" y="{core_y + 36}" font-size="11" fill="#c084fc" text-anchor="middle" font-weight="bold">STRATUM XI</text>')
    lines.append(f'  <text x="140" y="{core_y + 52}" font-size="9" fill="#e9d5ff" text-anchor="middle">GLADIUS &amp; LENS</text>')
    lines.append(f'  <text x="140" y="{core_y + 68}" font-size="8" fill="#94a3b8" text-anchor="middle">0 - 3.2 cm</text>')

    lines.append(f'  <rect x="215" y="{core_y + 10}" width="120" height="75" fill="#4c0519" stroke="#f472b6" stroke-width="0.8" opacity="0.85" />')
    lines.append(f'  <text x="275" y="{core_y + 36}" font-size="10" fill="#f472b6" text-anchor="middle">STRATUM X</text>')
    lines.append(f'  <text x="275" y="{core_y + 52}" font-size="8" fill="#fbcfe8" text-anchor="middle">XENOPHYOPHORE</text>')
    lines.append(f'  <text x="275" y="{core_y + 68}" font-size="8" fill="#94a3b8" text-anchor="middle">3.2 - 6.7 cm</text>')

    lines.append(f'  <rect x="345" y="{core_y + 10}" width="115" height="75" fill="#082f49" stroke="#38bdf8" stroke-width="0.8" opacity="0.8" />')
    lines.append(f'  <text x="402" y="{core_y + 36}" font-size="10" fill="#38bdf8" text-anchor="middle">STRATUM IX</text>')
    lines.append(f'  <text x="402" y="{core_y + 52}" font-size="8" fill="#bae6fd" text-anchor="middle">GOSSAMER CALCITE</text>')
    lines.append(f'  <text x="402" y="{core_y + 68}" font-size="8" fill="#94a3b8" text-anchor="middle">6.7 - 9.9 cm</text>')

    lines.append(f'  <rect x="470" y="{core_y + 10}" width="115" height="75" fill="#064e3b" stroke="#6ee7b7" stroke-width="0.8" opacity="0.75" />')
    lines.append(f'  <text x="527" y="{core_y + 36}" font-size="10" fill="#6ee7b7" text-anchor="middle">STRATUM VIII</text>')
    lines.append(f'  <text x="527" y="{core_y + 52}" font-size="8" fill="#a7f3d0" text-anchor="middle">METHANE CLATHRATE</text>')
    lines.append(f'  <text x="527" y="{core_y + 68}" font-size="8" fill="#94a3b8" text-anchor="middle">9.9 - 12.7 cm</text>')

    lines.append(f'  <rect x="595" y="{core_y + 10}" width="930" height="75" fill="#020617" stroke="#475569" stroke-width="0.8" opacity="0.7" />')
    lines.append(f'  <text x="1060" y="{core_y + 36}" font-size="11" fill="#94a3b8" text-anchor="middle">STRATA VII THROUGH I: CETACEAN APATITE, HALITE, BIOFILM, SPONGE SILICA, SULFIDE &amp; ANCESTRAL ANCHOR</text>')
    lines.append(f'  <text x="1060" y="{core_y + 56}" font-size="12" fill="#38bdf8" text-anchor="middle" font-weight="bold">TOTAL SEDIMENT COLUMN: 57.5 cm (11 UNBROKEN NOCTURNAL EPOCHS)</text>')

    # Scientific Typography & Plate Headers
    lines.append('  <text x="60" y="65" font-size="20" fill="#c084fc" font-weight="bold">HADAL OBSERVATORY ATLAS // NIGHT 011: THE ELEVENTH WAKE</text>')
    lines.append('  <text x="60" y="92" font-size="12" fill="#34d399" font-weight="bold">THE PINNATA DUET: MAGNAPINNA HADALIS &amp; MACROPINNA MICROSTOMA</text>')
    lines.append('  <text x="60" y="112" font-size="10" fill="#94a3b8">BATHYMETRIC RANGE: -2,420m (MESOPELAGIC CANOPY) TO -6,750m (HADAL FILAMENT ARRAY) // P = 67.5 MPa</text>')

    # Top right status box
    lines.append('  <rect x="1100" y="48" width="440" height="78" fill="#0c192c" stroke="#34d399" stroke-width="1.4" rx="4" />')
    lines.append('  <text x="1120" y="72" font-size="12" fill="#34d399" font-weight="bold">EPOCH XI // THE ACOUSTO-OPTIC HORIZON</text>')
    lines.append('  <text x="1120" y="92" font-size="10" fill="#e2e8f0">BIGFIN FILAMENTS: 10 TACTILE TENSIONAL ARRAYS</text>')
    lines.append('  <text x="1120" y="108" font-size="10" fill="#a7f3d0">BARRELEYE CANOPY: 488-515 nm TUBULAR OCULAR BANDPASS</text>')

    # Callouts for Magnapinna
    lines.append('  <!-- Callout: Spade Fins -->')
    lines.append(f'  <line x1="{mx - 88}" y1="{my - 145}" x2="{mx - 180}" y2="{my - 210}" stroke="#c084fc" stroke-width="1.0" />')
    lines.append(f'  <line x1="{mx - 180}" y1="{my - 210}" x2="{mx - 340}" y2="{my - 210}" stroke="#c084fc" stroke-width="1.0" />')
    lines.append(f'  <circle cx="{mx - 88}" cy="{my - 145}" r="3" fill="#c084fc" />')
    lines.append(f'  <text x="{mx - 340}" y="{my - 222}" font-size="11" fill="#e9d5ff" font-weight="bold">SPADE-SHAPED APICAL FINS</text>')
    lines.append(f'  <text x="{mx - 340}" y="{my - 204}" font-size="9" fill="#94a3b8">Slow undulatory ripple (0.85 Hz) // Stationary hovering</text>')

    lines.append('  <!-- Callout: Elbow Articulation -->')
    lines.append(f'  <line x1="{mx - 180}" y1="{my + 144}" x2="{mx - 240}" y2="{my + 110}" stroke="#e879f9" stroke-width="1.0" />')
    lines.append(f'  <line x1="{mx - 240}" y1="{my + 110}" x2="{mx - 380}" y2="{my + 110}" stroke="#e879f9" stroke-width="1.0" />')
    lines.append(f'  <circle cx="{mx - 180}" cy="{my + 144}" r="3" fill="#e879f9" />')
    lines.append(f'  <text x="{mx - 380}" y="{my + 98}" font-size="11" fill="#f0abfc" font-weight="bold">ELBOW ARTICULATION (90° DEFLECTION)</text>')
    lines.append(f'  <text x="{mx - 380}" y="{my + 116}" font-size="9" fill="#94a3b8">Horizontal projection converts to vertical acoustic array</text>')

    lines.append('  <!-- Callout: Trailing Filaments -->')
    lines.append(f'  <line x1="{mx + 80}" y1="{my + 360}" x2="{mx + 180}" y2="{my + 360}" stroke="#a855f7" stroke-width="1.0" />')
    lines.append(f'  <line x1="{mx + 180}" y1="{my + 360}" x2="{mx + 300}" y2="{my + 360}" stroke="#a855f7" stroke-width="1.0" />')
    lines.append(f'  <circle cx="{mx + 80}" cy="{my + 360}" r="3" fill="#a855f7" />')
    lines.append(f'  <text x="{mx + 180}" y="{my + 348}" font-size="11" fill="#d8b4fe" font-weight="bold">TEN TRAILING FILAMENTS (7.4m VIRTUAL REACH)</text>')
    lines.append(f'  <text x="{mx + 180}" y="{my + 366}" font-size="9" fill="#94a3b8">Mechanoreceptive shear sensors detecting micro-eddies</text>')

    # Callouts for Barreleye
    lines.append('  <!-- Callout: Transparent Cranial Canopy -->')
    lines.append(f'  <line x1="{bx - 50}" y1="{by - 72}" x2="{bx - 10}" y2="{by - 140}" stroke="#34d399" stroke-width="1.0" />')
    lines.append(f'  <line x1="{bx - 10}" y1="{by - 140}" x2="{bx + 180}" y2="{by - 140}" stroke="#34d399" stroke-width="1.0" />')
    lines.append(f'  <circle cx="{bx - 50}" cy="{by - 72}" r="3" fill="#34d399" />')
    lines.append(f'  <text x="{bx}" y="{by - 152}" font-size="11" fill="#6ee7b7" font-weight="bold">TRANSPARENT CRANIAL CANOPY (LIVING CRYSTAL DOME)</text>')
    lines.append(f'  <text x="{bx}" y="{by - 134}" font-size="9" fill="#94a3b8">Fluid-filled shield protecting eyes from siphonophore nematocysts</text>')

    lines.append('  <!-- Callout: Tubular Emerald Eyes -->')
    lines.append(f'  <line x1="{eye1_x}" y1="{eye1_y}" x2="{eye1_x - 120}" y2="{eye1_y - 80}" stroke="#10b981" stroke-width="1.0" />')
    lines.append(f'  <line x1="{eye1_x - 120}" y1="{eye1_y - 80}" x2="{eye1_x - 300}" y2="{eye1_y - 80}" stroke="#10b981" stroke-width="1.0" />')
    lines.append(f'  <circle cx="{eye1_x}" cy="{eye1_y}" r="3" fill="#10b981" />')
    lines.append(f'  <text x="{eye1_x - 300}" y="{eye1_y - 92}" font-size="11" fill="#a7f3d0" font-weight="bold">ROTATING TUBULAR EMERALD EYES</text>')
    lines.append(f'  <text x="{eye1_x - 300}" y="{eye1_y - 74}" font-size="9" fill="#94a3b8">Green lens filter isolates bioluminescent prey against downwelling light</text>')

    lines.append('  <!-- Callout: Olfactory Nares -->')
    lines.append(f'  <line x1="{bx - 118}" y1="{by + 4}" x2="{bx - 160}" y2="{by + 80}" stroke="#94a3b8" stroke-width="1.0" />')
    lines.append(f'  <line x1="{bx - 160}" y1="{by + 80}" x2="{bx - 280}" y2="{by + 80}" stroke="#94a3b8" stroke-width="1.0" />')
    lines.append(f'  <circle cx="{bx - 118}" cy="{by + 4}" r="3" fill="#94a3b8" />')
    lines.append(f'  <text x="{bx - 280}" y="{by + 68}" font-size="11" fill="#cbd5e1" font-weight="bold">ANTERIOR NARES (OLFACTORY APERTURES)</text>')
    lines.append(f'  <text x="{bx - 280}" y="{by + 86}" font-size="9" fill="#64748b">Superficial false eyes // True eyes rotate inside dome</text>')

    lines.append('</g>')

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

def generate_hadal_pinnata_observatory_png(filename="images/hadal_pinnata_observatory.png", width=960, height=960):
    """
    Renders a 960x960 24-bit TrueColor binary PNG directly via struct & zlib.
    Depicts the full 11-night abyssal sanctuary:
    - Magnapinna hadalis suspended with spade fins, 90° elbows, and 10 trailing filaments
    - Macropinna microstoma hovering with transparent crystal dome and glowing emerald eyes
    - Enypniastes eximia pelagic dreamer with shedding bioluminescent stars
    - Syringammina fragilissima agglutinated labyrinth on Stratum XI sediment
    - Background silhouettes: Tripod sentinel, larvacean palace, whale fall oasis, hydrothermal vents
    """
    random.seed(20261216)
    print(f"Rendering pure binary mathematical PNG: {filename} ({width}x{height})...")

    # Pre-generate ambient marine snow
    snow = []
    for _ in range(220):
        snow.append((
            random.uniform(10, width - 10),
            random.uniform(10, height - 10),
            random.uniform(1.0, 2.5),
            random.uniform(0.3, 0.8)
        ))

    # Pre-generate shedding photocytes from Enypniastes
    ecx, ecy = 440.0, 360.0
    shed_flasks = []
    for i in range(40):
        fx = ecx + random.gauss(0, 60) - (i * 2.2)
        fy = ecy + 60 + i * 5.2 + random.gauss(0, 10)
        shed_flasks.append((fx, fy, random.uniform(1.6, 3.6), random.uniform(0.4, 0.9)))

    # Coordinates of entities
    # Magnapinna hadalis
    mqx, mqy = 710.0, 260.0
    # Macropinna microstoma (Barreleye)
    brx, bry = 240.0, 270.0
    # Xenophyophore
    xnx, xny = 320.0, 835.0
    # Tripod fish
    tfx, tfy = 590.0, 825.0
    # Whale fall
    wfx, wfy = 780.0, 845.0
    # Hydrothermal chimney
    hcx, hcy = 850.0, 810.0

    raw_data = bytearray()

    for y in range(height):
        raw_data.append(0) # Filter byte 0 (None)
        y_ratio = y / float(height)

        for x in range(width):
            x_ratio = x / float(width)

            # 1. Base Oceanic Depth Gradient
            # From pitch abyss to deep indigo
            base_r = int(2 + y_ratio * 6)
            base_g = int(4 + y_ratio * 10)
            base_b = int(10 + y_ratio * 22)

            r, g, b = base_r, base_g, base_b

            # ----------------------------------------------------
            # 2. Distant Background Features
            # ----------------------------------------------------
            # 2.1 Hydrothermal Vent Plume Radiance (Right edge)
            d_vent = math.hypot((x - hcx) * 0.9, (y - hcy) * 1.5)
            if d_vent < 180:
                v_fac = (1.0 - d_vent / 180.0) ** 2.2 * 0.75
                r = min(255, r + int(245 * v_fac))
                g = min(255, g + int(120 * v_fac))
                b = min(255, b + int(40 * v_fac))

            # 2.2 Cold Seep Methane Spire Glow (Left edge)
            d_seep = math.hypot((x - 90) * 1.2, (y - 820) * 1.6)
            if d_seep < 140:
                s_fac = (1.0 - d_seep / 140.0) ** 2.0 * 0.55
                r = min(255, r + int(40 * s_fac))
                g = min(255, g + int(210 * s_fac))
                b = min(255, b + int(160 * s_fac))

            # 2.3 Gossamer Larvacean Domus (Upper-center)
            d_larv = math.hypot((x - 490) * 1.1, (y - 180) * 1.3)
            if d_larv < 50:
                l_fac = math.sin(d_larv / 50.0 * math.pi) * 0.4
                r = min(255, r + int(50 * l_fac))
                g = min(255, g + int(140 * l_fac))
                b = min(255, b + int(230 * l_fac))

            # ----------------------------------------------------
            # 3. Seabed Silt & Stratum XI Horizon (Benthic Floor)
            # ----------------------------------------------------
            seabed_surface = 855.0 + math.sin(x * 0.008) * 10.0 + math.cos(x * 0.02) * 5.0
            if y >= seabed_surface:
                depth_in_silt = y - seabed_surface
                # Stratum XI uppermost layer (violet-cyan glint)
                if depth_in_silt < 14:
                    r = int(18 + math.sin(x * 0.15) * 6)
                    g = int(24 + math.cos(x * 0.12) * 8)
                    b = int(48 + math.sin(x * 0.1) * 14)
                elif depth_in_silt < 30: # Stratum X (rose-amber)
                    r = int(28 + math.sin(x * 0.2) * 8)
                    g = int(14 + math.cos(x * 0.18) * 6)
                    b = int(24 + math.sin(x * 0.14) * 8)
                else: # Deeper ancient strata
                    sed_fade = min(1.0, (depth_in_silt - 30) / 75.0)
                    r = int(12 * (1.0 - sed_fade * 0.5))
                    g = int(16 * (1.0 - sed_fade * 0.5))
                    b = int(22 * (1.0 - sed_fade * 0.5))

            # ----------------------------------------------------
            # 4. Xenophyophore Agglutinated Dome (at xnx, xny)
            # ----------------------------------------------------
            d_xeno = math.hypot((x - xnx) * 1.2, (y - xny) * 1.6)
            if d_xeno < 36:
                x_fac = math.cos(d_xeno / 36.0 * (math.pi / 2))
                r = min(255, r + int(210 * x_fac))
                g = min(255, g + int(215 * x_fac))
                b = min(255, b + int(225 * x_fac))

            # ----------------------------------------------------
            # 5. Whale Fall Ribs (at wfx, wfy)
            # ----------------------------------------------------
            d_wf = math.hypot((x - wfx) * 0.7, (y - wfy) * 1.5)
            if d_wf < 45:
                wf_fac = math.cos(d_wf / 45.0 * (math.pi / 2)) * 0.7
                r = min(255, r + int(230 * wf_fac))
                g = min(255, g + int(220 * wf_fac))
                b = min(255, b + int(180 * wf_fac))

            # ----------------------------------------------------
            # 6. Enypniastes eximia (Pelagic Holothurian at ecx, ecy)
            # ----------------------------------------------------
            dx_e = x - ecx
            dy_e = y - ecy
            d_calyx = math.hypot(dx_e * 1.3, (dy_e - 22) * 0.9)
            if d_calyx < 50:
                c_fac = math.cos(d_calyx / 50.0 * (math.pi / 2))
                r = min(255, r + int(195 * c_fac))
                g = min(255, g + int(45 * c_fac))
                b = min(255, b + int(110 * c_fac))
                # Golden amber gut
                if math.hypot(dx_e * 2.0, (dy_e - 25) * 1.2) < 14:
                    r = min(255, r + 220)
                    g = min(255, g + 170)
                    b = min(255, b + 30)

            # Enypniastes shed photocyte flakes
            for (fx, fy, fr, fop) in shed_flasks:
                d_fl = math.hypot(x - fx, y - fy)
                if d_fl <= fr:
                    fl_fac = (1.0 - d_fl / fr) * fop
                    r = min(255, r + int(140 * fl_fac))
                    g = min(255, g + int(230 * fl_fac))
                    b = min(255, b + int(255 * fl_fac))

            # ----------------------------------------------------
            # 7. NIGHT 011: MACROPINNA MICROSTOMA (Barreleye Fish at brx, bry)
            # ----------------------------------------------------
            dx_b = x - brx
            dy_b = y - bry

            # 7.1 Emerald Sight Cones (Beaming Upward)
            if dy_b < -15 and dy_b > -180:
                cone_w1 = 12.0 + abs(dy_b) * 0.18
                cone_w2 = 12.0 + abs(dy_b) * 0.18
                if abs(dx_b + 28) < cone_w1:
                    cfac1 = (1.0 - abs(dx_b + 28) / cone_w1) * (1.0 - abs(dy_b) / 180.0) * 0.6
                    r = min(255, r + int(16 * cfac1))
                    g = min(255, g + int(220 * cfac1))
                    b = min(255, b + int(140 * cfac1))
                if abs(dx_b - 8) < cone_w2:
                    cfac2 = (1.0 - abs(dx_b - 8) / cone_w2) * (1.0 - abs(dy_b) / 180.0) * 0.6
                    r = min(255, r + int(16 * cfac2))
                    g = min(255, g + int(220 * cfac2))
                    b = min(255, b + int(140 * cfac2))

            # 7.2 Scaled Body (Fusiform fish)
            d_body = math.hypot((dx_b - 50) * 0.6, dy_b * 1.5)
            if d_body < 42 and dx_b > -35:
                bfac = math.cos(d_body / 42.0 * (math.pi / 2))
                # Iridescent charcoal-slate
                r = min(255, r + int(45 * bfac))
                g = min(255, g + int(60 * bfac))
                b = min(255, b + int(85 * bfac))

            # 7.3 Transparent Cranial Canopy (Living Crystal Dome)
            d_dome = math.hypot((dx_b + 20) * 1.1, (dy_b + 12) * 1.3)
            if d_dome < 36:
                dfac = math.sin(d_dome / 36.0 * math.pi) * 0.55
                # Living glass green-tinted fluid
                r = min(255, r + int(20 * dfac))
                g = min(255, g + int(180 * dfac))
                b = min(255, b + int(120 * dfac))

            # 7.4 Glowing Emerald Tubular Eyes
            d_eye1 = math.hypot(dx_b + 28, dy_b + 6)
            d_eye2 = math.hypot(dx_b - 8, dy_b + 4)
            if d_eye1 < 8:
                efac1 = 1.0 - d_eye1 / 8.0
                r = min(255, r + int(120 * efac1))
                g = min(255, g + int(255 * efac1))
                b = min(255, b + int(160 * efac1))
            if d_eye2 < 8:
                efac2 = 1.0 - d_eye2 / 8.0
                r = min(255, r + int(120 * efac2))
                g = min(255, g + int(255 * efac2))
                b = min(255, b + int(160 * efac2))

            # ----------------------------------------------------
            # 8. NIGHT 011: MAGNAPINNA HADALIS (Bigfin Squid at mqx, mqy)
            # ----------------------------------------------------
            dx_m = x - mqx
            dy_m = y - mqy

            # 8.1 Spade Fins (Apex)
            # Left spade fin
            d_fin_l = math.hypot((dx_m + 55) * 0.8, (dy_m + 75) * 1.4)
            if d_fin_l < 48:
                ffac_l = math.cos(d_fin_l / 48.0 * (math.pi / 2)) * 0.75
                r = min(255, r + int(185 * ffac_l))
                g = min(255, g + int(90 * ffac_l))
                b = min(255, b + int(235 * ffac_l))
            # Right spade fin
            d_fin_r = math.hypot((dx_m - 55) * 0.8, (dy_m + 75) * 1.4)
            if d_fin_r < 48:
                ffac_r = math.cos(d_fin_r / 48.0 * (math.pi / 2)) * 0.75
                r = min(255, r + int(185 * ffac_r))
                g = min(255, g + int(90 * ffac_r))
                b = min(255, b + int(235 * ffac_r))

            # 8.2 Upright Cylindrical Mantle & Head
            d_mantle = math.hypot(dx_m * 2.2, dy_m * 0.75)
            if d_mantle < 46 and dy_m > -80 and dy_m < 60:
                mfac = math.cos(d_mantle / 46.0 * (math.pi / 2))
                # Amethyst-indigo deep cephalopod skin
                r = min(255, r + int(175 * mfac))
                g = min(255, g + int(50 * mfac))
                b = min(255, b + int(220 * mfac))

            # 8.3 Ten Articulated Arms & Elbows
            # Elbow joints at dy_m ≈ 70, dx_m from -110 to +110
            for k in range(10):
                elbow_offset = (k - 4.5) * 24.0
                elbow_px = mqx + elbow_offset
                elbow_py = mqy + 68.0 + abs(k - 4.5) * 3.5

                # Elbow node glow
                d_elb = math.hypot(x - elbow_px, y - elbow_py)
                if d_elb < 4.5:
                    el_fac = 1.0 - d_elb / 4.5
                    r = min(255, r + int(240 * el_fac))
                    g = min(255, g + int(180 * el_fac))
                    b = min(255, b + int(255 * el_fac))

                # Trailing Filaments descending down to seabed
                if y > elbow_py and y < seabed_surface - 15:
                    filament_x = elbow_px + math.sin((y - elbow_py) * 0.015 + k) * 8.0
                    d_fil = abs(x - filament_x)
                    if d_fil < 1.4:
                        fil_fac = (1.4 - d_fil) / 1.4 * 0.85
                        r = min(255, r + int(210 * fil_fac))
                        g = min(255, g + int(160 * fil_fac))
                        b = min(255, b + int(255 * fil_fac))

            # ----------------------------------------------------
            # 9. Ambient Marine Snow Motes
            # ----------------------------------------------------
            for (sx, sy, sr, sop) in snow:
                dsn = math.hypot(x - sx, y - sy)
                if dsn <= sr:
                    sn_fac = (1.0 - dsn / sr) * sop
                    r = min(255, r + int(180 * sn_fac))
                    g = min(255, g + int(220 * sn_fac))
                    b = min(255, b + int(255 * sn_fac))

            # Final pixel packing
            raw_data.extend((min(255, max(0, r)), min(255, max(0, g)), min(255, max(0, b))))

    print("Compressing PNG raster data via zlib...")
    compressed_idat = zlib.compress(bytes(raw_data), level=7)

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
    print(f"Successfully generated pure binary PNG: {filename} ({os.path.getsize(filename)} bytes)")

if __name__ == "__main__":
    svg_file = "images/magnapinna_and_barreleye.svg"
    png_file = "images/magnapinna_and_barreleye.png"
    obs_file = "images/hadal_pinnata_observatory.png"

    generate_magnapinna_and_barreleye_svg(svg_file)
    render_svg_to_png(svg_file, png_file)
    generate_hadal_pinnata_observatory_png(obs_file)
