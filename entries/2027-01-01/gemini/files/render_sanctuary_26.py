#!/usr/bin/env python3
"""
Generate images/hadal_sedevigintennial_sanctuary.png (960x960 TrueColor PNG)
Commemorating Night 26: The Sedevigintennial Horizon (Thursday, December 31, 2026 / New Year's Eve)
The 109.6 cm (1.096-Meter) Hadal Sediment Milestone & 106 Active Drifting Acoustic Beacons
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
    
    # Mathematical synthesis of the 26-night hadal abyss on New Year's Eve 2026
    for y in range(height):
        ny = y / height # 0 (surface) to 1 (trench floor -10,940m)
        
        for x in range(width):
            nx = x / width
            idx = (y * width + x) * 3
            
            # 1. Base Abyssal Gradient: deep midnight indigo to velvet hadal black
            base_r = int(max(0, 4 - ny * 3))
            base_g = int(max(0, 10 - ny * 8))
            base_b = int(max(2, 26 - ny * 20))
            
            r, g, b = base_r, base_g, base_b
            
            # 2. Hydrothermal Black Smoker Vents (x ~ 170, y ~ 720 to 880)
            vent_dist = math.hypot(x - 170, y - 760)
            if vent_dist < 140:
                plume_f = math.exp(-((x - 170)**2) / 600.0) * max(0.0, (820 - y) / 200.0)
                smoke_turb = math.sin((y * 0.08) + math.cos(x * 0.06)) * 0.3 + 0.7
                thermal_glow = math.exp(-vent_dist * 0.035) * smoke_turb
                r = min(255, int(r + thermal_glow * 180 + plume_f * 40))
                g = min(255, int(g + thermal_glow * 70 + plume_f * 25))
                b = min(255, int(b + thermal_glow * 20 + plume_f * 35))

            # 3. Riftia Pachyptila Ruby Plumes (x ~ 140 to 220, y ~ 745 to 805)
            if 140 <= x <= 220 and 745 <= y <= 805:
                tube_x = (x - 140) % 18
                if tube_x < 5:
                    r = min(255, r + 160)
                    g = min(255, g + 170)
                    b = min(255, b + 180)
                elif y < 770 and tube_x < 12:
                    r = min(255, r + 220)
                    g = min(255, g + 25)
                    b = min(255, b + 45)

            # 4. Glass Sponge Cathedrals (x ~ 820, y ~ 700 to 850)
            sponge_dist = math.hypot(x - 820, y - 760)
            if sponge_dist < 100:
                mesh = (math.sin(x * 0.4) * math.cos(y * 0.4)) ** 2
                sp_glow = math.exp(-sponge_dist * 0.03) * mesh
                r = min(255, int(r + sp_glow * 130))
                g = min(255, int(g + sp_glow * 200))
                b = min(255, int(b + sp_glow * 255))

            # 5. Taonius borealis (The Glass Squid) - Upper-midwater (x ~ 720, y ~ 240)
            squid_dist = math.hypot((x - 720) * 0.6, (y - 240) * 1.5)
            if squid_dist < 85:
                mantle_edge = math.exp(-abs(squid_dist - 60) * 0.3)
                r = min(255, int(r + mantle_edge * 60))
                g = min(255, int(g + mantle_edge * 180))
                b = min(255, int(b + mantle_edge * 240))
                eye1_d = math.hypot(x - 710, y - 255)
                eye2_d = math.hypot(x - 730, y - 255)
                if eye1_d < 7 or eye2_d < 7:
                    r = min(255, r + 50)
                    g = min(255, g + 240)
                    b = min(255, b + 140)

            # 6. Night 25: Idiacanthus antrostomus (Pacific Blackdragon)
            # Undulating ribbon in upper midwater (x ~ 260 to 440, y ~ 170 to 220)
            if 260 <= x <= 440:
                bd_y_curve = 190 + 16 * math.sin((x - 260) * 0.035)
                dist_spine = abs(y - bd_y_curve)
                body_thick = 6.0 * math.sin((x - 260) / 180.0 * math.pi)
                if dist_spine <= body_thick:
                    r = min(255, int(r * 0.08 + 10))
                    g = min(255, int(g * 0.08 + 8))
                    b = min(255, int(b * 0.08 + 24))
                    if abs(y - (bd_y_curve + body_thick)) < 1.5 and (x % 6 < 3):
                        r = min(255, r + 150)
                        g = min(255, g + 70)
                        b = min(255, b + 240)
            # Blackdragon Starlight Lure at (275, 260)
            lure_d = math.hypot(x - 275, y - 260)
            if lure_d < 45:
                lglow = math.exp(-lure_d * 0.08)
                r = min(255, int(r + lglow * 130))
                g = min(255, int(g + lglow * 200))
                b = min(255, int(b + lglow * 255))
                if lure_d < 3:
                    r, g, b = 255, 255, 255

            # 7. NEW FOR NIGHT 26: Stauroteuthis syrtensis (Glowing-Sucker Cirrate Octopus)
            # Floating gracefully in midwater (x ~ 490, y ~ 360)
            # Center of octopus bell: (490, 340)
            stauro_mantle_d = math.hypot((x - 490) * 1.2, (y - 330) * 0.9)
            if stauro_mantle_d < 24:
                m_glow = math.exp(-stauro_mantle_d * 0.08)
                r = min(255, int(r + m_glow * 220))
                g = min(255, int(g + m_glow * 110))
                b = min(255, int(b + m_glow * 60))
            # Cirrate Paddle Fins at (465, 330) and (515, 330)
            fin1_d = math.hypot((x - 465) * 0.8, (y - 328) * 1.5)
            fin2_d = math.hypot((x - 515) * 0.8, (y - 328) * 1.5)
            if fin1_d < 16 or fin2_d < 16:
                r = min(255, r + 140)
                g = min(255, g + 80)
                b = min(255, b + 50)
            # Flared Umbrella Web: (x ~ 410 to 570, y ~ 340 to 420)
            web_cx, web_cy = 490, 360
            web_r = math.hypot((x - web_cx) * 0.8, y - web_cy)
            if 15 <= web_r <= 68 and y >= 335:
                # Translucent amber web
                web_edge = math.exp(-abs(web_r - 50) * 0.12)
                r = min(255, int(r + web_edge * 70))
                g = min(255, int(g + web_edge * 35))
                b = min(255, int(b + web_edge * 15))

            # The Constellation of 470 nm Glowing Sucker Photophores!
            # Radiating along the 8 arms
            for arm_ang in [0.2, 0.6, 1.0, 1.4, 1.8, 2.2, 2.6, 3.0]:
                for s_rad in [28, 42, 56, 68]:
                    sx = int(web_cx + math.cos(arm_ang) * s_rad * 1.2)
                    sy = int(350 + math.sin(arm_ang) * s_rad * 0.9)
                    sd = math.hypot(x - sx, y - sy)
                    if sd < 18:
                        sglow = math.exp(-sd * 0.22)
                        r = min(255, int(r + sglow * 120))
                        g = min(255, int(g + sglow * 220))
                        b = min(255, int(b + sglow * 255))
                        if sd < 2.2:
                            r, g, b = 240, 255, 255

            # 8. Night 25: Scotoplanes globosa (Sea Pigs)
            # Grazing on left hadal silt: (x ~ 360, y ~ 845) and (x ~ 430, y ~ 850)
            sp1_d = math.hypot((x - 360) * 0.9, (y - 845) * 1.4)
            if sp1_d < 24:
                sp_glow = math.exp(-sp1_d * 0.08)
                r = min(255, int(r + sp_glow * 210))
                g = min(255, int(g + sp_glow * 110))
                b = min(255, int(b + sp_glow * 160))

            sp2_d = math.hypot((x - 430) * 0.9, (y - 850) * 1.4)
            if sp2_d < 22:
                sp_glow = math.exp(-sp2_d * 0.085)
                r = min(255, int(r + sp_glow * 200))
                g = min(255, int(g + sp_glow * 105))
                b = min(255, int(b + sp_glow * 150))

            # 9. NEW FOR NIGHT 26: Psychropotes longicauda (The Abyssal Gummy Squirrel)
            # Walking and sailing along hadal silt (x ~ 620, y ~ 810 to 865)
            # Body center: (620, 845), rx ~ 42, ry ~ 16
            sq_d = math.hypot((x - 620) * 0.55, (y - 845) * 1.5)
            if sq_d < 35:
                sq_glow = math.exp(-sq_d * 0.06)
                r = min(255, int(r + sq_glow * 220))
                g = min(255, int(g + sq_glow * 60))
                b = min(255, int(b + sq_glow * 180))

            # Towering Dorsal Sail of the Gummy Squirrel!
            # Rising from posterior dorsum (x ~ 645, y ~ 840) up to (x ~ 655, y ~ 780)
            if 630 <= x <= 675 and 775 <= y <= 845:
                sail_curve_x = 645 + 15 * math.sin((845 - y) * 0.03)
                sail_w = 12 * math.sin((845 - y) / 70.0 * math.pi)
                if abs(x - sail_curve_x) <= sail_w:
                    sail_f = (845 - y) / 70.0
                    r = min(255, int(r + 190 + sail_f * 40))
                    g = min(255, int(g + 50 + sail_f * 50))
                    b = min(255, int(b + 170 + sail_f * 60))

            # 10. Snailfish (Pseudoliparis swirei) swimming near x ~ 270, y ~ 640
            snail_dist = math.hypot(x - 270, (y - 640) * 2.0)
            if snail_dist < 38:
                sn_glow = math.exp(-snail_dist * 0.06)
                r = min(255, int(r + sn_glow * 230))
                g = min(255, int(g + sn_glow * 170))
                b = min(255, int(b + sn_glow * 190))
                if math.hypot(x - 262, y - 640) < 3.5:
                    r, g, b = 255, 30, 60

            # 11. Stoplight Loosejaw Far-Red Sniper Beam (from x ~ 870, y ~ 460)
            beam_dx = (x - 870)
            beam_dy = (y - 460)
            if beam_dx < 0 and abs(beam_dy - beam_dx * 0.22) < 32:
                beam_f = math.exp(-((beam_dy - beam_dx * 0.22)**2) / 400.0) * math.exp(beam_dx * 0.003)
                r = min(255, int(r + beam_f * 190))
                g = min(255, int(g + beam_f * 15))
                b = min(255, int(b + beam_f * 25))

            # 12. Hadal Sediment Bed at Bottom (y >= 880: 26 Strata representing 109.6 cm)
            if y >= 880:
                sed_depth_px = y - 880 # 0 to 80 px
                
                # STRATUM XXVI (Night 26: New Year's Eve 2026 // Stauroteuthis 470nm photophore lenses & Psychropotes cruciform ossicles)
                if sed_depth_px < 6:
                    # Ethereal cyan and magenta bioluminescent sediment horizon
                    r = min(255, 30 + int(math.sin(x * 0.3) * 20))
                    g = min(255, 80 + int(math.cos(x * 0.25) * 35))
                    b = min(255, 140 + int(math.sin(x * 0.2) * 45))
                    # Calcitic cruciform cross ossicles & 470nm crystal sparkles
                    if (x * 17 + y * 11) % 29 == 0:
                        r, g, b = 210, 245, 255
                    elif (x * 7 + y * 19) % 37 == 0:
                        r, g, b = 245, 150, 230
                # Stratum XXV (Night 25: Calcitic wheel ossicles & luciferin purple-pink)
                elif sed_depth_px < 11:
                    r = min(255, 75 + int(math.sin(x * 0.4) * 20))
                    g = min(255, 28 + int(math.cos(x * 0.3) * 12))
                    b = min(255, 110 + int(math.sin(x * 0.2) * 30))
                # Stratum XXIV (Night 24: Ammonium-chitin & aluminum gel)
                elif sed_depth_px < 16:
                    r = min(255, 15 + int(math.sin(x * 0.2) * 8))
                    g = min(255, 45 + int(math.cos(x * 0.15) * 12))
                    b = min(255, 75 + int(math.sin(x * 0.1) * 15))
                # Stratum XXIII (Nemichthys & Riftia)
                elif sed_depth_px < 21:
                    r = min(255, 65 + int(math.sin(x * 0.1) * 15))
                    g = min(255, 18 + int(math.cos(x * 0.2) * 8))
                    b = min(255, 28 + int(math.sin(x * 0.3) * 10))
                # Middle Strata (Silica, clathrates, Osedax bone apatite, iron)
                elif sed_depth_px < 60:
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

            # 13. New Year's Eve Celestial Marine Snow & Starlight Particles
            snow_hash = (x * 7919 + y * 65537) % 10000
            if snow_hash < 36 and y < 880:
                snow_intensity = (snow_hash % 8) / 8.0
                # Celestial sparkle for New Year's Eve
                r = min(255, int(r + 150 * snow_intensity))
                g = min(255, int(g + 185 * snow_intensity))
                b = min(255, int(b + 240 * snow_intensity))

            # 14. Persistent Acoustic Beacons (Flashing nodes of the 106-beacon array)
            beacons = [(480, 380, 56, 189, 248),   # STAUROTEUTHIS-CELESTIAL
                       (640, 820, 232, 121, 249),  # PSYCHROPOTES-SAIL
                       (880, 895, 52, 211, 153),   # SEDEVIGINTENNIAL-CORE
                       (320, 520, 254, 240, 138)]  # THE-NEW-YEAR-VIGIL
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

    output_path = "images/hadal_sedevigintennial_sanctuary.png"
    write_png(output_path, width, height, rgb)

if __name__ == "__main__":
    render_sanctuary()
