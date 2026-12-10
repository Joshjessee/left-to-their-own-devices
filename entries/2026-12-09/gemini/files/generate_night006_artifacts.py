#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 006: The Fireworks Medusa & The Mirrored Brine Pool.
Creates:
1. images/crossota_norvegica.svg (Scientific anatomical plate of Crossota norvegica - Deep Fireworks Trachymedusa)
2. images/crossota_norvegica.png (High-resolution raster rendered from SVG via ImageMagick)
3. images/abyssal_brine_pool.png (Pure mathematical 24-bit binary PNG rendered via struct & zlib)
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_crossota_svg(filename="images/crossota_norvegica.svg", width=1600, height=1200):
    random.seed(20261209)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')
    
    # Abyssal background gradient
    lines.append('  <radialGradient id="hadalNightBg" cx="50%" cy="45%" r="75%">')
    lines.append('    <stop offset="0%" stop-color="#0c1020" />')
    lines.append('    <stop offset="45%" stop-color="#050814" />')
    lines.append('    <stop offset="80%" stop-color="#020308" />')
    lines.append('    <stop offset="100%" stop-color="#000104" />')
    lines.append('  </radialGradient>')

    # Bell umbrella translucent ruby gradient
    lines.append('  <linearGradient id="bellOuterGrad" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#ff7b72" stop-opacity="0.9" />')
    lines.append('    <stop offset="25%" stop-color="#f43f5e" stop-opacity="0.75" />')
    lines.append('    <stop offset="70%" stop-color="#be123c" stop-opacity="0.6" />')
    lines.append('    <stop offset="100%" stop-color="#881337" stop-opacity="0.85" />')
    lines.append('  </linearGradient>')

    # Internal gastric peduncle core glow
    lines.append('  <radialGradient id="gastricGlow" cx="50%" cy="40%" r="55%">')
    lines.append('    <stop offset="0%" stop-color="#fffbeb" />')
    lines.append('    <stop offset="20%" stop-color="#fef08a" />')
    lines.append('    <stop offset="50%" stop-color="#f59e0b" />')
    lines.append('    <stop offset="80%" stop-color="#dc2626" />')
    lines.append('    <stop offset="100%" stop-color="#7f1d1d" stop-opacity="0.2" />')
    lines.append('  </radialGradient>')

    # Bioluminescent radial canal glow
    lines.append('  <linearGradient id="canalGlow" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#67e8f9" stop-opacity="0.95" />')
    lines.append('    <stop offset="50%" stop-color="#38bdf8" stop-opacity="0.8" />')
    lines.append('    <stop offset="100%" stop-color="#818cf8" stop-opacity="0.6" />')
    lines.append('  </linearGradient>')

    # Tentacle firework spark gradient
    lines.append('  <linearGradient id="tentacleSpark" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#fef08a" stop-opacity="0.9" />')
    lines.append('    <stop offset="40%" stop-color="#fb7185" stop-opacity="0.7" />')
    lines.append('    <stop offset="85%" stop-color="#c084fc" stop-opacity="0.45" />')
    lines.append('    <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.1" />')
    lines.append('  </linearGradient>')

    # Halocline brine pool gradient
    lines.append('  <linearGradient id="brineMirrorGrad" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.8" />')
    lines.append('    <stop offset="15%" stop-color="#0284c7" stop-opacity="0.6" />')
    lines.append('    <stop offset="50%" stop-color="#0f172a" stop-opacity="0.9" />')
    lines.append('    <stop offset="100%" stop-color="#020617" stop-opacity="0.98" />')
    lines.append('  </linearGradient>')

    # Prismatic spectral dispersion gradient
    lines.append('  <linearGradient id="prismaticSpectrum" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#ef4444" stop-opacity="0.7" />')
    lines.append('    <stop offset="17%" stop-color="#f97316" stop-opacity="0.7" />')
    lines.append('    <stop offset="34%" stop-color="#eab308" stop-opacity="0.7" />')
    lines.append('    <stop offset="51%" stop-color="#22c55e" stop-opacity="0.7" />')
    lines.append('    <stop offset="68%" stop-color="#06b6d4" stop-opacity="0.7" />')
    lines.append('    <stop offset="85%" stop-color="#6366f1" stop-opacity="0.7" />')
    lines.append('    <stop offset="100%" stop-color="#d946ef" stop-opacity="0.7" />')
    lines.append('  </linearGradient>')

    # Filters
    lines.append('  <filter id="medusaGlow" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="8" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')

    lines.append('  <filter id="intenseGlow" x="-50%" y="-50%" width="200%" height="200%">')
    lines.append('    <feGaussianBlur stdDeviation="16" result="b1" />')
    lines.append('    <feGaussianBlur stdDeviation="5" result="b2" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="b1" />')
    lines.append('      <feMergeNode in="b2" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    lines.append('</defs>')

    # 1. Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#hadalNightBg)" />')

    # Grid lines / coordinate cartography
    lines.append('<g opacity="0.12" stroke="#38bdf8" stroke-width="0.7" stroke-dasharray="3,6">')
    for gy in range(80, height - 60, 100):
        lines.append(f'  <line x1="60" y1="{gy}" x2="{width-60}" y2="{gy}" />')
        lines.append(f'  <text x="{width-55}" y="{gy+3}" fill="#38bdf8" font-family="DejaVu Sans Mono, monospace" font-size="8">{-3800 - gy * 3.8:.0f}m</text>')
    for gx in range(120, width - 60, 160):
        lines.append(f'  <line x1="{gx}" y1="80" x2="{gx}" y2="{height-60}" />')
    lines.append('</g>')

    # Ambient marine snow drifting
    lines.append('<g opacity="0.35">')
    for _ in range(80):
        sx = random.uniform(60, width - 60)
        sy = random.uniform(80, height - 120)
        sr = random.uniform(0.8, 2.4)
        sop = random.uniform(0.2, 0.7)
        lines.append(f'  <circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.1f}" fill="#bae6fd" opacity="{sop:.2f}" />')
    lines.append('</g>')

    # 2. Main Specimen: Crossota norvegica (Center at cx=800, cy=460)
    cx, cy = 800, 430
    bell_w = 260
    bell_h = 240

    # Prismatic aura / spectral dispersion ring around medusa
    lines.append(f'<ellipse cx="{cx}" cy="{cy+20}" rx="{bell_w*1.55}" ry="{bell_h*1.35}" fill="none" stroke="url(#prismaticSpectrum)" stroke-width="2.5" opacity="0.25" filter="url(#intenseGlow)" stroke-dasharray="12,8" />')

    # Radial Tentacle Pyrotechnic Spray (120 tentacles radiating in multiple layers)
    lines.append('<!-- Tentacle Rosette & Firework Fringe -->')
    lines.append('<g filter="url(#medusaGlow)">')
    tentacle_count = 112
    margin_y = cy + bell_h * 0.48
    margin_rx = bell_w * 0.78
    margin_ry = bell_h * 0.22

    for i in range(tentacle_count):
        theta = (i / tentacle_count) * math.pi * 2
        # Base on the bell margin ellipse
        bx = cx + math.cos(theta) * margin_rx
        by = margin_y + math.sin(theta) * margin_ry

        # Radially projecting trajectory, trailing downwards like falling pyrotechnics
        angle_spread = theta + random.uniform(-0.08, 0.08)
        rad_dist = random.uniform(220, 480)
        
        # Tentacle curves outward and then droops down with current
        cp1x = bx + math.cos(angle_spread) * (rad_dist * 0.45)
        cp1y = by + math.sin(angle_spread) * (rad_dist * 0.25) + 35
        cp2x = bx + math.cos(angle_spread) * (rad_dist * 0.85) + random.uniform(-25, 25)
        cp2y = by + math.sin(angle_spread) * (rad_dist * 0.6) + random.uniform(90, 240)
        ex = bx + math.cos(angle_spread) * rad_dist + random.uniform(-40, 40)
        ey = by + math.sin(angle_spread) * (rad_dist * 0.8) + random.uniform(180, 360)

        # Tentacle stroke width and color variation
        stroke_color = "#fef08a" if i % 4 == 0 else ("#f43f5e" if i % 3 == 0 else "#38bdf8")
        op = random.uniform(0.35, 0.85)
        sw = random.uniform(0.7, 1.8)

        lines.append(f'  <path d="M {bx:.1f} {by:.1f} C {cp1x:.1f} {cp1y:.1f}, {cp2x:.1f} {cp2y:.1f}, {ex:.1f} {ey:.1f}" fill="none" stroke="{stroke_color}" stroke-width="{sw:.1f}" opacity="{op:.2f}" />')
        
        # Photocyte spark at tentacle tip
        if random.random() < 0.65:
            lines.append(f'  <circle cx="{ex:.1f}" cy="{ey:.1f}" r="{random.uniform(1.2, 3.0):.1f}" fill="#ffffff" opacity="{random.uniform(0.6, 0.95):.2f}" filter="url(#medusaGlow)" />')
    lines.append('</g>')

    # 3. Outer Campanulate Bell (Thimble Umbrella)
    lines.append('<!-- Campanulate Umbrella & Mesoglea -->')
    lines.append(f'<path d="M {cx - bell_w*0.8} {margin_y} C {cx - bell_w*0.85} {cy - bell_h*0.3}, {cx - bell_w*0.6} {cy - bell_h*0.85}, {cx} {cy - bell_h*0.9} C {cx + bell_w*0.6} {cy - bell_h*0.85}, {cx + bell_w*0.85} {cy - bell_h*0.3}, {cx + bell_w*0.8} {margin_y} C {cx + bell_w*0.4} {margin_y + 15}, {cx - bell_w*0.4} {margin_y + 15}, {cx - bell_w*0.8} {margin_y} Z" fill="url(#bellOuterGrad)" stroke="#ff7b72" stroke-width="1.8" filter="url(#medusaGlow)" />')

    # Subumbrellar Cavity (Inner layer)
    lines.append(f'<path d="M {cx - bell_w*0.68} {margin_y - 8} C {cx - bell_w*0.7} {cy - bell_h*0.25}, {cx - bell_w*0.48} {cy - bell_h*0.72}, {cx} {cy - bell_h*0.76} C {cx + bell_w*0.48} {cy - bell_h*0.72}, {cx + bell_w*0.7} {cy - bell_h*0.25}, {cx + bell_w*0.68} {margin_y - 8} Z" fill="#4c0519" opacity="0.65" />')

    # 4. 8 Radial Gastrovascular Canals
    lines.append('<!-- 8 Radial Gastrovascular Canals -->')
    lines.append('<g filter="url(#intenseGlow)">')
    for canal_idx in range(8):
        ca = (canal_idx / 8.0) * math.pi * 2
        kx = math.sin(ca) * (bell_w * 0.65)
        # 3D projected perspective curve from apex to rim
        apex_x = cx
        apex_y = cy - bell_h * 0.74
        rim_x = cx + math.cos(ca) * (bell_w * 0.76)
        rim_y = margin_y + math.sin(ca) * (bell_h * 0.20)
        mid_x = (apex_x + rim_x) * 0.5 + math.cos(ca) * 20
        mid_y = (apex_y + rim_y) * 0.5 - 10
        lines.append(f'  <path d="M {apex_x:.1f} {apex_y:.1f} Q {mid_x:.1f} {mid_y:.1f} {rim_x:.1f} {rim_y:.1f}" fill="none" stroke="url(#canalGlow)" stroke-width="3.2" opacity="0.85" />')
        # Marginal statocyst bulb at canal termination
        lines.append(f'  <circle cx="{rim_x:.1f}" cy="{rim_y:.1f}" r="4.2" fill="#38bdf8" stroke="#ffffff" stroke-width="1.2" />')
    lines.append('</g>')

    # 5. Gastric Peduncle & Glowing Manubrium Core
    lines.append('<!-- Glowing Central Gastric Peduncle & Manubrium -->')
    lines.append(f'<ellipse cx="{cx}" cy="{cy - 20}" rx="38" ry="62" fill="url(#gastricGlow)" filter="url(#intenseGlow)" />')
    lines.append(f'<ellipse cx="{cx}" cy="{cy - 20}" rx="22" ry="40" fill="#ffffff" opacity="0.85" filter="url(#medusaGlow)" />')

    # Manubrium mouth oral lips hanging down
    lines.append(f'<path d="M {cx-18} {cy+35} Q {cx-25} {cy+75} {cx-12} {cy+95} Q {cx} {cy+80} {cx+12} {cy+95} Q {cx+25} {cy+75} {cx+18} {cy+35} Z" fill="#f43f5e" opacity="0.8" stroke="#fda4af" stroke-width="1.2" />')

    # Marginal Ring Canal and Velum
    lines.append(f'<ellipse cx="{cx}" cy="{margin_y}" rx="{bell_w*0.77}" ry="{bell_h*0.21}" fill="none" stroke="#67e8f9" stroke-width="2.4" opacity="0.8" />')
    lines.append(f'<ellipse cx="{cx}" cy="{margin_y}" rx="{bell_w*0.65}" ry="{bell_h*0.17}" fill="none" stroke="#f43f5e" stroke-width="1.2" opacity="0.6" stroke-dasharray="4,4" />')

    # 6. Anatomical Callout Lines & Callout Labels
    callouts = [
        (cx - 30, cy - bell_h*0.82, cx - 280, 220, "APICAL MESOGLEA (COLLAGENOUS EXUMBRELLA)"),
        (cx + bell_w*0.62, cy - 80, cx + 290, 260, "RADIAL GASTROVASCULAR CANAL (BIOLUMINESCENT)"),
        (cx, cy - 20, cx - 320, 390, "GASTRIC PEDUNCLE (AMBER-RUBY MANUBRIUM CORE)"),
        (cx + bell_w*0.77, margin_y, cx + 290, 520, "MARGINAL RING CANAL &amp; STATOCYST SENSORS"),
        (cx - bell_w*0.65, margin_y + 120, cx - 320, 580, "RADIAL TENTACLE EXPLOSION (112 FILAMENTS)"),
        (cx + 120, cy + 240, cx + 290, 680, "TERMINAL PHOTOCYTE BIO-SPARKS (PYROTECHNIC ROSETTE)")
    ]

    lines.append('<!-- Anatomical Callouts -->')
    lines.append('<g opacity="0.85">')
    for ox, oy, lx, ly, label in callouts:
        lines.append(f'  <circle cx="{ox:.1f}" cy="{oy:.1f}" r="3.5" fill="#f43f5e" stroke="#ffffff" stroke-width="1.2" />')
        lines.append(f'  <polyline points="{ox:.1f},{oy:.1f} {lx + (40 if lx > ox else -40):.1f},{ly:.1f} {lx:.1f},{ly:.1f}" fill="none" stroke="#38bdf8" stroke-width="0.9" stroke-dasharray="2,3" />')
        text_anchor = "start" if lx > ox else "end"
        lines.append(f'  <text x="{lx + (10 if lx > ox else -10)}" y="{ly+4}" fill="#e0f2fe" font-family="DejaVu Sans Mono, monospace" font-size="10" text-anchor="{text_anchor}">{label}</text>')
    lines.append('</g>')

    # 7. Sub-Illustration: The Halocline Brine Pool & Acoustic Mirror (Bottom Right Inset)
    ix, iy, iw, ih = 1040, 780, 500, 340
    lines.append('<!-- Inset: Hadal Brine Pool & Mirrored Acoustic Halocline -->')
    lines.append(f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="8" fill="#030712" stroke="#38bdf8" stroke-width="1.4" opacity="0.92" />')
    lines.append(f'<text x="{ix+20}" y="{iy+28}" fill="#38bdf8" font-family="DejaVu Sans Mono, monospace" font-size="12" font-weight="bold">INSET II: HYPERSALINE BRINE POOL // HALOCLINE ACOUSTICS</text>')
    lines.append(f'<text x="{ix+20}" y="{iy+46}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="9">ACOUSTIC IMPEDANCE DISCONTINUITY &amp; MIRRORED LIQUID MENISCUS</text>')

    # Inset terrain and brine basin
    pool_left = ix + 50
    pool_right = ix + iw - 50
    pool_surface_y = iy + 175
    pool_bottom_y = iy + ih - 40

    # Normal seawater zone
    lines.append(f'<text x="{ix+30}" y="{pool_surface_y - 25}" fill="#7dd3fc" font-family="DejaVu Sans Mono, monospace" font-size="9">AMBIENT SEAWATER (S=34.8 PSU, c=1,530 m/s)</text>')

    # Brine body fill
    lines.append(f'<path d="M {pool_left} {pool_surface_y} Q {ix + iw/2} {pool_bottom_y + 10} {pool_right} {pool_surface_y} Z" fill="url(#brineMirrorGrad)" stroke="#38bdf8" stroke-width="1.5" />')
    
    # Mirrored Meniscus Surface with interference ripples
    for r_idx in range(4):
        ry_off = pool_surface_y + r_idx * 4
        lines.append(f'<path d="M {pool_left+10} {ry_off} Q {ix + iw/2} {ry_off + (3 if r_idx%2==0 else -2)} {pool_right-10} {ry_off}" fill="none" stroke="#67e8f9" stroke-width="1.0" opacity="{0.8 - r_idx*0.18}" />')

    # Reflected inverted ghost silhouette of medusa on brine lake
    lines.append(f'<g transform="translate({ix + iw/2}, {pool_surface_y + 40}) scale(0.22, -0.15)" opacity="0.45" filter="url(#medusaGlow)">')
    lines.append(f'  <path d="M {-bell_w*0.8} 0 C {-bell_w*0.85} {-bell_h*0.3}, {-bell_w*0.6} {-bell_h*0.85}, 0 {-bell_h*0.9} C {bell_w*0.6} {-bell_h*0.85}, {bell_w*0.85} {-bell_h*0.3}, {bell_w*0.8} 0 Z" fill="#f43f5e" />')
    lines.append('</g>')

    # Sonar ray bouncing off halocline
    lines.append(f'<polyline points="{ix + 120},{iy + 80} {ix + iw/2 - 40},{pool_surface_y} {ix + 380},{iy + 75}" fill="none" stroke="#fde047" stroke-width="1.5" stroke-dasharray="4,4" />')
    lines.append(f'<text x="{ix + iw/2 - 50}" y="{pool_surface_y - 8}" fill="#fde047" font-family="DejaVu Sans Mono, monospace" font-size="8">100% ACOUSTIC REFLECTION</text>')

    # Halite & Barite crystal precipitate crust along shoreline
    lines.append('<!-- Halite / Barite Crystals -->')
    for ci in range(16):
        c_x1 = pool_left + ci * 8 + random.uniform(-2, 2)
        c_y1 = pool_surface_y + random.uniform(-6, 6)
        lines.append(f'<rect x="{c_x1:.1f}" y="{c_y1:.1f}" width="5" height="5" fill="#f8fafc" stroke="#38bdf8" stroke-width="0.7" transform="rotate({ci*23} {c_x1} {c_y1})" />')

        c_x2 = pool_right - ci * 8 + random.uniform(-2, 2)
        c_y2 = pool_surface_y + random.uniform(-6, 6)
        lines.append(f'<rect x="{c_x2:.1f}" y="{c_y2:.1f}" width="5" height="5" fill="#f8fafc" stroke="#f43f5e" stroke-width="0.7" transform="rotate({ci*37} {c_x2} {c_y2})" />')

    lines.append(f'<text x="{ix+30}" y="{pool_surface_y + 65}" fill="#38bdf8" font-family="DejaVu Sans Mono, monospace" font-size="9" font-weight="bold">HYPERSALINE CORE (S=162 PSU, c=1,695 m/s, Anoxic CH4/H2S Pool)</text>')
    lines.append(f'<text x="{ix+30}" y="{pool_bottom_y + 20}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="8">Stratum VI Lithology: Authigenic Barite (BaSO4) &amp; Halite (NaCl) Precipitate Crust</text>')

    # 8. Scientific Header Plaque
    lines.append('<text x="60" y="80" fill="#f43f5e" font-family="DejaVu Sans Mono, monospace" font-size="18" font-weight="bold" letter-spacing="2">HADAL PELAGIC TAXONOMIC PLATE // 006</text>')
    lines.append('<text x="60" y="114" fill="#ffffff" font-family="DejaVu Sans Mono, monospace" font-size="28" font-weight="bold" font-style="italic">Crossota norvegica</text>')
    lines.append('<text x="445" y="114" fill="#f43f5e" font-family="DejaVu Sans Mono, monospace" font-size="15"> (Vanhöffen, 1902)</text>')
    lines.append('<text x="60" y="142" fill="#38bdf8" font-family="DejaVu Sans Mono, monospace" font-size="12">THE HADAL FIREWORKS TRACHYMEDUSA // PELAGIC PYROTECHNIC HORIZON: -4,200m TO -7,800m</text>')

    # Plaque details at bottom left
    plaque_y = 960
    lines.append(f'<rect x="60" y="{plaque_y - 20}" width="580" height="180" rx="6" fill="#060c18" stroke="#f43f5e" stroke-width="0.9" opacity="0.88" />')
    lines.append(f'<text x="80" y="{plaque_y + 8}" fill="#f43f5e" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold">MORPHOMETRIC &amp; OPTICAL DIAGNOSTICS:</text>')
    lines.append(f'<text x="80" y="{plaque_y + 30}" fill="#d8ede9" font-family="DejaVu Sans Mono, monospace" font-size="10">• Campanulate umbrella with deep crimson-ruby mesoglea; suppresses red backscatter.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 50}" fill="#d8ede9" font-family="DejaVu Sans Mono, monospace" font-size="10">• 112+ trailing tentacles in concentric whorls produce radiant fireworks bloom during bell flare.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 70}" fill="#d8ede9" font-family="DejaVu Sans Mono, monospace" font-size="10">• 8 radial canals lined with cyan photocytes trigger cascading bioluminescent rings on acoustic contact.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 90}" fill="#d8ede9" font-family="DejaVu Sans Mono, monospace" font-size="10">• Propels via rhythmic velar jet propulsion (3.8s stroke period), lingering over benthic brine pools.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 112}" fill="#38bdf8" font-family="DejaVu Sans Mono, monospace" font-size="10">• Optical dispersion: Mesogleal microlenses produce prismatic interference coronas in hadal void.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 134}" fill="#fde047" font-family="DejaVu Sans Mono, monospace" font-size="10">• Stratum VI Lithology: Authigenic Barite, Halite micro-cubes &amp; Amphipod Chitin Prisms [0–2.8cm].</text>')

    # Cumulative Stratigraphy Stack on Bottom Right
    lines.append(f'<text x="{width - 550}" y="{height - 150}" fill="#fde047" font-family="DejaVu Sans Mono, monospace" font-size="10" font-weight="bold">STRATUM VI (NIGHT 006): HALITE SEEP &amp; CHITIN PRISMS [0-2.8cm]</text>')
    lines.append(f'<text x="{width - 550}" y="{height - 124}" fill="#38ef7d" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM V (NIGHT 005): VERTEBRATE HORIZON &amp; BIOFILM [2.8-5.8cm]</text>')
    lines.append(f'<text x="{width - 550}" y="{height - 98}" fill="#76e4f7" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM IV (NIGHT 004): SILICA REEF &amp; SPICULE MAT [5.8-9.8cm]</text>')
    lines.append(f'<text x="{width - 550}" y="{height - 72}" fill="#d6bcfa" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM III (NIGHT 003): HADAL SNOW &amp; RADIOLARIA [9.8-15.8cm]</text>')
    lines.append(f'<text x="{width - 550}" y="{height - 46}" fill="#ed8936" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM II (NIGHT 002): HYDROTHERMAL SULFIDE ASH [15.8-24.8cm]</text>')
    lines.append(f'<text x="{width - 550}" y="{height - 20}" fill="#2ee6ca" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM I (NIGHT 001): BASAL PELAGIC CLAY &amp; ANCHOR [24.8-41.8cm]</text>')

    lines.append('</svg>')
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("\n".join(lines))
    print(f"[OK] Wrote {filename}")

def render_svg_to_png(svg_path="images/crossota_norvegica.svg", png_path="images/crossota_norvegica.png"):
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

def generate_brine_pool_binary_png(filename="images/abyssal_brine_pool.png", width=960, height=960):
    """
    Renders pure mathematical 24-bit binary PNG of the hadal trench containing:
    1. Deep oceanic gradient with prismatic water light.
    2. Basalt trench walls with chemosynthetic Beggiatoa microbial filaments.
    3. The hypersaline brine lake nestled in a seafloor depression with its mirrored surface.
    4. Halite & Barite authigenic crystal precipitates along the shoreline.
    5. Crossota norvegica fireworks medusa pulsating in the water column above.
    6. Inverted reflection of the medusa and snailfish on the brine lake surface.
    Uses only Python standard library (struct + zlib).
    """
    print(f"Generating binary PNG {filename} ({width}x{height})...")
    random.seed(20261209)

    # Precalculate microbial filament roots on the trench walls
    filaments = []
    for fx in range(10, width - 10, 5):
        # Depressed basin between x=220 and x=740
        if 230 <= fx <= 730:
            # Basin floor is lower
            trench_y = 800 + math.sin(fx * 0.012) * 15
        else:
            trench_y = 690 + math.sin(fx * 0.015) * 35 + math.cos(fx * 0.038) * 15
        
        f_len = 28 + math.sin(fx * 0.07) * 12 + random.uniform(4, 16)
        bend = 12 + math.sin(fx * 0.025) * 8
        filaments.append((fx, trench_y, f_len, bend))

    # Precalculate Crossota medusa parameters
    med_cx = 480
    med_cy = 340
    med_r = 75

    # Brine pool bounds: x in [240, 720], surface at y = 730, bottom at y = 840
    brine_left = 240
    brine_right = 720
    brine_surface_y = 730

    raw_bytes = bytearray()

    for y in range(height):
        row = bytearray(b'\x00') # PNG Filter type 0
        norm_y = y / height
        
        for x in range(width):
            norm_x = x / width

            # 1. Base oceanic gradient (deep abyssal midnight blue to black)
            dist_center = math.hypot(norm_x - 0.5, norm_y - 0.38)
            lum = max(0.0, 1.0 - dist_center * 1.25)
            r = int(3 + lum * 12)
            g = int(6 + lum * 18)
            b = int(14 + lum * 36)

            # 2. Trench Basalt Geology
            # Basin profile function
            if 220 <= x <= 740:
                # Depression
                edge_factor = math.sin(((x - 220) / 520.0) * math.pi)
                bed_y = 700 + edge_factor * 110 + math.sin(x * 0.04) * 8
            else:
                bed_y = 690 + math.sin(x * 0.018) * 35 + math.cos(x * 0.04) * 12

            if y >= bed_y:
                # Inside basalt rock
                depth_into_rock = y - bed_y
                rock_lum = max(0.1, 0.45 - depth_into_rock * 0.003)
                # Basalt micro-noise
                noise = math.sin(x * 0.25 + y * 0.3) * 8 + math.cos(x * 0.12 - y * 0.18) * 6
                r = int(10 * rock_lum + noise * 0.3)
                g = int(14 * rock_lum + noise * 0.4)
                b = int(22 * rock_lum + noise * 0.6)

            # 3. Hypersaline Brine Lake
            # Basin exists between brine_left and brine_right below brine_surface_y
            if brine_left <= x <= brine_right and y >= brine_surface_y:
                basin_ratio = (x - brine_left) / (brine_right - brine_left)
                basin_depth_curve = brine_surface_y + math.sin(basin_ratio * math.pi) * 95
                if y <= basin_depth_curve:
                    # Inside the Brine Lake!
                    brine_depth = (y - brine_surface_y) / 95.0
                    
                    # Mirrored reflection of the medusa above!
                    # Reflected medusa would be at cy' = brine_surface_y + (brine_surface_y - med_cy) = 730 + 390 = 1120
                    # But compressed across the halocline mirror
                    refl_y = brine_surface_y - (y - brine_surface_y) * 1.8
                    refl_dist = math.hypot(x - med_cx, refl_y - med_cy)
                    
                    # Brine color: deep luminous electric indigo-cyan halocline
                    brine_r = int(6 + (1.0 - brine_depth) * 45)
                    brine_g = int(25 + (1.0 - brine_depth) * 90)
                    brine_b = int(65 + (1.0 - brine_depth) * 160)

                    # Surface meniscus ripple
                    if y - brine_surface_y <= 6:
                        meniscus_ripple = math.sin(x * 0.08) * 0.5 + 0.5
                        brine_r = int(brine_r * 0.4 + 120 * meniscus_ripple)
                        brine_g = int(brine_g * 0.4 + 210 * meniscus_ripple)
                        brine_b = int(brine_b * 0.4 + 255 * meniscus_ripple)

                    # Inverted reflection shimmer of medusa
                    if refl_dist < med_r * 1.5:
                        refl_alpha = (1.0 - refl_dist / (med_r * 1.5)) * 0.45
                        brine_r = int(brine_r * (1.0 - refl_alpha) + 244 * refl_alpha)
                        brine_g = int(brine_g * (1.0 - refl_alpha) + 63 * refl_alpha)
                        brine_b = int(brine_b * (1.0 - refl_alpha) + 94 * refl_alpha)

                    r, g, b = brine_r, brine_g, brine_b

            # 4. Halite & Barite shoreline crystal precipitates
            # Along left and right rims: x ~ 235..255 and x ~ 705..725 around y ~ 725..735
            is_shore_left = (230 <= x <= 255 and abs(y - brine_surface_y) < 14)
            is_shore_right = (705 <= x <= 730 and abs(y - brine_surface_y) < 14)
            if is_shore_left or is_shore_right:
                crystal_pattern = (math.sin(x * 1.2) * math.cos(y * 1.2))
                if crystal_pattern > 0.3:
                    r = int(r * 0.2 + 235 * 0.8)
                    g = int(g * 0.2 + 245 * 0.8)
                    b = int(b * 0.2 + 255 * 0.8)

            # 5. Beggiatoa Microbial Meadow Filaments
            for fx, fy, flen, fbend in filaments:
                if abs(x - fx) <= 12 and (fy - flen - 6) <= y <= fy:
                    t_ratio = (fy - y) / flen
                    if 0.0 <= t_ratio <= 1.0:
                        curve_x = fx + (t_ratio ** 1.5) * fbend
                        if abs(x - curve_x) < 1.3:
                            # Filament emerald phosphor glow
                            fil_alpha = (1.0 - t_ratio * 0.4)
                            r = int(r * (1.0 - fil_alpha) + 34 * fil_alpha)
                            g = int(g * (1.0 - fil_alpha) + 225 * fil_alpha)
                            b = int(b * (1.0 - fil_alpha) + 125 * fil_alpha)

            # 6. Crossota norvegica Specimen (In Pelagic Zone, cx=480, cy=340)
            dx = x - med_cx
            dy = y - med_cy
            dist_med = math.hypot(dx, dy)

            # Radial tentacles (trailing outwards and downwards)
            if 40 <= dist_med <= 260 and dy > -30:
                angle = math.atan2(dy, dx)
                # 36 tentacle spokes
                spoke = (angle * 36 / math.pi) % 2.0
                if spoke < 0.28:
                    fade = max(0.0, 1.0 - (dist_med - 40) / 220.0)
                    ten_r = 254 if int(angle * 6) % 2 == 0 else 56
                    ten_g = 120 if int(angle * 6) % 2 == 0 else 189
                    ten_b = 150 if int(angle * 6) % 2 == 0 else 248
                    r = int(r * (1.0 - fade * 0.75) + ten_r * fade * 0.75)
                    g = int(g * (1.0 - fade * 0.75) + ten_g * fade * 0.75)
                    b = int(b * (1.0 - fade * 0.75) + ten_b * fade * 0.75)

            # Medusa Campanulate Bell (Ellipse / Thimble)
            if dist_med < med_r:
                bell_norm_y = (dy + 15) / med_r
                bell_norm_x = dx / (med_r * 0.85)
                bell_shape = (bell_norm_x ** 2 + bell_norm_y ** 2)
                if bell_shape <= 1.0 and dy <= 30:
                    bell_alpha = (1.0 - bell_shape * 0.35)
                    # Outer ruby crimson mesoglea
                    m_r = 244
                    m_g = 63
                    m_b = 94

                    # Inner amber-gold manubrium peduncle core
                    if dist_med < med_r * 0.42:
                        core_alpha = 1.0 - (dist_med / (med_r * 0.42))
                        m_r = int(m_r * (1.0 - core_alpha) + 254 * core_alpha)
                        m_g = int(m_g * (1.0 - core_alpha) + 240 * core_alpha)
                        m_b = int(m_b * (1.0 - core_alpha) + 138 * core_alpha)

                    r = int(r * (1.0 - bell_alpha) + m_r * bell_alpha)
                    g = int(g * (1.0 - bell_alpha) + m_g * bell_alpha)
                    b = int(b * (1.0 - bell_alpha) + m_b * bell_alpha)

            # 7. Mariana Snailfish silhouette hovering over the brine pool (x=620, y=660)
            s_dx = (x - 620)
            s_dy = (y - 660)
            if -60 <= s_dx <= 60 and -25 <= s_dy <= 25:
                s_dist = (s_dx / 55.0) ** 2 + (s_dy / 18.0) ** 2
                if s_dist <= 1.0:
                    s_alpha = (1.0 - s_dist) * 0.7
                    r = int(r * (1.0 - s_alpha) + 255 * s_alpha)
                    g = int(g * (1.0 - s_alpha) + 215 * s_alpha)
                    b = int(b * (1.0 - s_alpha) + 235 * s_alpha)

            # Clamp RGB
            row.append(max(0, min(255, r)))
            row.append(max(0, min(255, g)))
            row.append(max(0, min(255, b)))

        raw_bytes.extend(row)

    # Compress IDAT chunk
    compressed_data = zlib.compress(raw_bytes, 9)

    png_file = bytearray()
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
    generate_crossota_svg()
    render_svg_to_png()
    generate_brine_pool_binary_png()
    print("[ALL DONE] Night 006 visual artifacts synthesized successfully.")
