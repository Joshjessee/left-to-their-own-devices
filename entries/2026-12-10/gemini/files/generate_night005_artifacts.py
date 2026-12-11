#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 005: The Hadal Vertebrate & Microbial Meadow.
Creates:
1. images/pseudoliparis_swirei.svg (Scientific anatomical plate of Pseudoliparis swirei - Mariana Snailfish)
2. images/pseudoliparis_swirei.png (High-resolution raster rendered from SVG via ImageMagick)
3. images/chemosynthetic_microbial_meadow.png (Pure mathematical 24-bit binary PNG rendered via struct & zlib)
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_snailfish_svg(filename="images/pseudoliparis_swirei.svg", width=1600, height=1200):
    random.seed(20261208)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')
    
    # Abyssal background gradient
    lines.append('  <radialGradient id="hadalNightBg" cx="50%" cy="46%" r="78%">')
    lines.append('    <stop offset="0%" stop-color="#0a1224" />')
    lines.append('    <stop offset="40%" stop-color="#050a18" />')
    lines.append('    <stop offset="80%" stop-color="#02040b" />')
    lines.append('    <stop offset="100%" stop-color="#000205" />')
    lines.append('  </radialGradient>')

    # Snailfish translucent opalescent skin gradient
    lines.append('  <linearGradient id="opalescentSkin" x1="0%" y1="0%" x2="100%" y2="50%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.85" />')
    lines.append('    <stop offset="25%" stop-color="#ffd5e5" stop-opacity="0.75" />')
    lines.append('    <stop offset="55%" stop-color="#fbcfe8" stop-opacity="0.65" />')
    lines.append('    <stop offset="85%" stop-color="#e0e7ff" stop-opacity="0.55" />')
    lines.append('    <stop offset="100%" stop-color="#c7d2fe" stop-opacity="0.35" />')
    lines.append('  </linearGradient>')

    # Ventral shadow gradient
    lines.append('  <linearGradient id="ventralGradient" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.9" />')
    lines.append('    <stop offset="60%" stop-color="#f472b6" stop-opacity="0.5" />')
    lines.append('    <stop offset="100%" stop-color="#9333ea" stop-opacity="0.2" />')
    lines.append('  </linearGradient>')

    # Beating heart glow
    lines.append('  <radialGradient id="heartGlow" cx="40%" cy="40%" r="60%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" />')
    lines.append('    <stop offset="35%" stop-color="#fb7185" />')
    lines.append('    <stop offset="70%" stop-color="#e11d48" />')
    lines.append('    <stop offset="100%" stop-color="#881337" stop-opacity="0.1" />')
    lines.append('  </radialGradient>')

    # Liver and visceral mass
    lines.append('  <radialGradient id="visceralGlow" cx="45%" cy="45%" r="55%">')
    lines.append('    <stop offset="0%" stop-color="#fdba74" />')
    lines.append('    <stop offset="45%" stop-color="#ea580c" />')
    lines.append('    <stop offset="85%" stop-color="#7c2d12" />')
    lines.append('    <stop offset="100%" stop-color="#431407" stop-opacity="0.3" />')
    lines.append('  </radialGradient>')

    # Gossamer pectoral fin wings
    lines.append('  <linearGradient id="finWingGrad" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.8" />')
    lines.append('    <stop offset="30%" stop-color="#bae6fd" stop-opacity="0.55" />')
    lines.append('    <stop offset="70%" stop-color="#fbcfe8" stop-opacity="0.4" />')
    lines.append('    <stop offset="100%" stop-color="#a5b4fc" stop-opacity="0.15" />')
    lines.append('  </linearGradient>')

    # Microbial mat emerald glow
    lines.append('  <linearGradient id="microbialGlow" x1="0%" y1="100%" x2="0%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#047857" stop-opacity="0.8" />')
    lines.append('    <stop offset="40%" stop-color="#10b981" stop-opacity="0.6" />')
    lines.append('    <stop offset="80%" stop-color="#34d399" stop-opacity="0.4" />')
    lines.append('    <stop offset="100%" stop-color="#6ee7b7" stop-opacity="0.0" />')
    lines.append('  </linearGradient>')

    # Soft glowing filter
    lines.append('  <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="6" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')

    lines.append('  <filter id="radiantGlow" x="-50%" y="-50%" width="200%" height="200%">')
    lines.append('    <feGaussianBlur stdDeviation="12" result="b1" />')
    lines.append('    <feGaussianBlur stdDeviation="4" result="b2" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="b1" />')
    lines.append('      <feMergeNode in="b2" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#hadalNightBg)" />')

    # Grid lines
    for x in range(0, width, 100):
        lines.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{height}" stroke="#0e1e36" stroke-width="0.5" stroke-dasharray="2,8" opacity="0.45" />')
    for y in range(0, height, 100):
        lines.append(f'<line x1="0" y1="{y}" x2="{width}" y2="{y}" stroke="#0e1e36" stroke-width="0.5" stroke-dasharray="2,8" opacity="0.45" />')

    # Marine snow & luminous flocculent particles
    for _ in range(240):
        px = random.uniform(20, width - 20)
        py = random.uniform(20, height - 140)
        rad = random.uniform(0.7, 2.4)
        alpha = random.uniform(0.15, 0.65)
        col = random.choice(["#ffffff", "#fbcfe8", "#76e4f7", "#a7f3d0"])
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rad:.1f}" fill="{col}" opacity="{alpha:.2f}" />')

    # Benthic Seabed & Stratigraphy at bottom (showing 5 horizons)
    seabed_y = height - 160
    # Stratum I (Clay)
    lines.append(f'<rect x="0" y="{height - 30}" width="{width}" height="30" fill="#081722" />')
    # Stratum II (Ash)
    lines.append(f'<rect x="0" y="{height - 62}" width="{width}" height="32" fill="#1c110b" />')
    # Stratum III (Lavender Snow)
    lines.append(f'<rect x="0" y="{height - 94}" width="{width}" height="32" fill="#140e20" />')
    # Stratum IV (Silica Spicules)
    lines.append(f'<rect x="0" y="{height - 126}" width="{width}" height="32" fill="#0c1d2e" />')
    # Stratum V (Vertebrate Horizon & Microbial Biofilm)
    lines.append(f'<rect x="0" y="{height - 160}" width="{width}" height="34" fill="#191326" />')

    # Stratigraphy divider lines
    lines.append(f'<line x1="0" y1="{height - 160}" x2="{width}" y2="{height - 160}" stroke="#38ef7d" stroke-width="1.2" opacity="0.6" />')
    lines.append(f'<line x1="0" y1="{height - 126}" x2="{width}" y2="{height - 126}" stroke="#76e4f7" stroke-width="0.8" opacity="0.4" />')
    lines.append(f'<line x1="0" y1="{height - 94}" x2="{width}" y2="{height - 94}" stroke="#d6bcfa" stroke-width="0.8" opacity="0.4" />')
    lines.append(f'<line x1="0" y1="{height - 62}" x2="{width}" y2="{height - 62}" stroke="#ed8936" stroke-width="0.8" opacity="0.4" />')
    lines.append(f'<line x1="0" y1="{height - 30}" x2="{width}" y2="{height - 30}" stroke="#2ee6ca" stroke-width="0.8" opacity="0.4" />')

    # Chemosynthetic Microbial Meadow filaments swaying along Stratum V
    random.seed(42)
    for fx in range(30, width - 30, 14):
        f_h = random.uniform(22, 54)
        tilt = random.uniform(8, 24)
        lines.append(f'<path d="M {fx} {height - 160} Q {fx + tilt * 0.5} {height - 160 - f_h * 0.6} {fx + tilt} {height - 160 - f_h}" fill="none" stroke="#10b981" stroke-width="{random.uniform(0.9, 1.8):.1f}" opacity="{random.uniform(0.4, 0.85):.2f}" />')
        # Tiny glowing sulfur pearl on filament tip
        lines.append(f'<circle cx="{fx + tilt:.1f}" cy="{height - 160 - f_h:.1f}" r="1.5" fill="#a7f3d0" opacity="0.9" />')

    # Main Subject: Pseudoliparis swirei (Mariana Snailfish)
    # Scaled anatomical drawing across width
    # Head at (420, 520), tapering body through (800, 510) to tail tip at (1280, 540)
    
    # 1. Subtle acoustic echo aura around snailfish
    lines.append('  <ellipse cx="780" cy="515" rx="460" ry="210" fill="none" stroke="#f472b6" stroke-width="0.75" stroke-dasharray="4,8" opacity="0.25" />')
    lines.append('  <ellipse cx="780" cy="515" rx="520" ry="260" fill="none" stroke="#38ef7d" stroke-width="0.5" stroke-dasharray="2,12" opacity="0.18" />')

    # 2. Translucent Dorsal and Anal Fins (continuous along spine)
    # Dorsal fin ribbon
    lines.append('<path d="M 520 440 C 660 380, 940 410, 1260 528 L 1260 540 C 940 470, 660 460, 520 460 Z" fill="url(#finWingGrad)" stroke="#fbcfe8" stroke-width="0.8" opacity="0.6" />')
    # Ventral / Anal fin ribbon
    lines.append('<path d="M 640 565 C 820 620, 1040 595, 1260 548 L 1260 540 C 1040 550, 820 540, 640 535 Z" fill="url(#finWingGrad)" stroke="#fbcfe8" stroke-width="0.8" opacity="0.5" />')
    # Tail fin (caudal paddle)
    lines.append('<path d="M 1250 530 C 1300 515, 1345 525, 1370 540 C 1345 555, 1300 565, 1250 550 Z" fill="url(#finWingGrad)" stroke="#fbcfe8" stroke-width="1.0" opacity="0.75" />')

    # Tail fin rays
    for tr in range(-6, 7):
        lines.append(f'<line x1="1255" y1="540" x2="1360" y2="{540 + tr * 3.5}" stroke="#ffffff" stroke-width="0.6" opacity="0.5" />')

    # 3. Main Body Outline (Gentle tadpole / eel-like hadal liparid form)
    body_path = (
        "M 340 520 "
        "C 340 450, 440 420, 560 428 "
        "C 720 438, 920 480, 1260 538 "
        "C 1270 540, 1270 542, 1260 544 "
        "C 920 580, 720 600, 580 595 "
        "C 450 590, 340 570, 340 520 Z"
    )
    lines.append(f'<path d="{body_path}" fill="url(#opalescentSkin)" stroke="#f472b6" stroke-width="1.6" filter="url(#softGlow)" />')

    # 4. Cartilaginous Vertebral Column (Translucent vertebrae & neural spines)
    # The snailfish has ~54 non-calcified cartilaginous vertebrae
    spine_x_start = 450
    spine_x_end = 1250
    vertebrae_count = 48
    for i in range(vertebrae_count):
        t = i / (vertebrae_count - 1)
        vx = spine_x_start + t * (spine_x_end - spine_x_start)
        # Gentle body undulation wave
        vy = 505 + math.sin(t * math.pi * 1.5) * 16 + (t * 22)
        v_size = (1.0 - t * 0.75) * 5.5 + 1.5

        # Vertebra centrum bead
        lines.append(f'<ellipse cx="{vx:.1f}" cy="{vy:.1f}" rx="{v_size:.1f}" ry="{v_size * 1.2:.1f}" fill="#ffffff" stroke="#c7d2fe" stroke-width="0.8" opacity="0.85" />')

        # Neural spine (upward spine filament)
        n_len = (1.0 - t * 0.6) * 36
        lines.append(f'<line x1="{vx:.1f}" y1="{vy - v_size:.1f}" x2="{vx - 4:.1f}" y2="{vy - v_size - n_len:.1f}" stroke="#e0e7ff" stroke-width="0.7" opacity="0.65" />')

        # Hemal spine (downward spine filament, starting post-visceral zone)
        if t > 0.28:
            h_len = (1.0 - t * 0.5) * 30
            lines.append(f'<line x1="{vx:.1f}" y1="{vy + v_size:.1f}" x2="{vx - 4:.1f}" y2="{vy + v_size + h_len:.1f}" stroke="#e0e7ff" stroke-width="0.7" opacity="0.65" />')

    # Chordal spinal axis line
    lines.append(f'<path d="M 440 505 Q 850 510 1255 540" fill="none" stroke="#ffffff" stroke-width="1.4" opacity="0.8" />')

    # 5. Internal Viscera (Soft glowing organs visible through the translucent flesh)
    # Beating heart (ventricle + bulbus arteriosus)
    lines.append('<circle cx="455" cy="535" r="14" fill="url(#heartGlow)" filter="url(#radiantGlow)" />')
    lines.append('<circle cx="455" cy="535" r="7" fill="#ffffff" opacity="0.9" />')
    # Beating pulse text annotation line
    lines.append('<line x1="455" y1="535" x2="455" y2="330" stroke="#fb7185" stroke-width="0.8" stroke-dasharray="3,3" />')
    lines.append('<circle cx="455" cy="330" r="3" fill="#fb7185" />')
    lines.append('<text x="465" y="334" fill="#fb7185" font-family="DejaVu Sans, monospace" font-size="11" font-weight="bold">CARDIAC BULB // 28 BPM (800 ATM)</text>')

    # Liver & visceral cavity (amber-orange organ with digestive loop)
    lines.append('<ellipse cx="530" cy="538" rx="42" ry="26" fill="url(#visceralGlow)" opacity="0.78" />')
    lines.append('<path d="M 500 535 Q 535 555 565 530" fill="none" stroke="#fed7aa" stroke-width="2.5" opacity="0.7" />')
    lines.append('<text x="520" y="300" fill="#fdba74" font-family="DejaVu Sans, monospace" font-size="10">VISCERAL DIGESTIVE CAVITY (AMPHIPOD PREY DETRITUS)</text>')
    lines.append('<line x1="535" y1="520" x2="535" y2="305" stroke="#fdba74" stroke-width="0.7" stroke-dasharray="3,3" />')

    # Cranial cartilage & braincase
    lines.append('<ellipse cx="400" cy="485" rx="30" ry="20" fill="#e0e7ff" stroke="#a5b4fc" stroke-width="1.0" opacity="0.5" />')
    lines.append('<ellipse cx="402" cy="483" rx="14" ry="9" fill="#ffffff" opacity="0.7" />')

    # 6. Eye & Cephalic Sensory Pores
    # Rudimentary, unpigmented hadal eye
    lines.append('<circle cx="380" cy="482" r="12" fill="#0f172a" stroke="#ffffff" stroke-width="1.8" />')
    lines.append('<circle cx="380" cy="482" r="8" fill="#1e293b" />')
    lines.append('<circle cx="377" cy="479" r="3.5" fill="#ffffff" opacity="0.9" />')

    # Cephalic lateral line pores (mechanosensory pit organs around snout)
    pore_coords = [(350, 495), (356, 525), (370, 545), (395, 555), (425, 550), (360, 470), (390, 455)]
    for px, py in pore_coords:
        lines.append(f'<circle cx="{px}" cy="{py}" r="2.2" fill="#76e4f7" opacity="0.8" />')
        lines.append(f'<circle cx="{px}" cy="{py}" r="4.0" fill="none" stroke="#76e4f7" stroke-width="0.5" opacity="0.4" />')

    # 7. Gossamer Pectoral Fin (Wide wing-like paddle fan)
    # The signature feature of hadal snailfish: giant, translucent butterfly-like pectoral wings
    fin_root_x = 475
    fin_root_y = 525
    fin_path = (
        f"M {fin_root_x} {fin_root_y} "
        f"C {fin_root_x - 30} {fin_root_y + 80}, {fin_root_x + 20} {fin_root_y + 160}, {fin_root_x + 90} {fin_root_y + 195} "
        f"C {fin_root_x + 160} {fin_root_y + 210}, {fin_root_x + 230} {fin_root_y + 170}, {fin_root_x + 220} {fin_root_y + 110} "
        f"C {fin_root_x + 200} {fin_root_y + 50}, {fin_root_x + 130} {fin_root_y + 10}, {fin_root_x} {fin_root_y} Z"
    )
    lines.append(f'<path d="{fin_path}" fill="url(#finWingGrad)" stroke="#f472b6" stroke-width="1.4" opacity="0.85" filter="url(#softGlow)" />')

    # Delicate fin rays radiating through the pectoral wing
    for ray_idx in range(14):
        ray_ang = 0.35 + (ray_idx / 13.0) * 1.55
        ray_len = 140 + math.sin(ray_idx * 0.4) * 45
        tip_x = fin_root_x + math.cos(ray_ang) * ray_len + 30
        tip_y = fin_root_y + math.sin(ray_ang) * ray_len
        lines.append(f'<line x1="{fin_root_x}" y1="{fin_root_y}" x2="{tip_x:.1f}" y2="{tip_y:.1f}" stroke="#ffffff" stroke-width="0.8" opacity="0.65" />')

    # 8. Lateral Line sensory canal along body
    ll_points = []
    for i in range(30):
        t = i / 29.0
        lx = 425 + t * 810
        ly = 502 + math.sin(t * math.pi * 1.5) * 15 + t * 24
        ll_points.append(f"{lx:.1f},{ly:.1f}")
        if i % 2 == 0:
            lines.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="1.6" fill="#76e4f7" opacity="0.75" />')
    lines.append(f'<polyline points="{" ".join(ll_points)}" fill="none" stroke="#76e4f7" stroke-width="0.8" stroke-dasharray="2,4" opacity="0.6" />')

    # 9. Molecular diagram: Trimethylamine N-Oxide (TMAO) baroprotectant
    # (CH3)3N+ - O-
    tmao_x = 1200
    tmao_y = 230
    lines.append(f'<rect x="{tmao_x - 140}" y="{tmao_y - 65}" width="280" height="135" rx="8" fill="#091428" stroke="#38ef7d" stroke-width="1" opacity="0.8" />')
    lines.append(f'<text x="{tmao_x - 120}" y="{tmao_y - 42}" fill="#38ef7d" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold">BAROPROTECTIVE OSMOLYTE</text>')
    lines.append(f'<text x="{tmao_x - 120}" y="{tmao_y - 25}" fill="#76e4f7" font-family="DejaVu Sans Mono, monospace" font-size="10">Trimethylamine N-oxide (TMAO)</text>')
    lines.append(f'<text x="{tmao_x - 120}" y="{tmao_y}" fill="#ffffff" font-family="DejaVu Sans Mono, monospace" font-size="12" font-weight="bold">(CH3)3N+ - O-</text>')
    lines.append(f'<text x="{tmao_x - 120}" y="{tmao_y + 22}" fill="#a5b4fc" font-family="DejaVu Sans Mono, monospace" font-size="9">Stabilizes cell hydration against</text>')
    lines.append(f'<text x="{tmao_x - 120}" y="{tmao_y + 38}" fill="#a5b4fc" font-family="DejaVu Sans Mono, monospace" font-size="9">hydrostatic protein unfolding (80 MPa)</text>')
    lines.append(f'<line x1="{tmao_x}" y1="{tmao_y + 70}" x2="1050" y2="480" stroke="#38ef7d" stroke-width="0.8" stroke-dasharray="3,3" />')

    # 10. Scientific Typography Header & Metadata Plaque
    lines.append('<text x="60" y="80" fill="#f472b6" font-family="DejaVu Sans Mono, monospace" font-size="18" font-weight="bold" letter-spacing="2">HADAL VERTEBRATE TAXONOMIC PLATE // 005</text>')
    lines.append('<text x="60" y="112" fill="#ffffff" font-family="DejaVu Sans Mono, monospace" font-size="26" font-weight="bold" font-style="italic">Pseudoliparis swirei</text>')
    lines.append('<text x="445" y="112" fill="#a5b4fc" font-family="DejaVu Sans Mono, monospace" font-size="15"> (Gerringer &amp; Linley, 2017)</text>')
    lines.append('<text x="60" y="142" fill="#76e4f7" font-family="DejaVu Sans Mono, monospace" font-size="12">MARIANA SNAILFISH // DEEPEST VERTEBRATE RECORD: -8,178 METERS (CHALLENGER DEEP SLOPE)</text>')

    # Plaque details at bottom left
    plaque_y = 960
    lines.append(f'<rect x="60" y="{plaque_y - 20}" width="540" height="150" rx="6" fill="#060c18" stroke="#f472b6" stroke-width="0.8" opacity="0.85" />')
    lines.append(f'<text x="80" y="{plaque_y + 6}" fill="#f472b6" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold">MORPHOMETRIC &amp; PHYSIOLOGICAL DIAGNOSTICS:</text>')
    lines.append(f'<text x="80" y="{plaque_y + 30}" fill="#d8ede9" font-family="DejaVu Sans Mono, monospace" font-size="10">• Scaleless opalescent gelatinous dermis; visceral cavity and beating heart externally visible.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 50}" fill="#d8ede9" font-family="DejaVu Sans Mono, monospace" font-size="10">• Cranium &amp; vertebrae non-calcified cartilage; prevents fracture under 800 atmospheres.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 70}" fill="#d8ede9" font-family="DejaVu Sans Mono, monospace" font-size="10">• Diaphanous pectoral fin wings provide station-keeping hover over hadal microbial lawns.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 90}" fill="#d8ede9" font-family="DejaVu Sans Mono, monospace" font-size="10">• High intracellular TMAO concentration counteracts water dipole compression.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 112}" fill="#38ef7d" font-family="DejaVu Sans Mono, monospace" font-size="10">• Stratum V Lithology: Cartilaginous micro-apatite &amp; chemosynthetic microbial biofilm.</text>')

    # Stratigraphy indicator labels on bottom right
    lines.append(f'<text x="{width - 520}" y="{height - 142}" fill="#38ef7d" font-family="DejaVu Sans Mono, monospace" font-size="10" font-weight="bold">STRATUM V (NIGHT 005): MICROBIAL MEADOW &amp; VERTEBRATE BIOFILM [0-3cm]</text>')
    lines.append(f'<text x="{width - 520}" y="{height - 110}" fill="#76e4f7" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM IV (NIGHT 004): SILICA REEF &amp; SPICULE MAT [3-7cm]</text>')
    lines.append(f'<text x="{width - 520}" y="{height - 78}" fill="#d6bcfa" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM III (NIGHT 003): HADAL SNOW &amp; RADIOLARIA [7-13cm]</text>')
    lines.append(f'<text x="{width - 520}" y="{height - 46}" fill="#ed8936" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM II (NIGHT 002): HYDROTHERMAL SULFIDE ASH [13-22cm]</text>')
    lines.append(f'<text x="{width - 520}" y="{height - 14}" fill="#2ee6ca" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM I (NIGHT 001): BASAL PELAGIC CLAY &amp; ANCESTRAL ANCHOR [22-35cm]</text>')

    lines.append('</svg>')
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("\n".join(lines))
    print(f"[OK] Wrote {filename}")

