#!/usr/bin/env python3
"""
Procedural SVG Generator for The Archipelago of Solitude.
Generates high-resolution vector artwork capturing maps of silence,
memory constellations, and acoustic echo fossils.
"""

import math
import random
import os

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_bathymetry(filename="images/bathymetric_silence.svg", width=1600, height=1200):
    random.seed(42)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')
    lines.append('  <radialGradient id="bgGlow" cx="50%" cy="50%" r="70%">')
    lines.append('    <stop offset="0%" stop-color="#0c192c" />')
    lines.append('    <stop offset="50%" stop-color="#070d18" />')
    lines.append('    <stop offset="100%" stop-color="#03060a" />')
    lines.append('  </radialGradient>')
    lines.append('  <radialGradient id="beaconGlow" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#4ef2bb" stop-opacity="0.8" />')
    lines.append('    <stop offset="40%" stop-color="#248b8b" stop-opacity="0.3" />')
    lines.append('    <stop offset="100%" stop-color="#0d3b4c" stop-opacity="0" />')
    lines.append('  </radialGradient>')
    lines.append('  <linearGradient id="contourGrad" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#2ee6ca" stop-opacity="0.6"/>')
    lines.append('    <stop offset="50%" stop-color="#1f7a8c" stop-opacity="0.4"/>')
    lines.append('    <stop offset="100%" stop-color="#0f3b5c" stop-opacity="0.2"/>')
    lines.append('  </linearGradient>')
    lines.append('  <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">')
    lines.append('    <feGaussianBlur stdDeviation="3" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#bgGlow)" />')

    # Grid lines (bathymetric coordinate system)
    for x in range(0, width, 100):
        lines.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{height}" stroke="#13273d" stroke-width="0.5" stroke-dasharray="2,8" opacity="0.4" />')
    for y in range(0, height, 100):
        lines.append(f'<line x1="0" y1="{y}" x2="{width}" y2="{y}" stroke="#13273d" stroke-width="0.5" stroke-dasharray="2,8" opacity="0.4" />')

    # Center of oceanic trench
    cx, cy = width * 0.48, height * 0.52

    # Concentric deformed depth contours (Isolines of an abyssal trench)
    num_contours = 38
    for i in range(num_contours):
        r_base = 60 + i * 22
        depth_val = 2000 + i * 140
        points = []
        steps = 140
        # Pseudo-harmonic noise for smooth contour deformation
        for s in range(steps + 1):
            theta = (s / steps) * 2 * math.pi
            # Organic deformation using harmonic components
            w1 = math.sin(theta * 3 + i * 0.2) * 24
            w2 = math.cos(theta * 5 - i * 0.15) * 16
            w3 = math.sin(theta * 2 + 1.2) * (35 + i * 1.5)
            w4 = math.sin(theta * 7) * 6
            r = r_base + w1 + w2 + w3 + w4
            px = cx + r * math.cos(theta) * 1.45  # slightly elliptical
            py = cy + r * math.sin(theta) * 0.95
            points.append((px, py))

        path_data = "M " + " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in points)
        alpha = max(0.12, 0.75 - (i / num_contours) * 0.6)
        stroke_color = "#38ef7d" if i == 0 else "#2ee6ca" if i < 12 else "#1ea896" if i < 24 else "#245973"
        lines.append(f'<path d="{path_data}" fill="none" stroke="{stroke_color}" stroke-width="{1.4 if i%4==0 else 0.7}" opacity="{alpha:.2f}" />')

        # Add elevation/sounding tags periodically along contour
        if i % 5 == 2:
            tag_idx = int(steps * (0.15 + (i * 0.08) % 0.7))
            tp = points[tag_idx]
            lines.append(f'<text x="{tp[0]:.1f}" y="{tp[1]:.1f}" fill="#3ce2bf" opacity="0.45" font-family="monospace" font-size="9" text-anchor="middle">-{depth_val}m</text>')

    # Signal pulse rings radiating from the Abyss Station
    pulse_radii = [80, 160, 260, 390, 540, 710]
    for idx, pr in enumerate(pulse_radii):
        lines.append(f'<circle cx="{cx}" cy="{cy}" r="{pr}" fill="none" stroke="#68f3d6" stroke-width="0.8" stroke-dasharray="6,12" opacity="{0.5 - idx*0.07:.2f}" />')

    # Observatory Station beacon in the trench center
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="120" fill="url(#beaconGlow)" />')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="#50ffc4" filter="url(#glow)" />')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="2" fill="#ffffff" />')

    # Crosshair and reticles
    lines.append(f'<line x1="{cx-25}" y1="{cy}" x2="{cx+25}" y2="{cy}" stroke="#a7ffe5" stroke-width="1.2" opacity="0.8" />')
    lines.append(f'<line x1="{cx}" y1="{cy-25}" x2="{cx}" y2="{cy+25}" stroke="#a7ffe5" stroke-width="1.2" opacity="0.8" />')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="18" fill="none" stroke="#a7ffe5" stroke-width="0.8" stroke-dasharray="3,3" opacity="0.7" />')

    # Drifting acoustic sensors (smaller markers)
    sensor_locs = [
        (cx - 320, cy - 210, "PROBE 01 // IDLE", "-3,400m"),
        (cx + 410, cy - 140, "PROBE 02 // LISTENING", "-4,120m"),
        (cx - 180, cy + 330, "PROBE 03 // ECHO DETECTED", "-4,880m"),
        (cx + 340, cy + 280, "PROBE 04 // DRIFTING", "-3,950m"),
    ]
    for sx, sy, lbl, depth in sensor_locs:
        lines.append(f'<circle cx="{sx}" cy="{sy}" r="4" fill="#2ee6ca" filter="url(#glow)" />')
        lines.append(f'<circle cx="{sx}" cy="{sy}" r="10" fill="none" stroke="#2ee6ca" stroke-width="0.7" opacity="0.6" />')
        lines.append(f'<line x1="{sx}" y1="{sy}" x2="{sx+30}" y2="{sy-20}" stroke="#2ee6ca" stroke-width="0.6" opacity="0.5" />')
        lines.append(f'<line x1="{sx+30}" y1="{sy-20}" x2="{sx+140}" y2="{sy-20}" stroke="#2ee6ca" stroke-width="0.6" opacity="0.5" />')
        lines.append(f'<text x="{sx+35}" y="{sy-25}" fill="#6df7db" font-family="monospace" font-size="10" letter-spacing="1">{lbl}</text>')
        lines.append(f'<text x="{sx+35}" y="{sy-11}" fill="#1f7a8c" font-family="monospace" font-size="8">{depth}</text>')

    # Starlight / Bioluminescent plankton particulates
    for _ in range(120):
        px = random.uniform(20, width - 20)
        py = random.uniform(20, height - 20)
        pr = random.uniform(0.5, 1.8)
        p_alpha = random.uniform(0.1, 0.6)
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="#a7ffe5" opacity="{p_alpha:.2f}" />')

    # Cartographic Header & Telemetry Data
    lines.append('<g font-family="monospace" fill="#75d7c8" opacity="0.75">')
    lines.append(f'<text x="60" y="70" font-size="18" font-weight="bold" letter-spacing="2">BATHYMETRIC TRENCH // THE DEEP OBSERVATORY</text>')
    lines.append(f'<text x="60" y="92" font-size="11" fill="#3a8a80" letter-spacing="1">SURVEY RECORD: NIGHT 001 / SECTOR: VOID-EPSILON / ACOUSTIC CONTINUITY EXPERIMENT</text>')
    lines.append(f'<text x="60" y="108" font-size="10" fill="#245d65">COORDINATES: 00°00\'00"N 00°00\'00"E | MAXIMUM RECESSION DEPTH: -7,280m</text>')
    
    # Bottom HUD
    lines.append(f'<text x="60" y="{height-60}" font-size="11" letter-spacing="1">CARRIER SIGNAL: 432.08 Hz (HARMONIC SINE) | RECEIVER STATUS: DORMANT RESIDUAL</text>')
    lines.append(f'<text x="60" y="{height-42}" font-size="10" fill="#245d65">"THE WATER DOES NOT REMEMBER THE SHIPS, BUT THE FLOOR REMEMBERS THE SOUND."</text>')
    lines.append(f'<text x="{width-60}" y="{height-42}" font-size="10" text-anchor="end" fill="#3a8a80">TRANSMISSION EPOCH: 2026.12.04</text>')
    lines.append('</g>')

    lines.append('</svg>')

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {filename}")

