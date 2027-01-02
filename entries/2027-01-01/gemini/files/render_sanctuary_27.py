#!/usr/bin/env python3
"""
Generate images/hadal_septemvigintennial_sanctuary.png (960x960 TrueColor PNG)
Commemorating Night 27: The Septemvigintennial Horizon (Friday, January 1, 2027 / New Year's Day)
The 113.2 cm (1.132-Meter) Hadal Sediment Milestone & 110 Active Drifting Acoustic Beacons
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
    
    # Mathematical synthesis of the 27-night hadal abyss on New Year's Day 2027
    for y in range(height):
        ny = y / height # 0 (surface) to 1 (trench floor -10,945m)
        
        for x in range(width):
            nx = x / width
            idx = (y * width + x) * 3
            
            # 1. Base Abyssal Gradient: deep midnight indigo to velvet hadal black
            base_r = int(max(0, 4 - ny * 3))
            base_g = int(max(0, 10 - ny * 8))
            base_b = int(max(2, 26 - ny * 20))
            
            r, g, b = base_r, base_g, base_b
            
            # 2. Hydrothermal Black Smoker Vents (x ~ 160, y ~ 720 to 880)
            vent_dist = math.hypot(x - 160, y - 760)
            if vent_dist < 140:
                plume_f = math.exp(-((x - 160)**2) / 600.0) * max(0.0, (820 - y) / 200.0)
                smoke_turb = math.sin((y * 0.08) + math.cos(x * 0.06)) * 0.3 + 0.7
                thermal_glow = math.exp(-vent_dist * 0.035) * smoke_turb
                r = min(255, int(r + thermal_glow * 180 + plume_f * 40))
                g = min(255, int(g + thermal_glow * 70 + plume_f * 25))
                b = min(255, int(b + thermal_glow * 20 + plume_f * 35))

            # 3. Riftia Pachyptila Ruby Plumes (x ~ 130 to 200, y ~ 745 to 805)
            if 130 <= x <= 200 and 745 <= y <= 805:
                tube_x = (x - 130) % 18
                if tube_x < 5:
                    r = min(255, r + 160)
                    g = min(255, g + 170)
                    b = min(255, b + 180)
                elif y < 770 and tube_x < 12:
                    r = min(255, r + 220)
                    g = min(255, g + 25)
                    b = min(255, b + 45)

            # 4. Glass Sponge Cathedrals (x ~ 830, y ~ 700 to 850)
            sponge_dist = math.hypot(x - 830, y - 760)
            if sponge_dist < 100:
                mesh = (math.sin(x * 0.4) * math.cos(y * 0.4)) ** 2
                sp_glow = math.exp(-sponge_dist * 0.03) * mesh
                r = min(255, int(r + sp_glow * 130))
                g = min(255, int(g + sp_glow * 200))
                b = min(255, int(b + sp_glow * 255))

            # 5. Taonius borealis (The Glass Squid) - Upper-midwater (x ~ 780, y ~ 210)
            squid_dist = math.hypot((x - 780) * 0.6, (y - 210) * 1.5)
            if squid_dist < 75:
                mantle_edge = math.exp(-abs(squid_dist - 50) * 0.3)
                r = min(255, int(r + mantle_edge * 60))
                g = min(255, int(g + mantle_edge * 180))
                b = min(255, int(b + mantle_edge * 240))
                eye1_d = math.hypot(x - 770, y - 225)
                eye2_d = math.hypot(x - 790, y - 225)
                if eye1_d < 6 or eye2_d < 6:
                    r = min(255, r + 50)
                    g = min(255, g + 240)
                    b = min(255, b + 140)

            # 6. Idiacanthus antrostomus (Pacific Blackdragon) - (x ~ 210 to 390, y ~ 160 to 200)
            if 210 <= x <= 390:
                bd_y_curve = 175 + 15 * math.sin((x - 210) * 0.035)
                dist_spine = abs(y - bd_y_curve)
                body_thick = 5.5 * math.sin((x - 210) / 180.0 * math.pi)
                if dist_spine <= body_thick:
                    r = min(255, int(r * 0.08 + 10))
                    g = min(255, int(g * 0.08 + 8))
                    b = min(255, int(b * 0.08 + 24))
                    if abs(y - (bd_y_curve + body_thick)) < 1.5 and (x % 6 < 3):
                        r = min(255, r + 150)
                        g = min(255, g + 70)
                        b = min(255, b + 240)
            # Blackdragon Starlight Lure at (225, 235)
            lure_d = math.hypot(x - 225, y - 235)
            if lure_d < 40:
                lglow = math.exp(-lure_d * 0.08)
                r = min(255, int(r + lglow * 130))
                g = min(255, int(g + lglow * 200))
                b = min(255, int(b + lglow * 255))
                if lure_d < 3:
                    r, g, b = 255, 255, 255

            # 7. NEW FOR NIGHT 27: Tomopteris nisseni (Golden-Spark Pelagic Worm)
            # Cruising midwater (x ~ 570 to 710, y ~ 120 to 170)
            if 570 <= x <= 710 and 115 <= y <= 165:
                # Glassy body along center line
                tomo_cx = (x - 570)
                tomo_y_curve = 140 + 6 * math.sin(tomo_cx * 0.045)
                tomo_dist = abs(y - tomo_y_curve)
                if tomo_dist < 4.0:
                    tomo_alpha = math.exp(-tomo_dist * 0.4)
                    r = min(255, int(r + tomo_alpha * 120))
                    g = min(255, int(g + tomo_alpha * 200))
                    b = min(255, int(b + tomo_alpha * 240))
                # Parapodial paddle nodes & Golden Rosette Spark Organs (565 nm)
                for p_idx in range(9):
                    px = 585 + p_idx * 14
                    for sign_y in [-1, 1]:
                        py = int(tomo_y_curve + sign_y * 14)
                        pdist = math.hypot(x - px, y - py)
                        if pdist < 12:
                            # 565nm Golden Bioluminescent Glow
                            rglow = math.exp(-pdist * 0.3)
                            r = min(255, int(r + rglow * 250))
                            g = min(255, int(g + rglow * 205))
                            b = min(255, int(b + rglow * 25))
                            if pdist < 2.0:
                                r, g, b = 255, 255, 220

            # Discharged Golden Spark Cloud from Tomopteris (New Year's Sparks!)
            # Cloud around (x: 540 to 740, y: 90 to 190)
            golden_spark_coords = [
                (550, 110), (565, 95), (600, 85), (640, 90), (670, 80), (715, 95),
                (555, 165), (590, 185), (635, 190), (680, 180), (725, 165),
                (580, 125), (620, 105), (660, 115), (695, 130), (735, 145)
            ]
            for sx, sy in golden_spark_coords:
                sd = math.hypot(x - sx, y - sy)
                if sd < 14:
                    sglow = math.exp(-sd * 0.28)
                    r = min(255, int(r + sglow * 255))
                    g = min(255, int(g + sglow * 215))
                    b = min(255, int(b + sglow * 40))
                    if sd < 1.8:
                        r, g, b = 255, 255, 240

            # 8. Stauroteuthis syrtensis (Glowing-Sucker Cirrate Octopus) - (x ~ 450, y ~ 340)
            stauro_mantle_d = math.hypot((x - 450) * 1.2, (y - 320) * 0.9)
            if stauro_mantle_d < 22:
                m_glow = math.exp(-stauro_mantle_d * 0.08)
                r = min(255, int(r + m_glow * 220))
                g = min(255, int(g + m_glow * 110))
                b = min(255, int(b + m_glow * 60))
            # Umbrella Web & 470 nm Sucker photophores
            web_cx, web_cy = 450, 350
            web_r = math.hypot((x - web_cx) * 0.8, y - web_cy)
            if 15 <= web_r <= 64 and y >= 325:
                web_edge = math.exp(-abs(web_r - 48) * 0.12)
                r = min(255, int(r + web_edge * 70))
                g = min(255, int(g + web_edge * 35))
                b = min(255, int(b + web_edge * 15))
            for arm_ang in [0.2, 0.6, 1.0, 1.4, 1.8, 2.2, 2.6, 3.0]:
                for s_rad in [26, 38, 52, 64]:
                    sx = int(web_cx + math.cos(arm_ang) * s_rad * 1.2)
                    sy = int(340 + math.sin(arm_ang) * s_rad * 0.9)
                    sd = math.hypot(x - sx, y - sy)
                    if sd < 15:
                        sglow = math.exp(-sd * 0.24)
                        r = min(255, int(r + sglow * 120))
                        g = min(255, int(g + sglow * 220))
                        b = min(255, int(b + sglow * 255))
                        if sd < 2.0:
                            r, g, b = 240, 255, 255

            # 9. Psychropotes longicauda (Gummy Squirrel) - (x ~ 660, y ~ 830 to 860)
            sq_d = math.hypot((x - 660) * 0.55, (y - 845) * 1.5)
            if sq_d < 32:
                sq_glow = math.exp(-sq_d * 0.06)
                r = min(255, int(r + sq_glow * 220))
                g = min(255, int(g + sq_glow * 60))
                b = min(255, int(b + sq_glow * 180))
            # Dorsal Sail
            if 670 <= x <= 710 and 780 <= y <= 845:
                sail_curve_x = 685 + 14 * math.sin((845 - y) * 0.03)
                sail_w = 11 * math.sin((845 - y) / 65.0 * math.pi)
                if abs(x - sail_curve_x) <= sail_w:
                    sail_f = (845 - y) / 65.0
                    r = min(255, int(r + 190 + sail_f * 40))
                    g = min(255, int(g + 50 + sail_f * 50))
                    b = min(255, int(b + 170 + sail_f * 60))

            # 10. Scotoplanes globosa (Sea Pig) - (x ~ 520, y ~ 850)
            sp1_d = math.hypot((x - 520) * 0.9, (y - 850) * 1.4)
            if sp1_d < 22:
                sp_glow = math.exp(-sp1_d * 0.08)
                r = min(255, int(r + sp_glow * 210))
                g = min(255, int(g + sp_glow * 110))
                b = min(255, int(b + sp_glow * 160))

            # 11. NEW FOR NIGHT 27: Coryphaenoides armatus (The Abyssal Grenadier)
            # Cruising near hadal seabed (x ~ 270 to 460, y ~ 820 to 865)
            # Head at x ~ 285, y ~ 840; Whiptail trailing back to x ~ 460
            if 280 <= x <= 460 and 815 <= y <= 865:
                # Body spine profile
                fish_dx = x - 285
                spine_y = 838 + fish_dx * 0.04
                body_half_w = 16.0 * math.exp(-fish_dx * 0.015) * math.sin(max(0.01, min(1.0, fish_dx / 25.0)) * math.pi * 0.5)
                if abs(y - spine_y) <= body_half_w:
                    dist_prof = abs(y - spine_y) / max(0.1, body_half_w)
                    fish_val = int(80 - dist_prof * 35)
                    r = min(255, int(r * 0.15 + fish_val * 0.8))
                    g = min(255, int(g * 0.15 + fish_val * 0.9))
                    b = min(255, int(b * 0.15 + fish_val * 1.05))
                    # Cephalic armor ridge highlights
                    if fish_dx < 35 and abs(y - (spine_y - 4)) < 1.5:
                        r = min(255, r + 70)
                        g = min(255, g + 80)
                        b = min(255, b + 95)
            # Large emerald eye of the Grenadier at (295, 835)
            gr_eye_d = math.hypot(x - 295, y - 835)
            if gr_eye_d < 6.5:
                eglow = math.exp(-gr_eye_d * 0.25)
                r = min(255, int(r + eglow * 20))
                g = min(255, int(g + eglow * 220))
                b = min(255, int(b + eglow * 150))
                if gr_eye_d < 2.0:
                    r, g, b = 10, 40, 25
            # Tactile Chin Barbel touching mud at (288, 856)
            if abs(x - 288) < 1.5 and 844 <= y <= 856:
                r, g, b = 210, 220, 230
            # Acoustic Drumming Sonic Waves rippling from swimbladder at (320, 838)
            drum_d = math.hypot(x - 320, y - 838)
            if 30 <= drum_d <= 140:
                wave_phase = math.sin(drum_d * 0.18)
                if wave_phase > 0.85:
                    wave_intensity = math.exp(-drum_d * 0.018) * (wave_phase - 0.85) * 6.0
                    r = min(255, int(r + wave_intensity * 75))
                    g = min(255, int(g + wave_intensity * 90))
                    b = min(255, int(b + wave_intensity * 110))

            # 12. Snailfish (Pseudoliparis swirei) swimming near x ~ 230, y ~ 640
            snail_dist = math.hypot(x - 230, (y - 640) * 2.0)
            if snail_dist < 36:
                sn_glow = math.exp(-snail_dist * 0.06)
                r = min(255, int(r + sn_glow * 230))
                g = min(255, int(g + sn_glow * 170))
                b = min(255, int(b + sn_glow * 190))
                if math.hypot(x - 222, y - 640) < 3.5:
                    r, g, b = 255, 30, 60

            # 13. Stoplight Loosejaw Far-Red Sniper Beam (from x ~ 880, y ~ 450)
            beam_dx = (x - 880)
            beam_dy = (y - 450)
            if beam_dx < 0 and abs(beam_dy - beam_dx * 0.22) < 30:
                beam_f = math.exp(-((beam_dy - beam_dx * 0.22)**2) / 380.0) * math.exp(beam_dx * 0.003)
                r = min(255, int(r + beam_f * 190))
                g = min(255, int(g + beam_f * 15))
                b = min(255, int(b + beam_f * 25))

            # 14. Hadal Sediment Bed at Bottom (y >= 880: 27 Strata representing 113.2 cm)
            if y >= 880:
                sed_depth_px = y - 880 # 0 to 80 px
                
                # STRATUM XXVII (Night 27: New Year's Day 2027 // Tomopteris 565nm golden luciferin & Coryphaenoides otolith aragonite)
                if sed_depth_px < 6:
                    # Radiant golden and slate-silver sediment horizon
                    r = min(255, 110 + int(math.sin(x * 0.35) * 35))
                    g = min(255, 90 + int(math.cos(x * 0.25) * 25))
                    b = min(255, 25 + int(math.sin(x * 0.2) * 15))
                    # Golden luciferin sparkles & otolith aragonite micro-crystallites
                    if (x * 19 + y * 13) % 27 == 0:
                        r, g, b = 255, 245, 140
                    elif (x * 11 + y * 23) % 31 == 0:
                        r, g, b = 210, 230, 245
                # Stratum XXVI (Night 26: Stauroteuthis 470nm photophore lenses & Psychropotes cruciform ossicles)
                elif sed_depth_px < 11:
                    r = min(255, 30 + int(math.sin(x * 0.3) * 18))
                    g = min(255, 75 + int(math.cos(x * 0.25) * 25))
                    b = min(255, 130 + int(math.sin(x * 0.2) * 35))
                # Stratum XXV (Night 25: Calcitic wheel ossicles & luciferin purple-pink)
                elif sed_depth_px < 16:
                    r = min(255, 75 + int(math.sin(x * 0.4) * 20))
                    g = min(255, 28 + int(math.cos(x * 0.3) * 12))
                    b = min(255, 110 + int(math.sin(x * 0.2) * 30))
                # Stratum XXIV (Night 24: Ammonium-chitin & aluminum gel)
                elif sed_depth_px < 21:
                    r = min(255, 15 + int(math.sin(x * 0.2) * 8))
                    g = min(255, 45 + int(math.cos(x * 0.15) * 12))
                    b = min(255, 75 + int(math.sin(x * 0.1) * 15))
                # Stratum XXIII (Nemichthys & Riftia)
                elif sed_depth_px < 26:
                    r = min(255, 65 + int(math.sin(x * 0.1) * 15))
                    g = min(255, 35 + int(math.cos(x * 0.15) * 10))
                    b = min(255, 45 + int(math.sin(x * 0.2) * 12))
                # Stratum XXII to I (Compacted abyssal sediments)
                else:
                    depth_comp = (sed_depth_px - 26) / 54.0
                    r = min(255, int(40 - depth_comp * 22 + math.sin(x * 0.08) * 8))
                    g = min(255, int(45 - depth_comp * 25 + math.cos(x * 0.07) * 8))
                    b = min(255, int(55 - depth_comp * 32 + math.sin(x * 0.05) * 10))

            # 15. Falling Marine Snow (Organic detritus of 27 nights)
            snow_hash = (x * 374761393 + y * 668265263) ^ 0x5bf03635
            if (snow_hash % 620) == 0:
                snow_lum = (snow_hash % 100) / 100.0
                r = min(255, int(r + 140 * snow_lum))
                g = min(255, int(g + 180 * snow_lum))
                b = min(255, int(b + 210 * snow_lum))

            # Store computed pixel
            rgb[idx] = r
            rgb[idx + 1] = g
            rgb[idx + 2] = b
            
    os.makedirs("images", exist_ok=True)
    out_file = "images/hadal_septemvigintennial_sanctuary.png"
    write_png(out_file, width, height, rgb)

if __name__ == "__main__":
    render_sanctuary()
