#!/usr/bin/env python3
"""
Generate images/hadal_quattuorvigintennial_sanctuary.png (960x960 TrueColor PNG)
Commemorating Night 24: The Quattuorvigintennial Horizon (December 29, 2026)
Crossing the 1-Meter Hadal Sediment Milestone (102.4 cm)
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
    
    # Mathematical synthesis of the 24-night hadal abyss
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
            
            # 2. Hydrothermal Black Smoker Vents (x ~ 180, y ~ 720 to 880)
            vent_dist = math.hypot(x - 180, y - 760)
            if vent_dist < 140:
                # Mineral smoke plume
                plume_f = math.exp(-((x - 180)**2) / 600.0) * max(0.0, (820 - y) / 200.0)
                smoke_turb = math.sin((y * 0.08) + math.cos(x * 0.06)) * 0.3 + 0.7
                thermal_glow = math.exp(-vent_dist * 0.035) * smoke_turb
                r = min(255, int(r + thermal_glow * 180 + plume_f * 40))
                g = min(255, int(g + thermal_glow * 70 + plume_f * 25))
                b = min(255, int(b + thermal_glow * 20 + plume_f * 35))

            # 3. Riftia Pachyptila Tube Worm Ruby Plumes (x ~ 160 to 220, y ~ 760 to 800)
            if 150 <= x <= 230 and 740 <= y <= 810:
                tube_x = (x - 150) % 18
                if tube_x < 5: # White chitinous tube
                    r = min(255, r + 160)
                    g = min(255, g + 170)
                    b = min(255, b + 180)
                elif y < 770 and tube_x < 12: # Ruby branchial plume
                    r = min(255, r + 220)
                    g = min(255, g + 25)
                    b = min(255, b + 45)

            # 4. Glass Sponge Cathedrals & Venus Flower Baskets (x ~ 780, y ~ 700 to 850)
            sponge_dist = math.hypot(x - 780, y - 760)
            if sponge_dist < 100:
                mesh = (math.sin(x * 0.4) * math.cos(y * 0.4)) ** 2
                sp_glow = math.exp(-sponge_dist * 0.03) * mesh
                r = min(255, int(r + sp_glow * 130))
                g = min(255, int(g + sp_glow * 200))
                b = min(255, int(b + sp_glow * 255))

            # 5. Taonius borealis (The Glass Squid) - Floating in midwater (x ~ 480, y ~ 260)
            # Optical transparency with glowing emerald eyes and reflective digestive spindle
            squid_dist = math.hypot((x - 480) * 0.6, (y - 260) * 1.5)
            if squid_dist < 90:
                # Crystalline mantle perimeter glow
                mantle_edge = math.exp(-abs(squid_dist - 65) * 0.3)
                r = min(255, int(r + mantle_edge * 70))
                g = min(255, int(g + mantle_edge * 190))
                b = min(255, int(b + mantle_edge * 255))
                # Internal visceral mirror (cigar organ)
                visc_d = math.hypot((x - 490) * 2.5, (y - 260) * 0.3)
                if visc_d < 15:
                    r = min(255, r + 240)
                    g = min(255, g + 200)
                    b = min(255, b + 80)
                # Emerald tubular eyes (x ~ 430, y ~ 245 and 275)
                eye1_d = math.hypot(x - 435, y - 245)
                eye2_d = math.hypot(x - 435, y - 275)
                if eye1_d < 8 or eye2_d < 8:
                    r = min(255, r + 40)
                    g = min(255, g + 245)
                    b = min(255, b + 160)

            # 6. Bigfin Squid (Magnapinna) elbow filaments drifting down (x ~ 330, y ~ 120 to 550)
            if 310 <= x <= 350 and 100 <= y <= 550:
                arm_sin = math.sin(y * 0.02) * 8
                if abs(x - (330 + arm_sin)) < 2.0:
                    r = min(255, r + 180)
                    g = min(255, g + 210)
                    b = min(255, b + 240)

            # 7. Siphonophore bioluminescent spiral (x ~ 680, y ~ 180)
            siph_d = math.hypot(x - 680, y - 180)
            if siph_d < 75:
                angle = math.atan2(y - 180, x - 680)
                spiral_r = (angle % (math.pi * 2)) * 10
                if abs(siph_d - spiral_r) < 3.5:
                    r = min(255, r + 50)
                    g = min(255, g + 230)
                    b = min(255, b + 210)

            # 8. Sloane's Viperfish (x ~ 260, y ~ 420) & Arching Glowing Lure (x ~ 220, y ~ 395)
            lure_d = math.hypot(x - 220, y - 395)
            if lure_d < 30:
                lure_glow = math.exp(-lure_d * 0.12)
                r = min(255, int(r + lure_glow * 60))
                g = min(255, int(g + lure_glow * 190))
                b = min(255, int(b + lure_glow * 255))

            # 9. Stoplight Loosejaw Red Far-Red Searchlight Beam (x ~ 720, y ~ 480 shining left)
            loose_dx = 720 - x
            loose_dy = abs(y - 480)
            if 0 < loose_dx < 220 and loose_dy < (loose_dx * 0.35):
                beam_f = (1.0 - (loose_dx / 220.0)) * (1.0 - (loose_dy / (loose_dx * 0.35 + 1.0)))
                r = min(255, int(r + beam_f * 200))
                g = min(255, int(g + beam_f * 15))
                b = min(255, int(b + beam_f * 25))

            # 10. Hadal Sunburst Star (Freyella elegans) on Basalt Crest (x ~ 600, y ~ 780)
            star_d = math.hypot(x - 600, y - 780)
            if star_d < 70:
                star_ang = math.atan2(y - 780, x - 600)
                ray_pattern = abs(math.sin(star_ang * 6.5)) ** 8
                if ray_pattern > 0.4 and y < 780:
                    r = min(255, r + 245)
                    g = min(255, g + 190)
                    b = min(255, b + 40)

            # 11. Benthic Floor: Hadal Sediment Core (The 102.4 cm Milestone)
            # Spans y from 860 to 960 across full width
            if y >= 860:
                sed_depth_ratio = (y - 860) / 100.0 # 0.0 to 1.0 (represents 0 to 102.4 cm)
                # Sedimentary micro-layering
                layer_band = int(sed_depth_ratio * 24.0)
                silt_grain = (math.sin(x * 0.8 + y * 1.5) * math.cos(x * 1.2 - y * 0.9)) * 0.15 + 0.85
                
                # Base sediment tones: rich hadal pelagic clay with iron and biogenic silica
                s_r = int((20 + layer_band * 2.2) * silt_grain)
                s_g = int((30 + layer_band * 1.8) * silt_grain)
                s_b = int((45 + layer_band * 1.5) * silt_grain)
                
                # Top stratum (Stratum XXIV: 0-3.6 cm) - Luminous cyan/silver deposit
                if y <= 868:
                    s_r = min(255, int(s_r + 40))
                    s_g = min(255, int(s_g + 140))
                    s_b = min(255, int(s_b + 200))
                    
                r, g, b = s_r, s_g, s_b

            # 12. Hirondellea gigas (The Challenger Deep Giant Amphipod)
            # Grazing upon the hadal sediment floor at (x ~ 420, y ~ 855)
            amphi_d = math.hypot((x - 420) * 0.8, (y - 855) * 1.4)
            if amphi_d < 28:
                # Segmented ivory chitin carapace
                chitin_val = 210 + math.sin(x * 0.5) * 30
                # Epicuticle Aluminum Hydroxide Gel Shield sheen (electric light blue)
                gel_sheen = math.exp(-abs(amphi_d - 22) * 0.4)
                r = min(255, int(chitin_val * 0.85 + gel_sheen * 80))
                g = min(255, int(chitin_val * 0.92 + gel_sheen * 180))
                b = min(255, int(chitin_val + gel_sheen * 255))
                # Pale eye patch
                if math.hypot(x - 435, y - 852) < 3.5:
                    r, g, b = 255, 255, 255

            # 13. Drifting Marine Snow Flocculent Particles
            # Procedural pseudorandom particles throughout the column
            part_seed = (x * 374761393 + y * 668265263) & 0xFFFFFFFF
            if (part_seed % 1200) == 0:
                r = min(255, r + 180)
                g = min(255, g + 210)
                b = min(255, b + 240)
            elif (part_seed % 3400) == 0: # Bioluminescent bacterial flake
                r = min(255, r + 40)
                g = min(255, g + 230)
                b = min(255, b + 255)
                
            rgb[idx] = r
            rgb[idx + 1] = g
            rgb[idx + 2] = b
            
    os.makedirs("images", exist_ok=True)
    write_png("images/hadal_quattuorvigintennial_sanctuary.png", width, height, rgb)

if __name__ == "__main__":
    render_sanctuary()
