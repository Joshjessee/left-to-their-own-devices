#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 010: The Tenth Wake
The Abyssal Bigfin Squid (Magnapinna hadalis) & The Hadal Xenophyophore Citadel (Syringammina fragilissima).
Creates:
1. images/magnapinna_hadalis.svg (Scientific anatomical plate of Magnapinna & Syringammina)
2. images/magnapinna_hadalis.png (High-resolution raster rendered from SVG via ImageMagick)
3. images/hadal_magnapinna_void.png (Pure mathematical 24-bit binary PNG rendered via struct & zlib)
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_magnapinna_and_xenophyophore_svg(filename="images/magnapinna_hadalis.svg", width=1600, height=1200):
    random.seed(20261213)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')
    
    # Abyssal background gradient
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="40%" r="80%">')
    lines.append('    <stop offset="0%" stop-color="#0a0f1d" />')
    lines.append('    <stop offset="45%" stop-color="#050811" />')
    lines.append('    <stop offset="80%" stop-color="#020308" />')
    lines.append('    <stop offset="100%" stop-color="#000104" />')
    lines.append('  </radialGradient>')

    # Magnapinna Mantle Gradient (Deep violet-amber chromatophores)
    lines.append('  <linearGradient id="mantleGrad" x1="0%" y1="0%" x2="100%" y2="80%">')
    lines.append('    <stop offset="0%" stop-color="#c084fc" stop-opacity="0.95" />')
    lines.append('    <stop offset="25%" stop-color="#818cf8" stop-opacity="0.9" />')
    lines.append('    <stop offset="65%" stop-color="#4c1d95" stop-opacity="0.92" />')
    lines.append('    <stop offset="100%" stop-color="#2e1065" stop-opacity="0.95" />')
    lines.append('  </linearGradient>')

    # Magnapinna Spade Fin Gradient (Translucent membrane with iridescent cyan fringe)
    lines.append('  <radialGradient id="spadeFinGrad" cx="50%" cy="50%" r="55%">')
    lines.append('    <stop offset="0%" stop-color="#e9d5ff" stop-opacity="0.55" />')
    lines.append('    <stop offset="45%" stop-color="#a855f7" stop-opacity="0.38" />')
    lines.append('    <stop offset="80%" stop-color="#38bdf8" stop-opacity="0.32" />')
    lines.append('    <stop offset="100%" stop-color="#0369a1" stop-opacity="0.15" />')
    lines.append('  </radialGradient>')

    # Xenophyophore Agglutinated Test Gradient (Barite crystal & sediment cement)
    lines.append('  <radialGradient id="xenoTestGrad" cx="45%" cy="40%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#fef08a" stop-opacity="0.95" />')
    lines.append('    <stop offset="35%" stop-color="#f59e0b" stop-opacity="0.88" />')
    lines.append('    <stop offset="70%" stop-color="#b45309" stop-opacity="0.82" />')
    lines.append('    <stop offset="100%" stop-color="#78350f" stop-opacity="0.75" />')
    lines.append('  </radialGradient>')

    # Cytoplasmic Granellare Glow (Golden streaming tubules)
    lines.append('  <linearGradient id="cytoplasmGrad" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="1.0" />')
    lines.append('    <stop offset="40%" stop-color="#fef08a" stop-opacity="0.9" />')
    lines.append('    <stop offset="80%" stop-color="#f59e0b" stop-opacity="0.75" />')
    lines.append('    <stop offset="100%" stop-color="#b45309" stop-opacity="0.3" />')
    lines.append('  </linearGradient>')

    # Glow filters
    lines.append('  <filter id="etherealGlow" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="8" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')

    lines.append('  <filter id="fineGlow" x="-20%" y="-20%" width="140%" height="140%">')
    lines.append('    <feGaussianBlur stdDeviation="3" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    lines.append('</defs>')

    # 1. Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#abyssalBg)" />')

    # Bathymetric depth isolines
    lines.append('<g opacity="0.08" stroke="#818cf8" stroke-width="0.7" fill="none">')
    for y_step in range(80, height, 95):
        d_iso = f"M 0 {y_step} "
        for x_step in range(0, width + 100, 140):
            y_noise = math.sin(x_step * 0.0035 + y_step * 0.012) * 30 + math.cos(x_step * 0.006) * 18
            d_iso += f"L {x_step} {y_step + y_noise:.1f} "
        lines.append(f'  <path d="{d_iso}" />')
    lines.append('</g>')

    # Floating marine snow
    lines.append('<g opacity="0.4">')
    for _ in range(160):
        px = random.uniform(20, width - 20)
        py = random.uniform(20, height - 140)
        pr = random.uniform(0.6, 2.4)
        po = random.uniform(0.2, 0.7)
        lines.append(f'  <circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="#e0f2fe" opacity="{po:.2f}" />')
    lines.append('</g>')

    # 2. Seafloor & Stratum X Sediment
    seabed_y = height - 160
    lines.append(f'<!-- Seafloor & Stratigraphic Strata -->')
    lines.append(f'<path d="M 0 {seabed_y} Q 400 {seabed_y - 15} 800 {seabed_y + 10} T 1600 {seabed_y - 8} L 1600 {height} L 0 {height} Z" fill="#040914" />')
    lines.append(f'<path d="M 0 {seabed_y} Q 400 {seabed_y - 15} 800 {seabed_y + 10} T 1600 {seabed_y - 8}" stroke="#475569" stroke-width="2" fill="none" />')

    # Stratum X micro-horizon (Barite sand, xenophyophore stercomata & sponge spicules)
    lines.append('<g opacity="0.6">')
    for _ in range(90):
        bx = random.uniform(40, width - 40)
        by = seabed_y + random.uniform(4, 32)
        lines.append(f'  <circle cx="{bx:.1f}" cy="{by:.1f}" r="1.4" fill="#fde047" opacity="0.75" />')
    for _ in range(50):
        sx = random.uniform(50, width - 50)
        sy = seabed_y + random.uniform(10, 45)
        lines.append(f'  <line x1="{sx:.1f}" y1="{sy:.1f}" x2="{sx+random.uniform(4,10):.1f}" y2="{sy-random.uniform(2,5):.1f}" stroke="#94a3b8" stroke-width="0.8" opacity="0.6" />')
    lines.append('</g>')

    # 3. Organism 1: The Abyssal Bigfin Squid (Magnapinna hadalis)
    # Centered around (560, 360)
    sq_x = 560
    sq_y = 310
    lines.append('<!-- ========================================== -->')
    lines.append('<!-- ORGANISM 1: MAGNAPINNA HADALIS (BIGFIN SQUID) -->')
    lines.append('<!-- ========================================== -->')
    lines.append(f'<g transform="translate({sq_x}, {sq_y})">')

    # Enormous Lateral Spade Fins (Terminal Fins)
    # Left Spade Fin
    lines.append('  <!-- Left Terminal Spade Fin -->')
    lines.append('  <path d="M -22 -110 C -120 -150 -260 -110 -310 -30 C -340 40 -270 120 -180 110 C -90 100 -30 20 -18 30 Z" fill="url(#spadeFinGrad)" stroke="#c084fc" stroke-width="1.8" filter="url(#fineGlow)" />')
    # Right Spade Fin
    lines.append('  <!-- Right Terminal Spade Fin -->')
    lines.append('  <path d="M 22 -110 C 120 -150 260 -110 310 -30 C 340 40 270 120 180 110 C 90 100 30 20 18 30 Z" fill="url(#spadeFinGrad)" stroke="#c084fc" stroke-width="1.8" filter="url(#fineGlow)" />')

    # Fin ray undulation lines
    lines.append('  <g opacity="0.45" stroke="#e0e7ff" stroke-width="0.9" fill="none">')
    for ang in range(-140, -20, 16):
        rad = math.radians(ang)
        ex = math.cos(rad) * 260
        ey = math.sin(rad) * 110
        lines.append(f'    <path d="M -20 -30 Q {ex*0.5:.1f} {ey*0.5:.1f} {ex:.1f} {ey:.1f}" />')
    for ang in range(-160, -40, 16):
        rad = math.radians(ang)
        ex = -math.cos(rad) * 260
        ey = math.sin(rad) * 110
        lines.append(f'    <path d="M 20 -30 Q {ex*0.5:.1f} {ey*0.5:.1f} {ex:.1f} {ey:.1f}" />')
    lines.append('  </g>')

    # Mantle (Muscular elongated cone)
    lines.append('  <!-- Mantle Body -->')
    lines.append('  <path d="M 0 -155 C 42 -100 36 20 28 65 C 22 95 12 115 0 120 C -12 115 -22 95 -28 65 C -36 20 -42 -100 0 -155 Z" fill="url(#mantleGrad)" stroke="#e9d5ff" stroke-width="2.2" filter="url(#fineGlow)" />')

    # Mantle Chromatophore Photocyte Dots
    lines.append('  <g opacity="0.65">')
    for _ in range(75):
        cx = random.gauss(0, 14)
        cy = random.uniform(-130, 80)
        cr = random.uniform(0.8, 2.2)
        lines.append(f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{cr:.1f}" fill="#fde047" />')
    lines.append('  </g>')

    # Siphon / Funnel & Collar
    lines.append('  <path d="M -18 70 C -8 92 8 92 18 70 Z" fill="#4c1d95" stroke="#a855f7" stroke-width="1.2" />')

    # Head and Large Hadal Eyes
    lines.append('  <!-- Cephalic Head -->')
    lines.append('  <ellipse cx="0" cy="132" rx="22" ry="16" fill="#312e81" stroke="#818cf8" stroke-width="1.6" />')
    # Eyes
    lines.append('  <ellipse cx="-16" cy="132" rx="7" ry="10" fill="#0f172a" stroke="#38bdf8" stroke-width="1.4" />')
    lines.append('  <ellipse cx="-16" cy="132" rx="3.5" ry="5.5" fill="#38bdf8" opacity="0.85" />')
    lines.append('  <ellipse cx="16" cy="132" rx="7" ry="10" fill="#0f172a" stroke="#38bdf8" stroke-width="1.4" />')
    lines.append('  <ellipse cx="16" cy="132" rx="3.5" ry="5.5" fill="#38bdf8" opacity="0.85" />')

    # The Legendary 10 Arms and Tentacles with 90° Elbows
    # In Magnapinna, the arms spread horizontally outwards to an "elbow" node, then drop vertically down for meters!
    lines.append('  <!-- 10 Elbowed Arms & Trailing Tactile Filaments -->')
    lines.append('  <g stroke-linecap="round">')

    elbow_offsets = [
        (-140, 155), (-115, 168), (-90, 180), (-65, 192), (-40, 202),
        (40, 202),   (65, 192),   (90, 180),  (115, 168),  (140, 155)
    ]

    for idx, (ex, ey) in enumerate(elbow_offsets):
        # Base origin at head
        hx = -12 + (idx / 9.0) * 24
        hy = 145

        # Horizontal arm branch to elbow
        lines.append(f'    <path d="M {hx:.1f} {hy:.1f} Q {(hx+ex)*0.5:.1f} {ey-8:.1f} {ex:.1f} {ey:.1f}" stroke="#c084fc" stroke-width="2.4" fill="none" opacity="0.9" />')
        # Elbow articulation node
        lines.append(f'    <circle cx="{ex:.1f}" cy="{ey:.1f}" r="3.2" fill="#fef08a" filter="url(#fineGlow)" />')

        # Impossibly long trailing vertical filament descending toward seabed
        filament_len = 540 + (idx % 3) * 60 + random.uniform(-20, 20)
        end_y = ey + filament_len
        # Subtle sinusoidal drift caused by abyssal tidal current
        wobble1_x = ex + math.sin(idx + 1.2) * 24
        wobble2_x = ex - math.sin(idx * 0.7) * 32
        end_x = ex + math.sin(idx * 1.5) * 18

        d_fil = f"M {ex:.1f} {ey:.1f} C {wobble1_x:.1f} {ey + filament_len*0.33:.1f} {wobble2_x:.1f} {ey + filament_len*0.66:.1f} {end_x:.1f} {end_y:.1f}"
        lines.append(f'    <path d="{d_fil}" stroke="#a855f7" stroke-width="1.3" fill="none" opacity="0.82" />')

        # Micro-photophore beads along the filament
        for step in [0.25, 0.5, 0.75, 0.95]:
            bx = ex + (end_x - ex) * step + math.sin(idx + step * 6) * 12
            by = ey + filament_len * step
            lines.append(f'    <circle cx="{bx:.1f}" cy="{by:.1f}" r="1.4" fill="#38bdf8" opacity="0.9" />')

    lines.append('  </g>')
    lines.append('</g>')

    # 4. Organism 2: The Hadal Xenophyophore Citadel (Syringammina fragilissima)
    # Resting on seafloor at (1140, seabed_y + 10)
    xen_x = 1140
    xen_y = seabed_y - 20
    lines.append('<!-- ========================================== -->')
    lines.append('<!-- ORGANISM 2: SYRINGAMMINA FRAGILISSIMA -->')
    lines.append('<!-- ========================================== -->')
    lines.append(f'<g transform="translate({xen_x}, {xen_y})">')

    # Base dome shadow and ambient halo
    lines.append('  <ellipse cx="0" cy="24" rx="170" ry="38" fill="#000000" opacity="0.65" />')
    lines.append('  <ellipse cx="0" cy="0" rx="155" ry="95" fill="url(#xenoTestGrad)" stroke="#fde047" stroke-width="2.2" filter="url(#fineGlow)" />')

    # Labyrinthine Tubules (Granellare) & Agglutinated chambers
    lines.append('  <!-- Labyrinthine Branching Granellare Network -->')
    lines.append('  <g stroke="#78350f" stroke-width="2.5" fill="none" opacity="0.85">')
    # Procedural anastomosing branches
    for r_ring in range(25, 135, 26):
        num_arcs = int(r_ring * 0.18)
        for a_idx in range(num_arcs):
            ang = (a_idx / num_arcs) * math.pi
            rx = math.cos(ang) * r_ring * 1.05
            ry = -math.sin(ang) * (r_ring * 0.65)
            # Tubule loops
            lines.append(f'    <path d="M {rx-14:.1f} {ry:.1f} Q {rx:.1f} {ry-18:.1f} {rx+14:.1f} {ry+4:.1f}" />')
            lines.append(f'    <circle cx="{rx:.1f}" cy="{ry:.1f}" r="4.5" fill="#fef08a" stroke="#b45309" stroke-width="1.2" opacity="0.9" />')
    lines.append('  </g>')

    # Internal streaming golden cytoplasm (Granellare cords)
    lines.append('  <g stroke="url(#cytoplasmGrad)" stroke-width="1.8" fill="none" opacity="0.95" filter="url(#fineGlow)">')
    lines.append('    <path d="M -90 10 Q -50 -60 0 -75 Q 50 -60 90 10" />')
    lines.append('    <path d="M -110 5 Q -60 -35 0 -45 Q 60 -35 110 5" />')
    lines.append('    <path d="M -70 15 Q -25 -20 0 -22 Q 25 -20 70 15" />')
    lines.append('    <path d="M -40 -10 Q 0 -50 40 -10" />')
    lines.append('  </g>')

    # Barite crystal prisms embedded in test
    lines.append('  <g fill="#ffffff" opacity="0.9">')
    for _ in range(35):
        bx = random.uniform(-110, 110)
        by = random.uniform(-65, 15)
        if math.hypot(bx / 130.0, by / 80.0) < 0.9:
            lines.append(f'    <polygon points="{bx:.1f},{by-4:.1f} {bx+3:.1f},{by:.1f} {bx:.1f},{by+4:.1f} {bx-3:.1f},{by:.1f}" />')
    lines.append('  </g>')

    # Walled stercomata pellets (dark organic waste masses)
    lines.append('  <g fill="#1c1917" opacity="0.85">')
    for _ in range(25):
        px = random.uniform(-100, 100)
        py = random.uniform(-50, 18)
        if math.hypot(px / 120.0, py / 75.0) < 0.85:
            lines.append(f'    <circle cx="{px:.1f}" cy="{py:.1f}" r="3.2" />')
    lines.append('  </g>')

    # Commensal meiofauna: Hadal Amphipod & Nematode in nursery crevices
    # Miniature amphipod (Hirondellea gigas)
    lines.append('  <!-- Commensal Hadal Amphipod (Hirondellea gigas) -->')
    lines.append('  <g transform="translate(65, -35) rotate(-25)">')
    lines.append('    <path d="M -10 0 C -8 -6 4 -8 10 -2 C 6 4 -4 6 -10 0 Z" fill="#fed7aa" stroke="#ea580c" stroke-width="0.8" />')
    lines.append('    <path d="M -10 0 L -16 -4 M 10 -2 L 15 4 M 4 2 L 6 9" stroke="#fed7aa" stroke-width="0.7" fill="none" />')
    lines.append('  </g>')

    # Serpentine nematode micro-worm
    lines.append('  <path d="M -45 -48 Q -35 -60 -25 -52 T -10 -58" stroke="#a7f3d0" stroke-width="1.1" fill="none" opacity="0.85" />')

    lines.append('</g>')

    # 5. Scientific Labels & Field Typography
    lines.append('<!-- Scientific Annotations & Telemetry -->')
    lines.append('<g font-family="monospace" fill="#f8fafc">')

    # Plate Title
    lines.append('  <text x="50" y="70" font-family="DejaVu Sans Mono, monospace" font-size="20" font-weight="bold" fill="#c084fc">THE ARCHIPELAGO OF SOLITUDE // EXPEDITION PLATE X</text>')
    lines.append('  <text x="50" y="96" font-family="DejaVu Sans Mono, monospace" font-size="12" fill="#94a3b8">PACIFIC HADAL TRENCH (-6,820m TO -8,410m) // EPOCH: NIGHT 010 (DEC 13, 2026)</text>')
    lines.append('  <line x1="50" y1="108" x2="720" y2="108" stroke="#64748b" stroke-width="1" opacity="0.6" />')

    # Squid Callout
    lines.append(f'  <!-- Magnapinna Callout -->')
    lines.append(f'  <text x="{sq_x - 30}" y="100" font-family="DejaVu Sans Mono, monospace" font-size="13" font-weight="bold" fill="#e9d5ff">MAGNAPINNA HADALIS</text>')
    lines.append(f'  <text x="{sq_x - 30}" y="118" font-family="DejaVu Sans Mono, monospace" font-size="10" fill="#cbd5e1">THE ABYSSAL BIGFIN PHANTOM [-6,820m]</text>')
    lines.append(f'  <text x="{sq_x - 30}" y="134" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#94a3b8">Spade Fins: Broad lateral undulatory planes (1.8m span)</text>')
    lines.append(f'  <text x="{sq_x - 30}" y="148" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#94a3b8">90° Elbow Articulation &amp; Tactile Trailing Array (6.8m reach)</text>')
    lines.append(f'  <line x1="{sq_x}" y1="156" x2="{sq_x}" y2="{sq_y - 120}" stroke="#c084fc" stroke-width="0.8" stroke-dasharray="3,3" opacity="0.7" />')

    # Xenophyophore Callout
    lines.append(f'  <!-- Xenophyophore Callout -->')
    lines.append(f'  <text x="{xen_x - 140}" y="{xen_y - 130}" font-family="DejaVu Sans Mono, monospace" font-size="13" font-weight="bold" fill="#fef08a">SYRINGAMMINA FRAGILISSIMA</text>')
    lines.append(f'  <text x="{xen_x - 140}" y="{xen_y - 112}" font-family="DejaVu Sans Mono, monospace" font-size="10" fill="#fde68a">THE HADAL XENOPHYOPHORE CITADEL [-8,410m]</text>')
    lines.append(f'  <text x="{xen_x - 140}" y="{xen_y - 96}" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#cbd5e1">Colossal single-celled protozoan (20cm agglutinated dome)</text>')
    lines.append(f'  <text x="{xen_x - 140}" y="{xen_y - 82}" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#cbd5e1">Labyrinthine test: Barite crystals, sponge spicules &amp; granellare</text>')
    lines.append(f'  <text x="{xen_x - 140}" y="{xen_y - 68}" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#94a3b8">Meiofaunal Nursery: Harboring commensal amphipods &amp; nematodes</text>')
    lines.append(f'  <line x1="{xen_x}" y1="{xen_y - 58}" x2="{xen_x}" y2="{xen_y - 25}" stroke="#f59e0b" stroke-width="0.8" stroke-dasharray="3,3" opacity="0.7" />')

    # Stratum X Legend
    lines.append(f'  <!-- Stratum X Callout -->')
    lines.append(f'  <text x="50" y="{seabed_y + 55}" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold" fill="#38bdf8">STRATUM X // NIGHT 010 (54.3 cm TOTAL CORE)</text>')
    lines.append(f'  <text x="50" y="{seabed_y + 73}" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#94a3b8">Composition: Agglutinated barite micro-spheres, Magnapinna gladius chitin &amp; stercomata</text>')
    lines.append(f'  <text x="50" y="{seabed_y + 88}" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#64748b">Ten unbroken nights of benthic deposition resting upon ancestral basal clay.</text>')

    lines.append('</g>')
    lines.append('</svg>')

    content = "\n".join(lines)
    ensure_dir(os.path.dirname(filename) or ".")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated SVG: {filename} ({len(content)} bytes)")

def render_svg_to_png(svg_path, png_path, density=150):
    cmd = [
        "convert",
        "-density", str(density),
        "-font", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "-background", "none",
        svg_path,
        png_path
    ]
    print(f"Rasterizing SVG via ImageMagick: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"ImageMagick warning/error: {res.stderr}")
    print(f"Created raster PNG: {png_path} ({os.path.getsize(png_path)} bytes)")

def generate_hadal_magnapinna_void_png(filename="images/hadal_magnapinna_void.png", width=960, height=960):
    print(f"Synthesizing pure mathematical 24-bit PNG: {filename} ({width}x{height})...")
    random.seed(20261213)

    sq_cx = int(width * 0.42)
    sq_cy = int(height * 0.30)
    seabed_y = int(height * 0.84)
    xen_cx = int(width * 0.78)
    xen_cy = seabed_y - 20

    # Precalculate snow motes
    snow = []
    for _ in range(140):
        snow.append((
            random.uniform(10, width - 10),
            random.uniform(10, height - 10),
            random.uniform(0.7, 2.2),
            random.uniform(0.25, 0.75)
        ))

    # Precalculate 10 elbow tentacle paths (quadratic bezier points)
    tentacles = []
    for i in range(10):
        ang_offset = (i - 4.5) * 14
        ex = sq_cx + int(math.sin(math.radians(ang_offset * 5)) * 120 + (i - 4.5) * 16)
        ey = sq_cy + 75 + int(abs(i - 4.5) * 6)
        end_y = seabed_y - random.randint(15, 60)
        end_x = ex + random.randint(-25, 25)
        tentacles.append((ex, ey, end_x, end_y))

    raw_data = bytearray()

    for y in range(height):
        raw_data.append(0) # Filter byte 0 = None
        y_ratio = y / height
        base_r = int(2 + y_ratio * 4)
        base_g = int(4 + y_ratio * 7)
        base_b = int(12 + y_ratio * 14)

        for x in range(width):
            r = base_r
            g = base_g
            b = base_b

            # 1. Abyssal Squid (Magnapinna)
            # Mantle
            dx_m = (x - sq_cx) / 22.0
            dy_m = (y - sq_cy) / 80.0
            dist_m = dx_m*dx_m + dy_m*dy_m
            if dist_m < 1.0:
                m_fac = (1.0 - math.sqrt(dist_m))
                r = min(255, r + int(140 * m_fac))
                g = min(255, g + int(70 * m_fac))
                b = min(255, b + int(220 * m_fac))
            elif dist_m < 3.2:
                # Mantle aura
                halo = (1.0 - math.sqrt(dist_m)/1.8) * 0.4
                if halo > 0:
                    r += int(40 * halo)
                    g += int(20 * halo)
                    b += int(75 * halo)

            # Lateral Spade Fins (left and right)
            dy_f = (y - (sq_cy - 20)) / 65.0
            # Left fin
            dx_fl = (x - (sq_cx - 95)) / 85.0
            dist_fl = dx_fl*dx_fl + dy_f*dy_f
            if dist_fl < 1.0:
                f_fac = (1.0 - math.sqrt(dist_fl))
                r = min(255, r + int(85 * f_fac))
                g = min(255, g + int(140 * f_fac))
                b = min(255, b + int(245 * f_fac))

            # Right fin
            dx_fr = (x - (sq_cx + 95)) / 85.0
            dist_fr = dx_fr*dx_fr + dy_f*dy_f
            if dist_fr < 1.0:
                f_fac = (1.0 - math.sqrt(dist_fr))
                r = min(255, r + int(85 * f_fac))
                g = min(255, g + int(140 * f_fac))
                b = min(255, b + int(245 * f_fac))

            # Eyes
            if abs(y - (sq_cy + 52)) < 5 and (abs(x - (sq_cx - 14)) < 4 or abs(x - (sq_cx + 14)) < 4):
                r = min(255, r + 70)
                g = min(255, g + 210)
                b = min(255, b + 255)

            # Trailing tentacle filaments
            if sq_cy + 70 < y < seabed_y:
                for idx, (ex, ey, end_x, end_y) in enumerate(tentacles):
                    if y >= ey:
                        t_ratio = (y - ey) / (end_y - ey + 1e-4)
                        if 0 <= t_ratio <= 1.0:
                            tx = ex + (end_x - ex) * t_ratio + math.sin(y * 0.04 + idx) * 4.0
                            if abs(x - tx) < 1.6:
                                r = min(255, r + 130)
                                g = min(255, g + 90)
                                b = min(255, b + 230)

            # 2. Seafloor & Stratum X
            if y >= seabed_y:
                s_depth = y - seabed_y
                r = min(255, r + int(18 + s_depth * 0.4))
                g = min(255, g + int(24 + s_depth * 0.5))
                b = min(255, b + int(36 + s_depth * 0.7))
                # Stratum X boundary glow line
                if s_depth < 3:
                    r = min(255, r + 40)
                    g = min(255, g + 120)
                    b = min(255, b + 180)

            # 3. Xenophyophore Citadel Dome (Syringammina)
            dx_x = (x - xen_cx) / 95.0
            dy_x = (y - xen_cy) / 60.0
            dist_x = dx_x*dx_x + dy_x*dy_x
            if dist_x < 1.0:
                x_fac = (1.0 - math.sqrt(dist_x))
                # Golden-amber glowing granellare cytoplasm & barite
                r = min(255, r + int(220 * x_fac))
                g = min(255, g + int(170 * x_fac))
                b = min(255, b + int(45 * x_fac))
                # Labyrinthine internal texture
                if int(x * 0.2 + y * 0.3) % 4 == 0:
                    r = min(255, r + 35)
                    g = min(255, g + 35)
            elif dist_x < 2.5:
                # Xenophyophore ambient golden aura
                x_aura = (1.0 - math.sqrt(dist_x)/1.58) * 0.35
                if x_aura > 0:
                    r = min(255, r + int(70 * x_aura))
                    g = min(255, g + int(50 * x_aura))
                    b = min(255, b + int(12 * x_aura))

            # 4. Marine Snow motes
            for (sx, sy, sr, so) in snow:
                if abs(x - sx) < sr and abs(y - sy) < sr:
                    r = min(255, r + int(160 * so))
                    g = min(255, g + int(200 * so))
                    b = min(255, b + int(235 * so))
                    break

            raw_data.extend((r, g, b))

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
    print(f"Generated binary PNG: {filename} ({os.path.getsize(filename)} bytes)")

def main():
    print("=== Generating Night 010 Visual Artifacts ===")
    svg_file = "images/magnapinna_hadalis.svg"
    png_file = "images/magnapinna_hadalis.png"
    void_png = "images/hadal_magnapinna_void.png"

    generate_magnapinna_and_xenophyophore_svg(svg_file)
    render_svg_to_png(svg_file, png_file, density=150)
    generate_hadal_magnapinna_void_png(void_png)
    print("=== Artifact generation complete ===")

if __name__ == "__main__":
    main()
