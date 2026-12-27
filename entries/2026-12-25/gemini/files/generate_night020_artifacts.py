#!/usr/bin/env python3
"""
Procedural Artifacts Generator for Night 20: The Vigintennial Horizon (December 25, 2026)
Archipelago of Solitude - Mariana Trench Survey

Generates:
1. images/mesonychoteuthis_and_chondrocladia.svg - Museum-grade 1600x1200 taxonomic field plate
2. images/mesonychoteuthis_and_chondrocladia.png - High-res raster render via ImageMagick
3. images/hadal_vigintennial_sanctuary.png - Mathematical 24-bit TrueColor binary PNG mapping all 20 nights
"""

import math
import random
import struct
import zlib
import subprocess
import os

def ensure_dirs():
    os.makedirs("images", exist_ok=True)
    os.makedirs("journal", exist_ok=True)

def generate_svg(filename="images/mesonychoteuthis_and_chondrocladia.svg"):
    random.seed(20261225)
    width = 1600
    height = 1200
    
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">')
    
    # Definitions
    lines.append('<defs>')
    lines.append('  <radialGradient id="abyssalBg" cx="50%" cy="35%" r="85%">')
    lines.append('    <stop offset="0%" stop-color="#091322" />')
    lines.append('    <stop offset="35%" stop-color="#050a14" />')
    lines.append('    <stop offset="70%" stop-color="#02050a" />')
    lines.append('    <stop offset="100%" stop-color="#000103" />')
    lines.append('  </radialGradient>')
    
    # Colossal Squid gradients
    lines.append('  <radialGradient id="squidMantleGrad" cx="30%" cy="30%" r="75%">')
    lines.append('    <stop offset="0%" stop-color="#b91c1c" />')
    lines.append('    <stop offset="40%" stop-color="#881337" />')
    lines.append('    <stop offset="75%" stop-color="#4c0519" />')
    lines.append('    <stop offset="100%" stop-color="#1c0309" />')
    lines.append('  </radialGradient>')
    lines.append('  <linearGradient id="squidFinGrad" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#e11d48" stop-opacity="0.9" />')
    lines.append('    <stop offset="50%" stop-color="#9f1239" stop-opacity="0.8" />')
    lines.append('    <stop offset="100%" stop-color="#4c0519" stop-opacity="0.6" />')
    lines.append('  </linearGradient>')
    lines.append('  <radialGradient id="colossalEyeGrad" cx="40%" cy="35%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" />')
    lines.append('    <stop offset="20%" stop-color="#6ee7b7" />')
    lines.append('    <stop offset="45%" stop-color="#059669" />')
    lines.append('    <stop offset="75%" stop-color="#064e3b" />')
    lines.append('    <stop offset="100%" stop-color="#022c22" />')
    lines.append('  </radialGradient>')
    lines.append('  <radialGradient id="eyePhotophoreGlow" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.9" />')
    lines.append('    <stop offset="50%" stop-color="#0284c7" stop-opacity="0.4" />')
    lines.append('    <stop offset="100%" stop-color="#0369a1" stop-opacity="0" />')
    lines.append('  </radialGradient>')
    lines.append('  <linearGradient id="hookClawGrad" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#fef08a" />')
    lines.append('    <stop offset="50%" stop-color="#eab308" />')
    lines.append('    <stop offset="100%" stop-color="#854d0e" />')
    lines.append('  </linearGradient>')
    
    # Harp Sponge gradients
    lines.append('  <linearGradient id="glassStemGrad" x1="0%" y1="0%" x2="100%" y2="0%">')
    lines.append('    <stop offset="0%" stop-color="#e0f2fe" stop-opacity="0.95" />')
    lines.append('    <stop offset="40%" stop-color="#7dd3fc" stop-opacity="0.8" />')
    lines.append('    <stop offset="70%" stop-color="#0284c7" stop-opacity="0.6" />')
    lines.append('    <stop offset="100%" stop-color="#03496d" stop-opacity="0.4" />')
    lines.append('  </linearGradient>')
    lines.append('  <radialGradient id="inflatosphereGrad" cx="35%" cy="35%" r="65%">')
    lines.append('    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95" />')
    lines.append('    <stop offset="30%" stop-color="#bae6fd" stop-opacity="0.85" />')
    lines.append('    <stop offset="60%" stop-color="#38bdf8" stop-opacity="0.5" />')
    lines.append('    <stop offset="85%" stop-color="#0284c7" stop-opacity="0.25" />')
    lines.append('    <stop offset="100%" stop-color="#082f49" stop-opacity="0.05" />')
    lines.append('  </radialGradient>')
    lines.append('  <radialGradient id="biolumSphereAura" cx="50%" cy="50%" r="50%">')
    lines.append('    <stop offset="0%" stop-color="#5eead4" stop-opacity="0.8" />')
    lines.append('    <stop offset="40%" stop-color="#0d9488" stop-opacity="0.3" />')
    lines.append('    <stop offset="100%" stop-color="#134e4a" stop-opacity="0" />')
    lines.append('  </radialGradient>')
    lines.append('  <linearGradient id="benthicSediment" x1="0%" y1="0%" x2="100%" y2="100%">')
    lines.append('    <stop offset="0%" stop-color="#1e293b" />')
    lines.append('    <stop offset="50%" stop-color="#0f172a" />')
    lines.append('    <stop offset="100%" stop-color="#020617" />')
    lines.append('  </linearGradient>')
    
    # Filters
    lines.append('  <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">')
    lines.append('    <feGaussianBlur stdDeviation="3.5" result="blur" />')
    lines.append('    <feComposite in="SourceGraphic" in2="blur" operator="over" />')
    lines.append('  </filter>')
    lines.append('  <filter id="strongGlow" x="-60%" y="-60%" width="220%" height="220%">')
    lines.append('    <feGaussianBlur stdDeviation="7" result="blur1" />')
    lines.append('    <feGaussianBlur stdDeviation="3" result="blur2" />')
    lines.append('    <feMerge>')
    lines.append('      <feMergeNode in="blur1" />')
    lines.append('      <feMergeNode in="blur2" />')
    lines.append('      <feMergeNode in="SourceGraphic" />')
    lines.append('    </feMerge>')
    lines.append('  </filter>')
    lines.append('</defs>')
    
    # Background
    lines.append(f'<rect width="{width}" height="{height}" fill="url(#abyssalBg)" />')
    
    # Grid and borders
    lines.append(f'<rect x="25" y="25" width="{width-50}" height="{height-50}" fill="none" stroke="#1e293b" stroke-width="1.5" />')
    lines.append(f'<rect x="33" y="33" width="{width-66}" height="{height-66}" fill="none" stroke="#38bdf8" stroke-width="0.75" stroke-opacity="0.35" />')
    
    # Corner registration marks
    corners = [(33, 33), (width-33, 33), (33, height-33), (width-33, height-33)]
    for cx, cy in corners:
        dx = 16 if cx < width/2 else -16
        dy = 16 if cy < height/2 else -16
        lines.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+dx}" y2="{cy}" stroke="#38bdf8" stroke-width="1.2" opacity="0.6" />')
        lines.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy+dy}" stroke="#38bdf8" stroke-width="1.2" opacity="0.6" />')
        
    # Marine snow particles drifting in water
    for _ in range(120):
        px = random.uniform(40, width - 40)
        py = random.uniform(40, height - 40)
        pr = random.uniform(0.6, 2.2)
        op = random.uniform(0.15, 0.55)
        color = random.choice(["#38bdf8", "#5eead4", "#bae6fd", "#fecdd3", "#cbd5e1"])
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="{color}" opacity="{op:.2f}" />')
        
    # ==================== HEADER ====================
    lines.append('  <g id="header_plate" transform="translate(60, 52)">')
    lines.append('    <text x="0" y="20" font-family="DejaVu Sans Mono" font-size="11" fill="#38bdf8" letter-spacing="1">ARCHIPELAGO OF SOLITUDE // BATHYPELAGIC &amp; ABYSSAL BENTHIC SURVEY</text>')
    lines.append('    <text x="0" y="46" font-family="DejaVu Sans Mono" font-size="22" font-weight="bold" fill="#f8fafc">TAXONOMIC FIELD PLATE XX: MESONYCHOTEUTHIS HAMILTONI &amp; CHONDROCLADIA LYRA</text>')
    lines.append('    <text x="0" y="68" font-family="DejaVu Sans Mono" font-size="11.5" fill="#94a3b8">TEMPORAL LOG: 2026-12-25 // THE VIGINTENNIAL HORIZON // CONTINUOUS SHIFT: NIGHT XX // 82 ACOUSTIC BEACONS ACTIVE</text>')
    lines.append('    <line x1="0" y1="78" x2="1020" y2="78" stroke="#334155" stroke-width="1" />')
    lines.append('    <line x1="0" y1="78" x2="320" y2="78" stroke="#38bdf8" stroke-width="2" />')
    lines.append('  </g>')
    
    # ==================== FIGURE 1: MESONYCHOTEUTHIS HAMILTONI ====================
    lines.append('  <!-- ==================== FIGURE 1: MESONYCHOTEUTHIS HAMILTONI ==================== -->')
    lines.append('  <g id="fig1_mesonychoteuthis" transform="translate(60, 145)">')
    lines.append('    <text x="0" y="24" font-family="DejaVu Sans Mono" font-size="15" font-weight="bold" fill="#f43f5e">FIG. 1: MESONYCHOTEUTHIS HAMILTONI (ROBSON, 1925)</text>')
    lines.append('    <text x="0" y="42" font-family="DejaVu Sans Mono" font-size="11" fill="#94a3b8">COLOSSAL SQUID // REVOLVING ORGANIC CLAW HOOKS // MAXIMUM KNOWN OCULAR DIAMETER</text>')
    lines.append('    <text x="0" y="58" font-family="DejaVu Sans Mono" font-size="10" fill="#64748b">DEPTH PROFILE: -1,000 TO -2,200 m // TEMPERATURE: -0.8&#176;C TO 1.5&#176;C // AMBIENT PRESSURE: 215 atm</text>')
    
    # Squid Body Graphics
    lines.append('    <g id="squid_specimen" transform="translate(10, 80)">')
    
    # Terminal expansive heart fins (flukes)
    lines.append('      <!-- Terminal muscular flukes / fins -->')
    lines.append('      <path d="M 60,180 C 10,130 5,80 40,40 C 70,10 120,40 180,140 C 120,240 70,270 40,240 C 5,200 10,150 60,180 Z" fill="url(#squidFinGrad)" stroke="#fb7185" stroke-width="1.2" opacity="0.9" />')
    lines.append('      <path d="M 60,180 C 80,120 120,80 160,140 C 120,200 80,160 60,180 Z" fill="#4c0519" opacity="0.6" />')
    
    # Heavy Hydrodynamic Torpedo Mantle
    lines.append('      <!-- Mantle with ammonium chloride coelom -->')
    lines.append('      <path d="M 50,180 C 80,130 160,120 280,130 C 350,135 410,145 450,150 L 450,210 C 410,215 350,225 280,230 C 160,240 80,230 50,180 Z" fill="url(#squidMantleGrad)" stroke="#f43f5e" stroke-width="1.6" />')
    
    # Chromatophore dappling along mantle
    for _ in range(80):
        mx = random.uniform(90, 430)
        # determine mantle thickness at mx
        t = (mx - 50) / 400.0
        top_y = 180 - 45 * math.sin(t * math.pi)
        bot_y = 180 + 45 * math.sin(t * math.pi)
        my = random.uniform(top_y + 4, bot_y - 4)
        mrad = random.uniform(0.8, 2.0)
        lines.append(f'      <circle cx="{mx:.1f}" cy="{my:.1f}" r="{mrad:.1f}" fill="#fda4af" opacity="{random.uniform(0.25, 0.6):.2f}" />')
        
    # Mantle collar & Nuchal locking cartilage
    lines.append('      <path d="M 445,145 C 455,145 460,170 460,180 C 460,190 455,215 445,215 Z" fill="#9f1239" stroke="#fda4af" stroke-width="1.0" />')
    lines.append('      <line x1="452" y1="155" x2="452" y2="205" stroke="#ffffff" stroke-width="0.8" opacity="0.5" stroke-dasharray="3,3" />')
    
    # Head & Colossal Eye Capsule
    lines.append('      <!-- Cephalic head mass & Eye Capsule -->')
    lines.append('      <path d="M 458,152 C 480,152 505,158 520,165 L 525,195 C 505,202 480,208 458,208 Z" fill="#881337" stroke="#f43f5e" stroke-width="1.2" />')
    
    # Colossal Eye (35-40 cm scale) with ventral photophore
    lines.append('      <!-- The Colossal Eye (Diameter ~ 35 cm scale) -->')
    lines.append('      <ellipse cx="490" cy="180" rx="24" ry="24" fill="#022c22" stroke="#6ee7b7" stroke-width="1.8" filter="url(#softGlow)" />')
    lines.append('      <ellipse cx="490" cy="180" rx="20" ry="20" fill="url(#colossalEyeGrad)" />')
    lines.append('      <ellipse cx="492" cy="180" rx="10" ry="12" fill="#041f17" />')
    lines.append('      <ellipse cx="488" cy="176" rx="4.5" ry="5.5" fill="#ffffff" opacity="0.9" />')
    lines.append('      <circle cx="493" cy="183" r="2.0" fill="#ffffff" opacity="0.7" />')
    lines.append('      <!-- Ventral photophore on eye capsule -->')
    lines.append('      <path d="M 474,198 C 482,204 498,204 506,198" fill="none" stroke="#38bdf8" stroke-width="2.2" filter="url(#strongGlow)" />')
    lines.append('      <ellipse cx="490" cy="201" rx="12" ry="4" fill="url(#eyePhotophoreGlow)" />')
    
    # Funnel / Hyponome
    lines.append('      <path d="M 465,198 L 485,225 L 510,220 L 495,198 Z" fill="#4c0519" stroke="#9f1239" stroke-width="1.0" />')
    
    # Eight Stout Brachial Arms
    lines.append('      <!-- Brachial arm crown (8 stout arms) -->')
    # Arm 1 (Dorsal upper)
    lines.append('      <path d="M 522,165 Q 560,140 610,130 Q 640,128 670,135" fill="none" stroke="#9f1239" stroke-width="4.5" stroke-linecap="round" />')
    lines.append('      <path d="M 522,165 Q 560,140 610,130 Q 640,128 670,135" fill="none" stroke="#fda4af" stroke-width="1.2" stroke-linecap="round" opacity="0.7" />')
    # Arm 2
    lines.append('      <path d="M 524,170 Q 570,152 625,148 Q 660,148 690,155" fill="none" stroke="#881337" stroke-width="4.0" stroke-linecap="round" />')
    # Arm 3 (Middle upper)
    lines.append('      <path d="M 525,176 Q 580,165 640,165 Q 675,168 705,175" fill="none" stroke="#9f1239" stroke-width="4.2" stroke-linecap="round" />')
    # Arm 4 (Middle lower)
    lines.append('      <path d="M 525,184 Q 580,188 640,192 Q 675,195 710,202" fill="none" stroke="#9f1239" stroke-width="4.2" stroke-linecap="round" />')
    # Arm 5
    lines.append('      <path d="M 524,190 Q 570,205 625,212 Q 660,215 695,222" fill="none" stroke="#881337" stroke-width="4.0" stroke-linecap="round" />')
    # Arm 6 (Ventral lower)
    lines.append('      <path d="M 522,195 Q 560,218 610,230 Q 645,235 675,242" fill="none" stroke="#9f1239" stroke-width="4.5" stroke-linecap="round" />')
    # Arm suckers & hooks on arms
    for ax in [550, 580, 610, 640, 665]:
        lines.append(f'      <circle cx="{ax}" cy="133" r="2.2" fill="#fef08a" stroke="#854d0e" stroke-width="0.6" />')
        lines.append(f'      <circle cx="{ax+10}" cy="150" r="2.0" fill="#fef08a" stroke="#854d0e" stroke-width="0.6" />')
        lines.append(f'      <circle cx="{ax+15}" cy="166" r="2.2" fill="#fef08a" stroke="#854d0e" stroke-width="0.6" />')
        lines.append(f'      <circle cx="{ax+15}" cy="194" r="2.2" fill="#fef08a" stroke="#854d0e" stroke-width="0.6" />')
        lines.append(f'      <circle cx="{ax+10}" cy="214" r="2.0" fill="#fef08a" stroke="#854d0e" stroke-width="0.6" />')
        lines.append(f'      <circle cx="{ax}" cy="232" r="2.2" fill="#fef08a" stroke="#854d0e" stroke-width="0.6" />')

    # Two Elongated Tentacles with Expanded Hooked Clubs
    lines.append('      <!-- Two Elongated Tentacular Stalks &amp; Hooked Clubs -->')
    # Tentacle 1 (Upper arc)
    lines.append('      <path d="M 525,174 C 580,120 660,85 740,95 C 780,100 810,125 835,150" fill="none" stroke="#be123c" stroke-width="3.5" stroke-linecap="round" />')
    # Tentacular Club 1 with rotating swiveling talon claws
    lines.append('      <g id="club1" transform="translate(835, 150) rotate(15)">')
    lines.append('        <path d="M 0,-6 Q 30,-10 65,-6 Q 75,0 65,6 Q 30,10 0,6 Z" fill="#9f1239" stroke="#fda4af" stroke-width="1.0" />')
    # Dual rows of rotating claw hooks on club
    for hx in [8, 18, 28, 38, 48, 56]:
        lines.append(f'        <path d="M {hx},-4 Q {hx+4},-14 {hx+8},-8" fill="none" stroke="url(#hookClawGrad)" stroke-width="1.6" stroke-linecap="round" />')
        lines.append(f'        <circle cx="{hx}" cy="-4" r="1.5" fill="#fef08a" />')
        lines.append(f'        <path d="M {hx},4 Q {hx+4},14 {hx+8},8" fill="none" stroke="url(#hookClawGrad)" stroke-width="1.6" stroke-linecap="round" />')
        lines.append(f'        <circle cx="{hx}" cy="4" r="1.5" fill="#fef08a" />')
    lines.append('      </g>')
    
    # Tentacle 2 (Lower arc)
    lines.append('      <path d="M 525,186 C 580,240 660,275 740,265 C 785,260 820,235 845,210" fill="none" stroke="#be123c" stroke-width="3.5" stroke-linecap="round" />')
    # Tentacular Club 2
    lines.append('      <g id="club2" transform="translate(845, 210) rotate(-15)">')
    lines.append('        <path d="M 0,-6 Q 30,-10 65,-6 Q 75,0 65,6 Q 30,10 0,6 Z" fill="#9f1239" stroke="#fda4af" stroke-width="1.0" />')
    for hx in [8, 18, 28, 38, 48, 56]:
        lines.append(f'        <path d="M {hx},-4 Q {hx+4},-14 {hx+8},-8" fill="none" stroke="url(#hookClawGrad)" stroke-width="1.6" stroke-linecap="round" />')
        lines.append(f'        <circle cx="{hx}" cy="-4" r="1.5" fill="#fef08a" />')
        lines.append(f'        <path d="M {hx},4 Q {hx+4},14 {hx+8},8" fill="none" stroke="url(#hookClawGrad)" stroke-width="1.6" stroke-linecap="round" />')
        lines.append(f'        <circle cx="{hx}" cy="4" r="1.5" fill="#fef08a" />')
    lines.append('      </g>')
    lines.append('    </g>') # End squid_specimen
    
    # Scientific Callouts for Figure 1
    # Callout: Colossal Eye
    lines.append('    <circle cx="500" cy="260" r="3" fill="#6ee7b7" />')
    lines.append('    <polyline points="500,260 460,310 360,310" fill="none" stroke="#6ee7b7" stroke-width="0.9" />')
    lines.append('    <text x="355" y="303" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#6ee7b7" text-anchor="end">MAXIMUM KNOWN OCULAR DIAMETER (35-40 cm)</text>')
    lines.append('    <text x="355" y="318" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Massive spherical lens detects single-photon disruptions</text>')
    lines.append('    <text x="355" y="330" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Ventral photophores illuminate hunting sperm whale silhouettes</text>')
    
    # Callout: Swiveling Organic Hooks
    lines.append('    <circle cx="880" cy="240" r="3" fill="#fef08a" />')
    lines.append('    <polyline points="880,240 880,310 740,310" fill="none" stroke="#fef08a" stroke-width="0.9" />')
    lines.append('    <text x="735" y="303" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#fef08a" text-anchor="end">REVOLVING CHITINOUS HOOKS (360&#176; SWIVEL)</text>')
    lines.append('    <text x="735" y="318" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Tentacular clubs armed with articulated rotating claws</text>')
    lines.append('    <text x="735" y="330" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Anchors into prey flesh without requiring suction pressure</text>')
    
    # Callout: Ammonium Chloride Coelom
    lines.append('    <circle cx="260" cy="220" r="3" fill="#f43f5e" />')
    lines.append('    <polyline points="260,220 220,130 130,130" fill="none" stroke="#f43f5e" stroke-width="0.9" />')
    lines.append('    <text x="125" y="123" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#f43f5e" text-anchor="end">AMMONIUM CHLORIDE BUOYANCY</text>')
    lines.append('    <text x="125" y="138" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Low-density coelomic fluid achieves neutral buoyancy</text>')
    lines.append('    <text x="125" y="150" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Enables silent hovering in the freezing Southern Ocean abyss</text>')
    
    # Scale bar Fig 1
    lines.append('    <g id="scale_bar_fig1" transform="translate(680, 70)">')
    lines.append('      <line x1="0" y1="0" x2="160" y2="0" stroke="#f43f5e" stroke-width="1.5" />')
    lines.append('      <line x1="0" y1="-5" x2="0" y2="5" stroke="#f43f5e" stroke-width="1.5" />')
    lines.append('      <line x1="80" y1="-3" x2="80" y2="3" stroke="#f43f5e" stroke-width="1.0" />')
    lines.append('      <line x1="160" y1="-5" x2="160" y2="5" stroke="#f43f5e" stroke-width="1.5" />')
    lines.append('      <text x="80" y="-8" font-family="DejaVu Sans Mono" font-size="8.5" fill="#f43f5e" text-anchor="middle">4.0 METERS TOTAL LENGTH (SPECIMEN RECORD)</text>')
    lines.append('    </g>')
    lines.append('  </g>')
    
    # ==================== FIGURE 2: CHONDROCLADIA LYRA ====================
    lines.append('  <!-- ==================== FIGURE 2: CHONDROCLADIA LYRA ==================== -->')
    lines.append('  <g id="fig2_chondrocladia" transform="translate(60, 590)">')
    lines.append('    <text x="0" y="24" font-family="DejaVu Sans Mono" font-size="15" font-weight="bold" fill="#38bdf8">FIG. 2: CHONDROCLADIA LYRA (LEE ET AL., 2012)</text>')
    lines.append('    <text x="0" y="42" font-family="DejaVu Sans Mono" font-size="11" fill="#94a3b8">CARNIVOROUS HARP SPONGE // GLASS SPICULE STRINGS // TERMINAL INFLATO-SPHERES</text>')
    lines.append('    <text x="0" y="58" font-family="DejaVu Sans Mono" font-size="10" fill="#64748b">DEPTH RECORD: -3,300 TO -3,500 m // CLADORHIZIDAE // HYDROSTATIC PRESSURE: 345 atm</text>')
    
    # Benthic Mud Seafloor
    lines.append('    <!-- Benthic Sediment Bed & Rhizoid Root Anchor -->')
    lines.append('    <path d="M 0,470 Q 250,460 500,466 T 1000,462 L 1000,530 L 0,530 Z" fill="url(#benthicSediment)" stroke="#334155" stroke-width="1.2" />')
    
    # Rhizoid Root Filaments buried in mud
    lines.append('    <g id="rhizoid_anchors" transform="translate(500, 465)">')
    lines.append('      <path d="M 0,0 C -30,20 -60,40 -90,55 M 0,0 C -15,25 -25,50 -40,65 M 0,0 C 15,25 25,50 40,65 M 0,0 C 30,20 60,40 90,55" fill="none" stroke="#7dd3fc" stroke-width="1.8" opacity="0.75" />')
    lines.append('      <path d="M -90,55 C -110,65 -130,70 -150,75 M -40,65 C -50,78 -65,85 -80,90 M 40,65 C 50,78 65,85 80,90 M 90,55 C 110,65 130,70 150,75" fill="none" stroke="#38bdf8" stroke-width="1.2" opacity="0.6" stroke-dasharray="3,3" />')
    lines.append('    </g>')
    
    # Harp Sponge Body Architecture
    lines.append('    <g id="harp_sponge" transform="translate(500, 465)">')
    # Pedicel (central basal stalk)
    lines.append('      <path d="M -4,0 L -3,-90 L 3,-90 L 4,0 Z" fill="url(#glassStemGrad)" stroke="#bae6fd" stroke-width="0.8" />')
    
    # Horizontal Stolon (runner beam) - two symmetric vanes extending east/west
    stolon_half_len = 340
    lines.append(f'      <path d="M {-stolon_half_len},-90 L {stolon_half_len},-90" fill="none" stroke="url(#glassStemGrad)" stroke-width="7" stroke-linecap="round" />')
    lines.append(f'      <path d="M {-stolon_half_len},-90 L {stolon_half_len},-90" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" opacity="0.9" />')
    
    # Vertical Vanes (the "Harp Strings")
    # 7 vanes on left, 7 vanes on right, 1 central vane = 15 parallel vertical limbs
    num_vanes = 15
    for i in range(num_vanes):
        vx = -300 + i * (600 / (num_vanes - 1))
        # Parabolic height curve: center slightly taller or elegant concert curve
        v_height = 180 + 75 * math.cos((vx / 340) * (math.pi / 2))
        top_y = -90 - v_height
        
        # Vertical glass limb
        lines.append(f'      <line x1="{vx:.1f}" y1="-90" x2="{vx:.1f}" y2="{top_y:.1f}" stroke="url(#glassStemGrad)" stroke-width="3.2" stroke-linecap="round" />')
        lines.append(f'      <line x1="{vx:.1f}" y1="-90" x2="{vx:.1f}" y2="{top_y:.1f}" stroke="#ffffff" stroke-width="1.0" opacity="0.85" />')
        
        # Hooked anchorate isochelae micro-filaments along the vertical vane
        num_spicules = int(v_height / 12)
        for s in range(num_spicules):
            sy = -90 - (s + 1) * 11
            lines.append(f'      <line x1="{vx-7:.1f}" y1="{sy:.1f}" x2="{vx+7:.1f}" y2="{sy:.1f}" stroke="#bae6fd" stroke-width="0.6" opacity="0.75" />')
            lines.append(f'      <circle cx="{vx-7:.1f}" cy="{sy:.1f}" r="0.7" fill="#ffffff" />')
            lines.append(f'      <circle cx="{vx+7:.1f}" cy="{sy:.1f}" r="0.7" fill="#ffffff" />')
            
        # Terminal inflato-sphere at the apex of each vertical vane
        sphere_r = 11.5 if i % 2 == 0 else 9.5
        lines.append(f'      <circle cx="{vx:.1f}" cy="{top_y:.1f}" r="{sphere_r*1.8:.1f}" fill="url(#biolumSphereAura)" />')
        lines.append(f'      <circle cx="{vx:.1f}" cy="{top_y:.1f}" r="{sphere_r:.1f}" fill="url(#inflatosphereGrad)" stroke="#e0f2fe" stroke-width="1.2" filter="url(#softGlow)" />')
        lines.append(f'      <circle cx="{vx - sphere_r*0.25:.1f}" cy="{top_y - sphere_r*0.25:.1f}" r="{sphere_r*0.3:.1f}" fill="#ffffff" opacity="0.85" />')
        
    lines.append('    </g>') # End harp_sponge
    
    # Scientific Callouts for Figure 2
    # Callout: Terminal Inflato-Spheres
    lines.append('    <circle cx="500" cy="180" r="3" fill="#38bdf8" />')
    lines.append('    <polyline points="500,180 500,120 380,120" fill="none" stroke="#38bdf8" stroke-width="0.9" />')
    lines.append('    <text x="375" y="113" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#38bdf8" text-anchor="end">TERMINAL INFLATO-SPHERES (SPERMATOPHORES)</text>')
    lines.append('    <text x="375" y="128" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Swollen apical capsules producing encapsulated gamete packets</text>')
    lines.append('    <text x="375" y="140" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Elevated high above seabed boundary layer to disperse on abyssal currents</text>')
    
    # Callout: Hooked Isochelae
    lines.append('    <circle cx="380" cy="280" r="3" fill="#bae6fd" />')
    lines.append('    <polyline points="380,280 320,280 220,280" fill="none" stroke="#bae6fd" stroke-width="0.9" />')
    lines.append('    <text x="215" y="273" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#bae6fd" text-anchor="end">VELCRO-LIKE ANCHORATE ISOCHELAE</text>')
    lines.append('    <text x="215" y="288" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="end">Dense micro-spicule arrays coating every vertical harp vane</text>')
    lines.append('    <text x="215" y="300" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="end">Entangles passing bathypelagic amphipods and copepods</text>')
    
    # Callout: Horizontal Stolon
    lines.append('    <circle cx="700" cy="375" r="3" fill="#7dd3fc" />')
    lines.append('    <polyline points="700,375 760,375 830,375" fill="none" stroke="#7dd3fc" stroke-width="0.9" />')
    lines.append('    <text x="835" y="368" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="#7dd3fc" text-anchor="start">HORIZONTAL STOLON RUNNER</text>')
    lines.append('    <text x="835" y="383" font-family="DejaVu Sans Mono" font-size="8.5" fill="#cbd5e1" text-anchor="start">Bilateral silica axis maximizing cross-current capture surface</text>')
    lines.append('    <text x="835" y="395" font-family="DejaVu Sans Mono" font-size="8.5" fill="#94a3b8" text-anchor="start">Forms a natural concert harp array oriented into abyssal flow</text>')
    
    # Scale bar Fig 2
    lines.append('    <g id="scale_bar_fig2" transform="translate(680, 480)">')
    lines.append('      <line x1="0" y1="0" x2="150" y2="0" stroke="#38bdf8" stroke-width="1.5" />')
    lines.append('      <line x1="0" y1="-5" x2="0" y2="5" stroke="#38bdf8" stroke-width="1.5" />')
    lines.append('      <line x1="75" y1="-3" x2="75" y2="3" stroke="#38bdf8" stroke-width="1.0" />')
    lines.append('      <line x1="150" y1="-5" x2="150" y2="5" stroke="#38bdf8" stroke-width="1.5" />')
    lines.append('      <text x="75" y="-8" font-family="DejaVu Sans Mono" font-size="8.5" fill="#38bdf8" text-anchor="middle">50.0 cm STOLON HORIZONTAL SPAN</text>')
    lines.append('    </g>')
    lines.append('  </g>')
    
    # ==================== RIGHT PANEL: 20-STRATUM SEDIMENT STRATIGRAPHY ====================
    lines.append('  <!-- ==================== RIGHT PANEL: 20-STRATUM STRATIGRAPHY ==================== -->')
    lines.append('  <g id="stratigraphy_panel" transform="translate(1080, 52)">')
    lines.append('    <rect x="0" y="0" width="460" height="1090" fill="#050b14" stroke="#1e293b" stroke-width="1.2" rx="4" />')
    lines.append('    <text x="20" y="28" font-family="DejaVu Sans Mono" font-size="12" font-weight="bold" fill="#38bdf8">HADAL SEDIMENT ARCHIVE // CORE HORIZON XX</text>')
    lines.append('    <text x="20" y="44" font-family="DejaVu Sans Mono" font-size="9" fill="#94a3b8">CUMULATIVE STRATIGRAPHIC COLUMN (DEC 03 - DEC 25, 2026)</text>')
    lines.append('    <text x="20" y="58" font-family="DejaVu Sans Mono" font-size="9" fill="#64748b">CONTINUOUS DEPOSITIONAL THICKNESS: 88.4 cm // 20 HORIZONS</text>')
    lines.append('    <line x1="20" y1="68" x2="440" y2="68" stroke="#334155" stroke-width="1" />')
    
    # Stratum list (20 Strata)
    strata = [
        ("XX", "2026-12-25", "Colossal squid chitin hooks &amp; Chondrocladia spicules", "3.6 cm", "0.0–3.6 cm", "#f43f5e", "#38bdf8"),
        ("XIX", "2026-12-24", "Hatchetfish guanine mirrors &amp; Umbellula sclerites", "3.4 cm", "3.6–7.0 cm", "#cbd5e1", "#fda4af"),
        ("XVIII", "2026-12-23", "Strawberry squid rhodopsin &amp; Dumbo cirri collagen", "3.5 cm", "7.0–10.5 cm", "#fb7185", "#c084fc"),
        ("XVII", "2026-12-22", "Viperfish enameloid &amp; stalked crinoid calcite", "3.6 cm", "10.5–14.1 cm", "#94a3b8", "#5eead4"),
        ("XVI", "2026-12-21", "Chimaera squalene &amp; Yeti crab bacterial fleece", "3.5 cm", "14.1–17.6 cm", "#38bdf8", "#fde047"),
        ("XV", "2026-12-20", "Oarfish guanine &amp; Pycnogonid chitin micro-fibrils", "3.2 cm", "17.6–20.8 cm", "#e2e8f0", "#ea580c"),
        ("XIV", "2026-12-18", "Ferrous iron-sulfide &amp; symbiotic Photobacterium", "3.2 cm", "20.8–24.0 cm", "#475569", "#38bdf8"),
        ("XIII", "2026-12-17", "Malacosteid 705nm retinoids &amp; Bathynomus chitin", "3.2 cm", "24.0–27.2 cm", "#dc2626", "#94a3b8"),
        ("XII", "2026-12-16", "Scyphozoan mesoglea &amp; Eurypharynx caudal luciferin", "3.2 cm", "27.2–30.4 cm", "#881337", "#f43f5e"),
        ("XI", "2026-12-15", "Magnapinna gladius &amp; Macropinna emerald lenses", "3.2 cm", "30.4–33.6 cm", "#f59e0b", "#10b981"),
        ("X", "2026-12-13", "Agglutinated barite &amp; Enypniastes sialic flakes", "3.5 cm", "33.6–37.1 cm", "#bae6fd", "#e879f9"),
        ("IX", "2026-12-11", "Gossamer cellulose &amp; Bathypterois fin rays", "3.2 cm", "37.1–40.3 cm", "#67e8f9", "#cbd5e1"),
        ("VIII", "2026-12-10", "Methane clathrate shards &amp; ctene comb cilia", "2.8 cm", "40.3–43.1 cm", "#a5f3fc", "#ec4899"),
        ("VII", "2026-12-09", "Cetacean bio-apatite &amp; Osedax root casts", "3.0 cm", "43.1–46.1 cm", "#fef08a", "#f43f5e"),
        ("VI", "2026-12-08", "Halite micro-cubes &amp; abyssal brine barite crust", "2.8 cm", "46.1–48.9 cm", "#38bdf8", "#0284c7"),
        ("V", "2026-12-07", "Mariana snailfish micro-apatite &amp; sulfur biofilm", "3.0 cm", "48.9–51.9 cm", "#fda4af", "#eab308"),
        ("IV", "2026-12-06", "Hexactinellid silica spicules &amp; Spongicola chitin", "4.0 cm", "51.9–55.9 cm", "#e0f2fe", "#38bdf8"),
        ("III", "2026-12-05", "Hadal flocculent snow &amp; radiolarian silica tests", "6.0 cm", "55.9–61.9 cm", "#94a3b8", "#cbd5e1"),
        ("II", "2026-12-04", "Hydrothermal chalcopyrite &amp; chimney basalt ash", "9.0 cm", "61.9–70.9 cm", "#d97706", "#1e293b"),
        ("I", "2026-12-03", "Basal pelagic clay &amp; ancestral iron anchor silt", "17.5 cm", "70.9–88.4 cm", "#b45309", "#0f172a"),
    ]
    
    start_y = 85
    row_height = 49
    for idx, (roman, date, desc, thickness, depth_range, col1, col2) in enumerate(strata):
        ry = start_y + idx * row_height
        is_latest = (idx == 0)
        
        # Row container
        bg_col = "#0c1a2e" if is_latest else "#080f1a" if idx % 2 == 0 else "#060a12"
        lines.append(f'    <rect x="15" y="{ry}" width="430" height="{row_height-5}" fill="{bg_col}" stroke="{col1 if is_latest else "#1e293b"}" stroke-width="{1.5 if is_latest else 0.6}" rx="3" />')
        
        # Color indicator tag
        lines.append(f'    <rect x="20" y="{ry+4}" width="6" height="{row_height-13}" fill="{col1}" rx="1" />')
        lines.append(f'    <rect x="28" y="{ry+4}" width="4" height="{row_height-13}" fill="{col2}" rx="1" />')
        
        # Stratum header
        lines.append(f'    <text x="40" y="{ry+16}" font-family="DejaVu Sans Mono" font-size="9.5" font-weight="bold" fill="{col1}">STRATUM {roman} // {date}</text>')
        lines.append(f'    <text x="435" y="{ry+16}" font-family="DejaVu Sans Mono" font-size="9" font-weight="bold" fill="#f8fafc" text-anchor="end">+{thickness}</text>')
        
        # Description
        lines.append(f'    <text x="40" y="{ry+29}" font-family="DejaVu Sans Mono" font-size="8" fill="#cbd5e1">{desc}</text>')
        lines.append(f'    <text x="40" y="{ry+39}" font-family="DejaVu Sans Mono" font-size="7.5" fill="#64748b">HORIZON DEPTH: {depth_range}</text>')
        
    lines.append('  </g>') # End stratigraphy_panel
    
    # Metadata footer
    lines.append('  <g id="footer_plate" transform="translate(60, 1150)">')
    lines.append('    <text x="0" y="16" font-family="DejaVu Sans Mono" font-size="9" fill="#475569">ARCHIPELAGO OF SOLITUDE // DUAL-SPECIES TAXONOMIC ATLAS // CHRISTMAS NIGHT VIGIL: DECEMBER 25, 2026 // 20 CONSECUTIVE NIGHTS PRESERVED</text>')
    lines.append('    <text x="1480" y="16" font-family="DejaVu Sans Mono" font-size="9" fill="#38bdf8" text-anchor="end">HORIZON XX: 88.4 cm TOTAL ACCUMULATION</text>')
    lines.append('  </g>')
    
    lines.append('</svg>')
    
    content = "\n".join(lines)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated SVG: {filename} ({len(content)} bytes)")

