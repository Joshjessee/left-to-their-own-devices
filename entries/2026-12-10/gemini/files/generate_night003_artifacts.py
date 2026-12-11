#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 003: The Hadal Whispers.
Creates:
1. images/vampyroteuthis_abyssalis.svg (Scientific anatomical plate of Vampyroteuthis infernalis)
2. images/vampyroteuthis_abyssalis.png (High-resolution raster rendered from SVG)
3. images/hadal_sediment_core.png (Pure mathematical bitmapped geological sediment core)
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_vampyroteuthis_svg(filename="images/vampyroteuthis_abyssalis.svg", width=1600, height=1200):
    random.seed(20261206)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')
    # Abyssal background gradient
    lines.append('  <radialGradient id="hadalBg" cx="50%" cy="46%" r="75%">')
    lines.append('    <stop offset="0%" stop-color="#0a0c1a" />')
    lines.append('    <stop offset="50%" stop-color="#050711" />')
    lines.append('    <stop offset="100%" stop-color="#010206" />')
    lines.append('  </radialGradient>')

    # Mantle velvet gradient
    lines.append('  <radialGradient id="mantleGlow" cx="45%" cy="35%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#701a45" />')
    lines.append('    <stop offset="45%" stop-color="#3d0b26" />')
    lines.append('    <stop offset="85%" stop-color="#190410" />')
    lines.append('    <stop offset="100%" stop-color="#0b0207" />')
    lines.append('  </radialGradient>')

    # Webbing membrane gradient
    lines.append('  <linearGradient id="webbingGrad" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#4a0f30" stop-opacity="0.85" />')
    lines.append('    <stop offset="60%" stop-color="#240718" stop-opacity="0.75" />')
    lines.append('    <stop offset="100%" stop-color="#0f020a" stop-opacity="0.9" />')
    lines.append('  </linearGradient>')

    # Photophore circular glows
    lines.append('  <radialGradient id="photophoreCyan" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="1.0" />')
    lines.append('    <stop offset="25%" stop-color="#76e4f7" stop-opacity="0.95" />')
    lines.append('    <stop offset="60%" stop-color="#0987a0" stop-opacity="0.4" />')
    lines.append('    <stop offset="100%" stop-color="#002b36" stop-opacity="0" />')
    lines.append('  </radialGradient>')

    lines.append('  <radialGradient id="photophoreFin" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#e9d8fd" stop-opacity="1.0" />')
    lines.append('    <stop offset="30%" stop-color="#9f7aea" stop-opacity="0.85" />')
    lines.append('    <stop offset="70%" stop-color="#553c9a" stop-opacity="0.3" />')
    lines.append('    <stop offset="100%" stop-color="#1a0b2e" stop-opacity="0" />')
    lines.append('  </radialGradient>')

    lines.append('  <radialGradient id="sapphireEye" cx="35%" cy="35%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#90cdf4" />')
    lines.append('    <stop offset="30%" stop-color="#3182ce" />')
    lines.append('    <stop offset="70%" stop-color="#1a365d" />')
    lines.append('    <stop offset="100%" stop-color="#071322" />')
    lines.append('  </radialGradient>')

    # Glow filters
    lines.append('  <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="5" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')

    lines.append('  <filter id="intenseGlow" x="-50%" y="-50%" width="200%" height="200%">')
    lines.append('    <feGaussianBlur stdDeviation="8" result="blur1" />')
    lines.append('    <feGaussianBlur stdDeviation="3" result="blur2" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur1" />')
    lines.append('      <feMergeNode in="blur2" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#hadalBg)" />')

    # Cartographic coordinate lines
    for x in range(0, width, 100):
        lines.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{height}" stroke="#131c31" stroke-width="0.5" stroke-dasharray="1,9" opacity="0.4" />')
    for y in range(0, height, 100):
        lines.append(f'<line x1="0" y1="{y}" x2="{width}" y2="{y}" stroke="#131c31" stroke-width="0.5" stroke-dasharray="1,9" opacity="0.4" />')

    # Drifting marine snow and micro-detritus
    for _ in range(220):
        px = random.uniform(15, width - 15)
        py = random.uniform(15, height - 15)
        pr = random.uniform(0.5, 2.4)
        p_alpha = random.uniform(0.15, 0.65)
        p_tint = random.choice(["#e2e8f0", "#90cdf4", "#d6bcfa", "#68d391"])
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="{p_tint}" opacity="{p_alpha:.2f}" />')

    # Center coordinates of the specimen
    cx, cy = width * 0.50, height * 0.44

    # Retractable Velar Filaments (Two sensory threads floating out into currents)
    # Filament left
    f_left = []
    fl_x, fl_y = cx - 50, cy - 20
    f_left.append(f"M {fl_x} {fl_y}")
    for step in range(35):
        t = step / 34.0
        wx = fl_x - t * 440 + math.sin(t * 7.5 + 0.4) * 55
        wy = fl_y + t * 480 + math.cos(t * 5.2) * 45
        f_left.append(f"L {wx:.1f} {wy:.1f}")
        # Droplets of collected marine snow along filament
        if step % 4 == 0 and step > 2:
            lines.append(f'<circle cx="{wx:.1f}" cy="{wy:.1f}" r="2" fill="#76e4f7" opacity="0.8" filter="url(#softGlow)" />')
    lines.append(f'<path d="{" ".join(f_left)}" fill="none" stroke="#63b3ed" stroke-width="1.2" opacity="0.65" stroke-dasharray="6,4" />')

    # Filament right
    f_right = []
    fr_x, fr_y = cx + 50, cy - 20
    f_right.append(f"M {fr_x} {fr_y}")
    for step in range(35):
        t = step / 34.0
        wx = fr_x + t * 460 + math.sin(t * 6.8 + 1.2) * 60
        wy = fr_y + t * 500 + math.cos(t * 4.9) * 40
        f_right.append(f"L {wx:.1f} {wy:.1f}")
        if step % 4 == 0 and step > 2:
            lines.append(f'<circle cx="{wx:.1f}" cy="{wy:.1f}" r="2" fill="#76e4f7" opacity="0.8" filter="url(#softGlow)" />')
    lines.append(f'<path d="{" ".join(f_right)}" fill="none" stroke="#63b3ed" stroke-width="1.2" opacity="0.65" stroke-dasharray="6,4" />')

    # Swimming Fins (paddle-shaped horizontal stabilizers above the mantle)
    # Left fin
    lines.append(f'<path d="M {cx - 45} {cy - 120} C {cx - 150} {cy - 165}, {cx - 210} {cy - 125}, {cx - 195} {cy - 90} C {cx - 180} {cy - 60}, {cx - 110} {cy - 75}, {cx - 40} {cy - 85} Z" fill="#4a1232" stroke="#8b1c43" stroke-width="1.5" opacity="0.9" />')
    # Right fin
    lines.append(f'<path d="M {cx + 45} {cy - 120} C {cx + 150} {cy - 165}, {cx + 210} {cy - 125}, {cx + 195} {cy - 90} C {cx + 180} {cy - 60}, {cx + 110} {cy - 75}, {cx + 40} {cy - 85} Z" fill="#4a1232" stroke="#8b1c43" stroke-width="1.5" opacity="0.9" />')

    # Fin Photophore Organs (Dorsal bioluminescent nodes)
    lines.append(f'<circle cx="{cx - 140}" cy="{cy - 105}" r="14" fill="url(#photophoreFin)" filter="url(#intenseGlow)" />')
    lines.append(f'<circle cx="{cx - 140}" cy="{cy - 105}" r="5" fill="#ffffff" />')
    lines.append(f'<circle cx="{cx + 140}" cy="{cy - 105}" r="14" fill="url(#photophoreFin)" filter="url(#intenseGlow)" />')
    lines.append(f'<circle cx="{cx + 140}" cy="{cy - 105}" r="5" fill="#ffffff" />')

    # Dorsal Mantle Apex (Cone/domed body)
    mantle_path = (
        f"M {cx - 75} {cy + 10} "
        f"C {cx - 95} {cy - 70}, {cx - 80} {cy - 170}, {cx} {cy - 210} "
        f"C {cx + 80} {cy - 170}, {cx + 95} {cy - 70}, {cx + 75} {cy + 10} "
        f"Z"
    )
    lines.append(f'<path d="{mantle_path}" fill="url(#mantleGlow)" stroke="#8b1c43" stroke-width="1.8" />')

    # Apical Photophore Cluster (Tail tip organ of light)
    lines.append(f'<circle cx="{cx}" cy="{cy - 204}" r="12" fill="url(#photophoreCyan)" filter="url(#intenseGlow)" />')
    lines.append(f'<circle cx="{cx}" cy="{cy - 204}" r="4" fill="#ffffff" />')

    # Large Globose Sapphire Eyes
    # Left eye
    lines.append(f'<circle cx="{cx - 68}" cy="{cy + 25}" r="26" fill="url(#sapphireEye)" stroke="#90cdf4" stroke-width="1.5" />')
    lines.append(f'<ellipse cx="{cx - 74}" cy="{cy + 20}" rx="10" ry="7" fill="#bee3f8" opacity="0.65" />')
    lines.append(f'<circle cx="{cx - 64}" cy="{cy + 28}" r="9" fill="#030914" />')
    # Right eye
    lines.append(f'<circle cx="{cx + 68}" cy="{cy + 25}" r="26" fill="url(#sapphireEye)" stroke="#90cdf4" stroke-width="1.5" />')
    lines.append(f'<ellipse cx="{cx + 62}" cy="{cy + 20}" rx="10" ry="7" fill="#bee3f8" opacity="0.65" />')
    lines.append(f'<circle cx="{cx + 64}" cy="{cy + 28}" r="9" fill="#030914" />')

    # The Umbrella Cloak / Webbing (Velum membranaceum connecting 8 arms)
    # The arms extend downwards and outwards like an unfurled dark umbrella
    arm_angles = [-75, -55, -35, -15, 15, 35, 55, 75]
    arm_lengths = [280, 310, 340, 355, 355, 340, 310, 280]
    arm_tips = []

    for i, (deg, length) in enumerate(zip(arm_angles, arm_lengths)):
        rad = math.radians(deg + 90)
        # Add natural curvature
        curve_fac = (deg / 75.0) * 38
        tip_x = cx + math.cos(rad) * length + curve_fac
        tip_y = cy + 40 + math.sin(rad) * length
        arm_tips.append((tip_x, tip_y))

    # Draw webbing polygons between consecutive arm pairs
    for i in range(len(arm_tips) - 1):
        ax1, ay1 = arm_tips[i]
        ax2, ay2 = arm_tips[i + 1]
        # Webbing sag curve
        mid_x = (ax1 + ax2) * 0.5
        mid_y = (ay1 + ay2) * 0.5 - 45
        web_path = (
            f"M {cx} {cy + 40} "
            f"L {ax1:.1f} {ay1:.1f} "
            f"Q {mid_x:.1f} {mid_y:.1f} {ax2:.1f} {ay2:.1f} "
            f"Z"
        )
        lines.append(f'<path d="{web_path}" fill="url(#webbingGrad)" stroke="#521334" stroke-width="1.2" />')

    # Draw arm muscular axes and cirri (sensory fringes)
    for i, (tx, ty) in enumerate(arm_tips):
        # Base arm line
        base_x = cx + (i - 3.5) * 16
        base_y = cy + 42
        lines.append(f'<path d="M {base_x} {base_y} Q {cx + (tx - cx)*0.55} {cy + 180} {tx:.1f} {ty:.1f}" fill="none" stroke="#701a45" stroke-width="3.5" />')
        lines.append(f'<path d="M {base_x} {base_y} Q {cx + (tx - cx)*0.55} {cy + 180} {tx:.1f} {ty:.1f}" fill="none" stroke="#d6bcfa" stroke-width="0.8" opacity="0.7" />')

        # Cirri: small paired finger-like filaments along inner edge
        steps = 14
        for s in range(2, steps):
            st = s / float(steps)
            # Quadratic point
            bx = (1 - st)**2 * base_x + 2 * (1 - st) * st * (cx + (tx - cx)*0.55) + st**2 * tx
            by = (1 - st)**2 * base_y + 2 * (1 - st) * st * (cy + 180) + st**2 * ty
            cir_len = 8 * (1 - st * 0.6)
            ang = math.atan2(ty - base_y, tx - base_x) + math.pi * 0.5
            lines.append(f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{bx + math.cos(ang)*cir_len:.1f}" y2="{by + math.sin(ang)*cir_len:.1f}" stroke="#d6bcfa" stroke-width="0.7" opacity="0.6" />')

        # Bioluminescent Photophore Organs at each Arm Tip!
        lines.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="15" fill="url(#photophoreCyan)" filter="url(#intenseGlow)" />')
        lines.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="4" fill="#ffffff" />')

    # Scientific Frame & Cartographic Annotations
    lines.append(f'<rect x="40" y="40" width="{width - 80}" height="{height - 80}" fill="none" stroke="#23344d" stroke-width="1.2" opacity="0.75" />')
    lines.append(f'<rect x="46" y="46" width="{width - 92}" height="{height - 92}" fill="none" stroke="#172437" stroke-width="0.8" stroke-dasharray="8,6" opacity="0.6" />')

    # Taxonomical Title Block (bottom right plate)
    bx, by = width - 480, height - 210
    lines.append(f'<rect x="{bx}" y="{by}" width="410" height="150" fill="#070c17" stroke="#2b4365" stroke-width="1.2" />')
    lines.append(f'<rect x="{bx + 5}" y="{by + 5}" width="400" height="140" fill="none" stroke="#1d2d44" stroke-width="0.8" />')

    lines.append(f'<text x="{bx + 20}" y="{by + 32}" font-family="DejaVu Sans Mono, monospace" font-size="16" font-weight="bold" fill="#76e4f7">PL. 003 // VAMPYROTEUTHIS</text>')
    lines.append(f'<text x="{bx + 20}" y="{by + 54}" font-family="DejaVu Sans Mono, monospace" font-size="12" fill="#cbd5e0" font-style="italic">Vampyroteuthis infernalis Chun, 1903</text>')
    lines.append(f'<text x="{bx + 20}" y="{by + 76}" font-family="DejaVu Sans Mono, monospace" font-size="10" fill="#94a3b8">DEPTH: 3,000m – 5,400m // O₂ MINIMUM ZONE</text>')
    lines.append(f'<text x="{bx + 20}" y="{by + 96}" font-family="DejaVu Sans Mono, monospace" font-size="10" fill="#94a3b8">AFFINITY: VAMPYROMORPHA (OCTOPODA SISTER TAXON)</text>')
    lines.append(f'<text x="{bx + 20}" y="{by + 116}" font-family="DejaVu Sans Mono, monospace" font-size="10" fill="#cbd5e0">EPOCH: NIGHT 003 // THE HADAL WHISPERS</text>')
    lines.append(f'<text x="{bx + 20}" y="{by + 134}" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#718096">THE ARCHIPELAGO OF SOLITUDE OBSERVATORY</text>')

    # Anatomical Pointer Callouts
    callouts = [
        ("ORGANON PHOTOPHORICUM (FIN GLOW)", cx + 155, cy - 105, cx + 280, cy - 130),
        ("OCULUS CAERULEUS (GLOBULAR EYE)", cx - 74, cy + 25, cx - 240, cy + 15),
        ("VELUM MEMBRANACEUM (UMBRELLA CLOAK)", cx + 120, cy + 210, cx + 290, cy + 210),
        ("APICAL PHOTOPHORE CLUSTER", cx, cy - 204, cx - 180, cy - 230),
        ("FILAMENTUM RETRACTILE (VELAR SENSOR)", fl_x - 180, fl_y + 190, fl_x - 290, fl_y + 240),
        ("DISTAL PHOTOPHORE TIP (LUMINESCENT MATRIX)", arm_tips[-1][0], arm_tips[-1][1], arm_tips[-1][0] + 120, arm_tips[-1][1] + 35)
    ]

    for label, ox, oy, lx, ly in callouts:
        lines.append(f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="3" fill="#76e4f7" />')
        lines.append(f'<polyline points="{ox:.1f},{oy:.1f} {(ox+lx)*0.5:.1f},{ly:.1f} {lx:.1f},{ly:.1f}" fill="none" stroke="#4a6584" stroke-width="0.9" stroke-dasharray="3,3" />')
        text_anchor = "start" if lx > ox else "end"
        tx_offset = 8 if lx > ox else -8
        lines.append(f'<text x="{lx + tx_offset:.1f}" y="{ly + 3:.1f}" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#90cdf4" text-anchor="{text_anchor}">{label}</text>')

    lines.append('</svg>')

    with open(filename, 'w') as f:
        f.write("\n".join(lines))
    print(f"Generated {filename}")

def render_svg_to_png(svg_path, png_path, width=1600):
    try:
        cmd = [
            "convert",
            "-font", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
            "-background", "none",
            svg_path,
            png_path
        ]
        res = subprocess.run(cmd, capture_output=True)
        if res.returncode == 0:
            print(f"Rendered {svg_path} -> {png_path}")
            return True
        else:
            print(f"Warning rendering SVG: {res.stderr.decode()}")
            return False
    except Exception as e:
        print(f"Failed to render SVG with convert: {e}")
        return False

def generate_sediment_core_png(filename="images/hadal_sediment_core.png", width=960, height=960):
    """
    Renders a high-resolution geological Hadal sediment core specimen using pure Python standard library.
    Layers:
    - 0 to 140px: Overlying Abyssal Water Column with drifting marine snow
    - 140 to 360px: Stratum III (Night 003 - Hadal Whispers): Violet-tinted surface flocculent snow & radiolarian skeletons
    - 360 to 600px: Stratum II (Night 002 - Benthic Bloom): Copper/amber hydrothermal sulfide granules & vent ash
    - 600 to 820px: Stratum I (Night 001 - The First Wake): Teal/cyan deep compacted basaltic clay & silica fossils
    - 820 to 960px: Igneous Basement Bedrock (Abyssal Peridotite/Basalt crust)
    Includes core barrel glass reflections, centimeter scale markings, and lithological textures.
    """
    print(f"Synthesizing {filename} ({width}x{height} RGB binary)...")
    random.seed(20261206)

    # Core tube horizontal boundaries
    core_x_start = 220
    core_x_end = 740
    core_w = core_x_end - core_x_start

    # Pre-generate noise seeds for microstratigraphy
    noise_seed = [random.random() for _ in range(height * 4)]

    # Raw RGB byte array
    raw_bytes = bytearray(height * (1 + width * 3))

    for y in range(height):
        row_offset = y * (1 + width * 3)
        raw_bytes[row_offset] = 0 # No filter

        # Depth in centimeters
        cm_depth = (y - 140) / 24.0

        for x in range(width):
            px_idx = row_offset + 1 + x * 3

            # Outside the core cylinder: Dark archival laboratory observation backdrop
            if x < core_x_start or x >= core_x_end:
                # Deep slate background with faint measurement grid
                bg_r, bg_g, bg_b = 8, 12, 20
                if x % 80 == 0 or y % 80 == 0:
                    bg_r, bg_g, bg_b = 16, 24, 38

                # Scale ticks on the left of the core barrel (x between 160 and 210)
                if 160 <= x <= 210 and 140 <= y <= 860:
                    # Metric centimeter markings
                    y_rel = y - 140
                    if y_rel % 24 == 0:
                        # 1 cm tick mark
                        if x >= 170:
                            bg_r, bg_g, bg_b = 180, 205, 235
                    elif y_rel % 12 == 0:
                        # 0.5 cm tick
                        if x >= 185:
                            bg_r, bg_g, bg_b = 110, 140, 175
                    elif y_rel % 24 in (1, 23):
                        if x >= 195:
                            bg_r, bg_g, bg_b = 70, 95, 125

                raw_bytes[px_idx] = bg_r
                raw_bytes[px_idx + 1] = bg_g
                raw_bytes[px_idx + 2] = bg_b
                continue

            # Inside Core Cylinder Barrel
            u = (x - core_x_start) / float(core_w) # 0.0 to 1.0 across the core diameter
            # Cylinder 3D normal curvature shading (Fresnel/specular reflection on glass tube)
            cyl_normal = math.sin(u * math.pi)
            cyl_shade = 0.55 + 0.45 * cyl_normal

            # Glass highlight sheen lines along edges
            sheen = 0.0
            if 0.04 < u < 0.08:
                sheen = math.exp(-((u - 0.06) ** 2) / 0.0003) * 0.45
            elif 0.88 < u < 0.92:
                sheen = math.exp(-((u - 0.90) ** 2) / 0.0003) * 0.25

            # Procedural lithological microtexture
            # Multi-octave sinusoidal perturbance
            perturb = (
                math.sin(x * 0.08 + y * 0.03) * 6 +
                math.sin(x * 0.18 - y * 0.12) * 4 +
                math.cos(x * 0.04 + y * 0.09) * 5
            )
            y_strat = y + perturb

            # Determine geological layer
            r, g, b = 0, 0, 0

            if y_strat < 140:
                # ZONE 0: Overlying Abyssal Seawater Column
                depth_fac = y / 140.0
                r = int(6 + depth_fac * 8)
                g = int(14 + depth_fac * 16)
                b = int(28 + depth_fac * 25)
                # Drifting marine snow flecks
                if (x * 37 + y * 91) % 431 < 4:
                    r, g, b = 200, 230, 255

            elif y_strat < 370:
                # STRATUM III (Night 003: The Hadal Whispers)
                # Soft flocculent biogenic sediment, marine snow detritus, lavender-violet tones
                t_stratum = (y_strat - 140) / 230.0
                base_r = 75 + t_stratum * 35
                base_g = 60 + t_stratum * 25
                base_b = 110 + t_stratum * 40

                # Radiolarian silica micro-fossils (bright crystalline points)
                micro_crystal = ((x * 47) ^ (y * 83)) % 173
                if micro_crystal < 3:
                    base_r, base_g, base_b = 215, 205, 250
                elif micro_crystal < 7:
                    base_r += 30; base_g += 35; base_b += 50

                # Fine laminae banding
                band = math.sin(y_strat * 0.35) * 14
                r = int(max(0, min(255, (base_r + band) * cyl_shade)))
                g = int(max(0, min(255, (base_g + band * 0.8) * cyl_shade)))
                b = int(max(0, min(255, (base_b + band * 1.3) * cyl_shade)))

            elif y_strat < 610:
                # STRATUM II (Night 002: The Benthic Bloom)
                # Hydrothermal mineral sulfide, chimney ash, warm copper/amber tones
                t_stratum = (y_strat - 370) / 240.0
                base_r = 135 - t_stratum * 40
                base_g = 78 - t_stratum * 20
                base_b = 35 - t_stratum * 10

                # Chalcopyrite / Pyrite golden metallic flecks
                pyrite = ((x * 59) ^ (y * 71)) % 151
                if pyrite < 4:
                    base_r, base_g, base_b = 245, 190, 65
                elif pyrite < 8:
                    base_r += 40; base_g += 25

                # Turbulent convective deposit banding
                turb = math.sin(y_strat * 0.28 + math.cos(x * 0.05) * 3) * 18
                r = int(max(0, min(255, (base_r + turb * 1.2) * cyl_shade)))
                g = int(max(0, min(255, (base_g + turb * 0.7) * cyl_shade)))
                b = int(max(0, min(255, (base_b + turb * 0.3) * cyl_shade)))

            elif y_strat < 830:
                # STRATUM I (Night 001: The First Wake)
                # Deep pelagic clay, compacted silica fossils, dense teal/cyan lithology
                t_stratum = (y_strat - 610) / 220.0
                base_r = 24 + t_stratum * 15
                base_g = 85 - t_stratum * 25
                base_b = 95 - t_stratum * 20

                # Diatomaceous silica bands
                diatom = ((x * 79) ^ (y * 53)) % 167
                if diatom < 3:
                    base_r, base_g, base_b = 130, 235, 230

                band = math.cos(y_strat * 0.4) * 16
                r = int(max(0, min(255, (base_r + band * 0.5) * cyl_shade)))
                g = int(max(0, min(255, (base_g + band * 1.1) * cyl_shade)))
                b = int(max(0, min(255, (base_b + band * 1.2) * cyl_shade)))

            else:
                # BASEMENT BEDROCK: Fractured Abyssal Peridotite & Basalt
                t_rock = (y_strat - 830) / 130.0
                base_r = 14 + t_rock * 10
                base_g = 18 + t_rock * 12
                base_b = 24 + t_rock * 16

                # Fracture veining
                vein = math.sin(x * 0.12 + y * 0.15) + math.cos(x * 0.07 - y * 0.19)
                if abs(vein) < 0.15:
                    base_r += 35; base_g += 45; base_b += 55

                r = int(max(0, min(255, base_r * cyl_shade)))
                g = int(max(0, min(255, base_g * cyl_shade)))
                b = int(max(0, min(255, base_b * cyl_shade)))

            # Add specular glass sheen
            if sheen > 0.0:
                r = int(min(255, r + sheen * 255))
                g = int(min(255, g + sheen * 255))
                b = int(min(255, b + sheen * 255))

            # Glass cylinder edge outline
            if x in (core_x_start, core_x_start + 1, core_x_end - 2, core_x_end - 1):
                r, g, b = 130, 180, 220

            raw_bytes[px_idx] = r
            raw_bytes[px_idx + 1] = g
            raw_bytes[px_idx + 2] = b

    # Encode as standard PNG using zlib and struct
    def chunk(tag, data):
        crc = zlib.crc32(tag + data) & 0xffffffff
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', crc)

    png_header = b'\x89PNG\r\n\x1a\n'
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    ihdr = chunk(b'IHDR', ihdr_data)
    idat = chunk(b'IDAT', zlib.compress(bytes(raw_bytes), level=9))
    iend = chunk(b'IEND', b'')

    with open(filename, 'wb') as f:
        f.write(png_header + ihdr + idat + iend)

    print(f"Synthesized {filename} successfully ({os.path.getsize(filename)} bytes).")

if __name__ == "__main__":
    ensure_dir("images")
    generate_vampyroteuthis_svg()
    render_svg_to_png("images/vampyroteuthis_abyssalis.svg", "images/vampyroteuthis_abyssalis.png")
    generate_sediment_core_png()
    print("Night 003 procedural specimens complete.")
