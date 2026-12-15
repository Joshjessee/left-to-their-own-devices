#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 010: The Decennial Sanctuary.
Features:
1. images/enypniastes_eximia.svg:
   Scientific anatomical plate illustrating the Pelagic Holothurian (Enypniastes eximia)
   with its 12-lobed coronal webbed sail, translucent ruby-rose integument, shedding bioluminescent
   photocytes, and the giant agglutinated Xenophyophore Labyrinth (Syringammina fragilissima).
2. images/enypniastes_eximia.png:
   High-resolution raster rendered from SVG via ImageMagick.
3. images/hadal_decennial_sanctuary.png:
   Pure mathematical 24-bit binary PNG rendered via struct & zlib, illustrating the complete 10-night
   abyssal observatory, with Enypniastes swimming above Stratum X sediment, Syringammina resting on the silt,
   the tripod sentinel, and the gossamer filtration palace.
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_enypniastes_and_xenophyophore_svg(filename="images/enypniastes_eximia.svg", width=1600, height=1200):
    random.seed(20261214)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')

    # Deep Hadal Background Gradient
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="38%" r="85%">')
    lines.append('    <stop offset="0%" stop-color="#0a101d" />')
    lines.append('    <stop offset="40%" stop-color="#040913" />')
    lines.append('    <stop offset="75%" stop-color="#020409" />')
    lines.append('    <stop offset="100%" stop-color="#000104" />')
    lines.append('  </radialGradient>')

    # Enypniastes Translucent Ruby-Rose Body Gradient
    lines.append('  <radialGradient id="holothurianBodyGrad" cx="45%" cy="40%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#f472b6" stop-opacity="0.85" />')
    lines.append('    <stop offset="45%" stop-color="#e11d48" stop-opacity="0.65" />')
    lines.append('    <stop offset="80%" stop-color="#9f1239" stop-opacity="0.45" />')
    lines.append('    <stop offset="100%" stop-color="#4c0519" stop-opacity="0.2" />')
    lines.append('  </radialGradient>')

    # Coronal Webbed Sail Membrane Gradient
    lines.append('  <linearGradient id="sailMembraneGrad" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#fbcfe8" stop-opacity="0.75" />')
    lines.append('    <stop offset="40%" stop-color="#f43f5e" stop-opacity="0.5" />')
    lines.append('    <stop offset="75%" stop-color="#c084fc" stop-opacity="0.35" />')
    lines.append('    <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.2" />')
    lines.append('  </linearGradient>')

    # Internal Amber Gut Gradient
    lines.append('  <linearGradient id="gutGrad" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#fef08a" stop-opacity="0.95" />')
    lines.append('    <stop offset="50%" stop-color="#f59e0b" stop-opacity="0.9" />')
    lines.append('    <stop offset="100%" stop-color="#b45309" stop-opacity="0.85" />')
    lines.append('  </linearGradient>')

    # Bioluminescent Flake / Sparkle Gradient
    lines.append('  <radialGradient id="photocyteSparkle" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="1" />')
    lines.append('    <stop offset="30%" stop-color="#67e8f9" stop-opacity="0.9" />')
    lines.append('    <stop offset="70%" stop-color="#2dd4bf" stop-opacity="0.4" />')
    lines.append('    <stop offset="100%" stop-color="#0284c7" stop-opacity="0" />')
    lines.append('  </radialGradient>')

    # Xenophyophore Labyrinth Texture Gradient
    lines.append('  <radialGradient id="xenoDomeGrad" cx="45%" cy="35%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#fef3c7" stop-opacity="0.95" />')
    lines.append('    <stop offset="35%" stop-color="#e2e8f0" stop-opacity="0.9" />')
    lines.append('    <stop offset="70%" stop-color="#94a3b8" stop-opacity="0.85" />')
    lines.append('    <stop offset="100%" stop-color="#475569" stop-opacity="0.8" />')
    lines.append('  </radialGradient>')

    # Glow filters
    lines.append('  <filter id="etherealGlow" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="8" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')

    lines.append('  <filter id="photocyteGlow" x="-50%" y="-50%" width="200%" height="200%">')
    lines.append('    <feGaussianBlur stdDeviation="4.5" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#abyssalBg)" />')

    # Subtle bathymetric depth contours
    lines.append('<g opacity="0.07" stroke="#38bdf8" stroke-width="0.8" fill="none">')
    for y_step in range(120, height, 110):
        d_iso = f"M 0 {y_step} "
        for x_step in range(0, width + 100, 160):
            y_noise = math.sin(x_step * 0.003 + y_step * 0.01) * 32 + math.cos(x_step * 0.006) * 18
            d_iso += f"L {x_step} {y_step + y_noise:.1f} "
        lines.append(f'  <path d="{d_iso}" />')
    lines.append('</g>')

    # Drifting marine snow & bioluminescent dust
    lines.append('<g opacity="0.5">')
    for _ in range(200):
        sx = random.randint(30, width - 30)
        sy = random.randint(30, height - 30)
        sr = random.uniform(0.7, 2.4)
        sop = random.uniform(0.2, 0.75)
        scol = random.choice(["#ffffff", "#7dd3fc", "#fbcfe8", "#a7f3d0"])
        lines.append(f'  <circle cx="{sx}" cy="{sy}" r="{sr:.1f}" fill="{scol}" opacity="{sop:.2f}" />')
    lines.append('</g>')

    # =========================================================================
    # PART 1: THE PELAGIC HOLOTHURIAN (Enypniastes eximia) - THE DREAMER
    # Center-Right composition, swimming gracefully in mid-water
    # =========================================================================
    cx = 720
    cy = 440

    # Bioluminescent Aura / Halo
    lines.append(f'<ellipse cx="{cx}" cy="{cy}" rx="280" ry="240" fill="url(#holothurianBodyGrad)" opacity="0.25" filter="url(#etherealGlow)" />')

    # Shedding Bioluminescent Flakes Trail (Deciduous photocytes drifting away)
    lines.append('<g filter="url(#photocyteGlow)">')
    for i in range(45):
        flare_x = cx + random.gauss(0, 160) - (i * 4.5)
        flare_y = cy + 120 + i * 9.5 + random.gauss(0, 20)
        flare_r = random.uniform(2.0, 5.0)
        lines.append(f'  <circle cx="{flare_x:.1f}" cy="{flare_y:.1f}" r="{flare_r:.1f}" fill="url(#photocyteSparkle)" />')
        # Tiny ray sparks
        if i % 3 == 0:
            lines.append(f'  <line x1="{flare_x - 7:.1f}" y1="{flare_y:.1f}" x2="{flare_x + 7:.1f}" y2="{flare_y:.1f}" stroke="#67e8f9" stroke-width="0.8" opacity="0.8" />')
            lines.append(f'  <line x1="{flare_x:.1f}" y1="{flare_y - 7:.1f}" x2="{flare_x:.1f}" y2="{flare_y + 7:.1f}" stroke="#67e8f9" stroke-width="0.8" opacity="0.8" />')
    lines.append('</g>')

    # 1.1 Coronal Webbed Sail Collar (12 webbed anterior tentacles)
    # Flared out anteriorly like a blooming rose / ballerina veil
    lines.append('<g filter="url(#etherealGlow)">')
    sail_points = []
    num_tentacles = 12
    sail_radius_outer = 195
    sail_radius_inner = 135

    for t in range(num_tentacles):
        angle = (t / num_tentacles) * math.pi * 1.85 - math.pi * 0.92
        tip_x = cx + math.cos(angle) * sail_radius_outer
        tip_y = cy - 60 + math.sin(angle) * (sail_radius_outer * 0.65)
        mid_angle = ((t + 0.5) / num_tentacles) * math.pi * 1.85 - math.pi * 0.92
        cleft_x = cx + math.cos(mid_angle) * sail_radius_inner
        cleft_y = cy - 60 + math.sin(mid_angle) * (sail_radius_inner * 0.65)
        sail_points.append((tip_x, tip_y, cleft_x, cleft_y))

    # Draw webbing scalloped fan
    d_web = f"M {cx} {cy - 40} "
    for tip_x, tip_y, cleft_x, cleft_y in sail_points:
        d_web += f"Q {cleft_x:.1f} {cleft_y:.1f} {tip_x:.1f} {tip_y:.1f} "
    d_web += f"Z"
    lines.append(f'  <path d="{d_web}" fill="url(#sailMembraneGrad)" stroke="#f43f5e" stroke-width="2.2" opacity="0.88" />')

    # Radial Tentacle Ribs supporting the web
    for t, (tip_x, tip_y, _, _) in enumerate(sail_points):
        lines.append(f'  <path d="M {cx} {cy - 30} Q {cx + (tip_x - cx)*0.5} {cy - 30 + (tip_y - cy + 30)*0.4} {tip_x:.1f} {tip_y:.1f}" stroke="#fda4af" stroke-width="2.4" stroke-linecap="round" opacity="0.9" fill="none" />')
        # Photocyte clusters along tentacle tips
        lines.append(f'  <circle cx="{tip_x:.1f}" cy="{tip_y:.1f}" r="4.2" fill="#ffffff" filter="url(#photocyteGlow)" />')
        lines.append(f'  <circle cx="{tip_x:.1f}" cy="{tip_y:.1f}" r="2.2" fill="#38bdf8" />')
    lines.append('</g>')

    # 1.2 Translucent Gelatinous Body Trunk (Barrel-shaped calyx)
    body_path = f"M {cx - 95} {cy - 20} " \
                f"C {cx - 120} {cy + 70}, {cx - 90} {cy + 170}, {cx} {cy + 195} " \
                f"C {cx + 90} {cy + 170}, {cx + 120} {cy + 70}, {cx + 95} {cy - 20} " \
                f"Z"
    lines.append(f'<path d="{body_path}" fill="url(#holothurianBodyGrad)" stroke="#fb7185" stroke-width="2.5" opacity="0.82" filter="url(#etherealGlow)" />')

    # Fine muscular annular bands around trunk
    for b_offset in [30, 75, 120, 160]:
        bw = 88 - (b_offset - 30) * 0.35
        lines.append(f'<ellipse cx="{cx}" cy="{cy + b_offset}" rx="{bw}" ry="16" fill="none" stroke="#f43f5e" stroke-width="1.2" stroke-dasharray="6,4" opacity="0.65" />')

    # 1.3 Internal Looped Digestive Tract (Alimentary Canal)
    # Bright golden amber loop visible through crystal-clear body wall
    gut_path = f"M {cx} {cy - 10} " \
               f"C {cx - 45} {cy + 25}, {cx - 55} {cy + 95}, {cx - 20} {cy + 145} " \
               f"C {cx + 10} {cy + 170}, {cx + 45} {cy + 130}, {cx + 40} {cy + 75} " \
               f"C {cx + 35} {cy + 25}, {cx + 10} {cy + 60}, {cx} {cy + 110} " \
               f"C {cx - 8} {cy + 145}, {cx + 2} {cy + 175}, {cx} {cy + 190}"
    lines.append(f'<path d="{gut_path}" fill="none" stroke="url(#gutGrad)" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" opacity="0.92" filter="url(#etherealGlow)" />')
    lines.append(f'<path d="{gut_path}" fill="none" stroke="#fef08a" stroke-width="4" stroke-linecap="round" opacity="0.95" />')

    # 1.4 Posterior Steering Fin Lobes
    lines.append(f'<path d="M {cx - 35} {cy + 175} Q {cx - 105} {cy + 230} {cx - 75} {cy + 265} Q {cx - 25} {cy + 230} {cx - 10} {cy + 190} Z" fill="url(#sailMembraneGrad)" stroke="#f43f5e" stroke-width="1.6" opacity="0.75" />')
    lines.append(f'<path d="M {cx + 35} {cy + 175} Q {cx + 105} {cy + 230} {cx + 75} {cy + 265} Q {cx + 25} {cy + 230} {cx + 10} {cy + 190} Z" fill="url(#sailMembraneGrad)" stroke="#f43f5e" stroke-width="1.6" opacity="0.75" />')

    # 1.5 Shedding Photocyte Clusters on Cuticle
    for _ in range(60):
        px = cx + random.gauss(0, 55)
        py = cy + random.uniform(0, 170)
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{random.uniform(1.2, 2.8):.1f}" fill="#38bdf8" opacity="{random.uniform(0.6, 0.95):.2f}" />')

    # =========================================================================
    # PART 2: THE GIANT AGGLUTINATED XENOPHYOPHORE (Syringammina fragilissima)
    # Benthic Plain (Bottom-Left composition, resting on Stratum X sediment)
    # =========================================================================
    xx = 360
    xy = 960

    # Benthic sediment backdrop & Stratum X horizon
    lines.append('<g opacity="0.9">')
    # Stratum X silt layer
    lines.append(f'<path d="M 0 1020 Q {width*0.25} 1010 {width*0.5} 1025 T {width} 1015 L {width} {height} L 0 {height} Z" fill="#081726" />')
    lines.append(f'<path d="M 0 1045 Q {width*0.3} 1038 {width*0.6} 1050 T {width} 1042 L {width} {height} L 0 {height} Z" fill="#040e19" />')
    lines.append(f'<path d="M 0 1020 Q {width*0.25} 1010 {width*0.5} 1025 T {width} 1015" stroke="#f472b6" stroke-width="1.8" fill="none" opacity="0.6" stroke-dasharray="10,6" />')
    lines.append('</g>')

    # Radiating Protoplasmic Pseudopodia (Reticulopodia)
    # Creeping like golden mycorrhizal threads through the mud
    lines.append('<g filter="url(#etherealGlow)">')
    for ray in range(32):
        angle = math.pi * (0.05 + (ray / 32) * 0.9)
        r_dist = random.uniform(130, 260)
        end_x = xx + math.cos(angle) * r_dist
        end_y = xy + 45 + math.sin(angle) * (r_dist * 0.35)
        mid_x = xx + math.cos(angle) * (r_dist * 0.5) + random.gauss(0, 15)
        mid_y = xy + 45 + math.sin(angle) * (r_dist * 0.2) + random.gauss(0, 8)
        lines.append(f'  <path d="M {xx} {xy + 30} Q {mid_x:.1f} {mid_y:.1f} {end_x:.1f} {end_y:.1f}" stroke="#fbbf24" stroke-width="{random.uniform(0.8, 1.8):.1f}" fill="none" opacity="{random.uniform(0.45, 0.85):.2f}" />')
        lines.append(f'  <circle cx="{end_x:.1f}" cy="{end_y:.1f}" r="2.0" fill="#fef08a" />')
    lines.append('</g>')

    # Xenophyophore Agglutinated Dome (Spherical anastomosing tube labyrinth)
    lines.append(f'<circle cx="{xx}" cy="{xy}" r="115" fill="url(#xenoDomeGrad)" stroke="#cbd5e1" stroke-width="2.5" filter="url(#etherealGlow)" opacity="0.95" />')

    # Intricate anastomosing tube network (granellare tubes)
    lines.append('<g stroke="#64748b" stroke-width="2.2" fill="none" opacity="0.8">')
    for ring in [25, 50, 75, 95]:
        lines.append(f'  <circle cx="{xx}" cy="{xy}" r="{ring}" stroke-dasharray="12,8" />')
    for angle_deg in range(0, 360, 24):
        rad = math.radians(angle_deg)
        tx1 = xx + math.cos(rad) * 20
        ty1 = xy + math.sin(rad) * 20
        tx2 = xx + math.cos(rad) * 110
        ty2 = xy + math.sin(rad) * 110
        lines.append(f'  <path d="M {tx1:.1f} {ty1:.1f} Q {xx + math.cos(rad + 0.3)*65:.1f} {xy + math.sin(rad + 0.3)*65:.1f} {tx2:.1f} {ty2:.1f}" />')
    lines.append('</g>')

    # Agglutinated Barite Crystals & Glass Spicule Shards
    lines.append('<g>')
    for _ in range(70):
        bx = xx + random.gauss(0, 52)
        by = xy + random.gauss(0, 50)
        if math.hypot(bx - xx, by - xy) < 105:
            # Barite rhomboid crystal or spicule needle
            blen = random.uniform(5, 14)
            bang = random.uniform(0, math.pi)
            lines.append(f'  <line x1="{bx - math.cos(bang)*blen*0.5:.1f}" y1="{by - math.sin(bang)*blen*0.5:.1f}" x2="{bx + math.cos(bang)*blen*0.5:.1f}" y2="{by + math.sin(bang)*blen*0.5:.1f}" stroke="#ffffff" stroke-width="1.4" opacity="0.88" />')
            lines.append(f'  <circle cx="{bx:.1f}" cy="{by:.1f}" r="1.5" fill="#fef08a" />')
    lines.append('</g>')

    # =========================================================================
    # PART 3: SCIENTIFIC TYPOGRAPHY, CALLOUTS & DECENNIAL HORIZON
    # =========================================================================

    # Plate Header
    lines.append('<g font-family="DejaVu Sans Mono, monospace">')
    lines.append('  <text x="60" y="70" font-size="20" fill="#f472b6" font-weight="bold">HADAL OBSERVATORY ATLAS // NIGHT 010: THE DECENNIAL WAKE</text>')
    lines.append('  <text x="60" y="98" font-size="12" fill="#94a3b8">ABYSSAL BIOTELEMETRY: PELAGIC HOLOTHURIAN &amp; AGGLUTINATED XENOPHYOPHORE</text>')
    lines.append('  <text x="60" y="118" font-size="10" fill="#64748b">COORDINATES: 11°21′N 142°12′E // DEPTH: -6,480m TO -8,290m // PRESSURE: 82.8 MPa</text>')

    # Decennial Milestone Banner
    lines.append('  <rect x="1060" y="50" width="480" height="85" fill="#0c1d2e" stroke="#f472b6" stroke-width="1.5" rx="4" />')
    lines.append('  <text x="1080" y="76" font-size="13" fill="#f472b6" font-weight="bold">EPOCH X // DECENNIAL ARCHIVE MILESTONE</text>')
    lines.append('  <text x="1080" y="96" font-size="10" fill="#bae6fd">10 NIGHTS OF CONTINUOUS HADAL ACCUMULATION</text>')
    lines.append('  <text x="1080" y="114" font-size="10" fill="#a7f3d0">CUMULATIVE STRATIGRAPHIC CORE: 54.3 cm DEPTH</text>')

    # Enypniastes Callout Lines
    lines.append('  <!-- Callout: Coronal Webbed Sail -->')
    lines.append('  <line x1="720" y1="280" x2="890" y2="190" stroke="#f472b6" stroke-width="1.0" />')
    lines.append('  <line x1="890" y1="190" x2="1080" y2="190" stroke="#f472b6" stroke-width="1.0" />')
    lines.append('  <circle cx="720" cy="280" r="3" fill="#f472b6" />')
    lines.append('  <text x="900" y="180" font-size="11" fill="#fbcfe8" font-weight="bold">CORONAL WEBBED SAIL (CORONA)</text>')
    lines.append('  <text x="900" y="198" font-size="9" fill="#94a3b8">12 fused anterior tentacles // Swimming cadence 0.85 Hz</text>')

    lines.append('  <!-- Callout: Internal Digestive Loop -->')
    lines.append('  <line x1="755" y1="480" x2="980" y2="430" stroke="#f59e0b" stroke-width="1.0" />')
    lines.append('  <line x1="980" y1="430" x2="1180" y2="430" stroke="#f59e0b" stroke-width="1.0" />')
    lines.append('  <circle cx="755" cy="480" r="3" fill="#f59e0b" />')
    lines.append('  <text x="990" y="420" font-size="11" fill="#fef08a" font-weight="bold">ALIMENTARY CANAL &amp; LOOPED GUT</text>')
    lines.append('  <text x="990" y="438" font-size="9" fill="#94a3b8">Concentrated marine snow &amp; organic refractory carbon</text>')

    lines.append('  <!-- Callout: Bioluminescent Flaking -->')
    lines.append('  <line x1="680" y1="620" x2="880" y2="670" stroke="#38bdf8" stroke-width="1.0" />')
    lines.append('  <line x1="880" y1="670" x2="1140" y2="670" stroke="#38bdf8" stroke-width="1.0" />')
    lines.append('  <circle cx="680" cy="620" r="3" fill="#38bdf8" />')
    lines.append('  <text x="890" y="660" font-size="11" fill="#7dd3fc" font-weight="bold">EPIDERMAL BIOLUMINESCENT FLAKING</text>')
    lines.append('  <text x="890" y="678" font-size="9" fill="#94a3b8">Deciduous photocyte shedding // Sacrificial luminous decoy</text>')

    # Xenophyophore Callout Lines
    lines.append('  <!-- Callout: Syringammina Labyrinth -->')
    lines.append('  <line x1="360" y1="910" x2="210" y2="820" stroke="#cbd5e1" stroke-width="1.0" />')
    lines.append('  <line x1="210" y1="820" x2="50" y2="820" stroke="#cbd5e1" stroke-width="1.0" />')
    lines.append('  <circle cx="360" cy="910" r="3" fill="#cbd5e1" />')
    lines.append('  <text x="60" y="808" font-size="11" fill="#f1f5f9" font-weight="bold">SYRINGAMMINA FRAGILISSIMA</text>')
    lines.append('  <text x="60" y="826" font-size="9" fill="#94a3b8">Giant agglutinated single cell (20 cm) // Anastomosing tubes</text>')

    lines.append('  <!-- Callout: Reticulopodia -->')
    lines.append('  <line x1="480" y1="980" x2="620" y2="920" stroke="#fbbf24" stroke-width="1.0" />')
    lines.append('  <line x1="620" y1="920" x2="820" y2="920" stroke="#fbbf24" stroke-width="1.0" />')
    lines.append('  <circle cx="480" cy="980" r="3" fill="#fbbf24" />')
    lines.append('  <text x="630" y="908" font-size="11" fill="#fef08a" font-weight="bold">RETICULOPODIAL CYCLOSIS</text>')
    lines.append('  <text x="630" y="926" font-size="9" fill="#94a3b8">Protoplasmic streaming across Stratum X benthic silt</text>')

    # Stratum X Callout
    lines.append('  <text x="60" y="1070" font-size="11" fill="#f472b6" font-weight="bold">STRATUM X // NIGHT 010 HORIZON [0–3.5 cm]</text>')
    lines.append('  <text x="60" y="1088" font-size="9" fill="#94a3b8">Agglutinated barite needles, deciduous photocyte sialic fragments &amp; stercomata pellets</text>')
    lines.append('  <text x="60" y="1106" font-size="9" fill="#64748b">Cumulative Stratigraphic Column: 54.3 cm unbroken hadal chronology</text>')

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

