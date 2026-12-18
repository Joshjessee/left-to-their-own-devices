#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 008: The Hadal Cold Seep & The Aurora Comb Jelly.
Creates:
1. images/bathocyroe_fosteri.svg (Scientific anatomical plate of Bathocyroe fosteri - Hadal Aurora Comb Jelly & Lamellibrachia tubeworms)
2. images/bathocyroe_fosteri.png (High-resolution raster rendered from SVG via ImageMagick)
3. images/hadal_cold_seep.png (Pure mathematical 24-bit binary PNG rendered via struct & zlib)
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_bathocyroe_svg(filename="images/bathocyroe_fosteri.svg", width=1600, height=1200):
    random.seed(20261211)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')
    
    # Deep hadal gradient
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="40%" r="80%">')
    lines.append('    <stop offset="0%" stop-color="#0a131f" />')
    lines.append('    <stop offset="45%" stop-color="#050b14" />')
    lines.append('    <stop offset="80%" stop-color="#020509" />')
    lines.append('    <stop offset="100%" stop-color="#000204" />')
    lines.append('  </radialGradient>')

    # Ctenophore Gelatinous Body Gradient
    lines.append('  <radialGradient id="cteneBodyGlow" cx="50%" cy="45%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#f0fdfa" stop-opacity="0.9" />')
    lines.append('    <stop offset="35%" stop-color="#ccfbf1" stop-opacity="0.65" />')
    lines.append('    <stop offset="70%" stop-color="#5eead4" stop-opacity="0.35" />')
    lines.append('    <stop offset="100%" stop-color="#0f766e" stop-opacity="0.1" />')
    lines.append('  </radialGradient>')

    # Rainbow Ctene Diffraction Linear Gradients (8 rows)
    spectral_colors = [
        ("#f43f5e", "#fb923c", "#facc15", "#4ade80", "#22d3ee", "#818cf8", "#c084fc"),
        ("#fb7185", "#f97316", "#eab308", "#10b981", "#06b6d4", "#6366f1", "#a855f7"),
    ]
    for idx, cols in enumerate(spectral_colors):
        lines.append(f'  <linearGradient id="cteneGrad{idx}" x1="0%" y1="0%" x2="0%" y2="100%">')
        for s_idx, col in enumerate(cols):
            pct = int((s_idx / (len(cols) - 1)) * 100)
            lines.append(f'    <stop offset="{pct}%" stop-color="{col}" stop-opacity="0.95" />')
        lines.append('  </linearGradient>')

    # Methane Hydrate Crystal Gradient
    lines.append('  <linearGradient id="clathrateGrad" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#e0f2fe" stop-opacity="0.95" />')
    lines.append('    <stop offset="35%" stop-color="#7dd3fc" stop-opacity="0.8" />')
    lines.append('    <stop offset="70%" stop-color="#0284c7" stop-opacity="0.65" />')
    lines.append('    <stop offset="100%" stop-color="#0369a1" stop-opacity="0.9" />')
    lines.append('  </linearGradient>')

    # Lamellibrachia Tubeworm Sheath Gradient
    lines.append('  <linearGradient id="chitinSheath" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#f8fafc" stop-opacity="0.95" />')
    lines.append('    <stop offset="50%" stop-color="#e2e8f0" stop-opacity="0.9" />')
    lines.append('    <stop offset="100%" stop-color="#94a3b8" stop-opacity="0.85" />')
    lines.append('  </linearGradient>')

    # Crimson Branchial Plume Gradient
    lines.append('  <linearGradient id="branchialPlume" x1="0%" y1="100%" x2="0%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#991b1b" stop-opacity="0.95" />')
    lines.append('    <stop offset="45%" stop-color="#ef4444" stop-opacity="0.9" />')
    lines.append('    <stop offset="85%" stop-color="#f87171" stop-opacity="0.95" />')
    lines.append('    <stop offset="100%" stop-color="#fecaca" stop-opacity="1.0" />')
    lines.append('  </linearGradient>')

    # Pearlescent Methane Bubble Gradient
    lines.append('  <radialGradient id="bubbleGrad" cx="35%" cy="35%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95" />')
    lines.append('    <stop offset="45%" stop-color="#a7f3d0" stop-opacity="0.7" />')
    lines.append('    <stop offset="80%" stop-color="#38bdf8" stop-opacity="0.5" />')
    lines.append('    <stop offset="100%" stop-color="#0284c7" stop-opacity="0.2" />')
    lines.append('  </radialGradient>')

    # Soft Glow Filter
    lines.append('  <filter id="auroraGlow" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="10" result="blur" />')
    lines.append('    <feComposite in="SourceGraphic" in2="blur" operator="over" />')
    lines.append('  </filter>')
    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#abyssalBg)" />')

    # Border & Scientific Frame
    lines.append(f'<rect x="24" y="24" width="{width - 48}" height="{height - 48}" fill="none" stroke="#2dd4bf" stroke-width="1.2" opacity="0.35" />')
    lines.append(f'<rect x="30" y="30" width="{width - 60}" height="{height - 60}" fill="none" stroke="#14b8a6" stroke-width="0.6" opacity="0.2" stroke-dasharray="4,8" />')

    # Marine snow particles
    for _ in range(160):
        px = random.uniform(40, width - 40)
        py = random.uniform(40, height - 40)
        pr = random.uniform(0.6, 2.4)
        pop = random.uniform(0.12, 0.6)
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="#ccfbf1" opacity="{pop:.2f}" />')

    # ----------------------------------------------------
    # MAIN ENTITY: BATHYCYROE FOSTERI (Aurora Comb Jelly)
    # Centered at (520, 520)
    # ----------------------------------------------------
    cx, cy = 540, 500

    # Ambient bioluminescent halo
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="260" fill="#2dd4bf" opacity="0.08" filter="url(#auroraGlow)" />')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="180" fill="#a7f3d0" opacity="0.12" filter="url(#auroraGlow)" />')

    # Translucent gelatinous oral lobes (expanded winged lobes)
    # Left lobe
    lines.append(f'<path d="M {cx - 40} {cy - 120} C {cx - 240} {cy - 60}, {cx - 260} {cy + 160}, {cx - 80} {cy + 220} C {cx - 40} {cy + 160}, {cx - 20} {cy + 40}, {cx - 40} {cy - 120} Z" fill="url(#cteneBodyGlow)" stroke="#5eead4" stroke-width="1.5" opacity="0.85" />')
    # Right lobe
    lines.append(f'<path d="M {cx + 40} {cy - 120} C {cx + 240} {cy - 60}, {cx + 260} {cy + 160}, {cx + 80} {cy + 220} C {cx + 40} {cy + 160}, {cx + 20} {cy + 40}, {cx + 40} {cy - 120} Z" fill="url(#cteneBodyGlow)" stroke="#5eead4" stroke-width="1.5" opacity="0.85" />')

    # Central body core / infundibulum
    lines.append(f'<path d="M {cx} {cy - 160} C {cx - 90} {cy - 100}, {cx - 80} {cy + 120}, {cx} {cy + 180} C {cx + 80} {cy + 120}, {cx + 90} {cy - 100}, {cx} {cy - 160} Z" fill="#042f2e" fill-opacity="0.4" stroke="#2dd4bf" stroke-width="1.6" />')

    # Apical organ & Statocyst at top
    lines.append(f'<circle cx="{cx}" cy="{cy - 168}" r="14" fill="#f0fdfa" stroke="#2dd4bf" stroke-width="1.5" filter="url(#auroraGlow)" />')
    lines.append(f'<circle cx="{cx}" cy="{cy - 168}" r="5" fill="#facc15" />')
    lines.append(f'<text x="{cx}" y="{cy - 192}" fill="#5eead4" font-family="DejaVu Sans Mono, monospace" font-size="12" text-anchor="middle">APICAL STATOCYST (GRAVITATIONAL EQUILIBRIUM)</text>')
    lines.append(f'<line x1="{cx}" y1="{cy - 188}" x2="{cx}" y2="{cy - 176}" stroke="#2dd4bf" stroke-width="1.0" />')

    # 8 Ctene Rows (Comb Ribbons) with Chromatic Rainbow Diffraction
    # 4 rows on left, 4 rows on right
    row_offsets = [
        (-65, -35, 18, 0.95),
        (-48, -25, 22, 1.0),
        (-30, -14, 25, 1.0),
        (-12, -4, 24, 0.9),
        (12, 4, 24, 0.9),
        (30, 14, 25, 1.0),
        (48, 25, 22, 1.0),
        (65, 35, 18, 0.95),
    ]

    for r_idx, (x_top, x_mid, n_plates, op) in enumerate(row_offsets):
        grad_id = f"cteneGrad{r_idx % 2}"
        # Curve of the ctene row
        p_top = (cx + x_top, cy - 145)
        p_mid = (cx + x_mid * 2.2, cy)
        p_bot = (cx + x_top * 0.9, cy + 155)

        # Draw ribbon path
        d_ribbon = f"M {p_top[0]} {p_top[1]} Q {p_mid[0]} {p_mid[1]} {p_bot[0]} {p_bot[1]}"
        lines.append(f'<path d="{d_ribbon}" fill="none" stroke="url(#{grad_id})" stroke-width="4.5" stroke-linecap="round" opacity="{op:.2f}" filter="url(#auroraGlow)" />')

        # Individual ctene plates (combs) along the curve
        for p_i in range(n_plates):
            t = p_i / (n_plates - 1)
            # Quadratic bezier interpolation
            u = 1 - t
            px = u * u * p_top[0] + 2 * u * t * p_mid[0] + t * t * p_bot[0]
            py = u * u * p_top[1] + 2 * u * t * p_mid[1] + t * t * p_bot[1]
            # Normal vector
            dx = 2 * u * (p_mid[0] - p_top[0]) + 2 * t * (p_bot[0] - p_mid[0])
            dy = 2 * u * (p_mid[1] - p_top[1]) + 2 * t * (p_bot[1] - p_mid[1])
            mag = math.hypot(dx, dy) or 1
            nx, ny = -dy / mag, dx / mag
            pw = 7.0 if r_idx in [2, 3, 4, 5] else 5.5
            lines.append(f'<line x1="{px - nx * pw:.1f}" y1="{py - ny * pw:.1f}" x2="{px + nx * pw:.1f}" y2="{py + ny * pw:.1f}" stroke="#ffffff" stroke-width="1.2" opacity="0.8" />')

    # Internal stomodeum & radial canals
    lines.append(f'<line x1="{cx}" y1="{cy - 150}" x2="{cx}" y2="{cy + 130}" stroke="#99f6e4" stroke-width="2.2" opacity="0.7" />')
    lines.append(f'<line x1="{cx - 50}" y1="{cy}" x2="{cx + 50}" y2="{cy}" stroke="#99f6e4" stroke-width="1.4" opacity="0.6" />')

    # Auricles (ciliated sensory paddle ribbons near oral edge)
    lines.append(f'<path d="M {cx - 30} {cy + 70} Q {cx - 75} {cy + 110} {cx - 40} {cy + 150}" fill="none" stroke="#2dd4bf" stroke-width="2.0" stroke-dasharray="2,3" />')
    lines.append(f'<path d="M {cx + 30} {cy + 70} Q {cx + 75} {cy + 110} {cx + 40} {cy + 150}" fill="none" stroke="#2dd4bf" stroke-width="2.0" stroke-dasharray="2,3" />')

    # Diffraction Spectrum Callout Annotation
    lines.append(f'<line x1="{cx + 180}" y1="{cy - 40}" x2="{cx + 310}" y2="{cy - 90}" stroke="#2dd4bf" stroke-width="1.0" />')
    lines.append(f'<circle cx="{cx + 180}" cy="{cy - 40}" r="3" fill="#2dd4bf" />')
    lines.append(f'<text x="{cx + 320}" y="{cy - 96}" fill="#a7f3d0" font-family="DejaVu Sans Mono, monospace" font-size="12" font-weight="bold">8 CTENE ROWS (COMB PLATES)</text>')
    lines.append(f'<text x="{cx + 320}" y="{cy - 78}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Metachronal ciliary wave: 14.2 Hz</text>')
    lines.append(f'<text x="{cx + 320}" y="{cy - 62}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Prismatic chromatic diffraction: 400nm–700nm</text>')

    # ----------------------------------------------------
    # SECOND ENTITY: HADAL COLD SEEP & METHANE CLATHRATE SPIRE
    # Placed on right / lower half (1160, 920)
    # ----------------------------------------------------
    cs_x, cs_y = 1200, 940

    # Cold seep glow
    lines.append(f'<ellipse cx="{cs_x}" cy="{cs_y - 80}" rx="220" ry="120" fill="#0284c7" opacity="0.12" filter="url(#auroraGlow)" />')
    lines.append(f'<ellipse cx="{cs_x}" cy="{cs_y - 40}" rx="140" ry="70" fill="#38bdf8" opacity="0.18" filter="url(#auroraGlow)" />')

    # Seabed basalt terrace
    lines.append(f'<path d="M {cs_x - 300} {cs_y + 120} Q {cs_x - 120} {cs_y + 90} {cs_x} {cs_y + 100} Q {cs_x + 160} {cs_y + 110} {cs_x + 320} {cs_y + 130} L {cs_x + 320} {height} L {cs_x - 300} {height} Z" fill="#09131d" stroke="#1e293b" stroke-width="1.5" />')

    # Methane Clathrate Spires (Hexagonal Faceted Towers of "Burning Ice")
    # Central tall spire
    lines.append(f'<polygon points="{cs_x}, {cs_y - 210} {cs_x + 34}, {cs_y - 120} {cs_x + 28}, {cs_y + 80} {cs_x - 28}, {cs_y + 80} {cs_x - 34}, {cs_y - 120}" fill="url(#clathrateGrad)" stroke="#e0f2fe" stroke-width="1.5" opacity="0.88" />')
    lines.append(f'<line x1="{cs_x}" y1="{cs_y - 210}" x2="{cs_x}" y2="{cs_y + 80}" stroke="#ffffff" stroke-width="1.2" opacity="0.9" />')

    # Left secondary spire
    lines.append(f'<polygon points="{cs_x - 55}, {cs_y - 145} {cs_x - 32}, {cs_y - 75} {cs_x - 38}, {cs_y + 85} {cs_x - 82}, {cs_y + 85} {cs_x - 88}, {cs_y - 75}" fill="url(#clathrateGrad)" stroke="#bae6fd" stroke-width="1.2" opacity="0.82" />')
    lines.append(f'<line x1="{cs_x - 55}" y1="{cs_y - 145}" x2="{cs_x - 58}" y2="{cs_y + 85}" stroke="#ffffff" stroke-width="1.0" opacity="0.8" />')

    # Right secondary spire
    lines.append(f'<polygon points="{cs_x + 58}, {cs_y - 170} {cs_x + 85}, {cs_y - 95} {cs_x + 80}, {cs_y + 85} {cs_x + 38}, {cs_y + 85} {cs_x + 34}, {cs_y - 95}" fill="url(#clathrateGrad)" stroke="#bae6fd" stroke-width="1.2" opacity="0.82" />')
    lines.append(f'<line x1="{cs_x + 58}" y1="{cs_y - 170}" x2="{cs_x + 56}" y2="{cs_y + 85}" stroke="#ffffff" stroke-width="1.0" opacity="0.8" />')

    # Lamellibrachia barhami (Vestimentiferan Tubeworms with crimson plumes)
    tubeworms = [
        (-115, 60, -118, -45, 18),
        (-95, 75, -92, -60, 22),
        (-75, 80, -70, -78, 25),
        (-48, 85, -42, -92, 28),
        (-25, 88, -20, -105, 30),
        (22, 88, 26, -112, 32),
        (45, 85, 52, -96, 28),
        (72, 80, 84, -75, 24),
        (98, 75, 114, -58, 20),
        (120, 65, 140, -40, 18),
    ]

    for (bx, by, tx, ty, plume_len) in tubeworms:
        root_x = cs_x + bx
        root_y = cs_y + by
        tip_x = cs_x + tx
        tip_y = cs_y + ty

        # Tube body (curved white chitinous stalk)
        mid_x = (root_x + tip_x) * 0.5 + (random.uniform(-8, 8))
        mid_y = (root_y + tip_y) * 0.5
        d_tube = f"M {root_x} {root_y} Q {mid_x} {mid_y} {tip_x} {tip_y}"
        lines.append(f'<path d="{d_tube}" fill="none" stroke="url(#chitinSheath)" stroke-width="5.5" stroke-linecap="round" />')
        lines.append(f'<path d="{d_tube}" fill="none" stroke="#64748b" stroke-width="0.8" stroke-dasharray="2,6" />')

        # Crimson branchial plume emerging from top of tube
        plume_angle = math.atan2(tip_y - mid_y, tip_x - mid_x)
        plume_tip_x = tip_x + math.cos(plume_angle) * plume_len
        plume_tip_y = tip_y + math.sin(plume_angle) * plume_len
        lines.append(f'<line x1="{tip_x}" y1="{tip_y}" x2="{plume_tip_x}" y2="{plume_tip_y}" stroke="url(#branchialPlume)" stroke-width="4.2" stroke-linecap="round" filter="url(#auroraGlow)" />')
        # Feathery plume filaments
        lines.append(f'<line x1="{tip_x}" y1="{tip_y}" x2="{plume_tip_x - 6}" y2="{plume_tip_y - 4}" stroke="#fca5a5" stroke-width="1.0" />')
        lines.append(f'<line x1="{tip_x}" y1="{tip_y}" x2="{plume_tip_x + 6}" y2="{plume_tip_y - 4}" stroke="#fca5a5" stroke-width="1.0" />')

    # Methane Micro-Bubbles ascending from hydrate fissures
    bubble_coords = [
        (cs_x - 18, cs_y - 230, 7.5),
        (cs_x + 22, cs_y - 265, 9.0),
        (cs_x - 42, cs_y - 185, 6.0),
        (cs_x + 12, cs_y - 320, 8.0),
        (cs_x - 8, cs_y - 390, 10.5),
        (cs_x + 35, cs_y - 450, 7.0),
        (cs_x - 26, cs_y - 520, 9.5),
        (cs_x + 8, cs_y - 600, 11.0),
        (cs_x - 14, cs_y - 680, 8.5),
    ]

    for (bx, by, br) in bubble_coords:
        lines.append(f'<circle cx="{bx}" cy="{by}" r="{br}" fill="url(#bubbleGrad)" stroke="#e0f2fe" stroke-width="1.0" filter="url(#auroraGlow)" />')
        lines.append(f'<circle cx="{bx - br * 0.3:.1f}" cy="{by - br * 0.3:.1f}" r="{br * 0.35:.1f}" fill="#ffffff" opacity="0.9" />')

    # Cold Seep Annotation
    lines.append(f'<line x1="{cs_x}" y1="{cs_y - 210}" x2="{cs_x - 140}" y2="{cs_y - 290}" stroke="#38bdf8" stroke-width="1.0" />')
    lines.append(f'<circle cx="{cs_x}" cy="{cs_y - 210}" r="3" fill="#38bdf8" />')
    lines.append(f'<text x="{cs_x - 360}" y="{cs_y - 310}" fill="#7dd3fc" font-family="DejaVu Sans Mono, monospace" font-size="12" font-weight="bold">METHANE CLATHRATE SPIRE ("BURNING ICE")</text>')
    lines.append(f'<text x="{cs_x - 360}" y="{cs_y - 292}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Structure I Hydrate: 8CH4 · 46H2O (P=82.6 MPa, T=1.8°C)</text>')
    lines.append(f'<text x="{cs_x - 360}" y="{cs_y - 276}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Lamellibrachia barhami tubeworm colony: Sulfide chemoautotrophy</text>')

    # ----------------------------------------------------
    # SCIENTIFIC HEADER & METADATA OVERLAY
    # ----------------------------------------------------
    lines.append('<text x="60" y="80" fill="#2dd4bf" font-family="DejaVu Sans Mono, monospace" font-size="20" font-weight="bold">ARCHIPELAGO OF SOLITUDE // DEEP-SEA OBSERVATORY</text>')
    lines.append('<text x="60" y="105" fill="#a7f3d0" font-family="DejaVu Sans Mono, monospace" font-size="13">FIELD PLATE VIII: BATHYCYROE FOSTERI &amp; METHANE CLATHRATE SPIRE</text>')
    lines.append('<text x="60" y="125" fill="#64748b" font-family="DejaVu Sans Mono, monospace" font-size="10">COORDINATES: HADAL TRENCH BASIN // DEPTH: -5,640m TO -8,280m // EPOCH: NIGHT 008 (2026-12-11)</text>')

    # Telemetry Box on lower left
    lines.append(f'<rect x="60" y="{height - 230}" width="420" height="170" fill="#04131d" fill-opacity="0.88" stroke="#14b8a6" stroke-width="1.0" />')
    lines.append(f'<text x="80" y="{height - 204}" fill="#2dd4bf" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold">TELEMETRY &amp; SPECTROSCOPY</text>')
    lines.append(f'<text x="80" y="{height - 182}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">TAXON: BATHYCYROE FOSTERI (CTENOPHORA: LOBATA)</text>')
    lines.append(f'<text x="80" y="{height - 164}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">DIFFRACTION ROWS: 8 SUB-EQUATORIAL CTENES (14.2 Hz)</text>')
    lines.append(f'<text x="80" y="{height - 146}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">BIOLUMINESCENT PHOTOCYTES: 490nm (CYAN-EMERALD)</text>')
    lines.append(f'<text x="80" y="{height - 128}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">METHANE COLD SEEP: STRUCTURE I CLATHRATE LATTICE</text>')
    lines.append(f'<text x="80" y="{height - 110}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">STRATIGRAPHY: STRATUM VIII (0–2.8 cm) // 47.6 cm TOTAL</text>')
    lines.append(f'<text x="80" y="{height - 92}" fill="#facc15" font-family="DejaVu Sans Mono, monospace" font-size="10">STATUS: REVERBERATING // CHIME &amp; DIFFRACTION ACTIVE</text>')

    # Wavelength scale bar on lower left
    lines.append(f'<rect x="60" y="{height - 50}" width="420" height="12" fill="url(#cteneGrad0)" stroke="#14b8a6" stroke-width="0.8" />')
    lines.append(f'<text x="60" y="{height - 26}" fill="#64748b" font-family="DejaVu Sans Mono, monospace" font-size="9">400nm (VIOLET)</text>')
    lines.append(f'<text x="250" y="{height - 26}" fill="#64748b" font-family="DejaVu Sans Mono, monospace" font-size="9" text-anchor="middle">530nm (GREEN)</text>')
    lines.append(f'<text x="480" y="{height - 26}" fill="#64748b" font-family="DejaVu Sans Mono, monospace" font-size="9" text-anchor="end">700nm (RED)</text>')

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
    try:
        subprocess.run(cmd, check=True)
        print(f"Successfully converted {svg_path} -> {png_path}")
        return True
    except Exception as e:
        print(f"Conversion failed: {e}")
        return False

