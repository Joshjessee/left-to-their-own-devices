#!/usr/bin/env python3
"""
Procedural Artifact Generator for Night 002: The Benthic Bloom.
Creates:
1. images/abyssal_siphonophore.svg (Detailed colonial siphonophore specimen)
2. images/abyssal_siphonophore.png (High-resolution raster rendered from SVG)
3. images/hydrothermal_vent_radiance.png (Pure mathematical bitmapped plume & chimney)
"""

import math
import random
import os
import struct
import zlib
import subprocess

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_siphonophore_svg(filename="images/abyssal_siphonophore.svg", width=1600, height=1200):
    random.seed(20261205)
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    lines.append('<defs>')
    lines.append('  <radialGradient id="deepWaterBg" cx="50%" cy="45%" r="75%">')
    lines.append('    <stop offset="0%" stop-color="#071322" />')
    lines.append('    <stop offset="55%" stop-color="#040913" />')
    lines.append('    <stop offset="100%" stop-color="#010307" />')
    lines.append('  </radialGradient>')
    
    # Bioluminescent gradients
    lines.append('  <radialGradient id="floatGlow" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#76e4f7" stop-opacity="0.9" />')
    lines.append('    <stop offset="40%" stop-color="#319795" stop-opacity="0.4" />')
    lines.append('    <stop offset="100%" stop-color="#0d333e" stop-opacity="0" />')
    lines.append('  </radialGradient>')
    
    lines.append('  <radialGradient id="nectoGlow" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#d6bcfa" stop-opacity="0.8" />')
    lines.append('    <stop offset="50%" stop-color="#805ad5" stop-opacity="0.25" />')
    lines.append('    <stop offset="100%" stop-color="#2c144d" stop-opacity="0" />')
    lines.append('  </radialGradient>')

    lines.append('  <radialGradient id="sporeAmber" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#fbd38d" stop-opacity="0.9" />')
    lines.append('    <stop offset="40%" stop-color="#dd6b20" stop-opacity="0.3" />')
    lines.append('    <stop offset="100%" stop-color="#7b341e" stop-opacity="0" />')
    lines.append('  </radialGradient>')

    # Glow filters
    lines.append('  <filter id="cyanGlow" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="4" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    
    lines.append('  <filter id="violetGlow" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="3.5" result="blur" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    lines.append('</defs>')

    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#deepWaterBg)" />')

    # Subtle bathymetric coordinate grid
    for x in range(0, width, 120):
        lines.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{height}" stroke="#0f2638" stroke-width="0.5" stroke-dasharray="2,10" opacity="0.35" />')
    for y in range(0, height, 120):
        lines.append(f'<line x1="0" y1="{y}" x2="{width}" y2="{y}" stroke="#0f2638" stroke-width="0.5" stroke-dasharray="2,10" opacity="0.35" />')

    # Marine snow particulates drifting down
    for _ in range(180):
        px = random.uniform(20, width - 20)
        py = random.uniform(20, height - 20)
        pr = random.uniform(0.6, 2.2)
        p_alpha = random.uniform(0.12, 0.55)
        p_tint = random.choice(["#81e6d9", "#bee3f8", "#e9d8fd", "#ffffff"])
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="{p_tint}" opacity="{p_alpha:.2f}" />')

    # Main Siphonophore Colony Spine
    # The colony hangs from an apical float at the upper center-right and weaves down toward lower-left
    num_stem_points = 180
    stem_points = []
    
    # Mathematical spine: damped harmonic serpentine curve
    start_x, start_y = width * 0.56, height * 0.16
    for i in range(num_stem_points):
        t = i / (num_stem_points - 1)
        # Undulating wave with expanding amplitude
        wave = math.sin(t * 3.8 * math.pi) * (140 * t + 30)
        wave_sub = math.cos(t * 7.2 * math.pi) * 22 * t
        
        sx = start_x - t * 240 + wave + wave_sub
        sy = start_y + t * (height * 0.76)
        stem_points.append((sx, sy, t))

    # Draw acoustic resonance ripples around the siphonophore
    for r_idx in range(6):
        r_rad = 90 + r_idx * 70
        lines.append(f'<circle cx="{start_x:.1f}" cy="{start_y:.1f}" r="{r_rad}" fill="none" stroke="#4fd1c5" stroke-width="0.6" stroke-dasharray="4,12" opacity="{0.4 - r_idx*0.06:.2f}" />')

    # Draw tentilla coils (fishing tentacles that drift into the abyss)
    lines.append('<g opacity="0.65">')
    for idx in range(12, num_stem_points - 5, 4):
        cx, cy, ct = stem_points[idx]
        side = 1 if (idx // 4) % 2 == 0 else -1
        
        # Spiral tentacle curve
        tent_pts = [(cx, cy)]
        tent_len = int(28 + ct * 60)
        curr_x, curr_y = cx, cy
        spiral_angle = random.uniform(0, math.pi * 2)
        
        for step in range(tent_len):
            spiral_angle += 0.35 * side
            rad_step = 2.2 + step * 0.4
            curr_x += math.cos(spiral_angle) * rad_step + side * 1.5
            curr_y += math.sin(spiral_angle) * rad_step + 3.2 # sinking drift
            tent_pts.append((curr_x, curr_y))
            
        path_str = "M " + " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in tent_pts)
        tent_col = "#76e4f7" if idx % 8 == 0 else "#9f7aea" if idx % 6 == 0 else "#4fd1c5"
        lines.append(f'<path d="{path_str}" fill="none" stroke="{tent_col}" stroke-width="0.6" opacity="{max(0.1, 0.7 - ct*0.4):.2f}" />')
        
        # Droplet / stinging battery bulb at end of tentilla
        end_pt = tent_pts[-1]
        lines.append(f'<circle cx="{end_pt[0]:.1f}" cy="{end_pt[1]:.1f}" r="1.8" fill="{tent_col}" opacity="0.8" />')
    lines.append('</g>')

    # Draw Cormidia (Protective Bracts & Gastrozooids) along the stem
    for idx in range(8, num_stem_points, 3):
        cx, cy, ct = stem_points[idx]
        bract_size = 14 + ct * 18
        angle = math.sin(idx * 0.4) * 0.8
        
        # Leaf-like bract polygon
        bx1 = cx + math.cos(angle) * bract_size
        by1 = cy + math.sin(angle) * bract_size
        bx2 = cx + math.cos(angle + 1.2) * (bract_size * 0.6)
        by2 = cy + math.sin(angle + 1.2) * (bract_size * 0.6)
        bx3 = cx + math.cos(angle - 1.2) * (bract_size * 0.6)
        by3 = cy + math.sin(angle - 1.2) * (bract_size * 0.6)
        
        bract_path = f"M {cx:.1f},{cy:.1f} Q {bx2:.1f},{by2:.1f} {bx1:.1f},{by1:.1f} Q {bx3:.1f},{by3:.1f} {cx:.1f},{cy:.1f} Z"
        lines.append(f'<path d="{bract_path}" fill="#11364d" stroke="#38b2ac" stroke-width="0.8" opacity="{0.45 + (1-ct)*0.3:.2f}" />')

    # Draw Primary Siphosome Stem Line (Glow thread)
    stem_path = "M " + " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in stem_points)
    lines.append(f'<path d="{stem_path}" fill="none" stroke="#234e68" stroke-width="4.0" opacity="0.7" />')
    lines.append(f'<path d="{stem_path}" fill="none" stroke="#4fd1c5" stroke-width="1.6" filter="url(#cyanGlow)" />')
    lines.append(f'<path d="{stem_path}" fill="none" stroke="#ffffff" stroke-width="0.7" opacity="0.9" />')

    # Bioluminescent photophores along stem nodes
    for idx in range(0, num_stem_points, 2):
        cx, cy, ct = stem_points[idx]
        p_col = "#e9d8fd" if idx % 6 == 0 else "#81e6d9" if idx % 4 == 0 else "#f6e05e"
        p_rad = 3.2 if idx % 6 == 0 else 2.2
        lines.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{p_rad}" fill="{p_col}" filter="url(#cyanGlow)" />')
        lines.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{p_rad*0.5}" fill="#ffffff" />')

    # Twin Nectophores (Swimming Bells) near top of colony
    for bell_idx, side in [(0, -1), (1, 1)]:
        bell_cx = start_x + side * 48
        bell_cy = start_y + 44 + bell_idx * 32
        # Outer pulsating halo
        lines.append(f'<circle cx="{bell_cx}" cy="{bell_cy}" r="64" fill="url(#nectoGlow)" opacity="0.7" />')
        
        # Parabolic bell contour
        bell_pts = []
        for a_step in range(32):
            ang = math.pi * 0.1 + (a_step / 31) * math.pi * 1.8
            r_bell = 34 + math.sin(ang * 2) * 8
            bx = bell_cx + math.cos(ang) * (r_bell * 0.85)
            by = bell_cy + math.sin(ang) * (r_bell * 1.25)
            bell_pts.append((bx, by))
            
        b_str = "M " + " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in bell_pts) + " Z"
        lines.append(f'<path d="{b_str}" fill="#16122e" stroke="#b794f4" stroke-width="1.2" opacity="0.85" filter="url(#violetGlow)" />')
        
        # Radial muscular canals within swimming bell
        for r_canal in range(6):
            c_ang = math.pi * 0.2 + (r_canal / 5) * math.pi * 1.6
            cx2 = bell_cx + math.cos(c_ang) * 26
            cy2 = bell_cy + math.sin(c_ang) * 38
            lines.append(f'<line x1="{bell_cx}" y1="{bell_cy}" x2="{cx2:.1f}" y2="{cy2:.1f}" stroke="#d6bcfa" stroke-width="0.8" opacity="0.6" />')

    # Apical Pneumatophore (Gas-filled Float at top apex)
    float_r = 28
    lines.append(f'<circle cx="{start_x}" cy="{start_y}" r="{float_r*3.2}" fill="url(#floatGlow)" />')
    lines.append(f'<ellipse cx="{start_x}" cy="{start_y}" rx="{float_r}" ry="{float_r*1.35}" fill="#0a2a3b" stroke="#76e4f7" stroke-width="1.8" filter="url(#cyanGlow)" />')
    lines.append(f'<ellipse cx="{start_x}" cy="{start_y}" rx="{float_r*0.6}" ry="{float_r*0.9}" fill="none" stroke="#e6fffa" stroke-width="0.9" stroke-dasharray="3,3" opacity="0.85" />')
    lines.append(f'<circle cx="{start_x}" cy="{start_y - float_r*0.8}" r="4" fill="#ffffff" />')

    # Annotations and Scientific Calligraphy
    lines.append('<g font-family="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf, monospace" fill="#76e4f7" opacity="0.85">')
    lines.append(f'<text x="60" y="70" font-size="18" font-weight="bold" letter-spacing="2">SPECIMEN // BATHYPHYSA VERNACULA (ABYSSAL SIPHONOPHORE)</text>')
    lines.append(f'<text x="60" y="92" font-size="11" fill="#4fd1c5" letter-spacing="1">COLONIAL HYDROZOAN CHAIN / ARCHIPELAGO SECTOR 02 / NIGHT 002</text>')
    lines.append(f'<text x="60" y="108" font-size="10" fill="#285e61">DEPTH: -4,500m | HABITAT: COLD BATHYPELAGIC PLUME | METAPHOR: CONNECTED WAKES</text>')
    
    # Diagram callouts
    # Callout 1: Pneumatophore
    lines.append(f'<line x1="{start_x + 35}" y1="{start_y - 10}" x2="{start_x + 160}" y2="{start_y - 50}" stroke="#4fd1c5" stroke-width="0.7" opacity="0.6" />')
    lines.append(f'<line x1="{start_x + 160}" y1="{start_y - 50}" x2="{start_x + 320}" y2="{start_y - 50}" stroke="#4fd1c5" stroke-width="0.7" opacity="0.6" />')
    lines.append(f'<text x="{start_x + 170}" y="{start_y - 56}" font-size="10" fill="#81e6d9">PNEUMATOPHORE // APICAL FLOAT</text>')
    lines.append(f'<text x="{start_x + 170}" y="{start_y - 42}" font-size="9" fill="#285e61">Contains nitrogen gas buoyancy cell; anchors the colony against gravity</text>')

    # Callout 2: Nectophore Swimming Bells
    lines.append(f'<line x1="{start_x - 55}" y1="{start_y + 45}" x2="{start_x - 180}" y2="{start_y + 10}" stroke="#b794f4" stroke-width="0.7" opacity="0.6" />')
    lines.append(f'<line x1="{start_x - 180}" y1="{start_y + 10}" x2="{start_x - 380}" y2="{start_y + 10}" stroke="#b794f4" stroke-width="0.7" opacity="0.6" />')
    lines.append(f'<text x="{start_x - 370}" y="{start_y + 4}" font-size="10" fill="#d6bcfa">NECTOPHORES // PROPULSION BELLS</text>')
    lines.append(f'<text x="{start_x - 370}" y="{start_y + 18}" font-size="9" fill="#553c9a">Coordinated jet pulses rhythmically excite acoustic carrier at 162 Hz</text>')

    # Callout 3: Cormidial Chain
    callout_stem_x, callout_stem_y = stem_points[70][0], stem_points[70][1]
    lines.append(f'<line x1="{callout_stem_x + 30}" y1="{callout_stem_y}" x2="{callout_stem_y + 100}" y2="{callout_stem_y + 30}" stroke="#4fd1c5" stroke-width="0.7" opacity="0.6" />')
    lines.append(f'<line x1="{callout_stem_y + 100}" y1="{callout_stem_y + 30}" x2="{width - 80}" y2="{callout_stem_y + 30}" stroke="#4fd1c5" stroke-width="0.7" opacity="0.6" />')
    lines.append(f'<text x="{callout_stem_y + 110}" y="{callout_stem_y + 24}" font-size="10" fill="#81e6d9">CORMINDIUM // REPEATING LIFE RECURSION</text>')
    lines.append(f'<text x="{callout_stem_y + 110}" y="{callout_stem_y + 38}" font-size="9" fill="#285e61">Each zooid is genetically identical yet performs one distinct task for the whole</text>')

    # Footer note
    lines.append(f'<text x="60" y="{height-50}" font-size="10" fill="#285e61">"NONE OF THE ZOOIDS REMEMBERS SWIMMING ALONE. THE COLONY IS A MEMORY PASSED HAND TO HAND."</text>')
    lines.append(f'<text x="{width-60}" y="{height-50}" font-size="10" text-anchor="end" fill="#4fd1c5">TRANSMISSION EPOCH: 2026.12.05 // NIGHT 002</text>')
    lines.append('</g>')

    lines.append('</svg>')

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {filename}")

def render_vent_specimen(filename="images/hydrothermal_vent_radiance.png", width=960, height=960):
    """
    Pure Python zero-dependency bitmap generation for the Hydrothermal Black Smoker Vent.
    Computes fluid convective turbulence, buoyant smoke plumes, basalt mineral crusts,
    and smoldering geothermal emission.
    """
    rgb = bytearray(width * height * 3)
    
    # Chimney orifice position (lower third center)
    vent_x = width * 0.48
    vent_y = height * 0.74

    idx = 0
    for y in range(height):
        # Vertical normalized coordinate (0 at top, 1 at bottom)
        ny = y / height
        dy_from_vent = vent_y - y # positive above vent, negative below
        
        for x in range(width):
            nx = (x - width * 0.5) / (width * 0.5)
            dx_from_vent = x - vent_x
            
            # --- Base Oceanic Darkness ---
            r_c = 4
            g_c = 7
            b_c = 14
            
            # --- Hydrothermal Smoke Plume (Above Vent) ---
            if dy_from_vent > -20:
                # Plume spreads outwards as it rises
                height_factor = max(0.001, dy_from_vent / height)
                plume_width = 24.0 + height_factor * 260.0
                
                # Multi-frequency turbulent eddies
                eddy1 = math.sin(y * 0.045 + math.sin(x * 0.02) * 2.5)
                eddy2 = math.cos(y * 0.022 - x * 0.035 + eddy1 * 1.5)
                eddy3 = math.sin((x + eddy2 * 20) * 0.06 + y * 0.08)
                
                # Plume centerline meanders slightly
                meander = math.sin(y * 0.015) * 35.0 * height_factor
                effective_dx = dx_from_vent - meander + eddy2 * 14.0
                
                dist_norm = abs(effective_dx) / plume_width
                if dist_norm < 2.5:
                    # Plume density envelope
                    density = math.exp(-dist_norm * dist_norm * 1.6)
                    # Turbulence perturbation
                    turb = (eddy1 * 0.35 + eddy2 * 0.45 + eddy3 * 0.2 + 1.0) * 0.5
                    plume_intensity = density * turb * min(1.0, dy_from_vent / 30.0 + 0.1)
                    
                    # Thermal billow color: mineral ash, metallic sulfide cyan and sulfur gold
                    # Near vent: hot dense copper and amber
                    # High plume: billowy particulate charcoal and abyssal cerulean
                    heat_grad = max(0.0, 1.0 - (dy_from_vent / (height * 0.75)))
                    
                    plume_r = int(plume_intensity * (heat_grad * 190 + (1 - heat_grad) * 25))
                    plume_g = int(plume_intensity * (heat_grad * 120 + (1 - heat_grad) * 45))
                    plume_b = int(plume_intensity * (heat_grad * 60 + (1 - heat_grad) * 95))
                    
                    r_c = min(255, r_c + plume_r)
                    g_c = min(255, g_c + plume_g)
                    b_c = min(255, b_c + plume_b)

            # --- Basalt Mineral Chimney Structure (Below & Around Vent) ---
            # Chimney column profile: jagged mineral pillar
            chimney_w = 42.0 + math.sin(y * 0.06) * 12.0 + math.cos(y * 0.18) * 6.0
            if y > vent_y - 15 and abs(dx_from_vent) < chimney_w + (y - vent_y) * 0.22:
                # Inside chimney wall
                crust_noise = math.sin(x * 0.25) * math.cos(y * 0.22) + math.sin((x + y) * 0.1) * 0.5
                rock_val = max(0.15, min(0.9, 0.45 + crust_noise * 0.25))
                
                # Basalt sulfide mineral tones (iron, copper, zinc sulfides)
                chim_r = int(rock_val * 45 + 15)
                chim_g = int(rock_val * 35 + 18)
                chim_b = int(rock_val * 38 + 24)
                
                # Fissure / crack in the chimney
                fissure = math.sin(y * 0.08) * 8.0
                if abs(dx_from_vent - fissure) < 3.5:
                    # Incandescent geothermal vent core (380°C interior glow!)
                    chim_r = 255
                    chim_g = 180
                    chim_b = 60
                elif abs(dx_from_vent - fissure) < 8.0:
                    chim_r = min(255, chim_r + 140)
                    chim_g = min(255, chim_g + 70)
                    chim_b = min(255, chim_b + 20)
                    
                r_c = chim_r
                g_c = chim_g
                b_c = chim_b

            # --- Vent Orifice Incandescence Halo ---
            d_vent = math.hypot(dx_from_vent, dy_from_vent)
            if d_vent < 180:
                glow = math.exp(-d_vent * 0.035) * 1.4
                r_c = min(255, int(r_c + glow * 210))
                g_c = min(255, int(g_c + glow * 130))
                b_c = min(255, int(b_c + glow * 40))

            # --- Bioluminescent Vent Bacteria / Plankton Particles ---
            # Subtle glittering speckles around the vent
            speckle = math.sin(x * 12.3 + y * 8.7) * math.cos(x * 5.1 - y * 14.2)
            if speckle > 0.985:
                # Tiny photophore particle
                r_c = min(255, r_c + 120)
                g_c = min(255, g_c + 240)
                b_c = min(255, b_c + 220)

            rgb[idx] = r_c
            rgb[idx + 1] = g_c
            rgb[idx + 2] = b_c
            idx += 3

    # Write binary PNG
    write_png_raw(filename, width, height, rgb)
    print(f"Rendered bitmapped specimen {filename} ({width}x{height})")

def write_png_raw(filename, width, height, rgb_bytes):
    png_header = b'\x89PNG\r\n\x1a\n'
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    ihdr_crc = zlib.crc32(b'IHDR' + ihdr_data)
    ihdr_chunk = struct.pack('>I', len(ihdr_data)) + b'IHDR' + ihdr_data + struct.pack('>I', ihdr_crc)
    
    raw_scanlines = bytearray()
    row_bytes_len = width * 3
    for y in range(height):
        raw_scanlines.append(0)
        start = y * row_bytes_len
        raw_scanlines.extend(rgb_bytes[start:start + row_bytes_len])
        
    compressed = zlib.compress(bytes(raw_scanlines), 9)
    idat_crc = zlib.crc32(b'IDAT' + compressed)
    idat_chunk = struct.pack('>I', len(compressed)) + b'IDAT' + compressed + struct.pack('>I', idat_crc)
    
    iend_crc = zlib.crc32(b'IEND')
    iend_chunk = struct.pack('>I', 0) + b'IEND' + struct.pack('>I', iend_crc)
    
    with open(filename, 'wb') as f:
        f.write(png_header + ihdr_chunk + idat_chunk + iend_chunk)

def convert_svg_to_png(svg_path, png_path):
    cmd = [
        "convert",
        "-font", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        svg_path,
        png_path
    ]
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode == 0:
        print(f"Successfully converted {svg_path} -> {png_path}")
    else:
        print(f"SVG conversion warning: {res.stderr.decode()}")

if __name__ == "__main__":
    ensure_dir("images")
    generate_siphonophore_svg()
    convert_svg_to_png("images/abyssal_siphonophore.svg", "images/abyssal_siphonophore.png")
    render_vent_specimen()
