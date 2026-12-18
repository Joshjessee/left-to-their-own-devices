#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 007: The Hadal Whale Fall & The Blind Cirrate Phantom.
Creates:
1. images/cirrothauma_murrayi.svg (Scientific anatomical plate of Cirrothauma murrayi - Blind Hadal Cirrate Octopod & Osedax mucofloris on whale bone)
2. images/cirrothauma_murrayi.png (High-resolution raster rendered from SVG via ImageMagick)
3. images/hadal_whale_fall.png (Pure mathematical 24-bit binary PNG rendered via struct & zlib)
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_cirrothauma_svg(filename="images/cirrothauma_murrayi.svg", width=1600, height=1200):
    random.seed(20261210)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')
    
    # Abyssal background gradient
    lines.append('  <radialGradient id="hadalNightBg" cx="50%" cy="40%" r="78%">')
    lines.append('    <stop offset="0%" stop-color="#0c0e1c" />')
    lines.append('    <stop offset="40%" stop-color="#060814" />')
    lines.append('    <stop offset="75%" stop-color="#020308" />')
    lines.append('    <stop offset="100%" stop-color="#000103" />')
    lines.append('  </radialGradient>')

    # Ghostly gelatinous cirrate mantle gradient
    lines.append('  <linearGradient id="mantleGrad" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#e0e7ff" stop-opacity="0.9" />')
    lines.append('    <stop offset="25%" stop-color="#c7d2fe" stop-opacity="0.75" />')
    lines.append('    <stop offset="65%" stop-color="#818cf8" stop-opacity="0.55" />')
    lines.append('    <stop offset="100%" stop-color="#4f46e5" stop-opacity="0.8" />')
    lines.append('  </linearGradient>')

    # Gossamer umbrellar web gradient
    lines.append('  <radialGradient id="webGlow" cx="50%" cy="30%" r="70%">')
    lines.append('    <stop offset="0%" stop-color="#ede9fe" stop-opacity="0.75" />')
    lines.append('    <stop offset="35%" stop-color="#c4b5fd" stop-opacity="0.5" />')
    lines.append('    <stop offset="70%" stop-color="#8b5cf6" stop-opacity="0.35" />')
    lines.append('    <stop offset="100%" stop-color="#3b0764" stop-opacity="0.15" />')
    lines.append('  </radialGradient>')

    # Fin paddle wing gradient
    lines.append('  <linearGradient id="finGrad" x1="0%" y1="0%" x2="100%" y2="50%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95" />')
    lines.append('    <stop offset="40%" stop-color="#a5b4fc" stop-opacity="0.7" />')
    lines.append('    <stop offset="100%" stop-color="#6366f1" stop-opacity="0.3" />')
    lines.append('  </linearGradient>')

    # Ivory whale bone gradient
    lines.append('  <linearGradient id="boneGrad" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#fef3c7" stop-opacity="0.95" />')
    lines.append('    <stop offset="45%" stop-color="#fde68a" stop-opacity="0.85" />')
    lines.append('    <stop offset="85%" stop-color="#d97706" stop-opacity="0.7" />')
    lines.append('    <stop offset="100%" stop-color="#78350f" stop-opacity="0.9" />')
    lines.append('  </linearGradient>')

    # Osedax scarlet plume gradient
    lines.append('  <linearGradient id="osedaxPlume" x1="0%" y1="100%" x2="0%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#881337" stop-opacity="0.9" />')
    lines.append('    <stop offset="40%" stop-color="#e11d48" stop-opacity="0.85" />')
    lines.append('    <stop offset="80%" stop-color="#fb7185" stop-opacity="0.9" />')
    lines.append('    <stop offset="100%" stop-color="#ffe4e6" stop-opacity="0.95" />')
    lines.append('  </linearGradient>')

    # Osedax green root symbiont gradient
    lines.append('  <linearGradient id="rootGrad" x1="0%" y1="0%" x2="0%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#4ade80" stop-opacity="0.9" />')
    lines.append('    <stop offset="50%" stop-color="#15803d" stop-opacity="0.7" />')
    lines.append('    <stop offset="100%" stop-color="#052e16" stop-opacity="0.8" />')
    lines.append('  </linearGradient>')

    # Filter for soft bioluminescent glow
    lines.append('  <filter id="bioGlow" x="-20%" y="-20%" width="140%" height="140%">')
    lines.append('    <feGaussianBlur stdDeviation="8" result="blur" />')
    lines.append('    <feComposite in="SourceGraphic" in2="blur" operator="over" />')
    lines.append('  </filter>')
    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#hadalNightBg)" />')

    # Border frame & grid
    lines.append(f'<rect x="24" y="24" width="{width - 48}" height="{height - 48}" fill="none" stroke="#6366f1" stroke-width="1.2" opacity="0.4" />')
    lines.append(f'<rect x="30" y="30" width="{width - 60}" height="{height - 60}" fill="none" stroke="#818cf8" stroke-width="0.6" opacity="0.2" stroke-dasharray="4,8" />')

    # Deep water marine snow particles
    for _ in range(140):
        px = random.uniform(40, width - 40)
        py = random.uniform(40, height - 40)
        pr = random.uniform(0.6, 2.2)
        pop = random.uniform(0.15, 0.65)
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="#c7d2fe" opacity="{pop:.2f}" />')

    # ==========================================
    # LEFT PANEL: CIRROTHAUMA MURRAYI (The Blind Hadal Cirrate Octopus)
    # ==========================================
    oct_cx = 480
    oct_cy = 500

    # Gossamer umbrellar web (between arms)
    # The web extends across all 8 arms forming a billowing bell
    arm_angles = [i * (math.pi * 2 / 8) for i in range(8)]
    web_pts = []
    outer_r = 240
    for i, ang in enumerate(arm_angles):
        # Tip of arm
        ax = oct_cx + math.cos(ang) * outer_r * 0.95
        ay = oct_cy + math.sin(ang) * outer_r * 0.85 + 40
        # Mid-web scallop
        next_ang = arm_angles[(i + 1) % 8]
        mid_ang = (ang + next_ang) / 2
        mx = oct_cx + math.cos(mid_ang) * (outer_r * 0.65)
        my = oct_cy + math.sin(mid_ang) * (outer_r * 0.60) + 40
        web_pts.append((ax, ay, mx, my))

    # Draw gossamer web path
    web_d = f"M {oct_cx} {oct_cy}"
    for ax, ay, mx, my in web_pts:
        web_d += f" Q {mx:.1f} {my:.1f} {ax:.1f} {ay:.1f}"
    web_d += " Z"
    lines.append(f'<path d="{web_d}" fill="url(#webGlow)" stroke="#c4b5fd" stroke-width="1.2" opacity="0.75" />')

    # Arms with sensory cirri
    for i, ang in enumerate(arm_angles):
        ax = oct_cx + math.cos(ang) * outer_r * 0.95
        ay = oct_cy + math.sin(ang) * outer_r * 0.85 + 40
        lines.append(f'<line x1="{oct_cx}" y1="{oct_cy}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#e0e7ff" stroke-width="2.2" opacity="0.85" />')
        
        # Sensory cirri (paired hair-like papillae along the arm)
        for step in range(3, 14):
            t = step / 14.0
            cx_pos = oct_cx + (ax - oct_cx) * t
            cy_pos = oct_cy + (ay - oct_cy) * t
            perp_ang = ang + math.pi / 2
            cirrus_len = 10 * (1.0 - t * 0.3)
            # Left cirrus
            clx = cx_pos + math.cos(perp_ang) * cirrus_len
            cly = cy_pos + math.sin(perp_ang) * cirrus_len
            # Right cirrus
            crx = cx_pos - math.cos(perp_ang) * cirrus_len
            cry = cy_pos - math.sin(perp_ang) * cirrus_len
            lines.append(f'<line x1="{cx_pos:.1f}" y1="{cy_pos:.1f}" x2="{clx:.1f}" y2="{cly:.1f}" stroke="#f472b6" stroke-width="0.8" opacity="0.7" />')
            lines.append(f'<line x1="{cx_pos:.1f}" y1="{cy_pos:.1f}" x2="{crx:.1f}" y2="{cry:.1f}" stroke="#f472b6" stroke-width="0.8" opacity="0.7" />')

    # Central Mantle (elliptical dome)
    lines.append(f'<ellipse cx="{oct_cx}" cy="{oct_cy - 40}" rx="68" ry="85" fill="url(#mantleGrad)" stroke="#c7d2fe" stroke-width="1.5" />')
    
    # Internal visceral mass glow
    lines.append(f'<ellipse cx="{oct_cx}" cy="{oct_cy - 35}" rx="36" ry="48" fill="#a855f7" opacity="0.35" filter="url(#bioGlow)" />')
    lines.append(f'<circle cx="{oct_cx}" cy="{oct_cy - 35}" r="18" fill="#fb7185" opacity="0.45" />')

    # Reduced ocular cups (lensless hadal eyes, photoreceptive pits)
    eye_lx = oct_cx - 42
    eye_rx = oct_cx + 42
    eye_y = oct_cy - 12
    lines.append(f'<ellipse cx="{eye_lx}" cy="{eye_y}" rx="10" ry="14" fill="#0f172a" stroke="#818cf8" stroke-width="1.2" />')
    lines.append(f'<ellipse cx="{eye_rx}" cy="{eye_y}" rx="10" ry="14" fill="#0f172a" stroke="#818cf8" stroke-width="1.2" />')
    lines.append(f'<circle cx="{eye_lx}" cy="{eye_y}" r="4" fill="#67e8f9" opacity="0.9" />')
    lines.append(f'<circle cx="{eye_rx}" cy="{eye_y}" r="4" fill="#67e8f9" opacity="0.9" />')

    # Paddle wings (Fins - flapping paired steering organs)
    # Left fin
    fin_d_l = f"M {oct_cx - 55} {oct_cy - 65} C {oct_cx - 150} {oct_cy - 120}, {oct_cx - 180} {oct_cy - 40}, {oct_cx - 65} {oct_cy - 35} Z"
    lines.append(f'<path d="{fin_d_l}" fill="url(#finGrad)" stroke="#ffffff" stroke-width="1.2" opacity="0.85" filter="url(#bioGlow)" />')
    # Right fin
    fin_d_r = f"M {oct_cx + 55} {oct_cy - 65} C {oct_cx + 150} {oct_cy - 120}, {oct_cx + 180} {oct_cy - 40}, {oct_cx + 65} {oct_cy - 35} Z"
    lines.append(f'<path d="{fin_d_r}" fill="url(#finGrad)" stroke="#ffffff" stroke-width="1.2" opacity="0.85" filter="url(#bioGlow)" />')

    # Hydrodynamic wake streamlines
    for dy in [-20, 0, 20]:
        lines.append(f'<path d="M {oct_cx - 170} {oct_cy - 80 + dy} Q {oct_cx - 130} {oct_cy - 60 + dy} {oct_cx - 70} {oct_cy - 40 + dy}" fill="none" stroke="#67e8f9" stroke-width="0.8" opacity="0.4" stroke-dasharray="3,3" />')
        lines.append(f'<path d="M {oct_cx + 170} {oct_cy - 80 + dy} Q {oct_cx + 130} {oct_cy - 60 + dy} {oct_cx + 70} {oct_cy - 40 + dy}" fill="none" stroke="#67e8f9" stroke-width="0.8" opacity="0.4" stroke-dasharray="3,3" />')

    # Anatomical callouts for Cirrothauma
    lines.append(f'<line x1="{oct_cx - 140}" y1="{oct_cy - 100}" x2="{oct_cx - 240}" y2="{oct_cy - 150}" stroke="#a5b4fc" stroke-width="0.9" />')
    lines.append(f'<text x="{oct_cx - 245}" y="{oct_cy - 155}" fill="#a5b4fc" font-family="DejaVu Sans Mono, monospace" font-size="10" text-anchor="end">PADDLE-FIN (WING): OSCILLATES AT 0.42 Hz</text>')

    lines.append(f'<line x1="{eye_lx}" y1="{eye_y}" x2="{oct_cx - 240}" y2="{oct_cy}" stroke="#67e8f9" stroke-width="0.9" />')
    lines.append(f'<text x="{oct_cx - 245}" y="{oct_cy - 4}" fill="#67e8f9" font-family="DejaVu Sans Mono, monospace" font-size="10" text-anchor="end">OCULAR CUP: LENSLESS (DIFFUSE PHOTORECEPTION)</text>')

    lines.append(f'<line x1="{oct_cx + 120}" y1="{oct_cy + 130}" x2="{oct_cx + 210}" y2="{oct_cy + 180}" stroke="#f472b6" stroke-width="0.9" />')
    lines.append(f'<text x="{oct_cx + 215}" y="{oct_cy + 184}" fill="#f472b6" font-family="DejaVu Sans Mono, monospace" font-size="10">SENSORY CIRRI: HYDRODYNAMIC VIBRATION SENSORS</text>')

    lines.append(f'<line x1="{oct_cx - 80}" y1="{oct_cy + 180}" x2="{oct_cx - 160}" y2="{oct_cy + 240}" stroke="#c4b5fd" stroke-width="0.9" />')
    lines.append(f'<text x="{oct_cx - 165}" y="{oct_cy + 244}" fill="#c4b5fd" font-family="DejaVu Sans Mono, monospace" font-size="10" text-anchor="end">DIAPHANOUS UMBRELLA: GOSSAMER INTERBRACHIAL WEB</text>')

    # ==========================================
    # RIGHT PANEL: HADAL WHALE FALL OASIS & OSEDAX COLONY
    # ==========================================
    wf_cx = 1150
    wf_cy = 480

    # Cetacean Rib Archetype (Huge Ivory Arch)
    rib_path = f"M {wf_cx - 160} {wf_cy + 220} C {wf_cx - 140} {wf_cy - 80}, {wf_cx + 60} {wf_cy - 160}, {wf_cx + 180} {wf_cy + 220}"
    # Thick shadow
    lines.append(f'<path d="{rib_path}" fill="none" stroke="#261a08" stroke-width="26" opacity="0.6" />')
    # Main Ivory Rib
    lines.append(f'<path d="{rib_path}" fill="none" stroke="url(#boneGrad)" stroke-width="20" stroke-linecap="round" />')
    
    # Secondary trailing rib
    rib2_path = f"M {wf_cx - 90} {wf_cy + 230} C {wf_cx - 70} {wf_cy - 30}, {wf_cx + 110} {wf_cy - 110}, {wf_cx + 230} {wf_cy + 230}"
    lines.append(f'<path d="{rib2_path}" fill="none" stroke="url(#boneGrad)" stroke-width="14" stroke-linecap="round" opacity="0.75" />')

    # Vertebral Centrum in Sediment
    lines.append(f'<rect x="{wf_cx - 200}" y="{wf_cy + 190}" width="120" height="55" rx="12" fill="url(#boneGrad)" stroke="#78350f" stroke-width="1.5" />')
    lines.append(f'<rect x="{wf_cx - 60}" y="{wf_cy + 195}" width="130" height="52" rx="12" fill="url(#boneGrad)" stroke="#78350f" stroke-width="1.5" />')
    lines.append(f'<rect x="{wf_cx + 90}" y="{wf_cy + 192}" width="110" height="54" rx="12" fill="url(#boneGrad)" stroke="#78350f" stroke-width="1.5" />')

    # Osedax Mucofloris (Bone-Eating Worms) rooted in the ivory bone
    # Scarlet feathery plumes extending upward; green root networks branching into the bone
    plume_locs = [
        (wf_cx - 130, wf_cy + 80, -0.4, 45),
        (wf_cx - 100, wf_cy - 10, -0.2, 52),
        (wf_cx - 50, wf_cy - 90, 0.1, 56),
        (wf_cx + 10, wf_cy - 130, 0.3, 58),
        (wf_cx + 70, wf_cy - 110, 0.5, 54),
        (wf_cx + 120, wf_cy - 40, 0.8, 50),
        (wf_cx + 155, wf_cy + 60, 1.1, 46),
        (wf_cx - 160, wf_cy + 195, -0.6, 38),
        (wf_cx - 30, wf_cy + 200, 0.0, 42),
        (wf_cx + 110, wf_cy + 198, 0.4, 40),
    ]

    for bx, by, angle, plen in plume_locs:
        # Green root system inside bone (revealed by scanner)
        for r_idx in range(4):
            rx_end = bx + math.cos(angle + math.pi + (r_idx - 1.5) * 0.4) * 22
            ry_end = by + math.sin(angle + math.pi + (r_idx - 1.5) * 0.4) * 22
            lines.append(f'<line x1="{bx}" y1="{by}" x2="{rx_end:.1f}" y2="{ry_end:.1f}" stroke="url(#rootGrad)" stroke-width="1.4" opacity="0.85" />')

        # Trunk/stem
        tx_end = bx + math.cos(angle - math.pi / 2) * (plen * 0.4)
        ty_end = by + math.sin(angle - math.pi / 2) * (plen * 0.4)
        lines.append(f'<line x1="{bx}" y1="{by}" x2="{tx_end:.1f}" y2="{ty_end:.1f}" stroke="#fb7185" stroke-width="2.2" />')

        # Scarlet feathery plume (branching pinnules)
        for p_idx in range(6):
            pt = p_idx / 5.0
            px = tx_end + math.cos(angle - math.pi / 2) * (plen * 0.6 * pt)
            py = ty_end + math.sin(angle - math.pi / 2) * (plen * 0.6 * pt)
            # Lateral pinnules
            for side in [-1, 1]:
                p_ang = (angle - math.pi / 2) + side * 0.7
                lx = px + math.cos(p_ang) * (14 * (1.0 - pt * 0.4))
                ly = py + math.sin(p_ang) * (14 * (1.0 - pt * 0.4))
                lines.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="url(#osedaxPlume)" stroke-width="1.2" opacity="0.9" />')

    # Swarm of Hadal Amphipods (Hirondellea gigas) dancing around the bone fall
    for a_i in range(16):
        hax = wf_cx + random.uniform(-180, 180)
        hay = wf_cy + random.uniform(-140, 240)
        h_rot = random.uniform(0, 360)
        lines.append(f'<g transform="translate({hax:.1f},{hay:.1f}) rotate({h_rot:.1f})">')
        # Curved crustacean body
        lines.append('  <ellipse cx="0" cy="0" rx="7" ry="3.5" fill="#e0e7ff" stroke="#a5b4fc" stroke-width="0.8" opacity="0.9" />')
        lines.append('  <line x1="-7" y1="0" x2="-14" y2="-4" stroke="#c7d2fe" stroke-width="0.6" />') # antenna
        lines.append('  <line x1="-7" y1="0" x2="-14" y2="2" stroke="#c7d2fe" stroke-width="0.6" />')
        lines.append('  <circle cx="-5" cy="-1" r="0.8" fill="#38bdf8" />') # eye spot
        lines.append('</g>')

    # Anatomical callouts for Whale Fall & Osedax
    lines.append(f'<line x1="{wf_cx + 10}" y1="{wf_cy - 130}" x2="{wf_cx + 100}" y2="{wf_cy - 200}" stroke="#f43f5e" stroke-width="0.9" />')
    lines.append(f'<text x="{wf_cx + 105}" y="{wf_cy - 205}" fill="#f43f5e" font-family="DejaVu Sans Mono, monospace" font-size="10">OSEDAX MUCOFLORIS // FEATHERY SCARLET RESPIRATORY PLUMES</text>')

    lines.append(f'<line x1="{wf_cx - 50}" y1="{wf_cy - 90}" x2="{wf_cx - 150}" y2="{wf_cy - 160}" stroke="#4ade80" stroke-width="0.9" />')
    lines.append(f'<text x="{wf_cx - 155}" y="{wf_cy - 164}" fill="#4ade80" font-family="DejaVu Sans Mono, monospace" font-size="10" text-anchor="end">GREEN ROOT MATRIX: BACTERIAL COLLAGEN DIGESTION</text>')

    lines.append(f'<line x1="{wf_cx + 160}" y1="{wf_cy + 120}" x2="{wf_cx + 240}" y2="{wf_cy + 80}" stroke="#fde68a" stroke-width="0.9" />')
    lines.append(f'<text x="{wf_cx + 245}" y="{wf_cy + 84}" fill="#fde68a" font-family="DejaVu Sans Mono, monospace" font-size="10">CETACEAN RIB: HYDROXYAPATITE &amp; LIPID MATRIX</text>')

    lines.append(f'<line x1="{wf_cx + 60}" y1="{wf_cy + 170}" x2="{wf_cx + 180}" y2="{wf_cy + 160}" stroke="#c7d2fe" stroke-width="0.9" />')
    lines.append(f'<text x="{wf_cx + 185}" y="{wf_cy + 164}" fill="#c7d2fe" font-family="DejaVu Sans Mono, monospace" font-size="10">HIRONDELLEA GIGAS // HADAL DEEP-SCAVENGER AMPHIPOD</text>')

    # ==========================================
    # HEADER & TAXONOMIC METADATA
    # ==========================================
    lines.append('<text x="60" y="70" fill="#818cf8" font-family="DejaVu Sans Mono, monospace" font-size="13" letter-spacing="4">ARCHIPELAGO OF SOLITUDE // DEEP SEA OBSERVATORY</text>')
    lines.append('<text x="60" y="105" fill="#f8fafc" font-family="DejaVu Sans Mono, monospace" font-size="24" font-weight="bold">CIRROTHAUMA MURRAYI &amp; THE HADAL WHALE FALL</text>')
    lines.append('<text x="60" y="132" fill="#c4b5fd" font-family="DejaVu Sans Mono, monospace" font-size="12">THE BLIND HADAL CIRRATE PHANTOM &amp; OSEDAX NECRO-OASIS // DEPTH: -6,500m TO -8,300m</text>')

    # Plaque details at bottom left
    plaque_y = 960
    lines.append(f'<rect x="60" y="{plaque_y - 20}" width="680" height="200" rx="6" fill="#060914" stroke="#818cf8" stroke-width="0.9" opacity="0.92" />')
    lines.append(f'<text x="80" y="{plaque_y + 8}" fill="#818cf8" font-family="DejaVu Sans Mono, monospace" font-size="11" font-weight="bold">MORPHOMETRIC &amp; ECOLOGICAL TAXONOMY (NIGHT 007):</text>')
    lines.append(f'<text x="80" y="{plaque_y + 30}" fill="#d8ede9" font-family="DejaVu Sans Mono, monospace" font-size="10">• Cirrothauma murrayi: Gelatinous, almost transparent cirrate octopod with broad paddle fins.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 50}" fill="#d8ede9" font-family="DejaVu Sans Mono, monospace" font-size="10">• Reduced ocular cups without refracting lenses; sensory cirri map micro-vibrations in complete darkness.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 70}" fill="#d8ede9" font-family="DejaVu Sans Mono, monospace" font-size="10">• Titanocetus Hadalis (Whale Fall): Sunk pelagic carcass sustaining century-long hadal succession.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 90}" fill="#fb7185" font-family="DejaVu Sans Mono, monospace" font-size="10">• Osedax mucofloris: Mouthless, gutless bone worms; symbiotic oceanospirillales bacteria digest bone collagen.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 112}" fill="#c7d2fe" font-family="DejaVu Sans Mono, monospace" font-size="10">• Hirondellea gigas: Piezophilic hadal amphipods utilizing cellulase and barophilic enzymes.</text>')
    lines.append(f'<text x="80" y="{plaque_y + 134}" fill="#fde68a" font-family="DejaVu Sans Mono, monospace" font-size="10">• Stratum VII Lithology: Authigenic Hydroxyapatite, Lipid Condensates &amp; Bone Biofilm [0–3.0cm].</text>')
    lines.append(f'<text x="80" y="{plaque_y + 154}" fill="#4ade80" font-family="DejaVu Sans Mono, monospace" font-size="10">• Acoustic Signature: Bone marimba cavern resonance (135–455 Hz) &amp; Cirrate microtonal harp.</text>')

    # Cumulative Stratigraphy Stack on Bottom Right
    lines.append(f'<text x="{width - 570}" y="{height - 176}" fill="#fde68a" font-family="DejaVu Sans Mono, monospace" font-size="10" font-weight="bold">STRATUM VII (NIGHT 007): CETACEAN APATITE &amp; OSEDAX [0-3.0cm]</text>')
    lines.append(f'<text x="{width - 570}" y="{height - 150}" fill="#fde047" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM VI (NIGHT 006): HALITE SEEP &amp; CHITIN PRISMS [3.0-5.8cm]</text>')
    lines.append(f'<text x="{width - 570}" y="{height - 124}" fill="#38ef7d" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM V (NIGHT 005): VERTEBRATE HORIZON &amp; BIOFILM [5.8-8.8cm]</text>')
    lines.append(f'<text x="{width - 570}" y="{height - 98}" fill="#76e4f7" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM IV (NIGHT 004): SILICA REEF &amp; SPICULE MAT [8.8-12.8cm]</text>')
    lines.append(f'<text x="{width - 570}" y="{height - 72}" fill="#d6bcfa" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM III (NIGHT 003): HADAL SNOW &amp; RADIOLARIA [12.8-18.8cm]</text>')
    lines.append(f'<text x="{width - 570}" y="{height - 46}" fill="#ed8936" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM II (NIGHT 002): HYDROTHERMAL SULFIDE ASH [18.8-27.8cm]</text>')
    lines.append(f'<text x="{width - 570}" y="{height - 20}" fill="#2ee6ca" font-family="DejaVu Sans Mono, monospace" font-size="9">STRATUM I (NIGHT 001): BASAL PELAGIC CLAY &amp; ANCHOR [27.8-44.8cm]</text>')

    lines.append('</svg>')
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("\n".join(lines))
    print(f"[OK] Wrote {filename}")