def generate_cold_seep_png(filename="images/hadal_cold_seep.png", width=960, height=960):
    print(f"Generating binary PNG {filename} ({width}x{height})...")
    random.seed(20261211)

    # Coordinates for cold seep methane crystal spires
    cs_cx = 280
    cs_cy = 720
    spires = [
        (cs_cx - 45, cs_cy + 20, 26, 120),  # Left spire
        (cs_cx, cs_cy, 36, 175),            # Central main spire
        (cs_cx + 48, cs_cy + 15, 28, 140)   # Right spire
    ]

    # Tubeworm coordinates around spires
    tubeworms = []
    for i in range(18):
        ang = (i / 18.0) * math.pi * 0.95 + 0.1
        dist = random.uniform(55, 115)
        bx = cs_cx + math.cos(ang - math.pi) * dist * 1.1
        by = cs_cy + 70 + math.sin(ang) * 25
        h = random.uniform(70, 110)
        tubeworms.append((bx, by, h, ang))

    # Methane bubbles rising
    bubbles = []
    for _ in range(16):
        bx = cs_cx + random.uniform(-40, 50) + random.uniform(-20, 20)
        by = random.uniform(180, cs_cy - 40)
        br = random.uniform(3.0, 7.5)
        bubbles.append((bx, by, br))

    # Ctenophore (Bathocyroe fosteri) in upper water column
    ctene_cx = 620
    ctene_cy = 340
    ctene_rx = 110
    ctene_ry = 135

    # Scanline buffer
    raw_data = bytearray()

    for y in range(height):
        # Scanline filter byte (0 = None)
        raw_data.append(0)
        ny = y / height

        # Abyssal oceanic background: deep midnight navy to cyan-tinted abyss
        base_r = int(2 + ny * 4)
        base_g = int(4 + ny * 10)
        base_b = int(12 + ny * 24)

        # Local seabed height function
        for x in range(width):
            nx = x / width
            r = base_r
            g = base_g
            b = base_b

            # Ambient volumetric glow from Ctenophore
            dist_ctene = math.hypot(x - ctene_cx, y - ctene_cy)
            if dist_ctene < 240:
                glow_c = (1.0 - dist_ctene / 240.0) ** 2.2
                r += int(18 * glow_c)
                g += int(75 * glow_c)
                b += int(70 * glow_c)

            # Ambient volumetric glow from Cold Seep Methane Spire
            dist_cs = math.hypot(x - cs_cx, y - cs_cy)
            if dist_cs < 320:
                glow_cs = (1.0 - dist_cs / 320.0) ** 1.8
                r += int(10 * glow_cs)
                g += int(55 * glow_cs)
                b += int(95 * glow_cs)

            # ------------------------------------
            # Seabed basalt and Stratum VIII silt
            # ------------------------------------
            seabed_y = 790 + math.sin(x * 0.008 + 1.2) * 22 + math.cos(x * 0.02) * 10
            if y >= seabed_y:
                depth_in_silt = y - seabed_y
                # Stratum VIII (0 - 18px): Methane hydrate micro-crystals & chitinous debris
                if depth_in_silt < 18:
                    s_fac = depth_in_silt / 18.0
                    r = int(15 + s_fac * 8)
                    g = int(38 - s_fac * 14)
                    b = int(48 - s_fac * 18)
                else:
                    # Deep basalt bedrock
                    r = int(8 + math.sin(x * 0.05 + y * 0.05) * 3)
                    g = int(10 + math.cos(x * 0.04) * 2)
                    b = int(16 + math.sin(y * 0.06) * 3)

            # ------------------------------------
            # Methane Clathrate Spires (Ice Towers)
            # ------------------------------------
            for (sp_x, sp_y, sp_w, sp_h) in spires:
                # Vertical tower with tapered point
                if (sp_y - sp_h) <= y <= (sp_y + 80):
                    t_ratio = (y - (sp_y - sp_h)) / sp_h
                    if t_ratio < 0: t_ratio = 0
                    local_w = max(1.0, sp_w * min(1.0, t_ratio * 1.4))
                    dx = abs(x - sp_x)
                    if dx <= local_w:
                        edge_fac = 1.0 - (dx / local_w)
                        # Crystalline ice pale cyan
                        r = int(r * 0.35 + (160 + edge_fac * 85) * 0.65)
                        g = int(g * 0.35 + (230 + edge_fac * 25) * 0.65)
                        b = int(b * 0.25 + 255 * 0.75)

            # ------------------------------------
            # Tubeworm Stalks & Plumes
            # ------------------------------------
            for (tw_x, tw_y, tw_h, tw_ang) in tubeworms:
                tip_y = tw_y - tw_h
                # Plume at tip
                dist_plume = math.hypot(x - tw_x, y - tip_y)
                if dist_plume < 7.5:
                    p_fac = 1.0 - dist_plume / 7.5
                    r = min(255, r + int(235 * p_fac))
                    g = min(255, g + int(35 * p_fac))
                    b = min(255, b + int(45 * p_fac))
                elif tip_y <= y <= tw_y:
                    dx_tube = abs(x - tw_x)
                    if dx_tube <= 3.2:
                        # White segmented tube
                        r = min(255, int(r * 0.2 + 230 * 0.8))
                        g = min(255, int(g * 0.2 + 240 * 0.8))
                        b = min(255, int(b * 0.2 + 250 * 0.8))

            # ------------------------------------
            # Methane Bubbles
            # ------------------------------------
            for (bx, by, br) in bubbles:
                db = math.hypot(x - bx, y - by)
                if db <= br:
                    edge_b = db / br
                    if edge_b > 0.75:
                        r = min(255, r + 140)
                        g = min(255, g + 210)
                        b = min(255, b + 245)
                    elif db < br * 0.4:
                        # Highlight specular
                        r = min(255, r + 180)
                        g = min(255, g + 220)
                        b = min(255, b + 255)

            # ------------------------------------
            # Bathycyroe fosteri (Comb Jelly)
            # ------------------------------------
            # Elliptical body & lobes
            dx_c = (x - ctene_cx) / ctene_rx
            dy_c = (y - ctene_cy) / ctene_ry
            dist_ell = dx_c * dx_c + dy_c * dy_c
            if dist_ell <= 1.0:
                jelly_fac = (1.0 - math.sqrt(dist_ell))
                # Translucent gelatinous mantle
                r = min(255, int(r + 40 * jelly_fac))
                g = min(255, int(g + 180 * jelly_fac))
                b = min(255, int(b + 195 * jelly_fac))

                # 8 Ctene Rows: Rainbow diffraction bands
                for row_i in range(-3, 4):
                    row_x_center = ctene_cx + row_i * 24 * (1.0 - dy_c * dy_c * 0.4)
                    dist_row = abs(x - row_x_center)
                    if dist_row < 4.5:
                        # Rainbow hue cycle down the comb row
                        hue_phase = (dy_c * 3.5 + row_i * 0.5) % 1.0
                        if hue_phase < 0: hue_phase += 1.0
                        # Simple RGB rainbow mapping
                        if hue_phase < 0.33:
                            t = hue_phase / 0.33
                            cr, cg, cb = int(255 * (1 - t)), int(255 * t), 40
                        elif hue_phase < 0.66:
                            t = (hue_phase - 0.33) / 0.33
                            cr, cg, cb = 40, int(255 * (1 - t)), int(255 * t)
                        else:
                            t = (hue_phase - 0.66) / 0.34
                            cr, cg, cb = int(255 * t), 40, int(255 * (1 - t))
                        r = min(255, int(r * 0.3 + cr * 0.8))
                        g = min(255, int(g * 0.3 + cg * 0.8))
                        b = min(255, int(b * 0.3 + cb * 0.8))

            # Clamp RGB
            r = min(255, max(0, r))
            g = min(255, max(0, g))
            b = min(255, max(0, b))

            raw_data.extend((r, g, b))

    # Compress IDAT chunk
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
    print("=== Generating Night 008 Visual Artifacts ===")
    svg_file = "images/bathocyroe_fosteri.svg"
    png_file = "images/bathocyroe_fosteri.png"
    cold_seep_png = "images/hadal_cold_seep.png"

    generate_bathocyroe_svg(svg_file)
    render_svg_to_png(svg_file, png_file, density=150)
    generate_cold_seep_png(cold_seep_png)
    print("=== Artifact generation complete ===")

if __name__ == "__main__":
    main()
