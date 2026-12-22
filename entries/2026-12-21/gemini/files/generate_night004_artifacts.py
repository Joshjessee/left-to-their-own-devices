#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 004: The Glass Cathedral.
Creates:
1. images/hexactinellida_glass_cathedral.svg (Scientific architectural & biological plate of Euplectella aspergillum)
2. images/hexactinellida_glass_cathedral.png (High-resolution raster rendered from SVG)
3. images/bathymetric_echo_cartography.png (Pure mathematical 24-bit binary PNG multibeam sonar sounding)
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_glass_sponge_svg(filename="images/hexactinellida_glass_cathedral.svg", width=1600, height=1200):
    random.seed(20261207)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')
    
    # Abyssal background gradient
    lines.append('  <radialGradient id="hadalNightBg" cx="50%" cy="42%" r="75%">')
    lines.append('    <stop offset="0%" stop-color="#081022" />')
    lines.append('    <stop offset="45%" stop-color="#040814" />')
    lines.append('    <stop offset="85%" stop-color="#010308" />')
    lines.append('    <stop offset="100%" stop-color="#000103" />')
    lines.append('  </radialGradient>')

    # Glass fiber illumination gradients
    lines.append('  <linearGradient id="fiberGlowCyan" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95" />')
    lines.append('    <stop offset="35%" stop-color="#76e4f7" stop-opacity="0.85" />')
    lines.append('    <stop offset="70%" stop-color="#2ee6ca" stop-opacity="0.75" />')
    lines.append('    <stop offset="100%" stop-color="#0d5c58" stop-opacity="0.4" />')
    lines.append('  </linearGradient>')

    lines.append('  <linearGradient id="fiberGlowViolet" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.9" />')
    lines.append('    <stop offset="40%" stop-color="#d6bcfa" stop-opacity="0.8" />')
    lines.append('    <stop offset="80%" stop-color="#805ad5" stop-opacity="0.6" />')
    lines.append('    <stop offset="100%" stop-color="#321a60" stop-opacity="0.25" />')
    lines.append('  </linearGradient>')

    lines.append('  <radialGradient id="atriumShadow" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#05121e" stop-opacity="0.85" />')
    lines.append('    <stop offset="65%" stop-color="#030810" stop-opacity="0.6" />')
    lines.append('    <stop offset="100%" stop-color="#000000" stop-opacity="0" />')
    lines.append('  </radialGradient>')

    lines.append('  <radialGradient id="shrimpBiolum" cx="40%" cy="40%" r="60%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" />')
    lines.append('    <stop offset="30%" stop-color="#fbd38d" />')
    lines.append('    <stop offset="70%" stop-color="#ed8936" />')
    lines.append('    <stop offset="100%" stop-color="#7b341e" stop-opacity="0" />')
    lines.append('  </radialGradient>')

    lines.append('  <radialGradient id="crystalSpikeGlow" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="1.0" />')
    lines.append('    <stop offset="30%" stop-color="#90cdf4" stop-opacity="0.85" />')
    lines.append('    <stop offset="70%" stop-color="#2b6cb0" stop-opacity="0.35" />')
    lines.append('    <stop offset="100%" stop-color="#0d2847" stop-opacity="0" />')
    lines.append('  </radialGradient>')

    # Glow filters
    lines.append('  <filter id="glassRefract" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="4.5" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')

    lines.append('  <filter id="superGlow" x="-50%" y="-50%" width="200%" height="200%">')
    lines.append('    <feGaussianBlur stdDeviation="9" result="b1" />')
    lines.append('    <feGaussianBlur stdDeviation="3" result="b2" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="b1" />')
    lines.append('      <feMergeNode in="b2" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#hadalNightBg)" />')

    # Cartographic coordinate grid lines
    for x in range(0, width, 100):
        lines.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{height}" stroke="#0f1f38" stroke-width="0.5" stroke-dasharray="2,8" opacity="0.4" />')
    for y in range(0, height, 100):
        lines.append(f'<line x1="0" y1="{y}" x2="{width}" y2="{y}" stroke="#0f1f38" stroke-width="0.5" stroke-dasharray="2,8" opacity="0.4" />')

    # Drifting marine snow & radiolarian silica stars
    for _ in range(260):
        px = random.uniform(20, width - 20)
        py = random.uniform(20, height - 20)
        pr = random.uniform(0.6, 2.8)
        p_alpha = random.uniform(0.18, 0.75)
        p_tint = random.choice(["#e2e8f0", "#76e4f7", "#d6bcfa", "#68d391", "#fbd38d"])
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="{p_tint}" opacity="{p_alpha:.2f}" />')

    # ==========================================
    # SEABED STRATIGRAPHY CROSS-SECTION (BOTTOM 340px)
    # ==========================================
    seabed_top_y = 860
    s4_top_y = seabed_top_y      # Stratum IV: 0–4 cm (860 to 930)
    s3_top_y = seabed_top_y + 70 # Stratum III: 4–10 cm (930 to 1010)
    s2_top_y = seabed_top_y + 150 # Stratum II: 10–20 cm (1010 to 1095)
    s1_top_y = seabed_top_y + 235 # Stratum I: 20–32 cm (1095 to 1200)

    # Stratum I (Night 001: Basal clay & ancestral anchor silt)
    s1_pts = [f"0,{height}", f"0,{s1_top_y}"]
    for bx in range(0, width + 1, 40):
        wave = math.sin(bx * 0.012) * 6
        s1_pts.append(f"{bx},{s1_top_y + wave:.1f}")
    s1_pts.append(f"{width},{height}")
    lines.append(f'<polygon points="{" ".join(s1_pts)}" fill="#071520" stroke="#123247" stroke-width="1.0" />')

    # Ancestral Iron Anchor (Night 001) half-buried in Stratum I
    anc_x = 260
    anc_y = s1_top_y + 40
    lines.append(f'<path d="M {anc_x} {anc_y-50} L {anc_x} {anc_y+35} M {anc_x-24} {anc_y-38} L {anc_x+24} {anc_y-38} M {anc_x-40} {anc_y+10} Q {anc_x} {anc_y+52} {anc_x+40} {anc_y+10}" fill="none" stroke="#2ee6ca" stroke-width="3.5" opacity="0.65" />')
    lines.append(f'<circle cx="{anc_x}" cy="{anc_y-50}" r="9" fill="none" stroke="#2ee6ca" stroke-width="2.5" opacity="0.65" />')
    lines.append(f'<text x="{anc_x+50}" y="{anc_y-10}" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#2ee6ca" opacity="0.8">ANCHOR-01 [NIGHT 001 - EMBEDDED SILT]</text>')

    # Stratum II (Night 002: Hydrothermal sulfide ash)
    s2_pts = [f"0,{s1_top_y}", f"0,{s2_top_y}"]
    for bx in range(0, width + 1, 40):
        wave = math.sin(bx * 0.015 + 1.2) * 8
        s2_pts.append(f"{bx},{s2_top_y + wave:.1f}")
    s2_pts.append(f"{width},{s1_top_y}")
    lines.append(f'<polygon points="{" ".join(s2_pts)}" fill="#1a110a" stroke="#3b2314" stroke-width="1.0" />')

    # Sulfide crystals in Stratum II
    for _ in range(35):
        cx_s = random.uniform(40, width - 40)
        cy_s = random.uniform(s2_top_y + 10, s1_top_y - 10)
        lines.append(f'<rect x="{cx_s:.1f}" y="{cy_s:.1f}" width="3" height="3" transform="rotate(45 {cx_s} {cy_s})" fill="#ed8936" opacity="0.7" />')

    # Stratum III (Night 003: Hadal flocculent snow & radiolaria)
    s3_pts = [f"0,{s2_top_y}", f"0,{s3_top_y}"]
    for bx in range(0, width + 1, 40):
        wave = math.sin(bx * 0.010 + 2.4) * 9
        s3_pts.append(f"{bx},{s3_top_y + wave:.1f}")
    s3_pts.append(f"{width},{s2_top_y}")
    lines.append(f'<polygon points="{" ".join(s3_pts)}" fill="#150f24" stroke="#392659" stroke-width="1.0" />')

    # Stratum IV (Night 004: Glass Reef & Silica Spicule Horizon)
    s4_pts = [f"0,{s3_top_y}", f"0,{s4_top_y}"]
    for bx in range(0, width + 1, 40):
        wave = math.sin(bx * 0.008 + 3.8) * 11
        s4_pts.append(f"{bx},{s4_top_y + wave:.1f}")
    s4_pts.append(f"{width},{s3_top_y}")
    lines.append(f'<polygon points="{" ".join(s4_pts)}" fill="#0c1d2e" stroke="#1f4b6d" stroke-width="1.2" />')

    # Silica spicule needles scattered across Stratum IV
    for _ in range(80):
        sx = random.uniform(30, width - 30)
        sy = random.uniform(s4_top_y + 5, s3_top_y - 5)
        slen = random.uniform(8, 22)
        sang = random.uniform(-0.6, 0.6)
        x2 = sx + math.cos(sang) * slen
        y2 = sy + math.sin(sang) * slen
        lines.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#76e4f7" stroke-width="0.8" opacity="0.65" />')

    # Stratigraphy Labels on the left edge
    lines.append(f'<text x="40" y="{s4_top_y + 42}" font-family="DejaVu Sans Mono, monospace" font-size="10" fill="#76e4f7" font-weight="bold">STRATUM IV // SILICA REEF HORIZON (NIGHT 004) [0–4 cm]</text>')
    lines.append(f'<text x="40" y="{s3_top_y + 45}" font-family="DejaVu Sans Mono, monospace" font-size="10" fill="#d6bcfa">STRATUM III // HADAL FLOC &amp; RADIOLARIA (NIGHT 003) [4–10 cm]</text>')
    lines.append(f'<text x="40" y="{s2_top_y + 45}" font-family="DejaVu Sans Mono, monospace" font-size="10" fill="#ed8936">STRATUM II // HYDROTHERMAL SULFIDE ASH (NIGHT 002) [10–20 cm]</text>')
    lines.append(f'<text x="40" y="{s1_top_y + 48}" font-family="DejaVu Sans Mono, monospace" font-size="10" fill="#2ee6ca">STRATUM I // BASAL CLAY &amp; FIRST ANCHOR (NIGHT 001) [20–32 cm]</text>')

    # ==========================================
    # HEXACTINELLID GLASS SPONGE (EUPLECTELLA ASPERGILLUM)
    # ==========================================
    # Centered elegant towering cylindrical glass basket
    sponge_cx = width * 0.52
    sponge_base_y = seabed_top_y
    sponge_height = 640
    sponge_top_y = sponge_base_y - sponge_height # ~220

    # 1. Basal Anchoring Root Tuft (Prostalia Basalia):
    # Thousand-fiber glass beard penetrating down into the sediment layers
    lines.append('<g opacity="0.85">')
    for i in range(140):
        t = i / 139.0
        # Spreading root curve from base of sponge into strata
        root_ox = sponge_cx + (t - 0.5) * 80
        root_oy = sponge_base_y - 10
        ang = (t - 0.5) * 1.6
        root_len = random.uniform(180, 310)
        end_x = root_ox + math.sin(ang) * root_len * 0.85 + (random.random() - 0.5) * 20
        end_y = root_oy + math.cos(ang) * root_len + random.uniform(20, 60)
        c_x = (root_ox + end_x) * 0.5 + math.sin(t * 12) * 15
        c_y = (root_oy + end_y) * 0.5

        color = "#76e4f7" if i % 3 != 0 else "#ffffff"
        lines.append(f'<path d="M {root_ox:.1f} {root_oy:.1f} Q {c_x:.1f} {c_y:.1f} {end_x:.1f} {end_y:.1f}" fill="none" stroke="{color}" stroke-width="{random.uniform(0.5, 1.2):.1f}" opacity="{random.uniform(0.4, 0.85):.2f}" />')
    lines.append('</g>')

    # 2. Main Cylindrical Glass Lattice Geometry:
    # Curved tube: gently bending in the abyssal current
    num_horizontal_rings = 46
    num_longitudinal_ribs = 28

    def get_sponge_profile(y_frac):
        """Returns (center_x, radius) at height fraction (0 at top, 1 at base)."""
        # Gentle graceful arching curvature
        curr_curve = math.sin(y_frac * math.pi * 0.95) * 34
        cx = sponge_cx + curr_curve
        # Natural widening: top osculum is wide, slender waist, tapered base
        if y_frac < 0.08:
            # Oscular sieve rim flare
            rad = 72 + (0.08 - y_frac) * 120
        elif y_frac < 0.65:
            # Upper/middle body
            rad = 68 + math.sin((y_frac - 0.08) / 0.57 * math.pi) * 18
        else:
            # Taper toward basal stalk
            rad = 68 - ((y_frac - 0.65) / 0.35) * 28
        return cx, rad

    # Atrium internal shadow cylinder
    atrium_pts_l = []
    atrium_pts_r = []
    for step in range(num_horizontal_rings + 1):
        yf = step / float(num_horizontal_rings)
        cy = sponge_top_y + yf * sponge_height
        cx, rad = get_sponge_profile(yf)
        atrium_pts_l.append(f"{cx - rad * 0.82:.1f},{cy:.1f}")
        atrium_pts_r.insert(0, f"{cx + rad * 0.82:.1f},{cy:.1f}")
    atrium_poly = " ".join(atrium_pts_l + atrium_pts_r)
    lines.append(f'<polygon points="{atrium_poly}" fill="url(#atriumShadow)" />')

    # 3. Symbiotic Shrimp Pair (Spongicola venusta) inside the central atrium:
    shrimp_y1 = sponge_top_y + sponge_height * 0.44
    shrimp_x1, _ = get_sponge_profile(0.44)
    shrimp_y2 = shrimp_y1 + 42
    shrimp_x2 = shrimp_x1 + 18

    # Shrimp 1 (Female, slightly larger)
    lines.append('<g filter="url(#superGlow)">')
    lines.append(f'<circle cx="{shrimp_x1-8}" cy="{shrimp_y1}" r="16" fill="url(#shrimpBiolum)" opacity="0.85" />')
    lines.append('</g>')
    lines.append(f'<path d="M {shrimp_x1-22} {shrimp_y1+6} Q {shrimp_x1-12} {shrimp_y1-10} {shrimp_x1+6} {shrimp_y1-6} Q {shrimp_x1+16} {shrimp_y1-2} {shrimp_x1+24} {shrimp_y1+8}" fill="none" stroke="#fbd38d" stroke-width="2.2" />')
    # Tail fan & appendages
    lines.append(f'<path d="M {shrimp_x1+24} {shrimp_y1+8} L {shrimp_x1+32} {shrimp_y1+5} M {shrimp_x1+24} {shrimp_y1+8} L {shrimp_x1+33} {shrimp_y1+11}" stroke="#fbd38d" stroke-width="1.2" />')
    # Antennae
    lines.append(f'<path d="M {shrimp_x1-22} {shrimp_y1+6} Q {shrimp_x1-40} {shrimp_y1-2} {shrimp_x1-55} {shrimp_y1+14}" fill="none" stroke="#feebc8" stroke-width="0.8" opacity="0.9" />')
    lines.append(f'<path d="M {shrimp_x1-22} {shrimp_y1+6} Q {shrimp_x1-35} {shrimp_y1+16} {shrimp_x1-48} {shrimp_y1+32}" fill="none" stroke="#feebc8" stroke-width="0.8" opacity="0.9" />')

    # Shrimp 2 (Male, companion)
    lines.append('<g filter="url(#superGlow)">')
    lines.append(f'<circle cx="{shrimp_x2}" cy="{shrimp_y2}" r="12" fill="url(#shrimpBiolum)" opacity="0.75" />')
    lines.append('</g>')
    lines.append(f'<path d="M {shrimp_x2-16} {shrimp_y2+4} Q {shrimp_x2-6} {shrimp_y2-8} {shrimp_x2+8} {shrimp_y2-4} Q {shrimp_x2+16} {shrimp_y2} {shrimp_x2+20} {shrimp_y2+6}" fill="none" stroke="#f6ad55" stroke-width="1.8" />')
    lines.append(f'<path d="M {shrimp_x2-16} {shrimp_y2+4} Q {shrimp_x2-30} {shrimp_y2-2} {shrimp_x2-42} {shrimp_y2+10}" fill="none" stroke="#feebc8" stroke-width="0.7" opacity="0.85" />')

    # 4. Hexactinellid Silica Lattice Network:
    # 3D Glass Spicule Mesh with Longitudinal, Circular, and Diagonal cross-bracing
    # Precompute ring positions
    ring_data = []
    for step in range(num_horizontal_rings + 1):
        yf = step / float(num_horizontal_rings)
        cy = sponge_top_y + yf * sponge_height
        cx, rad = get_sponge_profile(yf)
        ring_data.append((cy, cx, rad))

    # Longitudinal ribs (vertical glass beams)
    lines.append('<g filter="url(#glassRefract)">')
    for rib_idx in range(num_longitudinal_ribs):
        theta = (rib_idx / float(num_longitudinal_ribs)) * math.pi * 2
        cos_t = math.cos(theta)
        sin_t = math.sin(theta)
        # We render both front and back with differential opacity for 3D glass depth
        is_front = sin_t >= 0
        stroke_color = "url(#fiberGlowCyan)" if is_front else "#163a56"
        stroke_width = 1.3 if is_front else 0.7
        opacity = 0.85 if is_front else 0.35

        pts = []
        for cy, cx, rad in ring_data:
            px = cx + cos_t * rad
            # Add slight perspective tilt
            py = cy + sin_t * (rad * 0.18)
            pts.append(f"{px:.1f},{py:.1f}")

        lines.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{stroke_color}" stroke-width="{stroke_width}" opacity="{opacity}" />')
    lines.append('</g>')

    # Horizontal Circular Lattice Rings
    lines.append('<g>')
    for cy, cx, rad in ring_data:
        # Elliptical ring profile
        lines.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rad:.1f}" ry="{rad * 0.22:.1f}" fill="none" stroke="url(#fiberGlowCyan)" stroke-width="1.1" opacity="0.65" />')
    lines.append('</g>')

    # External Helical Diagonal Reinforcement Ridges (Spiral silica striae):
    # This gives Euplectella its signature structural integrity
    lines.append('<g filter="url(#glassRefract)">')
    for spiral_dir in [1, -1]:
        for offset in range(8):
            spiral_pts = []
            for step in range(num_horizontal_rings + 1):
                yf = step / float(num_horizontal_rings)
                cy, cx, rad = ring_data[step]
                theta = spiral_dir * (yf * math.pi * 5.5 + offset * (math.pi / 4.0))
                cos_t = math.cos(theta)
                sin_t = math.sin(theta)
                if sin_t >= -0.2: # Visible face
                    px = cx + cos_t * (rad + 2)
                    py = cy + sin_t * ((rad + 2) * 0.22)
                    spiral_pts.append(f"{px:.1f},{py:.1f}")
                else:
                    if spiral_pts:
                        lines.append(f'<polyline points="{" ".join(spiral_pts)}" fill="none" stroke="url(#fiberGlowViolet)" stroke-width="1.2" opacity="0.75" />')
                        spiral_pts = []
            if spiral_pts:
                lines.append(f'<polyline points="{" ".join(spiral_pts)}" fill="none" stroke="url(#fiberGlowViolet)" stroke-width="1.2" opacity="0.75" />')
    lines.append('</g>')

    # 5. Apical Oscular Sieve Plate (Cribrum osculare):
    # Perforated geodesic silica dome cap sealing the top of the basket
    top_cy, top_cx, top_rad = ring_data[0]
    lines.append('<g filter="url(#superGlow)">')
    lines.append(f'<ellipse cx="{top_cx:.1f}" cy="{top_cy:.1f}" rx="{top_rad:.1f}" ry="{top_rad * 0.28:.1f}" fill="none" stroke="#ffffff" stroke-width="2.0" />')
    lines.append('</g>')

    # Geodesic sieve web on top dome
    lines.append('<g opacity="0.9">')
    for rad_frac in [0.25, 0.5, 0.75, 1.0]:
        lines.append(f'<ellipse cx="{top_cx:.1f}" cy="{top_cy:.1f}" rx="{top_rad * rad_frac:.1f}" ry="{top_rad * 0.28 * rad_frac:.1f}" fill="none" stroke="#76e4f7" stroke-width="0.9" />')
    for spoke in range(16):
        th = (spoke / 16.0) * math.pi * 2
        spx = top_cx + math.cos(th) * top_rad
        spy = top_cy + math.sin(th) * top_rad * 0.28
        lines.append(f'<line x1="{top_cx:.1f}" y1="{top_cy:.1f}" x2="{spx:.1f}" y2="{spy:.1f}" stroke="#ffffff" stroke-width="0.9" />')
    lines.append('</g>')

    # 6. Fiber-Optic Refraction Nodes (Nodes where silica beams intersect shine brightly)
    lines.append('<g filter="url(#superGlow)">')
    for step in range(2, num_horizontal_rings, 3):
        cy, cx, rad = ring_data[step]
        for rib_idx in range(0, num_longitudinal_ribs, 3):
            theta = (rib_idx / float(num_longitudinal_ribs)) * math.pi * 2
            sin_t = math.sin(theta)
            if sin_t > 0.3: # Facing viewer
                nx = cx + math.cos(theta) * rad
                ny = cy + sin_t * (rad * 0.22)
                lines.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="2.2" fill="#ffffff" />')
                if random.random() > 0.65:
                    lines.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="5.5" fill="url(#crystalSpikeGlow)" />')
    lines.append('</g>')

    # ==========================================
    # TAXONOMICAL CALLOUT ANNOTATIONS & LABELS
    # ==========================================
    callouts = [
        ("CRIBRUM OSCULARE (APICAL SIEVE DOME)", top_cx, top_cy, top_cx + 260, top_cy - 70),
        ("RETICULUM SILICEUM (HEXACTINE CROSS-BRACED GLASS LATTICE)", sponge_cx + 72, sponge_top_y + 190, sponge_cx + 310, sponge_top_y + 170),
        ("SPONGICOLA VENUSTA (COHABITING SYMBIOTIC SHRIMP PAIR)", shrimp_x1, shrimp_y1, sponge_cx - 330, shrimp_y1 - 30),
        ("FIBRA OPTICA NATURALIS (TOTAL INTERNAL REFLECTION CHANNEL)", sponge_cx - 65, sponge_top_y + 360, sponge_cx - 320, sponge_top_y + 360),
        ("STRIAE SPIRALES (EXTERNAL HELICAL REINFORCEMENT STRUT)", sponge_cx + 60, sponge_top_y + 440, sponge_cx + 300, sponge_top_y + 450),
        ("PROSTALIA BASALIA (ANCHORING GLASS FIBER ROOT BEARD)", sponge_cx + 15, seabed_top_y + 25, sponge_cx + 290, seabed_top_y + 30)
    ]

    for label, ox, oy, lx, ly in callouts:
        lines.append(f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="3.5" fill="#76e4f7" />')
        lines.append(f'<polyline points="{ox:.1f},{oy:.1f} {(ox+lx)*0.5:.1f},{ly:.1f} {lx:.1f},{ly:.1f}" fill="none" stroke="#4a709c" stroke-width="1.0" stroke-dasharray="3,3" />')
        text_anchor = "start" if lx > ox else "end"
        tx_offset = 8 if lx > ox else -8
        lines.append(f'<text x="{lx + tx_offset:.1f}" y="{ly + 3:.1f}" font-family="DejaVu Sans Mono, monospace" font-size="9.5" fill="#90cdf4" text-anchor="{text_anchor}">{label}</text>')

    # Top Telemetry Header Panel
    lines.append('<rect x="40" y="35" width="560" height="95" rx="4" fill="#040b17" stroke="#1d3d63" stroke-width="1.0" opacity="0.9" />')
    lines.append('<text x="60" y="60" font-family="DejaVu Sans Mono, monospace" font-size="12" fill="#2ee6ca" font-weight="bold">OBSERVATORIUM ABYSSALE // ARCHIPELAGO OF SOLITUDE</text>')
    lines.append('<text x="60" y="80" font-family="DejaVu Sans Mono, monospace" font-size="10" fill="#e2e8f0">SPECIMEN NO. 004: EUPLECTELLA ASPERGILLUM (VENUS\' FLOWER BASKET)</text>')
    lines.append('<text x="60" y="98" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="#76e4f7">DEPTH: -6,480m | BIOGENIC SILICA LATTICE | AGE ESTIMATE: ~4,200 YEARS</text>')
    lines.append('<text x="60" y="114" font-family="DejaVu Sans Mono, monospace" font-size="8.5" fill="#a0aec0">EPOCH: NIGHT 004 (DECEMBER 07, 2026) // HADAL GLASS CATHEDRAL</text>')

    # Bottom Right Scale Marker
    lines.append('<g transform="translate(1320, 1110)">')
    lines.append('  <rect x="0" y="0" width="220" height="50" rx="3" fill="#040b17" stroke="#1d3d63" stroke-width="0.8" opacity="0.85" />')
    lines.append('  <line x1="20" y1="26" x2="200" y2="26" stroke="#ffffff" stroke-width="1.5" />')
    lines.append('  <line x1="20" y1="20" x2="20" y2="32" stroke="#ffffff" stroke-width="1.5" />')
    lines.append('  <line x1="200" y1="20" x2="200" y2="32" stroke="#ffffff" stroke-width="1.5" />')
    lines.append('  <line x1="110" y1="22" x2="110" y2="30" stroke="#ffffff" stroke-width="1.0" />')
    lines.append('  <text x="110" y="16" font-family="DejaVu Sans Mono, monospace" font-size="8.5" fill="#e2e8f0" text-anchor="middle">METRIC SCALE: 200 mm</text>')
    lines.append('  <text x="110" y="42" font-family="DejaVu Sans Mono, monospace" font-size="8" fill="#76e4f7" text-anchor="middle">HEXACTINE SPICULE MATRIX</text>')
    lines.append('</g>')

    lines.append('</svg>')

    with open(filename, 'w') as f:
        f.write("\n".join(lines))
    print(f"Generated {filename}")

def render_svg_to_png(svg_path, png_path):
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

def generate_bathymetric_echo_cartography_png(filename="images/bathymetric_echo_cartography.png", width=960, height=960):
    """
    Renders a 960x960 24-bit RGB mathematical binary PNG without external libraries.
    Visualizes an active multibeam bathymetric sonar sounding of the Hadal Trench Chasm:
    - 3D perspective wireframe bathymetry of the Mariana-style tectonic subduction trench
    - Active acoustic sonar chirp beam fan radiating downward from transducer array
    - Acoustic backscatter intensity map (deep indigo abyss to electric cyan ridges)
    - Fault scarps, landslide debris fans, and hydrothermal vent thermal signature returns
    - Depth isolines, distance grid ticks, and technical sonar HUD
    """
    print(f"Synthesizing {filename} ({width}x{height} RGB binary)...")
    random.seed(20261207)

    # Raw RGB byte array
    raw_bytes = bytearray(height * (1 + width * 3))

    # Transducer origin at top center
    tx_x = width * 0.50
    tx_y = 60.0

    # Trench axis at bottom center
    axis_x = width * 0.50

    for y in range(height):
        row_offset = y * (1 + width * 3)
        raw_bytes[row_offset] = 0 # No filter

        # Depth mapping (from -4,000m at y=100 to -11,000m at y=880)
        norm_y = (y - 80) / float(height - 140)

        for x in range(width):
            px_idx = row_offset + 1 + x * 3

            # Default deep abyssal space tone
            r, g, b = 4, 7, 14

            # Top and bottom telemetry border regions
            if y < 75 or y > 895:
                # Dark slate border with faint measurement grid
                r, g, b = 6, 10, 18
                if x % 60 == 0:
                    r, g, b = 18, 28, 44
                raw_bytes[px_idx] = r
                raw_bytes[px_idx + 1] = g
                raw_bytes[px_idx + 2] = b
                continue

            # Distance from sonar transducer
            dx_tx = x - tx_x
            dy_tx = y - tx_y
            dist_tx = math.hypot(dx_tx, dy_tx)
            angle_tx = math.atan2(dx_tx, dy_tx) # 0 is straight down

            # Sonar Fan Beam Coverage: Cone of +/- 58 degrees
            in_sonar_fan = abs(angle_tx) <= (58.0 * math.pi / 180.0)

            # Trench Canyon Topography Model:
            # Distance from trench central axis
            dist_from_axis = abs(x - axis_x)
            norm_dist = dist_from_axis / (width * 0.5) # 0 at axis, 1 at edges

            # Stepped tectonic fault scarps profile:
            # Elevation rises sharply as norm_dist increases
            steps = math.floor(norm_dist * 7.0)
            scarp_step = steps * 0.14
            scarp_ramp = math.pow(norm_dist, 1.8) * 0.65
            terrain_elev = scarp_step + scarp_ramp

            # Micro-roughness and landslide talus fans
            roughness = math.sin(x * 0.08 + y * 0.04) * 0.04 + math.sin(x * 0.18 - y * 0.12) * 0.02

            # Combined canyon depth value at this screen coordinate:
            # We project a 3D floor that slopes down toward the trench nadir
            expected_y = 780 - terrain_elev * 520 + roughness * 40

            is_seabed = y >= expected_y

            # 1. Active Sonar Chirp Wavefronts (Concentric high-frequency spherical acoustic waves)
            chirp_wave = math.sin(dist_tx * 0.14 - 12.0)
            chirp_brightness = 0.0
            if in_sonar_fan and dist_tx > 60:
                chirp_brightness = max(0.0, chirp_wave) * 0.22 * (1.0 - dist_tx / (height * 1.1))

            # Sonar fan boundary lines
            if in_sonar_fan and abs(abs(angle_tx) - (58.0 * math.pi / 180.0)) < 0.008:
                chirp_brightness += 0.45

            # 2. Water Column Radiance inside Sonar Cone
            if in_sonar_fan and not is_seabed:
                # Acoustic volume backscatter from plankton / marine snow
                fan_falloff = 1.0 - (dist_tx / 900.0)
                vol_backscatter = 0.04 * fan_falloff
                r = int(6 + vol_backscatter * 25 + chirp_brightness * 40)
                g = int(14 + vol_backscatter * 65 + chirp_brightness * 120)
                b = int(28 + vol_backscatter * 110 + chirp_brightness * 170)

                # Sonar radial beam guide rays (every 10 degrees)
                deg_ang = angle_tx * 180.0 / math.pi
                if abs(deg_ang % 10.0) < 0.25:
                    r += 8; g += 20; b += 35

            # 3. Seabed Acoustic Backscatter & Bathymetric Contours
            if is_seabed:
                depth_under_seabed = y - expected_y

                # Tectonic fault scarp slopes reflect high acoustic energy directly back to transducer
                slope = abs(x - axis_x) / (width * 0.5)
                backscatter_intensity = math.pow(slope, 1.2) * 0.75 + roughness * 1.2

                # Depth isolines (concentric contour intervals)
                is_contour = (int(expected_y) % 28) in (0, 1)
                is_major_contour = (int(expected_y) % 112) in (0, 1)

                # Acoustic color map:
                # Low backscatter (axis silt): deep teal / midnight blue
                # High backscatter (scarp rocks & basalt cliffs): electric cyan & emerald
                if depth_under_seabed < 3:
                    # Seabed surface horizon
                    if is_major_contour:
                        r, g, b = 240, 255, 255
                    elif is_contour:
                        r, g, b = 46, 230, 202
                    else:
                        r = int(12 + backscatter_intensity * 34)
                        g = int(45 + backscatter_intensity * 185)
                        b = int(75 + backscatter_intensity * 180)
                else:
                    # Sub-bottom stratigraphy / acoustic penetration
                    sub_attenuation = math.exp(-depth_under_seabed * 0.035)
                    # Show sub-bottom sedimentary reflectors
                    sub_reflect = math.sin(depth_under_seabed * 0.35) * 0.5 + 0.5
                    r = int(5 + sub_attenuation * (8 + sub_reflect * 16))
                    g = int(10 + sub_attenuation * (22 + sub_reflect * 45))
                    b = int(20 + sub_attenuation * (38 + sub_reflect * 70))

                # Add acoustic wavefront highlight upon striking seafloor
                if in_sonar_fan:
                    r = min(255, int(r + chirp_brightness * 120))
                    g = min(255, int(g + chirp_brightness * 200))
                    b = min(255, int(b + chirp_brightness * 220))

            # 4. Western Fault Hydrothermal Vent Anomaly Return
            # Located around x=290, y=expected_y near a fault scarp
            vent_dx = x - 300
            vent_dy = y - 560
            v_dist = math.hypot(vent_dx, vent_dy)
            if v_dist < 45:
                v_heat = (1.0 - v_dist / 45.0)
                r = min(255, int(r + v_heat * 220))
                g = min(255, int(g + v_heat * 110))
                b = max(0, int(b - v_heat * 40))

            # 5. Coordinate Graticule & Metric Scale Overlays
            # Horizontal depth graduation lines across chart
            if y % 110 == 0 and 90 < y < 870:
                if x % 12 < 6:
                    r = min(255, r + 45)
                    g = min(255, g + 70)
                    b = min(255, b + 95)

            # Lateral distance soundings (vertical dashed graticules)
            if x % 120 == 0 and 80 < y < 880:
                if y % 12 < 6:
                    r = min(255, r + 45)
                    g = min(255, g + 70)
                    b = min(255, b + 95)

            # Nadir Axis Indicator (dashed cyan line down center of trench)
            if abs(x - axis_x) < 1.2 and 120 < y < 870:
                if y % 16 < 8:
                    r, g, b = 46, 230, 202

            raw_bytes[px_idx] = r
            raw_bytes[px_idx + 1] = g
            raw_bytes[px_idx + 2] = b

    # Encode PNG chunks using struct and zlib
    def chunk(chunk_type, data):
        c_len = struct.pack(">I", len(data))
        c_crc = struct.pack(">I", zlib.crc32(chunk_type + data) & 0xffffffff)
        return c_len + chunk_type + data + c_crc

    png_header = b"\x89PNG\r\n\x1a\n"
    ihdr_data = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    ihdr_chunk = chunk(b"IHDR", ihdr_data)
    idat_chunk = chunk(b"IDAT", zlib.compress(bytes(raw_bytes), level=9))
    iend_chunk = chunk(b"IEND", b"")

    with open(filename, "wb") as f:
        f.write(png_header + ihdr_chunk + idat_chunk + iend_chunk)

    print(f"Synthesized {filename} successfully ({os.path.getsize(filename)} bytes).")

def main():
    ensure_dir("images")
    generate_glass_sponge_svg("images/hexactinellida_glass_cathedral.svg")
    render_svg_to_png("images/hexactinellida_glass_cathedral.svg", "images/hexactinellida_glass_cathedral.png")
    generate_bathymetric_echo_cartography_png("images/bathymetric_echo_cartography.png")
    print("Night 004 artifacts generation completed.")

if __name__ == "__main__":
    main()
