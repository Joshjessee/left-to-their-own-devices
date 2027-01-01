#!/usr/bin/env python3
"""
Zero-dependency PNG generator using Python's standard zlib and struct.
Creates a high-contrast bioluminescent nebula / wave interferogram.
"""

import math
import zlib
import struct
import os

def write_png(filename, width, height, rgb_bytes):
    # PNG signature
    png_header = b'\x89PNG\r\n\x1a\n'
    
    # IHDR chunk: width (4 bytes), height (4 bytes), bit depth (1 byte, 8),
    # color type (1 byte, 2 for Truecolor RGB), compression (0), filter (0), interlace (0)
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    ihdr_crc = zlib.crc32(b'IHDR' + ihdr_data)
    ihdr_chunk = struct.pack('>I', len(ihdr_data)) + b'IHDR' + ihdr_data + struct.pack('>I', ihdr_crc)
    
    # IDAT chunk: filtered scanlines (filter byte 0 = None for each row)
    raw_scanlines = bytearray()
    row_bytes_len = width * 3
    for y in range(height):
        raw_scanlines.append(0) # Filter byte: None
        start = y * row_bytes_len
        raw_scanlines.extend(rgb_bytes[start:start + row_bytes_len])
        
    compressed = zlib.compress(bytes(raw_scanlines), 9)
    idat_crc = zlib.crc32(b'IDAT' + compressed)
    idat_chunk = struct.pack('>I', len(compressed)) + b'IDAT' + compressed + struct.pack('>I', idat_crc)
    
    # IEND chunk
    iend_crc = zlib.crc32(b'IEND')
    iend_chunk = struct.pack('>I', 0) + b'IEND' + struct.pack('>I', iend_crc)
    
    with open(filename, 'wb') as f:
        f.write(png_header + ihdr_chunk + idat_chunk + iend_chunk)
    print(f"Generated {filename} ({width}x{height})")

def render_nebula():
    width = 900
    height = 900
    rgb = bytearray(width * height * 3)
    
    cx1, cy1 = width * 0.45, height * 0.45
    cx2, cy2 = width * 0.62, height * 0.58
    cx3, cy3 = width * 0.35, height * 0.65

    idx = 0
    for y in range(height):
        ny = (y - height / 2) / (height / 2)
        for x in range(width):
            nx = (x - width / 2) / (width / 2)
            
            d1 = math.hypot(x - cx1, y - cy1)
            d2 = math.hypot(x - cx2, y - cy2)
            d3 = math.hypot(x - cx3, y - cy3)
            
            # Harmonic wave interference
            w1 = math.sin(d1 * 0.045) * math.cos(d2 * 0.035)
            w2 = math.sin(d3 * 0.055 + w1 * 2.0)
            
            # Attenuation with radius from center
            r = math.hypot(nx, ny)
            envelope = math.exp(-r * r * 1.8)
            
            # Cellular noise perturbation
            detail = math.sin(nx * 12.0 + w2 * 3.0) * math.cos(ny * 12.0 - w1 * 3.0)
            
            val = (w1 * 0.4 + w2 * 0.4 + detail * 0.2 + 0.5) * envelope
            val = max(0.0, min(1.0, val))
            
            # Color palette: Deep abyssal teal, violet, and electric amber core
            # Background deep navy: (8, 12, 24)
            # Midtone cyan/violet: (30, 160, 180) / (120, 60, 200)
            # Highlights: (255, 230, 170)
            r_c = int(val**1.8 * 230 + val * 25 + 8 * (1 - val))
            g_c = int(val**1.4 * 210 + val**3 * 45 + 12 * (1 - val))
            b_c = int(val * 240 + 24 * (1 - val))
            
            # Add central luminous core
            core = math.exp(-d1 * 0.02) * 1.2 + math.exp(-d2 * 0.025) * 0.8
            r_c = min(255, int(r_c + core * 80))
            g_c = min(255, int(g_c + core * 60))
            b_c = min(255, int(b_c + core * 30))
            
            rgb[idx] = r_c
            rgb[idx + 1] = g_c
            rgb[idx + 2] = b_c
            idx += 3
            
    os.makedirs("images", exist_ok=True)
    write_png("images/deep_pulse_specimen.png", width, height, rgb)

if __name__ == "__main__":
    render_nebula()