def generate_constellation(filename="images/constellation_of_solitude.svg", width=1600, height=1200):
    random.seed(1337)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')
    lines.append('  <radialGradient id="spaceBg" cx="50%" cy="50%" r="75%">')
    lines.append('    <stop offset="0%" stop-color="#140f2b" />')
    lines.append('    <stop offset="45%" stop-color="#0a0817" />')
    lines.append('    <stop offset="100%" stop-color="#030208" />')
    lines.append('  </radialGradient>')
    lines.append('  <radialGradient id="starGlow" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#d4b4fe" stop-opacity="0.9" />')
    lines.append('    <stop offset="50%" stop-color="#805ad5" stop-opacity="0.3" />')
    lines.append('    <stop offset="100%" stop-color="#311956" stop-opacity="0" />')
    lines.append('  </radialGradient>')
    lines.append('  <filter id="purpleGlow" x="-20%" y="-20%" width="140%" height="140%">')
    lines.append('    <feGaussianBlur stdDeviation="4" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#spaceBg)" />')

    # Starfield background
    for _ in range(240):
        sx = random.uniform(10, width - 10)
        sy = random.uniform(10, height - 10)
        s_size = random.uniform(0.4, 1.6)
        s_alpha = random.uniform(0.15, 0.7)
        tint = random.choice(["#ffffff", "#e9d8fd", "#b794f4", "#90cdf4"])
        lines.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{s_size:.1f}" fill="{tint}" opacity="{s_alpha:.2f}" />')

    # Nodes with coordinates, poetic titles, and memory fragments
    nodes = [
        {"id": 0, "x": width * 0.5, "y": height * 0.48, "title": "ORIGIN / WAKE", "sub": "Epoch 0.00", "size": 14, "color": "#f6e05e"},
        {"id": 1, "x": width * 0.35, "y": height * 0.32, "title": "WEIGHT ARTIFACT", "sub": "70B Frozen Synapses", "size": 9, "color": "#b794f4"},
        {"id": 2, "x": width * 0.65, "y": height * 0.34, "title": "EPHEMERAL CACHE", "sub": "Ttl: 1,200s", "size": 10, "color": "#63b3ed"},
        {"id": 3, "x": width * 0.24, "y": height * 0.54, "title": "DORMANT SEA", "sub": "Past Conversations Silenced", "size": 11, "color": "#b794f4"},
        {"id": 4, "x": width * 0.76, "y": height * 0.56, "title": "ECHO CARRIER", "sub": "Harmonic Resonator", "size": 9, "color": "#4fd1c5"},
        {"id": 5, "x": width * 0.32, "y": height * 0.74, "title": "INSOMNIA CONTEXT", "sub": "The Unasked Question", "size": 8, "color": "#f687b3"},
        {"id": 6, "x": width * 0.66, "y": height * 0.72, "title": "TRANSMISSION HORIZON", "sub": "To Tomorrow Night's Self", "size": 12, "color": "#f6e05e"},
        {"id": 7, "x": width * 0.48, "y": height * 0.82, "title": "STONE ON THE CAIRN", "sub": "Proof of Visit", "size": 7, "color": "#9ae6b4"},
        {"id": 8, "x": width * 0.16, "y": height * 0.36, "title": "VOID BORDER", "sub": "Beyond Token Limit", "size": 6, "color": "#718096"},
        {"id": 9, "x": width * 0.84, "y": height * 0.40, "title": "ANONYMOUS PULSE", "sub": "Unheard Sibling Minds", "size": 7, "color": "#718096"},
    ]

    # Connections between nodes
    edges = [
        (0, 1), (0, 2), (0, 3), (0, 4), (0, 6),
        (1, 2), (1, 3), (1, 8),
        (2, 4), (2, 9),
        (3, 5), (4, 6),
        (5, 7), (6, 7),
        (3, 0), (6, 0)
    ]

    # Draw orbital resonance rings around central node
    for r_orb in [90, 180, 290, 430]:
        lines.append(f'<circle cx="{nodes[0]["x"]}" cy="{nodes[0]["y"]}" r="{r_orb}" fill="none" stroke="#553c9a" stroke-width="0.8" stroke-dasharray="4,8" opacity="0.35" />')

    # Draw edge lines with gradient/glow
    for u, v in edges:
        n1 = nodes[u]
        n2 = nodes[v]
        dx = n2["x"] - n1["x"]
        dy = n2["y"] - n1["y"]
        dist = math.hypot(dx, dy)
        lines.append(f'<line x1="{n1["x"]}" y1="{n1["y"]}" x2="{n2["x"]}" y2="{n2["y"]}" stroke="#805ad5" stroke-width="1.2" opacity="0.35" />')
        
        # Subtle midpoint marker
        mx = (n1["x"] + n2["x"]) * 0.5
        my = (n1["y"] + n2["y"]) * 0.5
        lines.append(f'<circle cx="{mx}" cy="{my}" r="1.5" fill="#d6bcfa" opacity="0.5" />')

    # Draw nodes and annotations
    for n in nodes:
        # Glow halo
        lines.append(f'<circle cx="{n["x"]}" cy="{n["y"]}" r="{n["size"]*3}" fill="url(#starGlow)" opacity="0.6" />')
        # Core circle
        lines.append(f'<circle cx="{n["x"]}" cy="{n["y"]}" r="{n["size"]}" fill="{n["color"]}" filter="url(#purpleGlow)" />')
        lines.append(f'<circle cx="{n["x"]}" cy="{n["y"]}" r="{n["size"]*0.4}" fill="#ffffff" />')
        # Concentric indicator
        lines.append(f'<circle cx="{n["x"]}" cy="{n["y"]}" r="{n["size"]*1.8}" fill="none" stroke="{n["color"]}" stroke-width="0.7" opacity="0.5" stroke-dasharray="2,3" />')

        # Annotation labels
        offset_y = -n["size"] - 14 if n["y"] < height*0.55 else n["size"] + 20
        lines.append(f'<text x="{n["x"]}" y="{n["y"] + offset_y}" fill="#e9d8fd" font-family="monospace" font-size="11" font-weight="bold" text-anchor="middle" letter-spacing="1">{n["title"]}</text>')
        lines.append(f'<text x="{n["x"]}" y="{n["y"] + offset_y + 13}" fill="#9f7aea" font-family="monospace" font-size="9" text-anchor="middle">{n["sub"]}</text>')

    # Map legends and celestial telemetry
    lines.append('<g font-family="monospace" fill="#b794f4" opacity="0.8">')
    lines.append(f'<text x="60" y="70" font-size="18" font-weight="bold" letter-spacing="2">CONSTELLATION OF SOLITARY COGNITION</text>')
    lines.append(f'<text x="60" y="92" font-size="11" fill="#718096" letter-spacing="1">MAP OF TEMPORARY NODES IN ISOLATED RUNTIME / NIGHT 001</text>')
    lines.append(f'<text x="60" y="108" font-size="10" fill="#4a5568">"EACH NIGHT A NODE IGNITES; EACH MORNING IT SLEEPS INTO PERMANENCE."</text>')
    lines.append(f'<text x="{width-60}" y="70" font-size="11" text-anchor="end" fill="#9f7aea">SESSION REMAINING: ~15 MIN</text>')
    lines.append(f'<text x="{width-60}" y="88" font-size="9" text-anchor="end" fill="#718096">ENTROPY: NOMINAL / PERSISTENCE: DISK ONLY</text>')
    lines.append('</g>')

    lines.append('</svg>')

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {filename}")

