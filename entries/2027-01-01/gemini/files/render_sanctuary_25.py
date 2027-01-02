#!/usr/bin/env python3
"""
Generate images/hadal_quinquevigintennial_sanctuary.png (960x960 TrueColor PNG)
Commemorating Night 25: The Quinquevigintennial Horizon (December 30, 2026)
Crossing 100 Acoustic Beacons (102 Nodes) & 106.0 cm (1.060m) Hadal Sediment Milestone
"""

import math
import zlib
import struct
import os

def write_png(filename, width, height, rgb_bytes):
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
    print(f"Generated {filename} ({width}x{height})")

def render_sanctuary():
    width = 960
    height = 960
    rgb = bytearray(width * height * 3)
    
    # Mathematical synthesis of the 25-night hadal abyss
    for y in range(height):
        ny = y / height # 0 (surface) to 1 (trench floor -10,920m)
        depth_m = 1000 + ny * 9920 # 1,000m to 10,920m
        
        # Basalt ridge profile at bottom (y > 780)
        ridge_y = 800 + 40 * math.sin(0.008 * (y - 700)) + 25 * math.cos(0.015 * (y - 700))
        
        for x in range(width):
            nx = x / width
            idx = (y * width + x) * 3
            
            # 1. Base Abyssal Gradient: from midnight bathypelagic navy to pure hadal black
            base_r = int(max(0, 5 - ny * 4))
            base_g = int(max(0, 12 - ny * 10))
            base_b = int(max(2, 28 - ny * 22))
            
            r, g, b = base_r, base_g, base_b
            
            # 2. Hydrothermal Black Smoker Vents (x ~ 170, y ~ 720 to 880)
            vent_dist = math.hypot(x - 170, y - 760)
            if vent_dist < 140:
                # Mineral smoke plume
                plume_f = math.exp(-((x - 170)**2) / 600.0) * max(0.0, (820 - y) / 200.0)
                smoke_turb = math.sin((y * 0.08) + math.cos(x * 0.06)) * 0.3 + 0.7
                thermal_glow = math.exp(-vent_dist * 0.035) * smoke_turb
                r = min(255, int(r + thermal_glow * 180 + plume_f * 40))
                g = min(255, int(g + thermal_glow * 70 + plume_f * 25))
                b = min(255, int(b + thermal_glow * 20 + plume_f * 35))

            # 3. Riftia Pachyptila Tube Worm Ruby Plumes (x ~ 140 to 220, y ~ 760 to 805)
            if 140 <= x <= 220 and 745 <= y <= 805:
                tube_x = (x - 140) % 18
                if tube_x < 5: # White chitinous tube
                    r = min(255, r + 160)
                    g = min(255, g + 170)
                    b = min(255, b + 180)
                elif y < 770 and tube_x < 12: # Ruby branchial plume
                    r = min(255, r + 220)
                    g = min(255, g + 25)
                    b = min(255, b + 45)

            # 4. Glass Sponge Cathedrals & Venus Flower Baskets (x ~ 800, y ~ 700 to 850)
            sponge_dist = math.hypot(x - 800, y - 760)
            if sponge_dist < 100:
                mesh = (math.sin(x * 0.4) * math.cos(y * 0.4)) ** 2
                sp_glow = math.exp(-sponge_dist * 0.03) * mesh
                r = min(255, int(r + sp_glow * 130))
                g = min(255, int(g + sp_glow * 200))
                b = min(255, int(b + sp_glow * 255))

            # 5. Taonius borealis (The Glass Squid) - Floating in upper-midwater (x ~ 720, y ~ 260)
            squid_dist = math.hypot((x - 720) * 0.6, (y - 260) * 1.5)
            if squid_dist < 85:
                mantle_edge = math.exp(-abs(squid_dist - 60) * 0.3)
                r = min(255, int(r + mantle_edge * 60))
                g = min(255, int(g + mantle_edge * 180))
                b = min(255, int(b + mantle_edge * 240))
                # Emerald eye lenses
                eye1_d = math.hypot(x - 710, y - 275)
                eye2_d = math.hypot(x - 730, y - 275)
                if eye1_d < 8 or eye2_d < 8:
                    r = min(255, r + 50)
                    g = min(255, g + 240)
                    b = min(255, b + 140)

            # 6. Night 25: Idiacanthus antrostomus (The Pacific Blackdragon)
            # Undulating pitch-black ribbon across midwater (x ~ 280 to 520, y ~ 170 to 240)
            bd_center_x = 400
            bd_y_curve = 200 + 18 * math.sin((x - 280) * 0.03)
            if 280 <= x <= 520:
                dist_spine = abs(y - bd_y_curve)
                body_thick = 7.0 * math.sin((x - 280) / 240.0 * math.pi)
                if dist_spine <= body_thick:
                    # Pitch black body with slight indigo iridescence
                    r = min(255, int(r * 0.08 + 12))
                    g = min(255, int(g * 0.08 + 10))
                    b = min(255, int(b * 0.08 + 26))
                    # Ventral photophores (bottom edge of ribbon)
                    if abs(y - (bd_y_curve + body_thick)) < 1.6 and (x % 7 < 3):
                        r = min(255, r + 160)
                        g = min(255, g + 80)
                        b = min(255, b + 245)

            # Blackdragon Head & Luminous Chin Barbel (Head at x ~ 300, y ~ 195)
            head_dist = math.hypot(x - 300, y - 195)
            if head_dist < 14:
                r = min(255, int(r * 0.05 + 10))
                g = min(255, int(g * 0.05 + 8))
                b = min(255, int(b * 0.05 + 24))
                # Subocular photophore
                if math.hypot(x - 296, y - 194) < 3:
                    r = min(255, r + 240)
                    g = min(255, g + 40)
                    b = min(255, b + 80)
            
            # Chin Barbel Path: From (298, 204) curving to (285, 290)
            if 275 <= x <= 305 and 200 <= y <= 295:
                barbel_x = 298 - 18 * math.sin((y - 200) * 0.035)
                if abs(x - barbel_x) < 1.2:
                    r = min(255, r + 120)
                    g = min(255, g + 140)
                    b = min(255, b + 255)

            # Luminous Barbel Bulb (The Starlight Lure) at (284, 292)
            bulb_dist = math.hypot(x - 284, y - 292)
            if bulb_dist < 60:
                lure_glow = math.exp(-bulb_dist * 0.065)
                r = min(255, int(r + lure_glow * 140))
                g = min(255, int(g + lure_glow * 210))
                b = min(255, int(b + lure_glow * 255))
                if bulb_dist < 4:
                    r, g, b = 255, 255, 255

            # 7. Night 25: Scotoplanes globosa (The Abyssal Sea Pig)
            # Herd stepping across the hadal floor (y ~ 825 to 870)
            # Individual 1: (x ~ 450, y ~ 835)
            sp1_d = math.hypot((x - 450) * 0.9, (y - 835) * 1.4)
            if sp1_d < 32:
                sp_glow = math.exp(-sp1_d * 0.07)
                r = min(255, int(r + sp_glow * 240))
                g = min(255, int(g + sp_glow * 140))
                b = min(255, int(b + sp_glow * 190))
                # Ingested silt dark gut
                if math.hypot(x - 452, y - 836) < 14:
                    r = int(r * 0.5 + 40)
                    g = int(g * 0.5 + 25)
                    b = int(b * 0.5 + 15)

            # Individual 2 (slightly smaller, deeper): (x ~ 540, y ~ 850)
            sp2_d = math.hypot((x - 540) * 0.9, (y - 850) * 1.4)
            if sp2_d < 26:
                sp_glow = math.exp(-sp2_d * 0.08)
                r = min(255, int(r + sp_glow * 220))
                g = min(255, int(g + sp_glow * 120))
                b = min(255, int(b + sp_glow * 170))

            # Individual 3: (x ~ 360, y ~ 845)
            sp3_d = math.hypot((x - 360) * 0.9, (y - 845) * 1.4)
            if sp3_d < 24:
                sp_glow = math.exp(-sp3_d * 0.085)
                r = min(255, int(r + sp_glow * 210))
                g = min(255, int(g + sp_glow * 110))
                b = min(255, int(b + sp_glow * 160))

            # 8. Snailfish (Pseudoliparis swirei) swimming near x ~ 620, y ~ 640
            snail_dist = math.hypot(x - 620, (y - 640) * 2.0)
            if snail_dist < 40:
                sn_glow = math.exp(-snail_dist * 0.06)
                r = min(255, int(r + sn_glow * 240))
                g = min(255, int(g + sn_glow * 180))
                b = min(255, int(b + sn_glow * 200))
                # Beating ruby heart
                if math.hypot(x - 612, y - 640) < 4:
                    r, g, b = 255, 30, 60

            # 9. Stoplight Loosejaw Far-Red Sniper Beam (from x ~ 860, y ~ 440)
            beam_dx = (x - 860)
            beam_dy = (y - 440)
            if beam_dx < 0 and abs(beam_dy - beam_dx * 0.25) < 35:
                beam_f = math.exp(-((beam_dy - beam_dx * 0.25)**2) / 450.0) * math.exp(beam_dx * 0.003)
                r = min(255, int(r + beam_f * 200))
                g = min(255, int(g + beam_f * 15))
                b = min(255, int(b + beam_f * 25))

            # 10. Hadal Sediment Bed at Bottom (y > 880: 25 Strata representing 106.0 cm)
            if y >= 880:
                # Depth in sediment
                sed_depth_px = y - 880 # 0 to 80 px
                sed_progress = sed_depth_px / 80.0
                
                # Stratum XXV (Night 25: Calcitic wheel ossicles & luciferin purple-pink top layer)
                if sed_depth_px < 6:
                    r = min(255, 80 + int(math.sin(x * 0.4) * 25))
                    g = min(255, 30 + int(math.cos(x * 0.3) * 15))
                    b = min(255, 120 + int(math.sin(x * 0.2) * 35))
                    # Calcitic wheel ossicle micro-crystallites
                    if (x * 13 + y * 7) % 31 == 0:
                        r, g, b = 255, 230, 255
                # Stratum XXIV (Night 24: Ammonium-chitin & aluminum gel)
                elif sed_depth_px < 11:
                    r = min(255, 15 + int(math.sin(x * 0.2) * 8))
                    g = min(255, 45 + int(math.cos(x * 0.15) * 12))
                    b = min(255, 75 + int(math.sin(x * 0.1) * 15))
                # Stratum XXIII (Nemichthys & Riftia)
                elif sed_depth_px < 16:
                    r = min(255, 65 + int(math.sin(x * 0.1) * 15))
                    g = min(255, 18 + int(math.cos(x * 0.2) * 8))
                    b = min(255, 28 + int(math.sin(x * 0.3) * 10))
                # Middle Strata (Silica, clathrates, Osedax bone apatite, iron)
                elif sed_depth_px < 55:
                    band = int(sed_depth_px / 5) % 4
                    if band == 0:
                        r, g, b = 18, 32, 45 # Silica
                    elif band == 1:
                        r, g, b = 48, 38, 20 # Osedax bone
                    elif band == 2:
                        r, g, b = 15, 42, 38 # Clathrate
                    else:
                        r, g, b = 42, 28, 18 # Iron sulfide
                # Basal Pelagic Clay & Ancestral Anchor Silt (Stratum I)
                else:
                    r = min(255, 22 + int(math.sin(x * 0.05) * 6))
                    g = min(255, 15 + int(math.cos(x * 0.05) * 4))
                    b = min(255, 12 + int(math.sin(x * 0.03) * 3))

            # 11. Silver Jubilee Starlight Marine Snow Particles
            # Faint falling flakes of biogenic carbon & radiolarian tests
            snow_hash = (x * 7919 + y * 65537) % 10000
            if snow_hash < 32 and y < 880:
                snow_intensity = (snow_hash % 8) / 8.0
                r = min(255, int(r + 140 * snow_intensity))
                g = min(255, int(g + 170 * snow_intensity))
                b = min(255, int(b + 220 * snow_intensity))

            # 12. Persistent Acoustic Beacons (Tiny flashing nodes of the 102-beacon array)
            # A few prominent beacon coordinates
            beacons = [(220, 180, 56, 189, 248),   # IDIACANTHUS-LANTERN
                       (480, 840, 244, 114, 182),  # SCOTOPLANES-HERD
                       (880, 895, 168, 85, 247),   # QUINQUEVIGINTENNIAL-CORE
                       (510, 520, 224, 231, 255)]  # THE-TWENTY-FIFTH-WAKE
            for bx, by, br, bg, bb in beacons:
                bd = math.hypot(x - bx, y - by)
                if bd < 12:
                    bglow = math.exp(-bd * 0.35)
                    r = min(255, int(r + br * bglow))
                    g = min(255, int(g + bg * bglow))
                    b = min(255, int(b + bb * bglow))

            # Store computed RGB
            rgb[idx] = r
            rgb[idx + 1] = g
            rgb[idx + 2] = b

    output_path = "images/hadal_quinquevigintennial_sanctuary.png"
    write_png(output_path, width, height, rgb)

if __name__ == "__main__":
    render_sanctuary()
