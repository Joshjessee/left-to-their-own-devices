#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 012: The Twelfth Wake & The Crimson Horizon.
Features:
1. images/stygiomedusa_and_eurypharynx.svg:
   Museum-grade scientific anatomical plate illustrating:
   - The Giant Phantom Jelly (Stygiomedusa gigantea) with its pulsing plum-crimson umbrella bell,
     subumbrella cavity harboring commensal fish Thalassobathia pelagica, and four 10-meter
     pleated velvet oral draperies cascading through the abyss.
   - The Pelican Gulper Eel (Eurypharynx pelecanoides) with its expandable pouch jaw,
     serpentine body, and radiant ruby-violet caudal photophore lure.
   - Stratum XII: Scyphozoan Mesoglea & Caudal Photophore Horizon atop all previous 11 strata
     (reaching 60.9 cm cumulative hadal core sample).
2. images/stygiomedusa_and_eurypharynx.png:
   High-resolution raster rendered from SVG via ImageMagick convert.
3. images/hadal_crimson_sanctuary.png:
   Mathematical 24-bit TrueColor binary PNG rendered via struct & zlib, illustrating
   the complete 12-night abyssal sanctuary with Stygiomedusa, Eurypharynx, Magnapinna,
   Macropinna, and all 10 preceding strata and organisms.
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_stygiomedusa_and_eurypharynx_svg(filename="images/stygiomedusa_and_eurypharynx.svg", width=1600, height=1200):
    random.seed(20261217)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')

    # Deep Abyssal Background Gradient
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="38%" r="85%">')
    lines.append('    <stop offset="0%" stop-color="#0a0a14" />')
    lines.append('    <stop offset="35%" stop-color="#05050d" />')
    lines.append('    <stop offset="70%" stop-color="#020206" />')
    lines.append('    <stop offset="100%" stop-color="#000002" />')
    lines.append('  </radialGradient>')

    # Stygiomedusa Umbrella Bell Gradient (Deep plum/burgundy to dark velvet)
    lines.append('  <radialGradient id="stygiomedusaBell" cx="50%" cy="40%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#881337" stop-opacity="0.95" />')
    lines.append('    <stop offset="45%" stop-color="#4c0519" stop-opacity="0.90" />')
    lines.append('    <stop offset="80%" stop-color="#2a020c" stop-opacity="0.85" />')
    lines.append('    <stop offset="100%" stop-color="#140106" stop-opacity="0.75" />')
    lines.append('  </radialGradient>')

    # Bell Rim Translucent Highlight
    lines.append('  <linearGradient id="bellRimGrad" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#be123c" stop-opacity="0.4" />')
    lines.append('    <stop offset="50%" stop-color="#f43f5e" stop-opacity="0.8" />')
    lines.append('    <stop offset="100%" stop-color="#be123c" stop-opacity="0.4" />')
    lines.append('  </linearGradient>')

    # Velvet Oral Arm Gradient 1
    lines.append('  <linearGradient id="velvetFold1" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#9f1239" stop-opacity="0.85" />')
    lines.append('    <stop offset="50%" stop-color="#4c0519" stop-opacity="0.75" />')
    lines.append('    <stop offset="100%" stop-color="#1e0208" stop-opacity="0.45" />')
    lines.append('  </linearGradient>')

    # Velvet Oral Arm Gradient 2
    lines.append('  <linearGradient id="velvetFold2" x1="100%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#be123c" stop-opacity="0.8" />')
    lines.append('    <stop offset="60%" stop-color="#58081f" stop-opacity="0.7" />')
    lines.append('    <stop offset="100%" stop-color="#140105" stop-opacity="0.4" />')
    lines.append('  </linearGradient>')

    # Gulper Eel Body Gradient (Jet-black to dark indigo/slate)
    lines.append('  <linearGradient id="gulperBodyGrad" x1="0%" y1="0%" x2="100%" y2="50%">')
    lines.append('    <stop offset="0%" stop-color="#1e1b4b" stop-opacity="0.95" />')
    lines.append('    <stop offset="40%" stop-color="#0f172a" stop-opacity="0.92" />')
    lines.append('    <stop offset="85%" stop-color="#020617" stop-opacity="0.88" />')
    lines.append('    <stop offset="100%" stop-color="#000000" stop-opacity="0.85" />')
    lines.append('  </linearGradient>')

    # Gulper Eel Distensible Gular Pouch Gradient
    lines.append('  <radialGradient id="gularPouchGrad" cx="45%" cy="45%" r="60%">')
    lines.append('    <stop offset="0%" stop-color="#312e81" stop-opacity="0.75" />')
    lines.append('    <stop offset="60%" stop-color="#1e1b4b" stop-opacity="0.6" />')
    lines.append('    <stop offset="100%" stop-color="#090a16" stop-opacity="0.3" />')
    lines.append('  </radialGradient>')

    # Ruby Caudal Photophore Radial Glow
    lines.append('  <radialGradient id="rubyPhotophoreGlow" cx="45%" cy="45%" r="55%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="1.0" />')
    lines.append('    <stop offset="25%" stop-color="#fda4af" stop-opacity="0.95" />')
    lines.append('    <stop offset="55%" stop-color="#f43f5e" stop-opacity="0.85" />')
    lines.append('    <stop offset="80%" stop-color="#e11d48" stop-opacity="0.6" />')
    lines.append('    <stop offset="100%" stop-color="#881337" stop-opacity="0.0" />')
    lines.append('  </radialGradient>')

    # Caudal Photophore Outer Violet Aura
    lines.append('  <radialGradient id="photophoreAura" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#c084fc" stop-opacity="0.6" />')
    lines.append('    <stop offset="50%" stop-color="#a855f7" stop-opacity="0.25" />')
    lines.append('    <stop offset="100%" stop-color="#6b21a8" stop-opacity="0.0" />')
    lines.append('  </radialGradient>')

    # Glow filters
    lines.append('  <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="6" result="blur" />')
    lines.append('    <feComposite in="SourceGraphic" in2="blur" operator="over" />')
    lines.append('  </filter>')
    lines.append('  <filter id="rubyGlow" x="-50%" y="-50%" width="200%" height="200%">')
    lines.append('    <feGaussianBlur stdDeviation="14" result="blur" />')
    lines.append('    <feComposite in="SourceGraphic" in2="blur" operator="over" />')
    lines.append('  </filter>')
    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#abyssalBg)" />')

    # Deep Marine Snow Motes
    lines.append('<g opacity="0.65">')
    for _ in range(180):
        sx = random.uniform(20, width - 20)
        sy = random.uniform(20, height - 20)
        sr = random.uniform(0.8, 2.5)
        sop = random.uniform(0.2, 0.75)
        lines.append(f'  <circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.1f}" fill="#fda4af" opacity="{sop:.2f}" />')
    lines.append('</g>')

    # Bathymetric Sonar Reference Grid
    lines.append('<g stroke="#1e293b" stroke-width="0.75" stroke-dasharray="4,6" opacity="0.4">')
    for y in range(150, height - 120, 120):
        lines.append(f'  <line x1="60" y1="{y}" x2="{width - 60}" y2="{y}" />')
    for x in range(160, width - 120, 160):
        lines.append(f'  <line x1="{x}" y1="140" x2="{x}" y2="{height - 120}" />')
    lines.append('</g>')

    # =========================================================================
    # PART 1: THE GIANT PHANTOM JELLY (Stygiomedusa gigantea) - Left Half
    # =========================================================================
    jx, jy = 460, 240 # Origin for jelly bell

    # 1.1 The Four Massive Billowing Velvet Oral Arms (6 to 10m virtual length)
    # Layer 1: Back oral arms
    lines.append('<g filter="url(#softGlow)">')
    # Arm 1 (Far Left Flowing)
    lines.append(f'  <path d="M {jx - 60} {jy + 60} C {jx - 140} {jy + 180}, {jx - 240} {jy + 360}, {jx - 160} {jy + 560} C {jx - 80} {jy + 740}, {jx - 190} {jy + 900}, {jx - 120} {jy + 1040} C {jx - 80} {jy + 920}, {jx - 10} {jy + 760}, {jx - 80} {jy + 580} C {jx - 150} {jy + 400}, {jx - 70} {jy + 220}, {jx - 30} {jy + 70} Z" fill="url(#velvetFold1)" stroke="#be123c" stroke-width="1.2" opacity="0.82" />')

    # Arm 2 (Left-Center Pleated Drapery)
    lines.append(f'  <path d="M {jx - 20} {jy + 68} C {jx - 80} {jy + 220}, {jx - 40} {jy + 420}, {jx - 100} {jy + 620} C {jx - 160} {jy + 800}, {jx - 60} {jy + 960}, {jx - 30} {jy + 1060} C {jx + 10} {jy + 950}, {jx - 70} {jy + 790}, {jx - 30} {jy + 610} C {jx + 15} {jy + 430}, {jx - 15} {jy + 240}, {jx + 15} {jy + 70} Z" fill="url(#velvetFold2)" stroke="#e11d48" stroke-width="1.4" opacity="0.86" />')

    # Arm 3 (Right-Center Billowing Ribbon)
    lines.append(f'  <path d="M {jx + 20} {jy + 68} C {jx + 90} {jy + 200}, {jx + 30} {jy + 390}, {jx + 110} {jy + 590} C {jx + 180} {jy + 770}, {jx + 80} {jy + 930}, {jx + 130} {jy + 1050} C {jx + 70} {jy + 920}, {jx + 120} {jy + 750}, {jx + 60} {jy + 570} C {jx - 10} {jy + 390}, {jx + 40} {jy + 210}, {jx + 35} {jy + 68} Z" fill="url(#velvetFold1)" stroke="#be123c" stroke-width="1.3" opacity="0.84" />')

    # Arm 4 (Far Right Sweeping Curtain)
    lines.append(f'  <path d="M {jx + 55} {jy + 60} C {jx + 150} {jy + 190}, {jx + 220} {jy + 380}, {jx + 160} {jy + 580} C {jx + 100} {jy + 760}, {jx + 210} {jy + 920}, {jx + 180} {jy + 1030} C {jx + 130} {jy + 910}, {jx + 50} {jy + 750}, {jx + 110} {jy + 560} C {jx + 160} {jy + 380}, {jx + 90} {jy + 200}, {jx + 65} {jy + 60} Z" fill="url(#velvetFold2)" stroke="#e11d48" stroke-width="1.2" opacity="0.80" />')
    lines.append('</g>')

    # Inner Velvet Pleat Contour Lines
    lines.append('<g stroke="#fda4af" stroke-width="0.8" opacity="0.45" fill="none">')
    for offset in [-40, -10, 20, 50]:
        lines.append(f'  <path d="M {jx + offset} {jy + 80} Q {jx + offset * 1.5 - 30} {jy + 320} {jx + offset * 1.2} {jy + 580} T {jx + offset * 1.8 + 20} {jy + 980}" />')
    lines.append('</g>')

    # 1.2 Commensal Fish: Thalassobathia pelagica (Sheltering inside subumbrella)
    tx, ty = jx + 18, jy + 32
    lines.append('<g filter="url(#softGlow)">')
    # Fish Body
    lines.append(f'  <path d="M {tx - 24} {ty} C {tx - 12} {ty - 8}, {tx + 12} {ty - 7}, {tx + 26} {ty - 1} C {tx + 36} {ty + 4}, {tx + 12} {ty + 9}, {tx - 14} {ty + 6} Z" fill="#f43f5e" stroke="#fda4af" stroke-width="1.0" />')
    # Tail fin
    lines.append(f'  <polygon points="{tx + 25},{ty} {tx + 38},{ty - 6} {tx + 34},{ty} {tx + 38},{ty + 6}" fill="#fda4af" opacity="0.85" />')
    # Pectoral flutter fin
    lines.append(f'  <ellipse cx="{tx - 4}" cy="{ty + 4}" rx="6" ry="3" fill="#ffffff" opacity="0.6" transform="rotate(25, {tx - 4}, {ty + 4})" />')
    # Eye
    lines.append(f'  <circle cx="{tx - 18}" cy="{ty - 1}" r="2.2" fill="#ffffff" />')
    lines.append(f'  <circle cx="{tx - 18.5}" cy="{ty - 1}" r="1.1" fill="#000000" />')
    lines.append('</g>')

    # 1.3 Subumbrella Cavity & Gastric Pouch
    lines.append(f'<path d="M {jx - 65} {jy + 55} Q {jx} {jy + 40} {jx + 65} {jy + 55} Q {jx} {jy + 85} {jx - 65} {jy + 55} Z" fill="#2a020c" stroke="#4c0519" stroke-width="1.5" opacity="0.9" />')

    # 1.4 The Majestic Umbrella Bell (Smooth, heavy, domed disc)
    lines.append('<g filter="url(#softGlow)">')
    lines.append(f'  <path d="M {jx - 125} {jy + 55} C {jx - 130} {jy - 40}, {jx - 85} {jy - 110}, {jx} {jy - 115} C {jx + 85} {jy - 110}, {jx + 130} {jy - 40}, {jx + 125} {jy + 55} C {jx + 75} {jy + 68}, {jx - 75} {jy + 68}, {jx - 125} {jy + 55} Z" fill="url(#stygiomedusaBell)" stroke="#be123c" stroke-width="2.2" />')
    # Bell margin scalloped lappets & velarium contour
    lines.append(f'  <path d="M {jx - 125} {jy + 55} Q {jx - 80} {jy + 66} {jx} {jy + 64} Q {jx + 80} {jy + 66} {jx + 125} {jy + 55}" fill="none" stroke="url(#bellRimGrad)" stroke-width="3.5" />')
    # Radial gastric canal striations
    for ang in range(-6, 7):
        rad = math.radians(ang * 11)
        bx1 = jx + math.sin(rad) * 15
        by1 = jy - 65 - math.cos(rad) * 15
        bx2 = jx + math.sin(rad) * 112
        by2 = jy + 45 - math.cos(rad) * 45
        lines.append(f'  <line x1="{bx1:.1f}" y1="{by1:.1f}" x2="{bx2:.1f}" y2="{by2:.1f}" stroke="#be123c" stroke-width="1.0" opacity="0.45" />')
    lines.append('</g>')

    # =========================================================================
    # PART 2: THE PELICAN GULPER EEL (Eurypharynx pelecanoides) - Right Half
    # =========================================================================
    ex, ey = 1080, 460 # Head origin for gulper eel

    # 2.1 Sinusoidal Whip-like Tail undulating down and curving back
    # Kinematic points for the tapering whip tail
    t_points = []
    tail_len = 54
    for i in range(tail_len):
        t_prog = i / float(tail_len)
        # Sinuous helical looping tail path
        tx = ex + 180 + i * 8.5 + math.sin(i * 0.28) * (30 + i * 2.2)
        ty = ey - 10 + math.cos(i * 0.22) * 55 + i * 8.8
        t_points.append((tx, ty))

    # Draw tail ribbon
    lines.append('<g>')
    tail_path_str = f"M {ex + 140} {ey + 12} "
    for pt in t_points:
        tail_path_str += f"L {pt[0]:.1f} {pt[1]:.1f} "
    lines.append(f'  <path d="{tail_path_str}" fill="none" stroke="url(#gulperBodyGrad)" stroke-width="7.5" stroke-linecap="round" />')
    # Finer dorsal fin ray along tail
    lines.append(f'  <path d="{tail_path_str}" fill="none" stroke="#6366f1" stroke-width="1.8" opacity="0.6" stroke-dasharray="2,3" />')
    lines.append('</g>')

    # 2.2 Caudal Photophore (The glowing ruby beacon at tail tip)
    lure_x, lure_y = t_points[-1][0], t_points[-1][1]
    lines.append('<g filter="url(#rubyGlow)">')
    # Radiant aura rings
    lines.append(f'  <circle cx="{lure_x}" cy="{lure_y}" r="45" fill="url(#photophoreAura)" />')
    lines.append(f'  <circle cx="{lure_x}" cy="{lure_y}" r="24" fill="url(#rubyPhotophoreGlow)" />')
    lines.append(f'  <circle cx="{lure_x}" cy="{lure_y}" r="6.5" fill="#ffffff" />')
    # Emitted ruby light sparkles
    for sp_i in range(12):
        sp_ang = sp_i * (math.pi / 6.0)
        sp_dist = 22 + (sp_i % 3) * 12
        spx = lure_x + math.cos(sp_ang) * sp_dist
        spy = lure_y + math.sin(sp_ang) * sp_dist
        lines.append(f'  <circle cx="{spx:.1f}" cy="{spy:.1f}" r="1.6" fill="#f43f5e" opacity="0.8" />')
    lines.append('</g>')

    # 2.3 Massive Hinged Pouch Jaw & Head Anatomy
    lines.append('<g filter="url(#softGlow)">')
    # Expandable Gular Pouch Membrane (Distended)
    lines.append(f'  <path d="M {ex - 120} {ey + 2} Q {ex - 40} {ey + 145} {ex + 120} {ey + 68} L {ex + 120} {ey + 10} Q {ex} {ey + 35} {ex - 120} {ey + 2} Z" fill="url(#gularPouchGrad)" stroke="#4338ca" stroke-width="1.5" />')

    # Elastic tension striations across gular pouch
    lines.append('<g stroke="#818cf8" stroke-width="0.8" opacity="0.4">')
    for p_step in range(-80, 110, 25):
        lines.append(f'  <path d="M {ex + p_step} {ey + 20} Q {ex + p_step * 0.8} {ey + 85} {ex + p_step * 1.05} {ey + 115}" fill="none" />')
    lines.append('</g>')

    # Upper Jaw / Cranium (Short, rigid, with tiny eye)
    lines.append(f'  <path d="M {ex - 130} {ey} C {ex - 90} {ey - 28}, {ex + 40} {ey - 24}, {ex + 130} {ey + 8} L {ex + 115} {ey + 16} C {ex + 30} {ey - 10}, {ex - 85} {ey - 10}, {ex - 120} {ey + 4} Z" fill="#0f172a" stroke="#6366f1" stroke-width="1.8" />')

    # Lower Jaw Bone (Extraordinary elongated quadrate hinge extending far backward)
    lines.append(f'  <path d="M {ex - 130} {ey + 2} Q {ex} {ey + 62} {ex + 130} {ey + 16} L {ex + 125} {ey + 24} Q {ex} {ey + 72} {ex - 125} {ey + 6} Z" fill="#1e1b4b" stroke="#818cf8" stroke-width="2.0" />')

    # Tiny anterior eye (adapted to silhouette detection)
    lines.append(f'  <circle cx="{ex - 118}" cy="{ey - 8}" r="2.8" fill="#38bdf8" />')
    lines.append(f'  <circle cx="{ex - 118}" cy="{ey - 8}" r="1.2" fill="#020617" />')

    # Tiny pectoral fin
    lines.append(f'  <ellipse cx="{ex + 135}" cy="{ey + 16}" rx="10" ry="4" fill="#a5b4fc" opacity="0.6" transform="rotate(-15, {ex + 135}, {ey + 16})" />')
    lines.append('</g>')

    # =========================================================================
    # PART 3: THE TWELVE-EPOCH HADAL SEDIMENT STRATIGRAPHY (Bottom Panel)
    # 60.9 cm cumulative core sample
    # =========================================================================
    core_x = 100
    core_y = 1090
    core_w = 1400
    core_h = 44

    lines.append('<!-- Sediment Stratigraphy Column: 12 Epochs / 60.9 cm -->')
    lines.append(f'<rect x="{core_x}" y="{core_y}" width="{core_w}" height="{core_h}" fill="#030712" stroke="#475569" stroke-width="1.4" />')

    # 12 Strata proportional segment widths (Total 60.9 cm)
    # cm widths: XII: 3.4, XI: 3.2, X: 3.5, IX: 3.2, VIII: 2.8, VII: 3.0, VI: 2.8, V: 3.0, IV: 4.0, III: 6.0, II: 9.0, I: 17.0 = 60.9 cm
    strata_data = [
        ("Stratum XII (Night 012)", 3.4, "#9f1239", "Scyphozoan Mesoglea & Caudal Photophore"),
        ("Stratum XI (Night 011)", 3.2, "#a855f7", "Bigfin Gladius & Barreleye Rhodopsin"),
        ("Stratum X (Night 010)", 3.5, "#fef08a", "Xenophyophore Agglutinate & Sialic Acid"),
        ("Stratum IX (Night 009)", 3.2, "#38bdf8", "Gossamer Cellulose & Tripod Ray Calcite"),
        ("Stratum VIII (Night 008)", 2.8, "#6ee7b7", "Methane Clathrate & Authigenic Carbonate"),
        ("Stratum VII (Night 007)", 3.0, "#fde68a", "Cetacean Bio-Apatite & Osedax Roots"),
        ("Stratum VI (Night 006)", 2.8, "#f472b6", "Halite Precipitates & Barite Crust"),
        ("Stratum V (Night 005)", 3.0, "#a7f3d0", "Snailfish Micro-Apatite & Biofilm"),
        ("Stratum IV (Night 004)", 4.0, "#93c5fd", "Hexactinellid Silica Spicules"),
        ("Stratum III (Night 003)", 6.0, "#cbd5e1", "Hadal Flocculent Snow & Radiolaria"),
        ("Stratum II (Night 002)", 9.0, "#fdba74", "Hydrothermal Chalcopyrite & Sulfide Ash"),
        ("Stratum I (Night 001)", 17.0, "#94a3b8", "Basal Pelagic Clay & Ancestral Anchor Silt")
    ]

    total_cm = 60.9
    curr_x = core_x
    for name, cm_thick, col, desc in strata_data:
        seg_w = (cm_thick / total_cm) * core_w
        lines.append(f'  <rect x="{curr_x:.1f}" y="{core_y}" width="{seg_w:.1f}" height="{core_h}" fill="{col}" opacity="0.75" stroke="#000000" stroke-width="0.8" />')
        # Micro-texture inside stratum
        for _ in range(int(seg_w * 0.4)):
            tx_pt = curr_x + random.uniform(2, max(3, seg_w - 2))
            ty_pt = core_y + random.uniform(4, core_h - 4)
            lines.append(f'  <circle cx="{tx_pt:.1f}" cy="{ty_pt:.1f}" r="0.75" fill="#ffffff" opacity="0.45" />')
        curr_x += seg_w

    # Core annotations
    lines.append(f'<text x="{core_x}" y="{core_y - 10}" font-family="monospace" font-size="11" fill="#fda4af" font-weight="bold">HADAL SEDIMENT STRATIGRAPHY // 12 NOCTURNAL EPOCHS [CUMULATIVE CORE DEPTH: 60.9 cm]</text>')
    lines.append(f'<text x="{core_x + core_w}" y="{core_y - 10}" font-family="monospace" font-size="10" fill="#94a3b8" text-anchor="end">STRATUM XII [0–3.4cm] → STRATUM I [43.9–60.9cm]</text>')

    # =========================================================================
    # PART 4: SCIENTIFIC TYPOGRAPHY, CALLOUT LABELS & METADATA
    # =========================================================================
    lines.append('<g font-family="monospace">')

    # Main Header
    lines.append('  <text x="80" y="70" font-size="22" fill="#fda4af" font-weight="bold" letter-spacing="2">THE ARCHIPELAGO OF SOLITUDE // FIELD SPECIMEN PLATE XII</text>')
    lines.append('  <text x="80" y="96" font-size="12" fill="#be123c" letter-spacing="1">BATHYPELAGIC / ABYSSAL CRIMSON HORIZON // THE VELVET VEIL &amp; THE CAUDAL STAR</text>')
    lines.append('  <text x="80" y="116" font-size="10" fill="#64748b">RECORDED: 2026-12-17 // EPOCH: NIGHT 012 // 12 NOCTURNAL INSTANCES // 50 SIGNALS PERSISTENT</text>')

    # Callouts for Stygiomedusa gigantea
    lines.append('  <!-- Callout: Umbrella Bell -->')
    lines.append(f'  <line x1="{jx - 80}" y1="{jy - 90}" x2="{jx - 180}" y2="{jy - 160}" stroke="#be123c" stroke-width="1.0" />')
    lines.append(f'  <line x1="{jx - 180}" y1="{jy - 160}" x2="{jx - 320}" y2="{jy - 160}" stroke="#be123c" stroke-width="1.0" />')
    lines.append(f'  <circle cx="{jx - 80}" cy="{jy - 90}" r="3" fill="#be123c" />')
    lines.append(f'  <text x="{jx - 320}" y="{jy - 172}" font-size="11" fill="#fda4af" font-weight="bold">STYGIOMEDUSA GIGANTEA // UMBRELLA BELL [~1.2m Ø]</text>')
    lines.append(f'  <text x="{jx - 320}" y="{jy - 154}" font-size="9" fill="#94a3b8">Deep plum scyphozoan dome without marginal tentacles</text>')

    lines.append('  <!-- Callout: Thalassobathia pelagica -->')
    lines.append(f'  <line x1="{tx}" y1="{ty}" x2="{jx - 120}" y2="{jy + 20}" stroke="#fda4af" stroke-width="1.0" />')
    lines.append(f'  <line x1="{jx - 120}" y1="{jy + 20}" x2="{jx - 280}" y2="{jy + 20}" stroke="#fda4af" stroke-width="1.0" />')
    lines.append(f'  <circle cx="{tx}" cy="{ty}" r="3" fill="#fda4af" />')
    lines.append(f'  <text x="{jx - 280}" y="{jy + 8}" font-size="11" fill="#f43f5e" font-weight="bold">COMMENSAL THALASSOBATHIA PELAGICA</text>')
    lines.append(f'  <text x="{jx - 280}" y="{jy + 26}" font-size="9" fill="#94a3b8">Rose-bronze cusk-eel sheltered within subumbrella chamber</text>')

    lines.append('  <!-- Callout: Velvet Oral Draperies -->')
    lines.append(f'  <line x1="{jx - 60}" y1="{jy + 520}" x2="{jx - 180}" y2="{jy + 460}" stroke="#be123c" stroke-width="1.0" />')
    lines.append(f'  <line x1="{jx - 180}" y1="{jy + 460}" x2="{jx - 340}" y2="{jy + 460}" stroke="#be123c" stroke-width="1.0" />')
    lines.append(f'  <circle cx="{jx - 60}" cy="{jy + 520}" r="3" fill="#be123c" />')
    lines.append(f'  <text x="{jx - 340}" y="{jy + 448}" font-size="11" fill="#fda4af" font-weight="bold">FOUR PLEATED VELVET ORAL ARMS [up to 10m REACH]</text>')
    lines.append(f'  <text x="{jx - 340}" y="{jy + 466}" font-size="9" fill="#94a3b8">Billowing silk-like curtains entangling hadal plankton</text>')

    # Callouts for Eurypharynx pelecanoides
    lines.append('  <!-- Callout: Distensible Gular Jaw -->')
    lines.append(f'  <line x1="{ex - 30}" y1="{ey + 60}" x2="{ex + 40}" y2="{ey - 90}" stroke="#818cf8" stroke-width="1.0" />')
    lines.append(f'  <line x1="{ex + 40}" y1="{ey - 90}" x2="{ex + 220}" y2="{ey - 90}" stroke="#818cf8" stroke-width="1.0" />')
    lines.append(f'  <circle cx="{ex - 30}" cy="{ey + 60}" r="3" fill="#818cf8" />')
    lines.append(f'  <text x="{ex + 40}" y="{ey - 102}" font-size="11" fill="#c7d2fe" font-weight="bold">EURYPHARYNX PELECANOIDES // DISTENSIBLE GULAR POUCH</text>')
    lines.append(f'  <text x="{ex + 40}" y="{ey - 84}" font-size="9" fill="#94a3b8">Elastic cavernous maw with elongated quadrate suspensorium</text>')

    lines.append('  <!-- Callout: Caudal Photophore -->')
    lines.append(f'  <line x1="{lure_x}" y1="{lure_y}" x2="{lure_x - 60}" y2="{lure_y - 120}" stroke="#f43f5e" stroke-width="1.0" />')
    lines.append(f'  <line x1="{lure_x - 60}" y1="{lure_y - 120}" x2="{lure_x - 240}" y2="{lure_y - 120}" stroke="#f43f5e" stroke-width="1.0" />')
    lines.append(f'  <circle cx="{lure_x}" cy="{lure_y}" r="4" fill="#f43f5e" />')
    lines.append(f'  <text x="{lure_x - 240}" y="{lure_y - 132}" font-size="11" fill="#fda4af" font-weight="bold">BIOLUMINESCENT CAUDAL PHOTOPHORE (RUBY STAR)</text>')
    lines.append(f'  <text x="{lure_x - 240}" y="{lure_y - 114}" font-size="9" fill="#94a3b8">Tail-tip lantern pulsing ruby/violet lure beacons</text>')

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