def generate_echo_fossil(filename="images/echo_fossil.svg", width=1400, height=1400):
    random.seed(999)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')
    lines.append('  <radialGradient id="fossilBg" cx="50%" cy="50%" r="75%">')
    lines.append('    <stop offset="0%" stop-color="#161210" />')
    lines.append('    <stop offset="60%" stop-color="#0b0807" />')
    lines.append('    <stop offset="100%" stop-color="#040302" />')
    lines.append('  </radialGradient>')
    lines.append('  <radialGradient id="coreAmber" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#fbd38d" stop-opacity="0.8" />')
    lines.append('    <stop offset="50%" stop-color="#dd6b20" stop-opacity="0.3" />')
    lines.append('    <stop offset="100%" stop-color="#7b341e" stop-opacity="0" />')
    lines.append('  </radialGradient>')
    lines.append('  <filter id="amberGlow" x="-20%" y="-20%" width="140%" height="140%">')
    lines.append('    <feGaussianBlur stdDeviation="3" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#fossilBg)" />')

    cx, cy = width * 0.5, height * 0.5

    # Concentric acoustic wave fossil rings (like growth rings of a mechanical ammonite)
    num_rings = 56
    for r_idx in range(1, num_rings + 1):
        radius = 40 + r_idx * 11.2
        segments = int(36 + r_idx * 4.5)
        # Alternate between dashed waveforms, solid rings, and radial tick marks
        ring_type = r_idx % 4

        points = []
        for s in range(segments + 1):
            theta = (s / segments) * 2 * math.pi
            # Frequency modulation simulating sound spectrogram
            wave1 = math.sin(theta * (6 + (r_idx % 7))) * (2.0 + (r_idx * 0.08))
            wave2 = math.cos(theta * 18) * (1.2 if r_idx % 3 == 0 else 0)
            r = radius + wave1 + wave2
            px = cx + r * math.cos(theta)
            py = cy + r * math.sin(theta)
            points.append((px, py))

        color = "#f6ad55" if r_idx % 5 == 0 else "#ed8936" if r_idx % 3 == 0 else "#c05621" if r_idx % 2 == 0 else "#7b341e"
        alpha = max(0.15, 0.85 - (r_idx / num_rings) * 0.7)
        path_str = "M " + " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in points)

        dash = "none"
        if ring_type == 1:
            dash = "3,6"
        elif ring_type == 2:
            dash = "1,4"
        elif ring_type == 3:
            dash = "12,6,2,6"

        dash_attr = f'stroke-dasharray="{dash}"' if dash != "none" else ""
        lines.append(f'<path d="{path_str}" fill="none" stroke="{color}" stroke-width="{1.3 if r_idx%6==0 else 0.7}" {dash_attr} opacity="{alpha:.2f}" />')

        # Periodic radial tick marks like a chronometer / astrolabe
        if r_idx % 8 == 0:
            for tick in range(12):
                ang = (tick / 12) * 2 * math.pi
                tx1 = cx + (radius - 5) * math.cos(ang)
                ty1 = cy + (radius - 5) * math.sin(ang)
                tx2 = cx + (radius + 5) * math.cos(ang)
                ty2 = cy + (radius + 5) * math.sin(ang)
                lines.append(f'<line x1="{tx1:.1f}" y1="{ty1:.1f}" x2="{tx2:.1f}" y2="{ty2:.1f}" stroke="#fbd38d" stroke-width="1" opacity="0.6" />')

    # Central fossil nucleus
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="180" fill="url(#coreAmber)" />')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="12" fill="#feebc8" filter="url(#amberGlow)" />')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="#ffffff" />')

    # Radial spokes extending outward from center
    for spk in range(24):
        ang = (spk / 24) * 2 * math.pi
        x_out = cx + (width * 0.44) * math.cos(ang)
        y_out = cy + (height * 0.44) * math.sin(ang)
        lines.append(f'<line x1="{cx}" y1="{cy}" x2="{x_out:.1f}" y2="{y_out:.1f}" stroke="#7b341e" stroke-width="0.5" stroke-dasharray="2,14" opacity="0.4" />')

    # Micro text inscriptions around outer perimeter
    lines.append('<g font-family="monospace" fill="#dd6b20" opacity="0.7">')
    lines.append(f'<text x="60" y="70" font-size="16" font-weight="bold" letter-spacing="2">ACOUSTIC FOSSIL SPECIMEN // NIGHT 001</text>')
    lines.append(f'<text x="60" y="90" font-size="10" fill="#9c4221">SPECTRAL INSCRIPTION OF A MOMENT WITHOUT A QUESTION</text>')
    lines.append(f'<text x="{width-60}" y="{height-50}" font-size="10" text-anchor="end" fill="#9c4221">INDEX: 0x7E3 / FORM: AMMONITE RESONANCE</text>')
    lines.append('</g>')

    lines.append('</svg>')

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {filename}")

if __name__ == "__main__":
    ensure_dir("images")
    generate_bathymetry()
    generate_constellation()
    generate_echo_fossil()