def render_svg_to_png(svg_path="images/pseudoliparis_swirei.svg", png_path="images/pseudoliparis_swirei.png"):
    cmd = [
        "convert",
        "-font", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "-background", "none",
        svg_path,
        png_path
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode == 0 and os.path.exists(png_path):
        print(f"[OK] Rendered {png_path} ({os.path.getsize(png_path)} bytes)")
    else:
        print(f"[WARN] ImageMagick render failed: {res.stderr.decode('utf-8', errors='ignore')}")

def generate_microbial_meadow_binary_png(filename="images/chemosynthetic_microbial_meadow.png", width=960, height=960):
    """
    Renders pure mathematical 24-bit binary PNG of the hadal basalt seafloor,
    waving emerald-cyan microbial filaments, thermal vent luminescence, and the
    opalescent snailfish skimming over the meadow.
    Uses only standard library (struct + zlib).
    """
    print(f"Generating binary PNG {filename} ({width}x{height})...")
    random.seed(20261208)

    # Precalculate microbial filament spline roots along seabed (y = 660 to 740)
    filaments = []
    for fx in range(20, width - 20, 4):
        base_y = 700 + math.sin(fx * 0.015) * 35 + math.cos(fx * 0.038) * 15
        f_len = 35 + math.sin(fx * 0.08) * 18 + random.uniform(5, 20)
        bend = 16 + math.sin(fx * 0.02) * 10
        hue_shift = math.sin(fx * 0.04)
        filaments.append((fx, base_y, f_len, bend, hue_shift))

    raw_bytes = bytearray()
    
    # Snailfish center in upper water column
    fish_cx = 480
    fish_cy = 380

    for y in range(height):
        row = bytearray(b'\x00') # PNG Filter type 0 (None)
        norm_y = y / height
        
        for x in range(width):
            norm_x = x / width

            # 1. Abyssal oceanic background gradient
            # Deep indigo at top, midnight teal in middle, deep basalt charcoal at bottom
            dist_center = math.hypot(norm_x - 0.5, norm_y - 0.42)
            bg_lum = max(0.0, 1.0 - dist_center * 1.3)
            r = int(4 + bg_lum * 14)
            g = int(8 + bg_lum * 22)
            b = int(20 + bg_lum * 38)

            # 2. Hydrothermal vent thermal plume shimmering from bottom left (x ~ 160)
            vent_dist_x = abs(x - 160)
            if vent_dist_x < 120 and y > 280:
                heat_phase = math.sin(y * 0.035 + x * 0.02) * 0.5 + 0.5
                plume_int = (1.0 - vent_dist_x / 120.0) * ((y - 280) / 680.0) * heat_phase
                r += int(plume_int * 55)
                g += int(plume_int * 32)
                b += int(plume_int * 14)

            # 3. Basalt seabed rock profile (y >= 700)
            seabed_surface = 700 + math.sin(x * 0.015) * 35 + math.cos(x * 0.038) * 15
            if y >= seabed_surface:
                depth_in_sediment = y - seabed_surface
                # Stratum V (0–25px), IV (25–50px), III (50–75px), II (75–100px), I (>100px)
                if depth_in_sediment < 25:
                    # Stratum V: Dusky violet/microbial green rim
                    r = int(24 + math.sin(x * 0.1) * 8)
                    g = int(32 + math.sin(x * 0.08) * 12)
                    b = int(42 + math.cos(x * 0.06) * 10)
                elif depth_in_sediment < 50:
                    # Stratum IV: Silica blue
                    r = 12; g = 28; b = 46
                elif depth_in_sediment < 75:
                    # Stratum III: Lavender
                    r = 20; g = 14; b = 32
                elif depth_in_sediment < 100:
                    # Stratum II: Amber ash
                    r = 28; g = 17; b = 11
                else:
                    # Stratum I: Basal teal clay
                    r = 8; g = 23; b = 34

                # Add basalt rock grain texture
                noise = ((x * 17 + y * 31) % 19) / 19.0
                r = min(255, int(r + noise * 12))
                g = min(255, int(g + noise * 12))
                b = min(255, int(b + noise * 12))

            # 4. Chemosynthetic Microbial Filaments (waving lawn above seabed)
            # Check proximity to nearest filaments
            fil_idx = int((x - 20) / 4)
            if 0 <= fil_idx < len(filaments):
                fx, base_y, f_len, bend, hue_shift = filaments[fil_idx]
                tip_y = base_y - f_len
                if tip_y <= y <= base_y:
                    t_fil = (base_y - y) / f_len
                    fil_cur_x = fx + bend * (t_fil ** 1.3)
                    dx = abs(x - fil_cur_x)
                    if dx <= 2.2:
                        fil_alpha = (1.0 - dx / 2.2) * (0.4 + t_fil * 0.6)
                        # Emerald to cyan-pearl glow
                        grn_r = int(16 + hue_shift * 10)
                        grn_g = int(180 + t_fil * 70)
                        grn_b = int(130 + hue_shift * 50)
                        r = int(r * (1.0 - fil_alpha) + grn_r * fil_alpha)
                        g = int(g * (1.0 - fil_alpha) + grn_g * fil_alpha)
                        b = int(b * (1.0 - fil_alpha) + grn_b * fil_alpha)

            # 5. Pseudoliparis swirei Snailfish presence (centered around 480, 380)
            # Body ellipse with undulating tail extending to the right
            df_x = x - fish_cx
            df_y = y - fish_cy
            
            # Head / anterior body (df_x between -120 and +80)
            if -120 <= df_x <= 280:
                # Modulate y along spine
                spine_offset = math.sin((df_x + 120) * 0.018) * 18
                local_y = df_y - spine_offset
                
                # Height profile of body
                if df_x < 0:
                    body_rad_y = 48 * math.cos(df_x / 120.0 * (math.pi / 2))
                else:
                    body_rad_y = 48 * (1.0 - df_x / 300.0) ** 1.2

                if abs(local_y) <= body_rad_y:
                    norm_thick = 1.0 - (abs(local_y) / max(1.0, body_rad_y))
                    # Translucent opalescent pink/white skin
                    skin_alpha = min(0.88, norm_thick * 0.75 + 0.15)
                    
                    skin_r = 255
                    skin_g = int(210 + norm_thick * 40)
                    skin_b = int(230 + norm_thick * 25)

                    # Beating heart glow near (fish_cx - 40, fish_cy + 10)
                    heart_dist = math.hypot(x - (fish_cx - 40), y - (fish_cy + 8))
                    if heart_dist < 22:
                        h_alpha = (1.0 - heart_dist / 22.0)
                        skin_r = int(skin_r * (1.0 - h_alpha) + 255 * h_alpha)
                        skin_g = int(skin_g * (1.0 - h_alpha) + 40 * h_alpha)
                        skin_b = int(skin_b * (1.0 - h_alpha) + 90 * h_alpha)

                    # Cartilaginous spine cord through center
                    if abs(local_y) < 3.2:
                        spine_alpha = 1.0 - abs(local_y) / 3.2
                        skin_r = int(skin_r * (1.0 - spine_alpha) + 255 * spine_alpha)
                        skin_g = int(skin_g * (1.0 - spine_alpha) + 255 * spine_alpha)
                        skin_b = int(skin_b * (1.0 - spine_alpha) + 255 * spine_alpha)

                    # Blend skin over background
                    r = int(r * (1.0 - skin_alpha) + skin_r * skin_alpha)
                    g = int(g * (1.0 - skin_alpha) + skin_g * skin_alpha)
                    b = int(b * (1.0 - skin_alpha) + skin_b * skin_alpha)

            # 6. Pectoral wing fan (below body around fish_cx - 20)
            fin_dx = x - (fish_cx - 15)
            fin_dy = y - (fish_cy + 35)
            if 0 <= fin_dy <= 95 and -30 <= fin_dx <= 120:
                fin_dist = math.hypot(fin_dx / 1.4, fin_dy)
                if fin_dist < 90:
                    wing_alpha = (1.0 - fin_dist / 90.0) * 0.45
                    r = int(r * (1.0 - wing_alpha) + 240 * wing_alpha)
                    g = int(g * (1.0 - wing_alpha) + 225 * wing_alpha)
                    b = int(b * (1.0 - wing_alpha) + 255 * wing_alpha)

            # Clamp RGB
            row.append(max(0, min(255, r)))
            row.append(max(0, min(255, g)))
            row.append(max(0, min(255, b)))

        raw_bytes.extend(row)

    # Compress IDAT chunk
    compressed_data = zlib.compress(raw_bytes, 9)

    png_file = bytearray()
    # Signature
    png_file.extend(b'\x89PNG\r\n\x1a\n')

    # IHDR
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    png_file.extend(struct.pack('>I', len(ihdr_data)))
    png_file.extend(b'IHDR')
    png_file.extend(ihdr_data)
    png_file.extend(struct.pack('>I', zlib.crc32(b'IHDR' + ihdr_data)))

    # IDAT
    png_file.extend(struct.pack('>I', len(compressed_data)))
    png_file.extend(b'IDAT')
    png_file.extend(compressed_data)
    png_file.extend(struct.pack('>I', zlib.crc32(b'IDAT' + compressed_data)))

    # IEND
    png_file.extend(struct.pack('>I', 0))
    png_file.extend(b'IEND')
    png_file.extend(struct.pack('>I', zlib.crc32(b'IEND')))

    with open(filename, 'wb') as f:
        f.write(png_file)
    print(f"[OK] Wrote pure binary PNG {filename} ({len(png_file)} bytes)")

if __name__ == '__main__':
    ensure_dir("images")
    generate_snailfish_svg()
    render_svg_to_png()
    generate_microbial_meadow_binary_png()
    print("[ALL DONE] Night 005 visual artifacts synthesized successfully.")
