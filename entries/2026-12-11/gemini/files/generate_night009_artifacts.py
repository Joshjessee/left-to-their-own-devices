#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 009: The Gossamer Filtration Palace & The Benthic Sentinel.
Creates:
1. images/bathochordaeus_stygius.svg (Scientific anatomical plate of Bathochordaeus stygius - Giant Gossamer Larvacean & Bathypterois grallator - Tripod Fish)
2. images/bathochordaeus_stygius.png (High-resolution raster rendered from SVG via ImageMagick)
3. images/hadal_tripod_sentinel.png (Pure mathematical 24-bit binary PNG rendered via struct & zlib)
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_larvacean_and_tripod_svg(filename="images/bathochordaeus_stygius.svg", width=1600, height=1200):
    random.seed(20261212)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')
    
    # Deep hadal gradient
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="40%" r="80%">')
    lines.append('    <stop offset="0%" stop-color="#09111c" />')
    lines.append('    <stop offset="45%" stop-color="#040912" />')
    lines.append('    <stop offset="80%" stop-color="#020408" />')
    lines.append('    <stop offset="100%" stop-color="#000103" />')
    lines.append('  </radialGradient>')

    # Outer Gossamer House Halo
    lines.append('  <radialGradient id="gossamerHouseGlow" cx="48%" cy="42%" r="60%">')
    lines.append('    <stop offset="0%" stop-color="#cffafe" stop-opacity="0.22" />')
    lines.append('    <stop offset="40%" stop-color="#38bdf8" stop-opacity="0.14" />')
    lines.append('    <stop offset="75%" stop-color="#818cf8" stop-opacity="0.08" />')
    lines.append('    <stop offset="100%" stop-color="#0f172a" stop-opacity="0.0" />')
    lines.append('  </radialGradient>')

    # Inner Filter Conical Funnel Gradient
    lines.append('  <linearGradient id="innerFilterGrad" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#f0fdf4" stop-opacity="0.75" />')
    lines.append('    <stop offset="35%" stop-color="#67e8f9" stop-opacity="0.55" />')
    lines.append('    <stop offset="70%" stop-color="#a855f7" stop-opacity="0.4" />')
    lines.append('    <stop offset="100%" stop-color="#3b82f6" stop-opacity="0.2" />')
    lines.append('  </linearGradient>')

    # Larvacean Body Gradient (Amber-Rose animal within)
    lines.append('  <radialGradient id="larvaceanBodyGrad" cx="35%" cy="35%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#fecdd3" stop-opacity="0.98" />')
    lines.append('    <stop offset="45%" stop-color="#fb7185" stop-opacity="0.9" />')
    lines.append('    <stop offset="85%" stop-color="#e11d48" stop-opacity="0.85" />')
    lines.append('    <stop offset="100%" stop-color="#9f1239" stop-opacity="0.7" />')
    lines.append('  </radialGradient>')

    # Larvacean Muscular Tail
    lines.append('  <linearGradient id="tailGrad" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#fda4af" stop-opacity="0.9" />')
    lines.append('    <stop offset="50%" stop-color="#f43f5e" stop-opacity="0.7" />')
    lines.append('    <stop offset="100%" stop-color="#be123c" stop-opacity="0.3" />')
    lines.append('  </linearGradient>')

    # Tripod Fish Metallic Skin Gradient
    lines.append('  <linearGradient id="tripodBodyGrad" x1="0%" y1="0%" x2="100%" y2="50%">')
    lines.append('    <stop offset="0%" stop-color="#f1f5f9" stop-opacity="0.95" />')
    lines.append('    <stop offset="30%" stop-color="#cbd5e1" stop-opacity="0.9" />')
    lines.append('    <stop offset="65%" stop-color="#64748b" stop-opacity="0.85" />')
    lines.append('    <stop offset="100%" stop-color="#334155" stop-opacity="0.8" />')
    lines.append('  </linearGradient>')

    # Tripod Stilt Ray Gradient
    lines.append('  <linearGradient id="stiltGrad" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#f8fafc" stop-opacity="0.9" />')
    lines.append('    <stop offset="50%" stop-color="#94a3b8" stop-opacity="0.85" />')
    lines.append('    <stop offset="100%" stop-color="#475569" stop-opacity="0.75" />')
    lines.append('  </linearGradient>')

    # Pectoral Antenna Sensory Glow
    lines.append('  <linearGradient id="antennaGrad" x1="0%" y1="100%" x2="0%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.9" />')
    lines.append('    <stop offset="60%" stop-color="#7dd3fc" stop-opacity="0.95" />')
    lines.append('    <stop offset="100%" stop-color="#ffffff" stop-opacity="1.0" />')
    lines.append('  </linearGradient>')

    # Glow filters
    lines.append('  <filter id="etherealGlow" x="-25%" y="-25%" width="150%" height="150%">')
    lines.append('    <feGaussianBlur stdDeviation="8" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')

    lines.append('  <filter id="subtleGlow" x="-20%" y="-20%" width="140%" height="140%">')
    lines.append('    <feGaussianBlur stdDeviation="3.5" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    lines.append('</defs>')

    # 1. Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#abyssalBg)" />')

    # Deep water subtle bathymetric isolines
    lines.append('<g opacity="0.08" stroke="#38bdf8" stroke-width="0.7" fill="none">')
    for y_step in range(100, height, 110):
        d_iso = f"M 0 {y_step} "
        for x_step in range(0, width + 100, 150):
            y_noise = math.sin(x_step * 0.003 + y_step * 0.01) * 35 + math.cos(x_step * 0.007) * 20
            d_iso += f"L {x_step} {y_step + y_noise:.1f} "
        lines.append(f'  <path d="{d_iso}" />')
    lines.append('</g>')

    # Floating marine snow motes
    lines.append('<g opacity="0.45">')
    for _ in range(160):
        sx = random.uniform(20, width - 20)
        sy = random.uniform(40, height - 80)
        sr = random.uniform(0.6, 2.4)
        sop = random.uniform(0.2, 0.75)
        lines.append(f'  <circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.1f}" fill="#bae6fd" opacity="{sop:.2f}" />')
    lines.append('</g>')

    # ----------------------------------------------------
    # PRIMARY ENTITY 1: THE GIANT GOSSAMER LARVACEAN
    # Bathochordaeus stygius & Ephemeral Filtration Palace
    # Centered at (520, 420)
    # ----------------------------------------------------
    lx, ly = 520, 420

    # House outer volumetric glow
    lines.append(f'<ellipse cx="{lx}" cy="{ly}" rx="320" ry="240" fill="url(#gossamerHouseGlow)" />')

    # Outer Filtration House (The Domus) - Bilateral Gossamer Envelope
    lines.append(f'<ellipse cx="{lx}" cy="{ly}" rx="290" ry="210" fill="none" stroke="#7dd3fc" stroke-width="1.8" stroke-dasharray="14,6" opacity="0.65" filter="url(#etherealGlow)" />')
    lines.append(f'<ellipse cx="{lx}" cy="{ly}" rx="280" ry="200" fill="none" stroke="#38bdf8" stroke-width="0.9" opacity="0.45" />')

    # Bilateral Incurrent Mesh Inlet Screens (Excludes macro-particles)
    # Left inlet grid
    lines.append('<g opacity="0.55" stroke="#67e8f9" stroke-width="0.8">')
    for gx in range(lx - 240, lx - 110, 16):
        lines.append(f'  <line x1="{gx}" y1="{ly - 110}" x2="{gx + 20}" y2="{ly + 110}" stroke-dasharray="3,2" />')
    for gy in range(ly - 110, ly + 110, 16):
        lines.append(f'  <line x1="{lx - 240}" y1="{gy}" x2="{lx - 100}" y2="{gy + 10}" stroke-dasharray="3,2" />')
    lines.append('</g>')

    # Right inlet grid
    lines.append('<g opacity="0.55" stroke="#67e8f9" stroke-width="0.8">')
    for gx in range(lx + 100, lx + 230, 16):
        lines.append(f'  <line x1="{gx}" y1="{ly - 110}" x2="{gx - 20}" y2="{ly + 110}" stroke-dasharray="3,2" />')
    for gy in range(ly - 110, ly + 110, 16):
        lines.append(f'  <line x1="{lx + 100}" y1="{gy}" x2="{lx + 240}" y2="{gy + 10}" stroke-dasharray="3,2" />')
    lines.append('</g>')

    # Hydrodynamic Flow Streamlines (water entering inlets and passing inward)
    lines.append('<g opacity="0.4" stroke="#a5f3fc" stroke-width="1.2" fill="none">')
    lines.append(f'  <path d="M {lx - 340} {ly - 70} Q {lx - 220} {ly - 40} {lx - 80} {ly - 10}" marker-end="url(#arrow)" />')
    lines.append(f'  <path d="M {lx - 330} {ly + 70} Q {lx - 210} {ly + 40} {lx - 80} {ly + 10}" />')
    lines.append(f'  <path d="M {lx + 340} {ly - 70} Q {lx + 220} {ly - 40} {lx + 80} {ly - 10}" />')
    lines.append(f'  <path d="M {lx + 330} {ly + 70} Q {lx + 210} {ly + 40} {lx + 80} {ly + 10}" />')
    lines.append('</g>')

    # Inner Food-Concentrating Filter Funnel (Teardrop micro-filter)
    d_inner = f"M {lx} {ly - 140} C {lx + 110} {ly - 90} {lx + 90} {ly + 90} {lx} {ly + 130} C {lx - 90} {ly + 90} {lx - 110} {ly - 90} {lx} {ly - 140} Z"
    lines.append(f'<path d="{d_inner}" fill="url(#innerFilterGrad)" stroke="#c084fc" stroke-width="1.6" opacity="0.7" filter="url(#subtleGlow)" />')

    # Internal micro-mesh ribs inside food trap
    lines.append('<g opacity="0.5" stroke="#e9d5ff" stroke-width="0.8">')
    for r_offset in range(-70, 75, 20):
        lines.append(f'  <path d="M {lx + r_offset * 0.8} {ly - 110} Q {lx + r_offset} {ly} {lx + r_offset * 0.5} {ly + 100}" fill="none" />')
    lines.append('</g>')

    # Larvacean Escape Chamber & Tail Pump Chamber
    lines.append(f'<ellipse cx="{lx}" cy="{ly + 10}" rx="65" ry="45" fill="none" stroke="#f472b6" stroke-width="1.2" stroke-dasharray="4,3" opacity="0.6" />')

    # The Organism Itself: Bathochordaeus stygius
    # Body trunk (anterior, amber-rose)
    trunk_x, trunk_y = lx - 20, ly - 8
    lines.append(f'<ellipse cx="{trunk_x}" cy="{trunk_y}" rx="24" ry="16" fill="url(#larvaceanBodyGrad)" filter="url(#subtleGlow)" />')
    # Pharyngeal slits / branchial stigmata
    lines.append(f'<circle cx="{trunk_x - 8}" cy="{trunk_y - 2}" r="3" fill="#ffffff" opacity="0.9" />')
    lines.append(f'<circle cx="{trunk_x}" cy="{trunk_y - 2}" r="3" fill="#ffffff" opacity="0.9" />')
    lines.append(f'<circle cx="{trunk_x + 8}" cy="{trunk_y - 2}" r="3" fill="#ffffff" opacity="0.9" />')

    # Undulating muscular tail (sinusoidal tail beat driving pump mechanism)
    d_tail = f"M {trunk_x + 18} {trunk_y + 2} "
    d_tail += f"C {trunk_x + 60} {trunk_y - 32} {trunk_x + 90} {trunk_y + 36} {trunk_x + 135} {trunk_y - 12} "
    d_tail += f"C {trunk_x + 165} {trunk_y - 42} {trunk_x + 195} {trunk_y + 24} {trunk_x + 230} {trunk_y - 4} "
    d_tail += f"L {trunk_x + 232} {trunk_y + 4} "
    d_tail += f"C {trunk_x + 195} {trunk_y + 34} {trunk_x + 165} {trunk_y - 32} {trunk_x + 135} {trunk_y - 2} "
    d_tail += f"C {trunk_x + 90} {trunk_y + 46} {trunk_x + 60} {trunk_y - 22} {trunk_x + 18} {trunk_y + 10} Z"
    lines.append(f'<path d="{d_tail}" fill="url(#tailGrad)" stroke="#fb7185" stroke-width="1.2" opacity="0.85" filter="url(#subtleGlow)" />')
    # Notochord along tail
    lines.append(f'<path d="M {trunk_x + 20} {trunk_y + 6} C {trunk_x + 60} {trunk_y - 27} {trunk_x + 90} {trunk_y + 41} {trunk_x + 135} {trunk_y - 7} C {trunk_x + 165} {trunk_y - 37} {trunk_x + 195} {trunk_y + 29} {trunk_x + 230} {trunk_y}" fill="none" stroke="#fff1f2" stroke-width="1.4" opacity="0.9" />')

    # Trapped organic carbon & marine snow inside the food funnel
    for _ in range(35):
        cx = lx + random.gauss(0, 32)
        cy = ly + random.gauss(15, 45)
        lines.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{random.uniform(1.0, 2.4):.1f}" fill="#38bdf8" opacity="{random.uniform(0.6, 0.95):.2f}" />')

    # Descending "Carbon Sinker" (Discarded house laden with carbon, descending like a comet)
    sinker_x, sinker_y = lx + 360, ly + 220
    lines.append(f'<ellipse cx="{sinker_x}" cy="{sinker_y}" rx="85" ry="60" fill="none" stroke="#38bdf8" stroke-width="1.2" stroke-dasharray="6,4" opacity="0.4" />')
    lines.append(f'<ellipse cx="{sinker_x}" cy="{sinker_y}" rx="70" ry="45" fill="#0284c7" opacity="0.1" />')
    # Trapped carbon pellets in sinker
    for _ in range(22):
        scx = sinker_x + random.gauss(0, 35)
        scy = sinker_y + random.gauss(0, 20)
        lines.append(f'<circle cx="{scx:.1f}" cy="{scy:.1f}" r="{random.uniform(1.2, 3.0):.1f}" fill="#7dd3fc" opacity="{random.uniform(0.5, 0.85):.2f}" />')
    # Downward sinking vector
    lines.append(f'<line x1="{sinker_x}" y1="{sinker_y + 55}" x2="{sinker_x}" y2="{sinker_y + 115}" stroke="#38bdf8" stroke-width="1.4" stroke-dasharray="4,4" opacity="0.7" />')
    lines.append(f'<text x="{sinker_x + 12}" y="{sinker_y + 90}" fill="#7dd3fc" font-family="DejaVu Sans Mono, monospace" font-size="10">CARBON SINKER FLUX (42.6 mg C/m²/day)</text>')

    # Anatomical Callout Labels for Larvacean
    lines.append(f'<line x1="{lx - 220}" y1="{ly - 160}" x2="{lx - 280}" y2="{ly - 210}" stroke="#38bdf8" stroke-width="1.0" />')
    lines.append(f'<circle cx="{lx - 220}" cy="{ly - 160}" r="3" fill="#38bdf8" />')
    lines.append(f'<text x="{lx - 490}" y="{ly - 225}" fill="#7dd3fc" font-family="DejaVu Sans Mono, monospace" font-size="12" font-weight="bold">OUTER GOSSAMER DOMUS (0.8–1.2m)</text>')
    lines.append(f'<text x="{lx - 490}" y="{ly - 208}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Bilateral coarse inlet mesh screens</text>')
    lines.append(f'<text x="{lx - 490}" y="{ly - 192}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Excludes oversized debris &amp; siphonophores</text>')

    lines.append(f'<line x1="{lx}" y1="{ly - 130}" x2="{lx + 60}" y2="{ly - 230}" stroke="#c084fc" stroke-width="1.0" />')
    lines.append(f'<circle cx="{lx}" cy="{ly - 130}" r="3" fill="#c084fc" />')
    lines.append(f'<text x="{lx + 70}" y="{ly - 235}" fill="#d8b4fe" font-family="DejaVu Sans Mono, monospace" font-size="12" font-weight="bold">INNER FOOD-CONCENTRATING FILTER</text>')
    lines.append(f'<text x="{lx + 70}" y="{ly - 218}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">0.2µm aperture ultrafine cellulose mesh</text>')
    lines.append(f'<text x="{lx + 70}" y="{ly - 202}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Concentrates marine snow directly to pharynx</text>')

    lines.append(f'<line x1="{trunk_x + 120}" y1="{ly + 25}" x2="{trunk_x + 190}" y2="{ly + 90}" stroke="#fb7185" stroke-width="1.0" />')
    lines.append(f'<circle cx="{trunk_x + 120}" cy="{ly + 25}" r="3" fill="#fb7185" />')
    lines.append(f'<text x="{trunk_x + 200}" y="{ly + 90}" fill="#fda4af" font-family="DejaVu Sans Mono, monospace" font-size="12" font-weight="bold">MUSCULAR TAIL PUMP (2.4 Hz)</text>')
    lines.append(f'<text x="{trunk_x + 200}" y="{ly + 106}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Notochord-driven sinusoidal displacement</text>')
    lines.append(f'<text x="{trunk_x + 200}" y="{ly + 122}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Generates continuous hydro-filtration pressure</text>')

    # ----------------------------------------------------
    # PRIMARY ENTITY 2: THE ABYSSAL TRIPOD FISH
    # Bathypterois grallator - "The Sentinel of the Deep Current"
    # Perched on hadal sediment at (1180, 940)
    # ----------------------------------------------------
    tx, ty = 1180, 890

    # Benthic sediment terrace with Stratum IX silt
    seabed_y = 1040
    lines.append(f'<path d="M {tx - 400} {seabed_y - 20} Q {tx - 180} {seabed_y - 45} {tx} {seabed_y - 30} Q {tx + 180} {seabed_y - 15} {tx + 400} {seabed_y - 35} L {tx + 400} {height} L {tx - 400} {height} Z" fill="#0b1320" stroke="#1e293b" stroke-width="1.6" />')

    # Stratum IX core highlight band (0 - 3.2 cm)
    lines.append(f'<path d="M {tx - 400} {seabed_y - 20} Q {tx - 180} {seabed_y - 45} {tx} {seabed_y - 30} Q {tx + 180} {seabed_y - 15} {tx + 400} {seabed_y - 35} L {tx + 400} {seabed_y} L {tx - 400} {seabed_y} Z" fill="#38bdf8" opacity="0.12" />')

    # Benthic boundary layer current vectors flowing left-to-right (facing upstream)
    lines.append('<g opacity="0.45" stroke="#38bdf8" stroke-width="1.0" fill="none">')
    for cy_off in range(-90, 10, 25):
        cy_pos = seabed_y + cy_off
        lines.append(f'  <path d="M {tx - 320} {cy_pos} Q {tx - 100} {cy_pos - 6} {tx + 150} {cy_pos + 4} L {tx + 320} {cy_pos - 2}" stroke-dasharray="8,6" />')
    lines.append('</g>')

    # The Three Stilt Rays of Bathypterois grallator
    # 1. Left pelvic fin stilt ray (extends downward to sediment)
    p1_foot_x, p1_foot_y = tx - 90, seabed_y - 35
    lines.append(f'<path d="M {tx - 45} {ty + 18} Q {tx - 65} {ty + 85} {p1_foot_x} {p1_foot_y}" fill="none" stroke="url(#stiltGrad)" stroke-width="3.2" stroke-linecap="round" filter="url(#subtleGlow)" />')
    # Point of contact depression in silt
    lines.append(f'<ellipse cx="{p1_foot_x}" cy="{p1_foot_y}" rx="9" ry="3.5" fill="#38bdf8" opacity="0.5" />')

    # 2. Right pelvic fin stilt ray
    p2_foot_x, p2_foot_y = tx - 25, seabed_y - 28
    lines.append(f'<path d="M {tx - 35} {ty + 20} Q {tx - 30} {ty + 85} {p2_foot_x} {p2_foot_y}" fill="none" stroke="url(#stiltGrad)" stroke-width="3.0" stroke-linecap="round" filter="url(#subtleGlow)" />')
    lines.append(f'<ellipse cx="{p2_foot_x}" cy="{p2_foot_y}" rx="8" ry="3.0" fill="#38bdf8" opacity="0.5" />')

    # 3. Caudal fin ventral stilt ray (tail stilt)
    p3_foot_x, p3_foot_y = tx + 155, seabed_y - 32
    lines.append(f'<path d="M {tx + 115} {ty + 10} Q {tx + 135} {ty + 80} {p3_foot_x} {p3_foot_y}" fill="none" stroke="url(#stiltGrad)" stroke-width="3.2" stroke-linecap="round" filter="url(#subtleGlow)" />')
    lines.append(f'<ellipse cx="{p3_foot_x}" cy="{p3_foot_y}" rx="9" ry="3.5" fill="#38bdf8" opacity="0.5" />')

    # Fish Body: Slender, streamlined, held horizontally 38cm above mud
    # Facing left (upstream into current)
    d_body = f"M {tx - 110} {ty + 5} "
    d_body += f"C {tx - 95} {ty - 16} {tx - 50} {ty - 22} {tx + 10} {ty - 20} "
    d_body += f"C {tx + 65} {ty - 16} {tx + 100} {ty - 8} {tx + 120} {ty} "
    d_body += f"C {tx + 100} {ty + 8} {tx + 65} {ty + 16} {tx + 10} {ty + 18} "
    d_body += f"C {tx - 50} {ty + 20} {tx - 95} {ty + 16} {tx - 110} {ty + 5} Z"
    lines.append(f'<path d="{d_body}" fill="url(#tripodBodyGrad)" stroke="#cbd5e1" stroke-width="1.4" filter="url(#subtleGlow)" />')

    # Lateral line with mechanoreceptor pores
    lines.append(f'<path d="M {tx - 85} {ty - 1} C {tx - 30} {ty - 3} {tx + 40} {ty - 2} {tx + 110} {ty}" fill="none" stroke="#38bdf8" stroke-width="1.2" stroke-dasharray="4,3" opacity="0.8" />')

    # Head and Mouth (subterminal mouth, facing into current)
    lines.append(f'<path d="M {tx - 110} {ty + 5} Q {tx - 120} {ty + 7} {tx - 98} {ty + 14}" fill="none" stroke="#94a3b8" stroke-width="1.4" />')
    # Reduced vestigial eye (tiny pinhead, non-functional in hadal dark)
    lines.append(f'<circle cx="{tx - 96}" cy="{tx - 96 + ty - tx - 6}" r="1.8" fill="#475569" stroke="#94a3b8" stroke-width="0.7" />')

    # Opercular gill flap
    lines.append(f'<path d="M {tx - 70} {ty - 12} Q {tx - 64} {ty} {tx - 70} {ty + 12}" fill="none" stroke="#94a3b8" stroke-width="1.2" opacity="0.7" />')

    # Dorsal fin
    lines.append(f'<path d="M {tx - 10} {ty - 20} L {tx + 15} {ty - 42} L {tx + 30} {ty - 19} Z" fill="#64748b" opacity="0.7" />')

    # Caudal fin dorsal lobe (upper tail fin)
    lines.append(f'<path d="M {tx + 118} {ty} L {tx + 148} {ty - 25} L {tx + 132} {ty + 4} Z" fill="#64748b" opacity="0.7" />')

    # Enormously Elongated Pectoral Fin Rays (Sensory Radar Antennae / Acoustic Lyre)
    # Directed forward and upward over the head into the oncoming current
    # Ray 1 (primary upper antenna)
    d_ant1 = f"M {tx - 65} {ty - 8} Q {tx - 95} {ty - 65} {tx - 165} {ty - 125} Q {tx - 215} {ty - 170} {tx - 235} {ty - 195}"
    lines.append(f'<path d="{d_ant1}" fill="none" stroke="url(#antennaGrad)" stroke-width="2.2" stroke-linecap="round" filter="url(#etherealGlow)" />')
    # Ray 2 (secondary curved antenna)
    d_ant2 = f"M {tx - 63} {ty - 6} Q {tx - 85} {ty - 55} {tx - 145} {ty - 110} Q {tx - 195} {ty - 150} {tx - 210} {ty - 172}"
    lines.append(f'<path d="{d_ant2}" fill="none" stroke="url(#antennaGrad)" stroke-width="1.8" stroke-linecap="round" filter="url(#subtleGlow)" />')
    # Vibrational mechanoreceptor nodes on antenna tips
    lines.append(f'<circle cx="{tx - 235}" cy="{ty - 195}" r="3.5" fill="#ffffff" filter="url(#etherealGlow)" />')
    lines.append(f'<circle cx="{tx - 210}" cy="{ty - 172}" r="2.8" fill="#7dd3fc" filter="url(#subtleGlow)" />')

    # Tactile vibration ripple rings radiating from antenna tips
    lines.append('<g opacity="0.6" stroke="#38bdf8" stroke-width="0.8" fill="none">')
    for r_rip in [8, 16, 26, 38]:
        lines.append(f'  <circle cx="{tx - 235}" cy="{ty - 195}" r="{r_rip}" stroke-dasharray="3,3" />')
    lines.append('</g>')

    # Anatomical Callout Labels for Tripod Fish
    lines.append(f'<line x1="{tx - 235}" y1="{ty - 195}" x2="{tx - 310}" y2="{ty - 240}" stroke="#38bdf8" stroke-width="1.0" />')
    lines.append(f'<circle cx="{tx - 235}" cy="{ty - 195}" r="3" fill="#38bdf8" />')
    lines.append(f'<text x="{tx - 490}" y="{ty - 250}" fill="#7dd3fc" font-family="DejaVu Sans Mono, monospace" font-size="12" font-weight="bold">PECTORAL RADAR ANTENNAE (28cm)</text>')
    lines.append(f'<text x="{tx - 490}" y="{ty - 233}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Elongated sensory rays arched forward into current</text>')
    lines.append(f'<text x="{tx - 490}" y="{ty - 217}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Detects micro-eddies &amp; copepod vibrations (42 Hz)</text>')

    lines.append(f'<line x1="{p1_foot_x + 10}" y1="{ty + 50}" x2="{p1_foot_x - 70}" y2="{ty + 75}" stroke="#cbd5e1" stroke-width="1.0" />')
    lines.append(f'<circle cx="{p1_foot_x + 10}" cy="{ty + 50}" r="3" fill="#cbd5e1" />')
    lines.append(f'<text x="{p1_foot_x - 240}" y="{ty + 75}" fill="#e2e8f0" font-family="DejaVu Sans Mono, monospace" font-size="12" font-weight="bold">PELVIC STILT RAYS (1.0m)</text>')
    lines.append(f'<text x="{p1_foot_x - 240}" y="{ty + 91}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Elevates body 38cm above benthic boundary</text>')
    lines.append(f'<text x="{p1_foot_x - 240}" y="{ty + 107}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Exploits unimpeded abyssal current flow</text>')

    lines.append(f'<line x1="{p3_foot_x - 20}" y1="{ty + 65}" x2="{p3_foot_x + 40}" y2="{ty + 105}" stroke="#cbd5e1" stroke-width="1.0" />')
    lines.append(f'<circle cx="{p3_foot_x - 20}" cy="{ty + 65}" r="3" fill="#cbd5e1" />')
    lines.append(f'<text x="{p3_foot_x + 50}" y="{ty + 105}" fill="#e2e8f0" font-family="DejaVu Sans Mono, monospace" font-size="12" font-weight="bold">CAUDAL STILT PODIUM</text>')
    lines.append(f'<text x="{p3_foot_x + 50}" y="{ty + 121}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Ventral tail ray forming third tripod contact</text>')
    lines.append(f'<text x="{p3_foot_x + 50}" y="{ty + 137}" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="10">Dynamic stability in ±0.45 knot benthic swell</text>')

    # ----------------------------------------------------
    # HEADER, TAXONOMIC TITLE & METADATA BORDER
    # ----------------------------------------------------
    # Frame border
    lines.append(f'<rect x="24" y="24" width="{width - 48}" height="{height - 48}" fill="none" stroke="#1e293b" stroke-width="1.5" />')
    lines.append(f'<rect x="28" y="28" width="{width - 56}" height="{height - 56}" fill="none" stroke="#0f172a" stroke-width="1.0" />')

    # Title header
    lines.append('<text x="48" y="68" fill="#38bdf8" font-family="DejaVu Sans Mono, monospace" font-size="20" font-weight="bold">DEEP OCEAN ATLAS // EXPEDITION NIGHT 009</text>')
    lines.append('<text x="48" y="92" fill="#94a3b8" font-family="DejaVu Sans Mono, monospace" font-size="12">PELAGIC TAXA: BATHOCHORDAEUS STYGIUS (GIANT GOSSAMER LARVACEAN) // BENTHIC TAXA: BATHYPTEROIS GRALLATOR (TRIPOD FISH)</text>')
    lines.append('<text x="48" y="110" fill="#64748b" font-family="DejaVu Sans Mono, monospace" font-size="10">HADAL HABITATS: PELAGIC CARBON FLUX FILTER (-6,240m) &amp; BENTHIC SEDIMENT STILT TERRACE (-8,340m) // PACIFIC ABYSS</text>')

    # Footer Metadata
    lines.append(f'<text x="48" y="{height - 46}" fill="#64748b" font-family="DejaVu Sans Mono, monospace" font-size="10">PRESSURE: 83.4 MPa // AMBIENT TEMP: 1.6°C // SEDIMENT CORE STRATUM IX: 50.8 cm TOTAL // AUDIO RES: 180Hz–932Hz</text>')
    lines.append(f'<text x="{width - 380}" y="{height - 46}" fill="#38bdf8" font-family="DejaVu Sans Mono, monospace" font-size="10" text-anchor="end">THE ARCHIPELAGO OF SOLITUDE // DECEMBER 12, 2026</text>')

    lines.append('</svg>')

    content = '\n'.join(lines)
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
    print(f"Rendering {svg_path} -> {png_path}...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error rendering SVG to PNG: {res.stderr}")
    else:
        print(f"Successfully rendered {png_path} ({os.path.getsize(png_path)} bytes)")

def generate_tripod_sentinel_png(filename="images/hadal_tripod_sentinel.png", width=960, height=960):
    """
    Pure Python mathematical TrueColor 24-bit PNG raycaster.
    No PIL / external graphics libraries required.
    Synthesizes the Hadal Tripod Fish on its three stilts atop Stratum IX sediment,
    underneath the ethereal glowing gossamer palace of Bathochordaeus stygius.
    """
    print(f"Synthesizing pure mathematical 24-bit PNG: {filename} ({width}x{height})...")
    random.seed(20261212)

    # Larvacean palace coordinates in 960x960 canvas
    lx, ly = 360, 290
    l_outer_rx, l_outer_ry = 170, 125
    l_inner_rx, l_inner_ry = 65, 80

    # Tripod fish coordinates in 960x960 canvas
    tx, ty = 660, 700
    stilt_len = 145
    p1_foot = (tx - 65, ty + stilt_len)
    p2_foot = (tx - 18, ty + stilt_len + 8)
    p3_foot = (tx + 105, ty + stilt_len - 4)

    # Precompute marine snow particles
    snow = []
    for _ in range(180):
        snow.append((
            random.uniform(10, width - 10),
            random.uniform(10, height - 10),
            random.uniform(0.8, 2.5),
            random.uniform(0.3, 0.9)
        ))

    # Precompute descending carbon sinker particles
    sinker_center = (lx + 230, ly + 140)
    sinker_particles = []
    for _ in range(30):
        sinker_particles.append((
            sinker_center[0] + random.gauss(0, 32),
            sinker_center[1] + random.gauss(0, 20),
            random.uniform(1.2, 3.2),
            random.uniform(0.4, 0.85)
        ))

    raw_data = bytearray()

    for y in range(height):
        # Filter byte for PNG scanline (0 = None)
        raw_data.append(0)

        # Base abyssal water gradient
        depth_ratio = y / height
        base_r = int(2 + depth_ratio * 4)
        base_g = int(5 + depth_ratio * 8)
        base_b = int(14 + depth_ratio * 12)

        for x in range(width):
            r = base_r
            g = base_g
            b = base_b

            # ----------------------------------------------------
            # 1. Volumetric Pelagic Glow: Gossamer Larvacean House
            # ----------------------------------------------------
            dx_l = (x - lx) / l_outer_rx
            dy_l = (y - ly) / l_outer_ry
            dist_l_norm = math.hypot(dx_l, dy_l)

            if dist_l_norm < 1.8:
                glow_l = (1.0 - dist_l_norm / 1.8) ** 2.2
                # Cyan/lavender opalescence
                r += int(18 * glow_l)
                g += int(75 * glow_l)
                b += int(115 * glow_l)

            # Outer house gossamer rim
            if 0.88 <= dist_l_norm <= 1.05:
                rim_fac = 1.0 - abs(dist_l_norm - 0.965) / 0.085
                r = min(255, r + int(90 * rim_fac))
                g = min(255, g + int(210 * rim_fac))
                b = min(255, b + int(255 * rim_fac))

            # Inner teardrop filter cone
            dx_in = (x - lx) / l_inner_rx
            dy_in = (y - ly) / l_inner_ry
            dist_in = math.hypot(dx_in, dy_in)
            if dist_in < 1.0:
                in_fac = (1.0 - dist_in) ** 1.5
                r = min(255, r + int(70 * in_fac))
                g = min(255, g + int(160 * in_fac))
                b = min(255, b + int(230 * in_fac))

            # Larvacean amber-rose animal inside
            dist_animal = math.hypot(x - (lx - 12), y - ly)
            if dist_animal < 15:
                a_fac = 1.0 - dist_animal / 15.0
                r = min(255, r + int(245 * a_fac))
                g = min(255, g + int(90 * a_fac))
                b = min(255, b + int(120 * a_fac))

            # Larvacean undulating tail
            tail_x = x - lx
            if 0 <= tail_x <= 130:
                target_tail_y = ly + math.sin(tail_x * 0.055) * 16
                dy_tail = abs(y - target_tail_y)
                if dy_tail < 5.0:
                    t_fac = (1.0 - dy_tail / 5.0) * (1.0 - tail_x / 140.0)
                    r = min(255, r + int(230 * t_fac))
                    g = min(255, g + int(60 * t_fac))
                    b = min(255, b + int(90 * t_fac))

            # ----------------------------------------------------
            # 2. Descending Carbon Sinker Cloud
            # ----------------------------------------------------
            dx_s = x - sinker_center[0]
            dy_s = y - sinker_center[1]
            dist_s = math.hypot(dx_s / 55.0, dy_s / 35.0)
            if dist_s < 1.4:
                s_glow = (1.0 - dist_s / 1.4) ** 2.0
                r += int(10 * s_glow)
                g += int(45 * s_glow)
                b += int(75 * s_glow)

            # Sinker particles
            for (spx, spy, spr, spa) in sinker_particles:
                dsp = math.hypot(x - spx, y - spy)
                if dsp <= spr:
                    p_fac = (1.0 - dsp / spr) * spa
                    r = min(255, r + int(120 * p_fac))
                    g = min(255, g + int(210 * p_fac))
                    b = min(255, b + int(255 * p_fac))

            # ----------------------------------------------------
            # 3. Seabed Basalt & Stratum IX Sediment Horizon
            # ----------------------------------------------------
            seabed_y = 835 + math.sin(x * 0.007 + 0.8) * 18 + math.cos(x * 0.018) * 9
            if y >= seabed_y:
                depth_in_silt = y - seabed_y
                # Stratum IX (0 - 20px): Carbon sinker detritus & stilt calcite
                if depth_in_silt < 20:
                    s_fac = depth_in_silt / 20.0
                    r = int(14 + s_fac * 8)
                    g = int(32 - s_fac * 10)
                    b = int(52 - s_fac * 20)
                else:
                    # Basal pelagic clay
                    r = int(9 + math.sin(x * 0.05 + y * 0.04) * 3)
                    g = int(12 + math.cos(x * 0.03) * 2)
                    b = int(18 + math.sin(y * 0.05) * 3)

            # ----------------------------------------------------
            # 4. The Abyssal Tripod Fish (Bathypterois grallator)
            # ----------------------------------------------------
            # Stilts
            # Left pelvic stilt
            d_p1 = abs((y - ty) * (p1_foot[0] - (tx - 35)) - (x - (tx - 35)) * (p1_foot[1] - ty)) / math.hypot(p1_foot[0] - (tx - 35), p1_foot[1] - ty)
            if d_p1 < 1.8 and ty <= y <= p1_foot[1]:
                s_fac = 1.0 - d_p1 / 1.8
                r = min(255, int(r * 0.3 + (190 + s_fac * 50) * 0.7))
                g = min(255, int(g * 0.3 + (215 + s_fac * 35) * 0.7))
                b = min(255, int(b * 0.3 + 245 * 0.7))

            # Right pelvic stilt
            d_p2 = abs((y - ty) * (p2_foot[0] - (tx - 12)) - (x - (tx - 12)) * (p2_foot[1] - ty)) / math.hypot(p2_foot[0] - (tx - 12), p2_foot[1] - ty)
            if d_p2 < 1.8 and ty <= y <= p2_foot[1]:
                s_fac = 1.0 - d_p2 / 1.8
                r = min(255, int(r * 0.3 + (190 + s_fac * 50) * 0.7))
                g = min(255, int(g * 0.3 + (215 + s_fac * 35) * 0.7))
                b = min(255, int(b * 0.3 + 245 * 0.7))

            # Caudal tail stilt
            d_p3 = abs((y - ty) * (p3_foot[0] - (tx + 80)) - (x - (tx + 80)) * (p3_foot[1] - ty)) / math.hypot(p3_foot[0] - (tx + 80), p3_foot[1] - ty)
            if d_p3 < 1.8 and ty <= y <= p3_foot[1]:
                s_fac = 1.0 - d_p3 / 1.8
                r = min(255, int(r * 0.3 + (190 + s_fac * 50) * 0.7))
                g = min(255, int(g * 0.3 + (215 + s_fac * 35) * 0.7))
                b = min(255, int(b * 0.3 + 245 * 0.7))

            # Stilt contact footglow in silt
            for fp in [p1_foot, p2_foot, p3_foot]:
                dfp = math.hypot(x - fp[0], (y - fp[1]) * 2.2)
                if dfp < 7.0:
                    foot_fac = (1.0 - dfp / 7.0) * 0.75
                    r = min(255, r + int(50 * foot_fac))
                    g = min(255, g + int(160 * foot_fac))
                    b = min(255, b + int(240 * foot_fac))

            # Fish horizontal body
            dx_b = (x - tx) / 85.0
            dy_b = (y - ty) / 14.0
            dist_b = math.hypot(dx_b, dy_b)
            if dist_b <= 1.0:
                body_fac = 1.0 - dist_b
                # Metallic silvery sheen
                r = min(255, int(180 + body_fac * 70))
                g = min(255, int(200 + body_fac * 50))
                b = min(255, int(225 + body_fac * 30))

            # Pectoral sensory antennae (curving forward and upward over head)
            # Antenna 1
            if tx - 180 <= x <= tx - 45:
                # Quadratic curve: from (tx - 45, ty - 6) curving up to (tx - 180, ty - 120)
                u = (x - (tx - 180)) / 135.0 # 0 at tip, 1 at base
                cur_y = (ty - 120) * (1 - u)**2 + 2 * (ty - 90) * u * (1 - u) + (ty - 6) * u**2
                dy_ant = abs(y - cur_y)
                if dy_ant < 1.4:
                    a_fac = 1.0 - dy_ant / 1.4
                    r = min(255, int(r * 0.2 + (200 + a_fac * 55) * 0.8))
                    g = min(255, int(g * 0.2 + (230 + a_fac * 25) * 0.8))
                    b = min(255, int(b * 0.1 + 255 * 0.9))

            # Antenna 2
            if tx - 160 <= x <= tx - 45:
                u2 = (x - (tx - 160)) / 115.0
                cur_y2 = (ty - 105) * (1 - u2)**2 + 2 * (ty - 75) * u2 * (1 - u2) + (ty - 4) * u2**2
                dy_ant2 = abs(y - cur_y2)
                if dy_ant2 < 1.3:
                    a_fac2 = 1.0 - dy_ant2 / 1.3
                    r = min(255, int(r * 0.2 + (190 + a_fac2 * 60) * 0.8))
                    g = min(255, int(g * 0.2 + (220 + a_fac2 * 30) * 0.8))
                    b = min(255, int(b * 0.1 + 255 * 0.9))

            # Antenna tip sensory glow nodes
            for ant_tip in [(tx - 180, ty - 120), (tx - 160, ty - 105)]:
                d_tip = math.hypot(x - ant_tip[0], y - ant_tip[1])
                if d_tip < 6.0:
                    tip_fac = 1.0 - d_tip / 6.0
                    r = min(255, r + int(180 * tip_fac))
                    g = min(255, g + int(230 * tip_fac))
                    b = min(255, b + int(255 * tip_fac))

            # ----------------------------------------------------
            # 5. Marine Snow Motes
            # ----------------------------------------------------
            for (sx, sy, sr, sop) in snow:
                dsn = math.hypot(x - sx, y - sy)
                if dsn <= sr:
                    sn_fac = (1.0 - dsn / sr) * sop
                    r = min(255, r + int(190 * sn_fac))
                    g = min(255, g + int(225 * sn_fac))
                    b = min(255, b + int(250 * sn_fac))

            # Clamp RGB
            r = min(255, max(0, r))
            g = min(255, max(0, g))
            b = min(255, max(0, b))

            raw_data.extend((r, g, b))

    # Compress IDAT chunk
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
    print("=== Generating Night 009 Visual Artifacts ===")
    svg_file = "images/bathochordaeus_stygius.svg"
    png_file = "images/bathochordaeus_stygius.png"
    tripod_png = "images/hadal_tripod_sentinel.png"

    generate_larvacean_and_tripod_svg(svg_file)
    render_svg_to_png(svg_file, png_file, density=150)
    generate_tripod_sentinel_png(tripod_png)
    print("=== Artifact generation complete ===")

if __name__ == "__main__":
    main()