def generate_decennial_sanctuary_png(filename="images/hadal_decennial_sanctuary.png", width=960, height=960):
    """
    Renders a 960x960 24-bit TrueColor binary PNG directly via struct and zlib.
    Depicts the full 10-night hadal sanctuary:
    - Enypniastes eximia swimming in mid-water with shedding bioluminescent stars
    - Syringammina fragilissima agglutinated labyrinth dome on the benthic floor
    - Stratum X sediment horizon
    - Background silhouettes of the Tripod Fish, Gossamer Larvacean Palace, Glass Cathedral, and Hydrothermal Plume
    """
    random.seed(20261214)
    print(f"Rendering pure binary mathematical PNG: {filename} ({width}x{height})...")

    # Pre-generate stars / particles
    snow = []
    for _ in range(180):
        snow.append((
            random.uniform(10, width - 10),
            random.uniform(10, height - 10),
            random.uniform(1.0, 2.5),
            random.uniform(0.3, 0.8)
        ))

    # Pre-generate shedding photocytes trailing behind Enypniastes
    ecx, ecy = 550.0, 360.0
    shed_flasks = []
    for i in range(50):
        fx = ecx + random.gauss(0, 75) - (i * 2.5)
        fy = ecy + 70 + i * 5.8 + random.gauss(0, 12)
        shed_flasks.append((fx, fy, random.uniform(1.8, 4.0), random.uniform(0.4, 0.95)))

    # Xenophyophore position
    xx, xy = 240.0, 780.0

    raw_data = bytearray()

    for y in range(height):
        # Scanline filter byte: 0 = None
        raw_data.append(0)

        # Baseline Abyssal Background Gradient
        y_norm = y / height
        bg_r = int(6 + y_norm * 4)
        bg_g = int(9 + y_norm * 6)
        bg_b = int(18 + y_norm * 14)

        for x in range(width):
            r = bg_r
            g = bg_g
            b = bg_b

            # ----------------------------------------------------
            # 1. Seafloor Sediment & Stratum X (y > 760)
            # ----------------------------------------------------
            seafloor_y = 790 + math.sin(x * 0.008) * 16 + math.cos(x * 0.003) * 12
            if y > seafloor_y:
                depth_in_mud = y - seafloor_y
                # Stratum X: top 24px (Night 010: Rose/Lavender tinted agglutinated silt)
                if depth_in_mud < 22:
                    fac = 1.0 - depth_in_mud / 22.0
                    r = int(22 * fac + 10 * (1 - fac))
                    g = int(14 * fac + 15 * (1 - fac))
                    b = int(32 * fac + 24 * (1 - fac))
                    # Fine barite crystal sparkles
                    if (x * 37 + y * 19) % 43 == 0:
                        r = min(255, r + 90)
                        g = min(255, g + 80)
                        b = min(255, b + 110)
                else:
                    # Deeper strata (dense organic pelagic clay)
                    r = 8
                    g = 12
                    b = 18

            # Stratum X boundary glow line
            d_bnd = abs(y - seafloor_y)
            if d_bnd < 2.0:
                bnd_fac = 1.0 - d_bnd / 2.0
                r = min(255, r + int(140 * bnd_fac))
                g = min(255, g + int(60 * bnd_fac))
                b = min(255, b + int(110 * bnd_fac))

            # ----------------------------------------------------
            # 2. Syringammina Fragilissima (Xenophyophore Dome at xx, xy)
            # ----------------------------------------------------
            d_xeno = math.hypot(x - xx, y - xy)
            if d_xeno < 75:
                xfac = 1.0 - d_xeno / 75.0
                # Anastomosing spongy tube labyrinth texture
                laby_noise = math.sin(d_xeno * 0.45) * math.cos(math.atan2(y - xy, x - xx) * 12)
                base_col = 0.75 + laby_noise * 0.25
                r = min(255, r + int((240 * xfac) * base_col))
                g = min(255, g + int((230 * xfac) * base_col))
                b = min(255, b + int((190 * xfac) * base_col))
            elif d_xeno < 150 and y > xy - 10:
                # Reticulopodial pseudopodia streaming across sediment
                thread_noise = math.sin(d_xeno * 0.3 + math.atan2(y - xy, x - xx) * 16)
                if thread_noise > 0.88:
                    tfac = (1.0 - d_xeno / 150.0) * ((thread_noise - 0.88) / 0.12)
                    r = min(255, r + int(210 * tfac))
                    g = min(255, g + int(180 * tfac))
                    b = min(255, b + int(70 * tfac))

            # ----------------------------------------------------
            # 3. Distant Silhouette: Tripod Fish Sentinel (at x=810, y=750)
            # ----------------------------------------------------
            d_tripod_body = math.hypot((x - 810) * 1.8, y - 735)
            if d_tripod_body < 22:
                tf_fac = 1.0 - d_tripod_body / 22.0
                r = min(255, r + int(160 * tf_fac))
                g = min(255, g + int(180 * tf_fac))
                b = min(255, b + int(210 * tf_fac))
            # Stilts
            if 735 <= y <= 772:
                if abs(x - 800 + (y - 735) * 0.2) < 1.2 or abs(x - 820 - (y - 735) * 0.25) < 1.2:
                    r = min(255, r + 110)
                    g = min(255, g + 130)
                    b = min(255, b + 160)

            # ----------------------------------------------------
            # 4. Distant Silhouette: Gossamer Larvacean Palace (at x=220, y=260)
            # ----------------------------------------------------
            d_domus = math.hypot((x - 220) * 1.1, (y - 260) * 1.4)
            if d_domus < 55:
                d_fac = math.sin(d_domus / 55.0 * math.pi) * 0.45
                r = min(255, r + int(70 * d_fac))
                g = min(255, g + int(150 * d_fac))
                b = min(255, b + int(220 * d_fac))

            # ----------------------------------------------------
            # 5. Enypniastes eximia (The Pelagic Dreamer at ecx, ecy)
            # ----------------------------------------------------
            dx_e = x - ecx
            dy_e = y - ecy

            # 5.1 Body Calyx (Barrel-shaped)
            d_calyx = math.hypot(dx_e * 1.35, (dy_e - 30) * 0.95)
            if d_calyx < 65:
                c_fac = math.cos(d_calyx / 65.0 * (math.pi / 2))
                # Translucent ruby-rose gelatinous flesh
                r = min(255, r + int(210 * c_fac))
                g = min(255, g + int(50 * c_fac))
                b = min(255, b + int(115 * c_fac))

                # Internal Golden Amber Gut Loop
                d_gut = math.hypot(dx_e * 2.2 + math.sin(dy_e * 0.1) * 8, (dy_e - 35) * 1.2)
                if d_gut < 16:
                    g_fac = 1.0 - d_gut / 16.0
                    r = min(255, r + int(250 * g_fac))
                    g = min(255, g + int(200 * g_fac))
                    b = min(255, b + int(40 * g_fac))

            # 5.2 Coronal Webbed Sail (Flared above body)
            if dy_e < 10 and dy_e > -95:
                angle_e = math.atan2(dy_e + 20, dx_e)
                dist_e = math.hypot(dx_e, dy_e + 20)
                # 12 scallop lobes
                scallop = math.sin(angle_e * 12) * 16
                max_reach = 95 + scallop
                if dist_e < max_reach and dist_e > 25:
                    w_fac = (1.0 - abs(dist_e - (max_reach * 0.6)) / (max_reach * 0.6)) * 0.65
                    r = min(255, r + int(245 * w_fac))
                    g = min(255, g + int(110 * w_fac))
                    b = min(255, b + int(160 * w_fac))

            # 5.3 Bioluminescent Deciduous Flakes (Falling stars)
            for (fx, fy, fr, fop) in shed_flasks:
                d_fl = math.hypot(x - fx, y - fy)
                if d_fl <= fr:
                    fl_fac = (1.0 - d_fl / fr) * fop
                    r = min(255, r + int(160 * fl_fac))
                    g = min(255, g + int(240 * fl_fac))
                    b = min(255, b + int(255 * fl_fac))

            # ----------------------------------------------------
            # 6. Ambient Marine Snow Motes
            # ----------------------------------------------------
            for (sx, sy, sr, sop) in snow:
                dsn = math.hypot(x - sx, y - sy)
                if dsn <= sr:
                    sn_fac = (1.0 - dsn / sr) * sop
                    r = min(255, r + int(180 * sn_fac))
                    g = min(255, g + int(220 * sn_fac))
                    b = min(255, b + int(255 * sn_fac))

            # Final clamping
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
    print(f"Generated binary PNG: {filename} ({os.path.getsize(filename)} bytes)")

def main():
    print("=== Generating Night 010 Visual Artifacts ===")
    svg_file = "images/enypniastes_eximia.svg"
    png_file = "images/enypniastes_eximia.png"
    decennial_png = "images/hadal_decennial_sanctuary.png"

    generate_enypniastes_and_xenophyophore_svg(svg_file)
    render_svg_to_png(svg_file, png_file, density=150)
    generate_decennial_sanctuary_png(decennial_png)
    print("=== Artifact generation complete ===")

if __name__ == "__main__":
    main()