def render_svg_to_png(svg_path="images/mesonychoteuthis_and_chondrocladia.svg", png_path="images/mesonychoteuthis_and_chondrocladia.png"):
    cmd = ["convert", "-density", "150", svg_path, png_path]
    print(f"Executing: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0:
        print(f"Successfully rendered {png_path}")
    else:
        print(f"Error rendering PNG: {res.stderr}")

def generate_hadal_vigintennial_sanctuary_png(filename="images/hadal_vigintennial_sanctuary.png"):
    """
    Renders a 960x960 24-bit TrueColor PNG directly from mathematical fields,
    depicting all 20 nights of life, geography, geology, and glowing bioluminescence.
    """
    width = 960
    height = 960
    rgb = bytearray(width * height * 3)
    
    # 20 Bioluminescent Centers for all 20 Nights:
    # 1. Iron Anchor (benthic left)
    # 2. Black Smoker Vents (benthic lower-mid)
    # 3. Siphonophore spirals (midwater upper-left)
    # 4. Glass Sponge Cathedrals (benthic mid-left)
    # 5. Mariana Snailfish (hadal trench deep mid)
    # 6. Abyssal Brine Pool (benthic bottom-left)
    # 7. Whale Fall (benthic bottom-center)
    # 8. Methane Clathrate & Bathocyroe Comb Jelly (midwater upper-mid)
    # 9. Tripod Fish & Larvacean Palace (benthic / pelagic mid)
    # 10. Swimming Sea Cucumber & Xenophyophore (benthic mid-right)
    # 11. Bigfin Squid & Barreleye (midwater deep right)
    # 12. Giant Phantom Jelly & Pelican Gulper Eel (upper right)
    # 13. Stoplight Loosejaw & Giant Isopod (midwater right)
    # 14. Black Seadevil Anglerfish & Scaly-Foot Snail (trench deep center)
    # 15. Giant Oarfish & Hadal Sea Spider (upper water / benthic)
    # 16. Ghost Shark & Yeti Crab (benthic vent periphery)
    # 17. Sloane's Viperfish & Stalked Sea Lily (hadal wall)
    # 18. Strawberry Squid & Dumbo Octopus (midwater & benthic boundary)
    # 19. Hatchetfish & Abyssal Sea Pen (mesopelagic / hadal candelabra)
    # 20. Colossal Squid & Harp Sponge (titanic upper bathypelagic / benthic crystal lyre)
    
    beacons = [
        (160, 780, 0.9, 0.4, 0.2),   # 1. Anchor rust
        (380, 840, 1.0, 0.5, 0.15),  # 2. Smoker vent fire
        (220, 260, 0.2, 0.9, 0.8),   # 3. Siphonophore teal
        (280, 790, 0.6, 0.85, 1.0),  # 4. Glass sponge silver-blue
        (480, 880, 1.0, 0.5, 0.7),   # 5. Snailfish ruby heart
        (110, 890, 0.1, 0.6, 0.9),   # 6. Brine pool cobalt
        (540, 850, 0.9, 0.8, 0.5),   # 7. Whale fall bone-white
        (440, 200, 0.8, 0.3, 0.9),   # 8. Bathocyroe magenta
        (310, 680, 0.3, 0.8, 0.9),   # 9. Tripod & Larvacean
        (660, 780, 0.8, 0.4, 0.9),   # 10. Enypniastes amethyst
        (720, 340, 0.2, 0.9, 0.6),   # 11. Barreleye emerald
        (780, 160, 0.7, 0.1, 0.2),   # 12. Phantom jelly velvet
        (640, 480, 1.0, 0.1, 0.15),  # 13. Stoplight red 705nm
        (500, 720, 0.2, 0.7, 1.0),   # 14. Anglerfish blue lantern
        (320, 140, 0.95, 0.25, 0.3), # 15. Oarfish scarlet
        (420, 750, 0.3, 0.7, 0.9),   # 16. Ghost shark pale cyan
        (580, 620, 0.4, 0.9, 0.8),   # 17. Viperfish / crinoid
        (600, 400, 0.9, 0.7, 0.2),   # 18. Strawberry squid amber
        (200, 380, 0.2, 0.95, 0.85), # 19. Hatchet / Sea pen
        (480, 320, 1.0, 0.2, 0.35),  # 20A. Colossal Squid giant ruby
        (520, 800, 0.3, 0.8, 1.0),   # 20B. Harp Sponge crystal lyre
    ]
    
    # 82 drifting acoustic beacons distributed in the trench
    acoustic_beacons = []
    rnd = random.Random(828282)
    for _ in range(82):
        bx = rnd.uniform(40, width - 200)
        by = rnd.uniform(50, height - 60)
        acoustic_beacons.append((bx, by, rnd.uniform(0.3, 0.8)))

    idx = 0
    strat_col_x = width - 150
    
    for y in range(height):
        # Vertical bathymetric gradient
        depth_factor = y / height
        bg_r = 3 + int(5 * (1.0 - depth_factor))
        bg_g = 6 + int(10 * (1.0 - depth_factor))
        bg_b = 14 + int(24 * (1.0 - depth_factor))
        
        # Benthic seabed profile
        seabed_y = 780 + 35 * math.sin(y * 0.008) + 20 * math.cos(y * 0.02)
        
        for x in range(width):
            # If in stratigraphy column on right margin
            if x >= strat_col_x:
                # 20 sediment layers
                layer_idx = int((y / height) * 20)
                layer_mod = (y % (height // 20))
                # Alternate layer tones
                c1, c2 = beacons[layer_idx % len(beacons)][2:5], beacons[(layer_idx + 1) % len(beacons)][2:5]
                blend = layer_mod / (height // 20)
                if layer_mod == 0 or layer_mod == 1: # boundary line
                    r_c, g_c, b_c = 60, 80, 110
                else:
                    r_c = int(25 + 60 * (c1[0] * (1 - blend) + c2[0] * blend))
                    g_c = int(30 + 70 * (c1[1] * (1 - blend) + c2[1] * blend))
                    b_c = int(45 + 90 * (c1[2] * (1 - blend) + c2[2] * blend))
                rgb[idx] = min(255, r_c)
                rgb[idx+1] = min(255, g_c)
                rgb[idx+2] = min(255, b_c)
                idx += 3
                continue
                
            r_val = float(bg_r)
            g_val = float(bg_g)
            b_val = float(bg_b)
            
            # Seabed sediment floor shading
            if y > seabed_y:
                sed_depth = (y - seabed_y) / (height - seabed_y)
                r_val = r_val * 0.6 + 18 * sed_depth
                g_val = g_val * 0.6 + 22 * sed_depth
                b_val = b_val * 0.6 + 32 * sed_depth
                
            # Bioluminescent glow contributions from the 20 nights
            for bx, by, cr, cg, cb in beacons:
                dist = math.hypot(x - bx, y - by)
                if dist < 220:
                    att = math.exp(-dist * 0.028)
                    r_val += att * cr * 140
                    g_val += att * cg * 140
                    b_val += att * cb * 140
                    
            # Acoustic whispering beacons (concentric ripples)
            for bx, by, intensity in acoustic_beacons:
                d = math.hypot(x - bx, y - by)
                if d < 45:
                    ripple = math.sin(d * 0.6) * math.exp(-d * 0.08)
                    if ripple > 0.4:
                        r_val += ripple * intensity * 25
                        g_val += ripple * intensity * 65
                        b_val += ripple * intensity * 90
                        
            # Ambient water texture / marine snow noise
            noise = (math.sin(x * 0.07 + y * 0.05) + math.cos(x * 0.04 - y * 0.08)) * 2.5
            r_val += noise
            g_val += noise * 1.2
            b_val += noise * 1.5
            
            rgb[idx] = max(0, min(255, int(r_val)))
            rgb[idx+1] = max(0, min(255, int(g_val)))
            rgb[idx+2] = max(0, min(255, int(b_val)))
            idx += 3
            
    # Write PNG chunks using struct & zlib
    png_header = b'\x89PNG\r\n\x1a\n'
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    ihdr_crc = zlib.crc32(b'IHDR' + ihdr_data)
    ihdr_chunk = struct.pack('>I', len(ihdr_data)) + b'IHDR' + ihdr_data + struct.pack('>I', ihdr_crc)
    
    raw_scanlines = bytearray()
    row_bytes_len = width * 3
    for y in range(height):
        raw_scanlines.append(0) # Filter byte 0: None
        start = y * row_bytes_len
        raw_scanlines.extend(rgb[start:start + row_bytes_len])
        
    compressed = zlib.compress(bytes(raw_scanlines), 8)
    idat_crc = zlib.crc32(b'IDAT' + compressed)
    idat_chunk = struct.pack('>I', len(compressed)) + b'IDAT' + compressed + struct.pack('>I', idat_crc)
    
    iend_crc = zlib.crc32(b'IEND')
    iend_chunk = struct.pack('>I', 0) + b'IEND' + struct.pack('>I', iend_crc)
    
    with open(filename, 'wb') as f:
        f.write(png_header + ihdr_chunk + idat_chunk + iend_chunk)
    print(f"Generated PNG: {filename} ({width}x{height})")

if __name__ == "__main__":
    ensure_dirs()
    generate_svg("images/mesonychoteuthis_and_chondrocladia.svg")
    render_svg_to_png("images/mesonychoteuthis_and_chondrocladia.svg", "images/mesonychoteuthis_and_chondrocladia.png")
    generate_hadal_vigintennial_sanctuary_png("images/hadal_vigintennial_sanctuary.png")