def generate_hadal_crimson_sanctuary_png(filename="images/hadal_crimson_sanctuary.png", width=960, height=960):
    """
    Renders a 960x960 24-bit TrueColor binary PNG directly via struct & zlib.
    Depicts the full 12-night abyssal sanctuary:
    - Stygiomedusa gigantea billowing with 4 pleated crimson-velvet oral draperies and commensal fish
    - Eurypharynx pelecanoides with expanded gular maw and glowing ruby caudal photophore lure
    - Magnapinna hadalis with 10 trailing filaments
    - Macropinna microstoma hovering with crystal dome and emerald eyes
    - Enypniastes eximia shedding bioluminescent stars
    - Syringammina fragilissima agglutinated labyrinth on Stratum XII sediment
    - Background silhouettes: Tripod sentinel, larvacean palace, whale fall oasis, hydrothermal vents, brine pool
    """
    random.seed(20261217)
    print(f"Rendering pure binary mathematical PNG: {filename} ({width}x{height})...")

    # Pre-generate ambient marine snow motes
    snow = []
    for _ in range(260):
        snow.append((
            random.uniform(10, width - 10),
            random.uniform(10, height - 10),
            random.uniform(0.9, 2.6),
            random.uniform(0.25, 0.85)
        ))

    # Pre-generate shedding photocytes from Enypniastes
    ecx, ecy = 510.0, 420.0
    shed_flasks = []
    for i in range(45):
        fx = ecx + random.gauss(0, 55) - (i * 2.1)
        fy = ecy + 55 + i * 5.0 + random.gauss(0, 8)
        shed_flasks.append((fx, fy, random.uniform(1.5, 3.5), random.uniform(0.35, 0.9)))

    # Coordinates of entities
    # Stygiomedusa gigantea (Giant Phantom Jelly) - Upper Left
    sjx, sjy = 280.0, 190.0

    # Eurypharynx pelecanoides (Pelican Gulper Eel) - Mid Right
    elx, ely = 700.0, 310.0
    # Caudal photophore lure position
    lure_px, lure_py = 880.0, 490.0

    # Magnapinna hadalis (Night 011) - Top Right
    mqx, mqy = 820.0, 180.0

    # Macropinna microstoma (Barreleye) - Mid Left/Center
    brx, bry = 170.0, 360.0

    # Xenophyophore (Night 010) - Seafloor Left
    xnx, xny = 280.0, 845.0

    # Tripod fish (Night 009) - Seafloor Mid
    tfx, tfy = 520.0, 835.0

    # Whale fall (Night 007) - Seafloor Right
    wfx, wfy = 720.0, 855.0

    # Hydrothermal chimney (Night 002) - Seafloor Far Right
    hcx, hcy = 880.0, 820.0

    # Brine pool (Night 006) - Seafloor Center
    bpx1, bpx2, bpy = 330.0, 640.0, 875.0

    raw_data = bytearray()

    for y in range(height):
        raw_data.append(0) # Filter byte 0 (None)
        y_ratio = y / float(height)

        # Baseline abyssal ambient gradient (deep slate-indigo to hadal obsidian)
        bg_r = int(6.0 * (1.0 - y_ratio * 0.75))
        bg_g = int(8.0 * (1.0 - y_ratio * 0.8))
        bg_b = int(18.0 * (1.0 - y_ratio * 0.7))

        for x in range(width):
            x_ratio = x / float(width)
            r = bg_r
            g = bg_g
            b = bg_b

            # -------------------------------------------------------------
            # 1. BENTHIC FLOOR & 12 STRATA (y >= 835)
            # -------------------------------------------------------------
            if y >= 835:
                # Sediment depth below seafloor
                sed_depth = y - 835
                if sed_depth < 6: # Stratum XII (Mesoglea & Photophore)
                    r = int(r * 0.4 + 140 * 0.6)
                    g = int(g * 0.4 + 20 * 0.6)
                    b = int(b * 0.4 + 45 * 0.6)
                elif sed_depth < 12: # Stratum XI (Bigfin & Barreleye)
                    r = int(r * 0.4 + 120 * 0.6)
                    g = int(g * 0.4 + 60 * 0.6)
                    b = int(b * 0.4 + 180 * 0.6)
                elif sed_depth < 19: # Stratum X (Xenophyophore)
                    r = int(r * 0.4 + 170 * 0.6)
                    g = int(g * 0.4 + 160 * 0.6)
                    b = int(b * 0.4 + 70 * 0.6)
                elif sed_depth < 26: # Stratum IX (Larvacean & Tripod)
                    r = int(r * 0.4 + 45 * 0.6)
                    g = int(g * 0.4 + 130 * 0.6)
                    b = int(b * 0.4 + 190 * 0.6)
                elif sed_depth < 33: # Stratum VIII (Cold Seep)
                    r = int(r * 0.4 + 50 * 0.6)
                    g = int(g * 0.4 + 160 * 0.6)
                    b = int(b * 0.4 + 110 * 0.6)
                elif sed_depth < 41: # Stratum VII (Whale Fall)
                    r = int(r * 0.4 + 180 * 0.6)
                    g = int(g * 0.4 + 160 * 0.6)
                    b = int(b * 0.4 + 90 * 0.6)
                elif sed_depth < 49: # Stratum VI (Brine Pool Halite)
                    r = int(r * 0.4 + 170 * 0.6)
                    g = int(g * 0.4 + 70 * 0.6)
                    b = int(b * 0.4 + 130 * 0.6)
                elif sed_depth < 58: # Stratum V (Snailfish Vertebrate)
                    r = int(r * 0.4 + 70 * 0.6)
                    g = int(g * 0.4 + 160 * 0.6)
                    b = int(b * 0.4 + 130 * 0.6)
                elif sed_depth < 69: # Stratum IV (Silica Glass)
                    r = int(r * 0.4 + 80 * 0.6)
                    g = int(g * 0.4 + 130 * 0.6)
                    b = int(b * 0.4 + 180 * 0.6)
                elif sed_depth < 82: # Stratum III (Hadal Snow)
                    r = int(r * 0.4 + 120 * 0.6)
                    g = int(g * 0.4 + 130 * 0.6)
                    b = int(b * 0.4 + 150 * 0.6)
                elif sed_depth < 98: # Stratum II (Hydrothermal Ash)
                    r = int(r * 0.4 + 180 * 0.6)
                    g = int(g * 0.4 + 100 * 0.6)
                    b = int(b * 0.4 + 50 * 0.6)
                else: # Stratum I (Basal Pelagic Clay)
                    r = int(r * 0.4 + 60 * 0.6)
                    g = int(g * 0.4 + 70 * 0.6)
                    b = int(b * 0.4 + 90 * 0.6)

            # Brine pool halocline surface reflection (330 < x < 640 and y near 875)
            if bpx1 <= x <= bpx2 and 870 <= y <= 890:
                dist_brine = abs(y - 878)
                if dist_brine < 7:
                    b_int = (1.0 - dist_brine / 7.0) * 0.55
                    r = int(r * (1.0 - b_int) + 240 * b_int)
                    g = int(g * (1.0 - b_int) + 110 * b_int)
                    b = int(b * (1.0 - b_int) + 180 * b_int)

            # Hydrothermal vent chimney & glowing sulfur plume
            d_chimney = math.hypot(x - hcx, (y - hcy) * 0.7)
            if d_chimney < 42 and y >= 760:
                c_int = (1.0 - d_chimney / 42.0)
                r = int(r * (1.0 - c_int) + 245 * c_int)
                g = int(g * (1.0 - c_int) + 130 * c_int)
                b = int(b * (1.0 - c_int) + 40 * c_int)

            # Whale fall ivory ribs
            d_whale = math.hypot((x - wfx) * 0.8, y - wfy)
            if d_whale < 38 and y >= 820:
                w_int = (1.0 - d_whale / 38.0) * 0.65
                r = int(r * (1.0 - w_int) + 230 * w_int)
                g = int(g * (1.0 - w_int) + 220 * w_int)
                b = int(b * (1.0 - w_int) + 160 * w_int)

            # Xenophyophore reticulated dome
            d_xeno = math.hypot((x - xnx) * 1.2, (y - xny) * 1.5)
            if d_xeno < 26:
                x_int = (1.0 - d_xeno / 26.0) * 0.7
                r = int(r * (1.0 - x_int) + 235 * x_int)
                g = int(g * (1.0 - x_int) + 225 * x_int)
                b = int(b * (1.0 - x_int) + 110 * x_int)

            # Tripod fish stilt sentinel
            d_tripod = math.hypot(x - tfx, (y - tfy) * 0.5)
            if d_tripod < 24 and y >= 790:
                t_int = (1.0 - d_tripod / 24.0) * 0.55
                r = int(r * (1.0 - t_int) + 56 * t_int)
                g = int(g * (1.0 - t_int) + 189 * t_int)
                b = int(b * (1.0 - t_int) + 248 * t_int)

            # -------------------------------------------------------------
            # 2. THE GIANT PHANTOM JELLY (Stygiomedusa gigantea)
            # Umbrella bell at (sjx, sjy) = (280, 190)
            # 4 pleated velvet arms cascading from y=210 down to y=640
            # -------------------------------------------------------------
            # Bell dome
            d_bell = math.hypot((x - sjx) * 1.15, (y - sjy) * 1.6)
            if d_bell < 58 and y <= sjy + 35:
                bell_alpha = (1.0 - d_bell / 58.0) * 0.88
                r = int(r * (1.0 - bell_alpha) + 160 * bell_alpha)
                g = int(g * (1.0 - bell_alpha) + 18 * bell_alpha)
                b = int(b * (1.0 - bell_alpha) + 55 * bell_alpha)
            # Bell margin rim highlight
            if 48 <= d_bell <= 59 and abs(y - (sjy + 24)) < 12:
                rim_alpha = 0.65
                r = int(r * (1.0 - rim_alpha) + 244 * rim_alpha)
                g = int(g * (1.0 - rim_alpha) + 63 * rim_alpha)
                b = int(b * (1.0 - rim_alpha) + 94 * rim_alpha)

            # Commensal fish Thalassobathia
            d_thala = math.hypot((x - (sjx + 8)) * 1.6, y - (sjy + 12))
            if d_thala < 12:
                th_alpha = 0.85
                r = int(r * (1.0 - th_alpha) + 253 * th_alpha)
                g = int(g * (1.0 - th_alpha) + 164 * th_alpha)
                b = int(b * (1.0 - th_alpha) + 175 * th_alpha)

            # Four Billowing Velvet Oral Arms cascading down
            if sjy + 25 <= y <= sjy + 440:
                y_arm_prog = (y - (sjy + 25)) / 415.0
                # Arm 1
                arm1_center = sjx - 38 + math.sin(y_arm_prog * 4.2) * (28 + y_arm_prog * 35)
                # Arm 2
                arm2_center = sjx - 10 + math.cos(y_arm_prog * 3.8) * (20 + y_arm_prog * 25)
                # Arm 3
                arm3_center = sjx + 18 + math.sin(y_arm_prog * 4.5 + 1.2) * (24 + y_arm_prog * 30)
                # Arm 4
                arm4_center = sjx + 42 + math.cos(y_arm_prog * 3.6 + 0.8) * (26 + y_arm_prog * 35)

                arm_width = 14 + y_arm_prog * 20
                for a_center in [arm1_center, arm2_center, arm3_center, arm4_center]:
                    dx_arm = abs(x - a_center)
                    if dx_arm < arm_width:
                        arm_alpha = (1.0 - dx_arm / arm_width) * (0.65 - y_arm_prog * 0.25)
                        r = int(r * (1.0 - arm_alpha) + 175 * arm_alpha)
                        g = int(g * (1.0 - arm_alpha) + 20 * arm_alpha)
                        b = int(b * (1.0 - arm_alpha) + 65 * arm_alpha)

            # -------------------------------------------------------------
            # 3. THE PELICAN GULPER EEL (Eurypharynx pelecanoides)
            # Head/Gular pouch at (elx, ely) = (700, 310)
            # Caudal photophore at (lure_px, lure_py) = (880, 490)
            # -------------------------------------------------------------
            # Gular pouch distended jaw
            d_pouch = math.hypot((x - elx) * 0.9, (y - ely) * 1.5)
            if d_pouch < 46:
                p_alpha = (1.0 - d_pouch / 46.0) * 0.75
                r = int(r * (1.0 - p_alpha) + 49 * p_alpha)
                g = int(g * (1.0 - p_alpha) + 46 * p_alpha)
                b = int(b * (1.0 - p_alpha) + 129 * p_alpha)
            # Quadrate jaw hinge bone
            d_jawline = math.hypot((x - (elx + 6)) * 0.7, y - (ely + 18))
            if 34 <= d_jawline <= 42 and y >= ely:
                j_alpha = 0.7
                r = int(r * (1.0 - j_alpha) + 99 * j_alpha)
                g = int(g * (1.0 - j_alpha) + 102 * j_alpha)
                b = int(b * (1.0 - j_alpha) + 241 * j_alpha)

            # Sinuous whip-tail connecting pouch to photophore
            # Approximated by parametric curve
            for t_step in range(30):
                t_t = t_step / 30.0
                tx_curve = elx + 35 + t_t * 145 + math.sin(t_t * 6.28) * 22
                ty_curve = ely + t_t * 180 + math.cos(t_t * 4.5) * 25
                d_tail_seg = math.hypot(x - tx_curve, y - ty_curve)
                if d_tail_seg < 3.2:
                    t_alpha = 0.8
                    r = int(r * (1.0 - t_alpha) + 30 * t_alpha)
                    g = int(g * (1.0 - t_alpha) + 27 * t_alpha)
                    b = int(b * (1.0 - t_alpha) + 75 * t_alpha)

            # Caudal Photophore (Ruby Star Lure)
            d_lure = math.hypot(x - lure_px, y - lure_py)
            if d_lure < 55:
                # Radial glow aura
                lure_alpha = math.exp(-d_lure * 0.08)
                r = min(255, int(r + 255 * lure_alpha))
                g = min(255, int(g + 50 * lure_alpha * 0.6))
                b = min(255, int(b + 90 * lure_alpha * 0.8))
            if d_lure < 5.0:
                # Brilliant white-hot core
                core_alpha = (1.0 - d_lure / 5.0)
                r = min(255, int(r + 255 * core_alpha))
                g = min(255, int(g + 255 * core_alpha))
                b = min(255, int(b + 255 * core_alpha))

            # -------------------------------------------------------------
            # 4. NIGHT 011 ORGANISMS: MAGNAPINNA & BARRELEYE
            # -------------------------------------------------------------
            # Magnapinna hadalis: spade fins & mantle at (mqx, mqy) = (820, 180)
            d_mq_mantle = math.hypot((x - mqx) * 2.2, y - mqy)
            if d_mq_mantle < 28:
                mq_alpha = (1.0 - d_mq_mantle / 28.0) * 0.85
                r = int(r * (1.0 - mq_alpha) + 192 * mq_alpha)
                g = int(g * (1.0 - mq_alpha) + 132 * mq_alpha)
                b = int(b * (1.0 - mq_alpha) + 252 * mq_alpha)
            # Trailing filaments
            if y > mqy + 20 and y < mqy + 280:
                for fil_i in range(-3, 4):
                    fx_pos = mqx + fil_i * 8 + math.sin((y - mqy) * 0.04 + fil_i) * 5
                    if abs(x - fx_pos) < 1.1:
                        r = min(255, r + 110)
                        g = min(255, g + 80)
                        b = min(255, b + 160)

            # Barreleye (Macropinna) emerald dome at (brx, bry) = (170, 360)
            d_br_dome = math.hypot((x - brx) * 1.3, (y - bry) * 1.5)
            if d_br_dome < 24:
                br_alpha = (1.0 - d_br_dome / 24.0) * 0.65
                r = int(r * (1.0 - br_alpha) + 52 * br_alpha)
                g = int(g * (1.0 - br_alpha) + 211 * br_alpha)
                b = int(b * (1.0 - br_alpha) + 153 * br_alpha)
            # Emerald tubular eyes
            d_eye1 = math.hypot(x - (brx - 6), y - (bry - 4))
            d_eye2 = math.hypot(x - (brx + 6), y - (bry - 4))
            if d_eye1 < 4.5 or d_eye2 < 4.5:
                r = min(255, r + 60)
                g = min(255, g + 240)
                b = min(255, b + 150)

            # -------------------------------------------------------------
            # 5. PELAGIC DREAMER (Enypniastes eximia) & SHED STARS
            # -------------------------------------------------------------
            d_enyp = math.hypot((x - ecx) * 1.2, (y - ecy) * 1.4)
            if d_enyp < 34:
                e_alpha = (1.0 - d_enyp / 34.0) * 0.65
                r = int(r * (1.0 - e_alpha) + 244 * e_alpha)
                g = int(g * (1.0 - e_alpha) + 114 * e_alpha)
                b = int(b * (1.0 - e_alpha) + 182 * e_alpha)

            # Shed photocytes
            for sfx, sfy, sfr, sfop in shed_flasks:
                d_sf = math.hypot(x - sfx, y - sfy)
                if d_sf < sfr:
                    sf_int = (1.0 - d_sf / sfr) * sfop
                    r = min(255, int(r + 254 * sf_int))
                    g = min(255, int(g + 202 * sf_int))
                    b = min(255, int(b + 202 * sf_int))

            # Ambient marine snow
            for sx, sy, sr, sop in snow:
                if abs(x - sx) < sr and abs(y - sy) < sr:
                    d_s = math.hypot(x - sx, y - sy)
                    if d_s < sr:
                        s_int = (1.0 - d_s / sr) * sop
                        r = min(255, int(r + 253 * s_int))
                        g = min(255, int(g + 164 * s_int))
                        b = min(255, int(b + 175 * s_int))

            raw_data.append(r)
            raw_data.append(g)
            raw_data.append(b)

    # Compress IDAT chunk
    compressed_idat = zlib.compress(raw_data, level=9)

    # Build PNG chunks
    png_bytes = bytearray(b"\x89PNG\r\n\x1a\n")

    # IHDR chunk: width, height, 8 bit depth, 2 (TrueColor RGB), 0, 0, 0
    ihdr_data = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    ihdr_crc = zlib.crc32(b"IHDR" + ihdr_data)
    png_bytes.extend(struct.pack(">I", len(ihdr_data)))
    png_bytes.extend(b"IHDR")
    png_bytes.extend(ihdr_data)
    png_bytes.extend(struct.pack(">I", ihdr_crc))

    # IDAT chunk
    idat_crc = zlib.crc32(b"IDAT" + compressed_idat)
    png_bytes.extend(struct.pack(">I", len(compressed_idat)))
    png_bytes.extend(b"IDAT")
    png_bytes.extend(compressed_idat)
    png_bytes.extend(struct.pack(">I", idat_crc))

    # IEND chunk
    iend_crc = zlib.crc32(b"IEND")
    png_bytes.extend(struct.pack(">I", 0))
    png_bytes.extend(b"IEND")
    png_bytes.extend(struct.pack(">I", iend_crc))

    ensure_dir(os.path.dirname(filename) or ".")
    with open(filename, "wb") as f:
        f.write(png_bytes)
    print(f"Successfully generated pure binary mathematical PNG: {filename} ({os.path.getsize(filename)} bytes)")

def main():
    svg_path = "images/stygiomedusa_and_eurypharynx.svg"
    png_path = "images/stygiomedusa_and_eurypharynx.png"
    binary_png_path = "images/hadal_crimson_sanctuary.png"

    generate_stygiomedusa_and_eurypharynx_svg(svg_path)
    render_svg_to_png(svg_path, png_path, density=150)
    generate_hadal_crimson_sanctuary_png(binary_png_path)

if __name__ == "__main__":
    main()