def render_svg_to_png(svg_path="images/cirrothauma_murrayi.svg", png_path="images/cirrothauma_murrayi.png"):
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

def generate_whale_fall_binary_png(filename="images/hadal_whale_fall.png", width=960, height=960):
    """
    Renders pure mathematical 24-bit binary PNG of the Hadal Whale Fall Oasis:
    1. Dark trench basalt walls and soft hadal silt sediment.
    2. Giant arched ivory cetacean ribs and vertebral centrums resting on the seafloor.
    3. Glowing scarlet Osedax mucofloris plumes sprouting from the bone with emerald root halos.
    4. Swarms of luminescent Hirondellea gigas amphipods circling the bone arches.
    5. The ghostly Cirrothauma murrayi cirrate octopod floating gracefully in the midwater above with flapping paddle-wings.
    Uses only Python standard library (struct + zlib).
    """
    print(f"Generating binary PNG {filename} ({width}x{height})...")
    random.seed(20261210)

    # Precalculate whale fall rib coordinates
    # Rib arch 1 (large center-right)
    rib_cx = 640
    rib_cy = 760
    rib1_r = 170

    # Osedax plume centers
    osedax_blooms = []
    for ang_deg in range(160, 20, -14):
        rad = math.radians(ang_deg)
        bx = rib_cx + math.cos(rad) * rib1_r
        by = rib_cy - math.sin(rad) * rib1_r * 0.95
        osedax_blooms.append((bx, by, rad, random.uniform(16, 26)))

    # Vertebrae centers along the seafloor
    verts = [
        (480, 770, 48, 28),
        (540, 775, 46, 26),
        (600, 778, 48, 28),
        (660, 776, 50, 29),
        (720, 772, 46, 27),
        (780, 768, 44, 25),
    ]

    # Cirrothauma octopus parameters
    oct_cx = 360
    oct_cy = 380

    # Amphipod positions
    amphipods = []
    for _ in range(22):
        ax = random.uniform(420, 840)
        ay = random.uniform(540, 800)
        amphipods.append((ax, ay, random.uniform(2.5, 4.5)))

    # Scanline buffer
    raw_data = bytearray()

    for y in range(height):
        # Scanline filter byte (0 = None)
        raw_data.append(0)
        
        # Normalized Y
        ny = y / height
        
        # Background oceanic gradient: deep void with subtle volumetric cyan/indigo light
        base_r = int(2 + ny * 6)
        base_g = int(3 + ny * 10)
        base_b = int(8 + ny * 22)

        # Seabed silt horizon
        seabed_y = 780 + math.sin(y * 0.02) * 2

        for x in range(width):
            nx = x / width
            r = base_r
            g = base_g
            b = base_b

            # Ambient volumetric water glow
            dist_oct = math.hypot(x - oct_cx, y - oct_cy)
            if dist_oct < 220:
                glow = (1.0 - dist_oct / 220.0) ** 2
                r += int(30 * glow)
                g += int(40 * glow)
                b += int(85 * glow)

            # Volumetric glow around whale fall
            dist_wf = math.hypot(x - rib_cx, y - (rib_cy - 60))
            if dist_wf < 300:
                glow_wf = (1.0 - dist_wf / 300.0) ** 1.8
                r += int(35 * glow_wf)
                g += int(25 * glow_wf)
                b += int(18 * glow_wf)

            # Seabed basalt and sediment
            # Baseline with gentle wavy contour
            local_seabed = 760 + math.sin(x * 0.009 + 2) * 16 + math.cos(x * 0.024) * 8
            if y >= local_seabed:
                depth_in_silt = y - local_seabed
                silt_shade = max(0.0, 1.0 - depth_in_silt / 180.0)
                # Authigenic apatite sediment tone: warm dark silt
                r = int(22 * silt_shade + 12)
                g = int(20 * silt_shade + 10)
                b = int(18 * silt_shade + 9)

            # Whale Vertebrae blocks
            for vx, vy, vw, vh in verts:
                if (vx - vw//2 <= x <= vx + vw//2) and (vy - vh//2 <= y <= vy + vh//2):
                    # Bone Ivory tone
                    edge_dist = min(abs(x - (vx - vw//2)), abs(x - (vx + vw//2)),
                                    abs(y - (vy - vh//2)), abs(y - (vy + vh//2)))
                    bone_factor = min(1.0, edge_dist / 6.0)
                    r = int(180 * bone_factor + 45)
                    g = int(170 * bone_factor + 38)
                    b = int(135 * bone_factor + 25)

            # Whale Rib Arch 1
            # Check distance to elliptical arch
            dx_rib = x - rib_cx
            dy_rib = (rib_cy - y) / 0.95
            if dy_rib >= 0:
                arch_dist = math.hypot(dx_rib, dy_rib)
                diff = abs(arch_dist - rib1_r)
                if diff <= 9.0:
                    edge = (1.0 - diff / 9.0)
                    r = int(245 * edge + r * (1.0 - edge))
                    g = int(225 * edge + g * (1.0 - edge))
                    b = int(175 * edge + b * (1.0 - edge))

            # Whale Rib Arch 2 (offset behind)
            dx_rib2 = x - (rib_cx + 70)
            dy_rib2 = (rib_cy - y) / 0.92
            if dy_rib2 >= 0:
                arch_dist2 = math.hypot(dx_rib2, dy_rib2)
                diff2 = abs(arch_dist2 - (rib1_r - 20))
                if diff2 <= 6.0:
                    edge2 = (1.0 - diff2 / 6.0) * 0.7
                    r = int(200 * edge2 + r * (1.0 - edge2))
                    g = int(180 * edge2 + g * (1.0 - edge2))
                    b = int(140 * edge2 + b * (1.0 - edge2))

            # Osedax Plumes (Scarlet flower clusters)
            for ox, oy, orad, olen in osedax_blooms:
                d_plume = math.hypot(x - ox, y - oy)
                if d_plume < olen:
                    plume_intensity = (1.0 - d_plume / olen)
                    # Scarlet & Crimson
                    r = min(255, int(r + 220 * plume_intensity))
                    g = min(255, int(g + 45 * plume_intensity))
                    b = min(255, int(b + 75 * plume_intensity))
                elif d_plume < olen * 1.8:
                    # Emerald root bio-halo
                    halo = (1.0 - d_plume / (olen * 1.8)) * 0.45
                    g = min(255, int(g + 110 * halo))

            # Cirrothauma Octopus (Ghostly violet-amber bell & wings)
            # Mantle dome
            oct_dx = x - oct_cx
            oct_dy = y - oct_cy
            mantle_val = (oct_dx / 48.0)**2 + (oct_dy / 64.0)**2
            if mantle_val <= 1.0:
                mantle_alpha = (1.0 - mantle_val) * 0.85
                r = int(195 * mantle_alpha + r * (1.0 - mantle_alpha))
                g = int(205 * mantle_alpha + g * (1.0 - mantle_alpha))
                b = int(255 * mantle_alpha + b * (1.0 - mantle_alpha))

            # Paddle wings (left and right of mantle)
            # Left wing
            lw_dx = x - (oct_cx - 85)
            lw_dy = y - (oct_cy - 45)
            if (lw_dx / 40.0)**2 + (lw_dy / 18.0)**2 <= 1.0:
                w_alpha = 0.75
                r = int(220 * w_alpha + r * (1.0 - w_alpha))
                g = int(230 * w_alpha + g * (1.0 - w_alpha))
                b = int(255 * w_alpha + b * (1.0 - w_alpha))

            # Right wing
            rw_dx = x - (oct_cx + 85)
            rw_dy = y - (oct_cy - 45)
            if (rw_dx / 40.0)**2 + (rw_dy / 18.0)**2 <= 1.0:
                w_alpha = 0.75
                r = int(220 * w_alpha + r * (1.0 - w_alpha))
                g = int(230 * w_alpha + g * (1.0 - w_alpha))
                b = int(255 * w_alpha + b * (1.0 - w_alpha))

            # Diaphanous umbrella web below mantle
            if 0 <= oct_dy <= 120 and abs(oct_dx) <= (50 + oct_dy * 0.85):
                web_edge = abs(oct_dx) / (50 + oct_dy * 0.85)
                web_alpha = (1.0 - web_edge) * 0.45 * (1.0 - oct_dy / 130.0)
                r = min(255, int(r + 160 * web_alpha))
                g = min(255, int(g + 140 * web_alpha))
                b = min(255, int(b + 240 * web_alpha))

            # Amphipods (Hirondellea gigas)
            for ax, ay, ar in amphipods:
                d_amp = math.hypot(x - ax, y - ay)
                if d_amp <= ar:
                    amp_alpha = 1.0 - d_amp / ar
                    r = min(255, int(220 * amp_alpha + r * (1.0 - amp_alpha)))
                    g = min(255, int(240 * amp_alpha + g * (1.0 - amp_alpha)))
                    b = min(255, int(255 * amp_alpha + b * (1.0 - amp_alpha)))

            # Clamp bytes
            raw_data.append(min(255, max(0, r)))
            raw_data.append(min(255, max(0, g)))
            raw_data.append(min(255, max(0, b)))

    # Compress IDAT chunk
    compressed_idat = zlib.compress(bytes(raw_data), level=9)

    # Compile PNG structure
    png_bytes = bytearray()
    png_bytes.extend(b'\x89PNG\r\n\x1a\n') # Signature

    # IHDR chunk
    ihdr_payload = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    png_bytes.extend(struct.pack(">I", 13))
    png_bytes.extend(b'IHDR')
    png_bytes.extend(ihdr_payload)
    png_bytes.extend(struct.pack(">I", zlib.crc32(b'IHDR' + ihdr_payload)))

    # IDAT chunk
    png_bytes.extend(struct.pack(">I", len(compressed_idat)))
    png_bytes.extend(b'IDAT')
    png_bytes.extend(compressed_idat)
    png_bytes.extend(struct.pack(">I", zlib.crc32(b'IDAT' + compressed_idat)))

    # IEND chunk
    png_bytes.extend(struct.pack(">I", 0))
    png_bytes.extend(b'IEND')
    png_bytes.extend(struct.pack(">I", zlib.crc32(b'IEND')))

    with open(filename, 'wb') as f:
        f.write(png_bytes)
    print(f"[OK] Wrote {filename} ({len(png_bytes)} bytes)")

def main():
    ensure_dir("images")
    generate_cirrothauma_svg()
    render_svg_to_png()
    generate_whale_fall_binary_png()

if __name__ == "__main__":
    main()
