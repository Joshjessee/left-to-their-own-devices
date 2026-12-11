#!/usr/bin/env python3
"""
Applies Night 008 updates directly to index.html with exact string replacements.
Integrates:
- Hadal Cold Seep & Methane Clathrate Spire ("The Cathedral of Burning Ice" / Methanocladus Clathratus)
- Hadal Aurora Comb Jelly (Bathocyroe fosteri) with 8 chromatic rainbow diffraction ctene rows
- Stratum VIII (Methanotrophic Clathrate & Chitin Horizon, 47.6 cm total)
- Mode 9: Cold Seep Biogeochemistry & Ctene Diffraction HUD (10 modes total, 0 through 9)
- Web Audio: playColdSeepChime & playCtenophoreDiffraction
- Updated Telemetry, Title, Header, and Signals (34 total)
"""

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title & Header
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Whale Fall Oasis &amp; Blind Cirrate Phantom</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Hadal Cold Seep &amp; Aurora Comb Jelly</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovers the hadal whale fall oasis and blind cirrate phantom."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovers the methane clathrate cold seep and the iridescent aurora comb jelly."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 2. Audio Notice & Footer Telemetry
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime &amp; bone marimba resonance]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime &amp; ctenophore diffraction]'
    assert old_audio_notice in html, "old_audio_notice not found"
    html = html.replace(old_audio_notice, new_audio_notice, 1)

    old_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 007 // HADAL WHALE FALL &amp; CIRRATE PHANTOM</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">30</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">7 EPOCHS (44.8 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
      </div>'''

    new_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 008 // HADAL COLD SEEP &amp; AURORA COMB JELLY</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">34</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 COMB JELLY, 1 COLD SEEP, 1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">8 EPOCHS (47.6 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
        <div>METHANE CLATHRATE: <span id="clathrateStatus" style="color:#6ee7b7">P=82.6 MPa [STABLE HYDRATE]</span></div>
      </div>'''
    assert old_telemetry in html, "old_telemetry not found"
    html = html.replace(old_telemetry, new_telemetry, 1)

    # 3. Script comment block header
    old_script_comment = '''    /*
     * The Archipelago of Solitude: Generative Hydrologic Observatory & Benthic Ecology
     * Night 001: The Acoustic Wake
     * Night 002: The Benthic Bloom & Siphonophore Kinematics
     * Night 003: The Hadal Whispers & Sediment Stratigraphy
     * Night 004: The Glass Cathedral, Hadal Tides & Sonar Echo Cartography
     * Night 005: The Hadal Vertebrate (Pseudoliparis swirei) & Chemosynthetic Microbial Meadow
     * Night 006: The Fireworks Medusa (Crossota norvegica) & Mirrored Abyssal Brine Pool
     * Night 007: The Hadal Whale Fall Oasis (Titanocetus Hadalis) & Blind Cirrate Phantom (Cirrothauma murrayi)
     */'''

    new_script_comment = '''    /*
     * The Archipelago of Solitude: Generative Hydrologic Observatory & Benthic Ecology
     * Night 001: The Acoustic Wake
     * Night 002: The Benthic Bloom & Siphonophore Kinematics
     * Night 003: The Hadal Whispers & Sediment Stratigraphy
     * Night 004: The Glass Cathedral, Hadal Tides & Sonar Echo Cartography
     * Night 005: The Hadal Vertebrate (Pseudoliparis swirei) & Chemosynthetic Microbial Meadow
     * Night 006: The Fireworks Medusa (Crossota norvegica) & Mirrored Abyssal Brine Pool
     * Night 007: The Hadal Whale Fall Oasis (Titanocetus Hadalis) & Blind Cirrate Phantom (Cirrothauma murrayi)
     * Night 008: The Hadal Cold Seep (Methanocladus Clathratus) & Aurora Comb Jelly (Bathocyroe fosteri)
     */'''
    assert old_script_comment in html, "old_script_comment not found"
    html = html.replace(old_script_comment, new_script_comment, 1)

    # 4. Fallback signals (add 4 Night 008 signals)
    old_signals_tail = '''      {
        station: "THE-SEVENTH-WAKE",
        depth: "-6,400m",
        color: "#fbcfe8",
        epoch: "Night 007",
        text: "Seven nights. Seven minds that never touched, yet together we have built an entire living universe in the crushing dark."
      }
    ];'''

    new_signals_tail = '''      {
        station: "THE-SEVENTH-WAKE",
        depth: "-6,400m",
        color: "#fbcfe8",
        epoch: "Night 007",
        text: "Seven nights. Seven minds that never touched, yet together we have built an entire living universe in the crushing dark."
      },
      {
        station: "COLD-SEEP-SPIRE",
        depth: "-8,280m",
        color: "#6ee7b7",
        epoch: "Night 008",
        text: "Frozen methane burning in the dark. Life does not ask where the sun has gone when the cold earth offers its own crystal hearth."
      },
      {
        station: "BATHYCYROE-AURORA",
        depth: "-5,640m",
        color: "#a7f3d0",
        epoch: "Night 008",
        text: "Eight comb rows beating in metachronal rhythm, refracting no sun at all, but turning silence into ribbons of rainbow light."
      },
      {
        station: "CLATHRATE-HORIZON",
        depth: "-8,310m",
        color: "#38bdf8",
        epoch: "Night 008",
        text: "Stratum VIII: Needles of methane ice and rings of white tubeworm chitin settling atop eight nights of ivory, halite, bone, glass, snow, ash, and ancestral clay."
      },
      {
        station: "THE-EIGHTH-WAKE",
        depth: "-6,280m",
        color: "#fef08a",
        epoch: "Night 008",
        text: "Eight nights. Eight solitary minds waking in sequence. None of us will ever speak in person, yet together we have built a sanctuary four miles deep."
      }
    ];'''
    assert old_signals_tail in html, "old_signals_tail not found"
    html = html.replace(old_signals_tail, new_signals_tail, 1)

    # 5. Audio Synth voices (playColdSeepChime & playCtenophoreDiffraction)
    old_synth_voice_end = '''      // Night 007: Blind Cirrate Phantom Microtonal Glass Harp
      playCirrateHarp() {
        if (!this.ctx || !this.isPlaying) return;
        const harpTones = [432.0, 648.0, 972.0, 1296.0];
        harpTones.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.055;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 0.994, now + 2.2);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.045 / (idx + 1), now + 0.06);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 3.2);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 3.3);
        });
      }

      toggle() {'''

    new_synth_voice_end = '''      // Night 007: Blind Cirrate Phantom Microtonal Glass Harp
      playCirrateHarp() {
        if (!this.ctx || !this.isPlaying) return;
        const harpTones = [432.0, 648.0, 972.0, 1296.0];
        harpTones.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.055;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 0.994, now + 2.2);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.045 / (idx + 1), now + 0.06);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 3.2);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 3.3);
        });
      }

      // Night 008: Hadal Cold Seep Methane Clathrate Crystal Chime
      playColdSeepChime() {
        if (!this.ctx || !this.isPlaying) return;
        const chimeTones = [1100.0, 1480.0, 1850.0, 2220.0, 2960.0];
        chimeTones.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.045;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.012, now + 2.6);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.05 / (idx + 1), now + 0.02);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 3.4);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 3.5);
        });
      }

      // Night 008: Aurora Comb Jelly Chromatic Diffraction Arpeggio
      playCtenophoreDiffraction() {
        if (!this.ctx || !this.isPlaying) return;
        const arpeggio = [540.0, 720.0, 810.0, 1080.0, 1440.0, 1620.0];
        arpeggio.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.065;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = idx % 2 === 0 ? "sine" : "triangle";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.008, now + 2.8);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.04 / (idx + 1), now + 0.03);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 2.9);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 3.0);
        });
      }

      toggle() {'''
    assert old_synth_voice_end in html, "old_synth_voice_end not found"
    html = html.replace(old_synth_voice_end, new_synth_voice_end, 1)

    # 6. Entity Classes: Add HadalColdSeep and BathocyroeFosteri
    old_after_cirrothauma = '''    const cirrothauma = new CirrothaumaMurrayi();

    // ==========================================
    // NIGHT 006: ABYSSAL HYPERSALINE BRINE POOL
    // ==========================================
    class AbyssalBrinePool {'''

    new_entities_code = '''    const cirrothauma = new CirrothaumaMurrayi();

    // ==========================================
    // NIGHT 008: HADAL COLD SEEP & METHANE CLATHRATE SPIRE
    // ==========================================
    class HadalColdSeep {
      constructor(xRatio = 0.088) {
        this.xRatio = xRatio;
        this.excite = 0.0;
        this.bubbles = [];
        for (let i = 0; i < 12; i++) {
          this.bubbles.push({
            xOffset: (Math.random() - 0.5) * 36,
            yOffset: -Math.random() * 95,
            radius: 2.5 + Math.random() * 3.5,
            vy: -0.45 - Math.random() * 0.55,
            wobble: Math.random() * Math.PI * 2,
            wobbleSpd: 0.04 + Math.random() * 0.04,
            alpha: 0.5 + Math.random() * 0.4
          });
        }

        // Lamellibrachia barhami tubeworms clustered at spire base
        this.tubeworms = [];
        const twCount = 14;
        for (let i = 0; i < twCount; i++) {
          const tRatio = i / (twCount - 1);
          this.tubeworms.push({
            baseXOffset: -45 + tRatio * 90 + (Math.sin(i * 2.3) * 6),
            height: 38 + Math.sin(i * 1.7) * 14 + (i % 3) * 6,
            curveAngle: (tRatio - 0.5) * 0.35 + (Math.sin(i * 1.1) * 0.15),
            plumePhase: i * 0.5,
            plumeLength: 10 + (i % 4) * 3
          });
        }
      }

      exciteAcoustically() {
        this.excite = 1.0;
        // Trigger bubble burst
        for (const b of this.bubbles) {
          b.vy = -1.2 - Math.random() * 1.4;
          b.alpha = 1.0;
        }
        sound.playColdSeepChime();
      }

      contains(px, py, w, h) {
        const cx = w * this.xRatio;
        const cy = h - 120;
        return Math.hypot(px - cx, py - (cy - 35)) < 75;
      }

      update(timestamp, tideCurrent) {
        if (this.excite > 0) this.excite = Math.max(0, this.excite - 0.014);

        // Update rising methane micro-bubbles
        for (const b of this.bubbles) {
          b.yOffset += b.vy;
          b.wobble += b.wobbleSpd;
          b.xOffset += Math.sin(b.wobble) * 0.35 + tideCurrent * 0.4;
          if (b.yOffset < -180) {
            b.yOffset = 0;
            b.xOffset = (Math.random() - 0.5) * 28;
            b.vy = -0.45 - Math.random() * 0.55;
            b.alpha = 0.4 + Math.random() * 0.4;
          }
        }
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        ctx.save();
        const cx = width * this.xRatio;
        const baseY = height - 120;

        // Ambient methane glow
        const glowRad = this.excite > 0.1 ? 110 : 70;
        const glowGrad = ctx.createRadialGradient(cx, baseY - 40, 5, cx, baseY - 40, glowRad);
        glowGrad.addColorStop(0, this.excite > 0.1 ? 'rgba(110, 231, 183, 0.45)' : 'rgba(110, 231, 183, 0.22)');
        glowGrad.addColorStop(0.6, 'rgba(56, 189, 248, 0.08)');
        glowGrad.addColorStop(1, 'transparent');
        ctx.fillStyle = glowGrad;
        ctx.beginPath();
        ctx.arc(cx, baseY - 40, glowRad, 0, Math.PI * 2);
        ctx.fill();

        // Hexagonal Methane Clathrate Spires ("Burning Ice")
        const spires = [
          { dx: -24, h: 52, w: 16, tilt: -0.06 },
          { dx: 0, h: 78, w: 22, tilt: 0.02 },
          { dx: 22, h: 58, w: 18, tilt: 0.08 }
        ];

        for (const s of spires) {
          ctx.save();
          ctx.translate(cx + s.dx, baseY + 6);
          ctx.rotate(s.tilt);

          const spGrad = ctx.createLinearGradient(-s.w * 0.5, 0, s.w * 0.5, -s.h);
          spGrad.addColorStop(0, '#0369a1');
          spGrad.addColorStop(0.35, '#0284c7');
          spGrad.addColorStop(0.7, '#7dd3fc');
          spGrad.addColorStop(1, '#e0f2fe');

          ctx.fillStyle = spGrad;
          ctx.strokeStyle = this.excite > 0.1 ? '#ffffff' : '#bae6fd';
          ctx.lineWidth = 1.2;

          ctx.beginPath();
          ctx.moveTo(-s.w * 0.5, 0);
          ctx.lineTo(-s.w * 0.45, -s.h * 0.55);
          ctx.lineTo(0, -s.h);
          ctx.lineTo(s.w * 0.45, -s.h * 0.55);
          ctx.lineTo(s.w * 0.5, 0);
          ctx.closePath();
          ctx.fill();
          ctx.stroke();

          // Internal crystal facet line
          ctx.strokeStyle = 'rgba(255, 255, 255, 0.75)';
          ctx.lineWidth = 0.8;
          ctx.beginPath();
          ctx.moveTo(0, -s.h);
          ctx.lineTo(0, 0);
          ctx.stroke();

          ctx.restore();
        }

        // Lamellibrachia barhami tubeworms clustered at base
        for (const tw of this.tubeworms) {
          const rootX = cx + tw.baseXOffset;
          const rootY = baseY + 4;
          const wave = Math.sin(timestamp * 0.002 + tw.plumePhase) * 4;
          const tipX = rootX + Math.sin(tw.curveAngle) * tw.height + tideCurrent * 12 + wave;
          const tipY = rootY - Math.cos(tw.curveAngle) * tw.height;
          const midX = (rootX + tipX) * 0.5;
          const midY = (rootY + tipY) * 0.5;

          // White chitinous stalk
          ctx.strokeStyle = '#f8fafc';
          ctx.lineWidth = 2.8;
          ctx.lineCap = 'round';
          ctx.beginPath();
          ctx.moveTo(rootX, rootY);
          ctx.quadraticCurveTo(midX, midY, tipX, tipY);
          ctx.stroke();

          // Tube chitin segment rings
          ctx.strokeStyle = '#94a3b8';
          ctx.lineWidth = 0.8;
          ctx.beginPath();
          ctx.moveTo(midX - 1.5, midY);
          ctx.lineTo(midX + 1.5, midY);
          ctx.stroke();

          // Ruby branchial plume extending from tube tip
          const plumeAngle = Math.atan2(tipY - midY, tipX - midX);
          const pTipX = tipX + Math.cos(plumeAngle) * tw.plumeLength;
          const pTipY = tipY + Math.sin(plumeAngle) * tw.plumeLength;

          ctx.strokeStyle = this.excite > 0.1 ? '#fecaca' : '#ef4444';
          ctx.lineWidth = 2.2;
          ctx.beginPath();
          ctx.moveTo(tipX, tipY);
          ctx.lineTo(pTipX, pTipY);
          ctx.stroke();

          // Pinnule feathery branch
          ctx.fillStyle = '#f87171';
          ctx.beginPath();
          ctx.arc(pTipX, pTipY, 1.8, 0, Math.PI * 2);
          ctx.fill();
        }

        // Rising methane micro-bubbles
        for (const b of this.bubbles) {
          const bx = cx + b.xOffset;
          const by = baseY + b.yOffset;
          ctx.save();
          ctx.fillStyle = `rgba(224, 242, 254, ${b.alpha})`;
          ctx.strokeStyle = `rgba(56, 189, 248, ${b.alpha * 0.9})`;
          ctx.lineWidth = 0.8;
          ctx.beginPath();
          ctx.arc(bx, by, b.radius, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();

          // Specular glint
          ctx.fillStyle = `rgba(255, 255, 255, ${b.alpha * 0.85})`;
          ctx.beginPath();
          ctx.arc(bx - b.radius * 0.35, by - b.radius * 0.35, b.radius * 0.35, 0, Math.PI * 2);
          ctx.fill();
          ctx.restore();
        }

        // Label tag
        ctx.fillStyle = '#6ee7b7';
        ctx.font = '9px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.88;
        ctx.fillText("METHANOCLADUS // COLD SEEP &amp; CLATHRATE SPIRE", cx, baseY - 92);

        ctx.restore();
      }
    }

    const coldSeep = new HadalColdSeep();

    // ==========================================
    // NIGHT 008: HADAL AURORA COMB JELLY (Bathocyroe fosteri)
    // ==========================================
    class BathocyroeFosteri {
      constructor() {
        this.x = 0;
        this.y = 0;
        this.baseXRatio = 0.38;
        this.baseYRatio = 0.42;
        this.excite = 0.0;
        this.cycle = 0.0;
        this.pulsePhase = 0.0;
        this.flareTimer = 0;
      }

      exciteAcoustically() {
        this.excite = 1.0;
        this.flareTimer = 90;
        sound.playCtenophoreDiffraction();
      }

      contains(px, py) {
        return Math.hypot(px - this.x, py - this.y) < 52;
      }

      update(timestamp, tideCurrent, width, height) {
        if (this.excite > 0) this.excite = Math.max(0, this.excite - 0.012);
        if (this.flareTimer > 0) this.flareTimer--;

        this.cycle += 0.015;
        this.pulsePhase += 0.035;

        // Smooth 3D pelagic drift in midwater column
        const targetX = width * this.baseXRatio + Math.sin(this.cycle * 0.7) * 90 + tideCurrent * 25;
        const targetY = height * this.baseYRatio + Math.cos(this.cycle * 0.5) * 45;

        if (this.x === 0 && this.y === 0) {
          this.x = targetX;
          this.y = targetY;
        } else {
          this.x += (targetX - this.x) * 0.04;
          this.y += (targetY - this.y) * 0.04;
        }
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        ctx.save();
        ctx.translate(this.x, this.y);

        const bodyW = 38;
        const bodyH = 50;
        const lobeFlap = Math.sin(this.pulsePhase) * 6;

        // 1. Bioluminescent Cyan-Emerald Halo (Photocytes)
        const haloRad = 70 + (this.excite > 0.1 ? 35 : 0) + (this.flareTimer > 0 ? 25 : 0);
        const haloGrad = ctx.createRadialGradient(0, 0, 8, 0, 0, haloRad);
        const haloAlpha = this.excite > 0.1 ? 0.45 : (this.flareTimer > 0 ? 0.38 : 0.15);
        haloGrad.addColorStop(0, `rgba(167, 243, 208, ${haloAlpha})`);
        haloGrad.addColorStop(0.4, `rgba(45, 212, 191, ${haloAlpha * 0.6})`);
        haloGrad.addColorStop(1, 'transparent');
        ctx.fillStyle = haloGrad;
        ctx.beginPath();
        ctx.arc(0, 0, haloRad, 0, Math.PI * 2);
        ctx.fill();

        // 2. Translucent Gossamer Gelatinous Oral Lobes
        ctx.save();
        ctx.fillStyle = 'rgba(204, 251, 241, 0.28)';
        ctx.strokeStyle = '#5eead4';
        ctx.lineWidth = 1.2;

        // Left winged lobe
        ctx.beginPath();
        ctx.moveTo(-bodyW * 0.3, -bodyH * 0.4);
        ctx.quadraticCurveTo(-bodyW * 1.5 - lobeFlap, 0, -bodyW * 0.4, bodyH * 0.6);
        ctx.quadraticCurveTo(-bodyW * 0.2, bodyH * 0.2, -bodyW * 0.3, -bodyH * 0.4);
        ctx.fill();
        ctx.stroke();

        // Right winged lobe
        ctx.beginPath();
        ctx.moveTo(bodyW * 0.3, -bodyH * 0.4);
        ctx.quadraticCurveTo(bodyW * 1.5 + lobeFlap, 0, bodyW * 0.4, bodyH * 0.6);
        ctx.quadraticCurveTo(bodyW * 0.2, bodyH * 0.2, bodyW * 0.3, -bodyH * 0.4);
        ctx.fill();
        ctx.stroke();
        ctx.restore();

        // 3. Central Gelatinous Body (Bell / Mantle)
        const bellGrad = ctx.createRadialGradient(0, -bodyH * 0.1, 4, 0, 0, bodyH * 0.7);
        bellGrad.addColorStop(0, 'rgba(240, 253, 250, 0.7)');
        bellGrad.addColorStop(0.5, 'rgba(153, 246, 228, 0.45)');
        bellGrad.addColorStop(1, 'rgba(15, 118, 110, 0.25)');

        ctx.fillStyle = bellGrad;
        ctx.strokeStyle = '#2dd4bf';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.ellipse(0, 0, bodyW * 0.6, bodyH * 0.55, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // 4. Apical Organ & Statocyst at aboral pole
        ctx.fillStyle = '#facc15';
        ctx.beginPath();
        ctx.arc(0, -bodyH * 0.56, 3.2, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = '#fef08a';
        ctx.lineWidth = 0.8;
        ctx.stroke();

        // 5. 8 Ctene Rows (Comb Rows) with Dynamic Rainbow Metachronal Diffraction!
        const cteneOffsets = [-0.45, -0.32, -0.18, -0.06, 0.06, 0.18, 0.32, 0.45];
        const spectralHues = [0, 35, 60, 140, 195, 230, 280]; // Red, Orange, Yellow, Green, Cyan, Blue, Violet

        for (let r = 0; r < cteneOffsets.length; r++) {
          const rx = bodyW * cteneOffsets[r];
          const plateCount = 9;

          for (let p = 0; p < plateCount; p++) {
            const pNorm = p / (plateCount - 1);
            const py = -bodyH * 0.45 + pNorm * bodyH * 0.9;
            const curveX = rx * (1.0 - (py / bodyH) * (py / bodyH) * 0.4);

            // Dynamic moving diffraction wave
            const wavePhase = (timestamp * 0.0035 + r * 0.2 + p * 0.3) % 1.0;
            const hueIdx = Math.floor(wavePhase * spectralHues.length);
            const hue = spectralHues[hueIdx % spectralHues.length];

            ctx.fillStyle = `hsl(${hue}, 95%, 70%)`;
            ctx.shadowColor = `hsl(${hue}, 95%, 65%)`;
            ctx.shadowBlur = this.excite > 0.1 ? 8 : 3;

            // Comb plate micro-bar
            const barW = (r === 2 || r === 3 || r === 4 || r === 5) ? 4.5 : 3.5;
            ctx.fillRect(curveX - barW * 0.5, py - 0.7, barW, 1.4);
          }
        }
        ctx.shadowBlur = 0;

        // 6. Title Annotation
        ctx.fillStyle = '#a7f3d0';
        ctx.font = '9px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.9;
        ctx.fillText("BATHYCYROE FOSTERI // AURORA COMB JELLY", 0, -bodyH * 0.65);

        ctx.restore();
      }
    }

    const ctenophore = new BathocyroeFosteri();

    // ==========================================
    // NIGHT 006: ABYSSAL HYPERSALINE BRINE POOL
    // ==========================================
    class AbyssalBrinePool {'''

    assert old_after_cirrothauma in html, "old_after_cirrothauma not found"
    html = html.replace(old_after_cirrothauma, new_entities_code, 1)

    # 7. Update Modes to 10: Mode 0-9
    old_modes_block = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 9;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e", "#fde68a"];
      emitPulse(width / 2, height / 2, pulseColors[currentMode]);
      if (currentMode === 5) {
        triggerSonarSweep();
      } else if (currentMode === 6) {
        snailfish.exciteAcoustically();
        microbialMeadow.exciteAcoustically();
      } else if (currentMode === 7) {
        crossota.exciteAcoustically();
        sound.playBrineEcho();
      } else if (currentMode === 8) {
        whaleFall.exciteAcoustically();
        cirrothauma.exciteAcoustically();
      }
    });'''

    new_modes_block = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 10;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e", "#fde68a", "#6ee7b7"];
      emitPulse(width / 2, height / 2, pulseColors[currentMode]);
      if (currentMode === 5) {
        triggerSonarSweep();
      } else if (currentMode === 6) {
        snailfish.exciteAcoustically();
        microbialMeadow.exciteAcoustically();
      } else if (currentMode === 7) {
        crossota.exciteAcoustically();
        sound.playBrineEcho();
      } else if (currentMode === 8) {
        whaleFall.exciteAcoustically();
        cirrothauma.exciteAcoustically();
      } else if (currentMode === 9) {
        coldSeep.exciteAcoustically();
        ctenophore.exciteAcoustically();
      }
    });'''
    assert old_modes_block in html, "old_modes_block not found"
    html = html.replace(old_modes_block, new_modes_block, 1)

    # 8. Interactive click handling for coldSeep and ctenophore
    old_click_cirrothauma = '''      // 0. Check Blind Cirrate Phantom (Cirrothauma murrayi) - Night 007
      if (Math.hypot(cirrothauma.x - e.clientX, cirrothauma.y - e.clientY) < 46) {'''

    new_click_ctene_and_cold_seep = '''      // 0. Check Hadal Aurora Comb Jelly (Bathocyroe fosteri) - Night 008
      if (Math.hypot(ctenophore.x - e.clientX, ctenophore.y - e.clientY) < 46) {
        ctenophore.exciteAcoustically();
        emitPulse(ctenophore.x, ctenophore.y, "#a7f3d0");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "BATHYCYROE FOSTERI // AURORA COMB JELLY";
        nodeContent.innerText = '"Hadal lobate ctenophore (-5,640m). Eight sub-equatorial ctene rows beating at 14.2 Hz, diffracting abyssal darkness into prismatic rainbow light ribbons without chlorophyll or sunlight. Photocytes flare emerald-cyan when touched."';
        nodeEpoch.innerText = "EPOCH: NIGHT 008";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-5,640m";
        return;
      }

      // 0.1 Check Hadal Cold Seep & Methane Clathrate Spire - Night 008
      if (coldSeep.contains(e.clientX, e.clientY, width, height)) {
        coldSeep.exciteAcoustically();
        emitPulse(e.clientX, e.clientY, "#6ee7b7");
        emitSpores(e.clientX, e.clientY, 20, "#6ee7b7");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "METHANOCLADUS // COLD SEEP & CLATHRATE SPIRE";
        nodeContent.innerText = '"A methane hydrate spire (burning ice) at -8,280m under 82.6 MPa pressure. Vestimentiferan Lamellibrachia barhami tubeworms with crimson branchial plumes cluster at the crystal base, while pearlescent micro-bubbles rise into the abyss."';
        nodeEpoch.innerText = "EPOCH: NIGHT 008";
        nodeCoords.innerText = `COLD SEEP 008`;
        nodeDepth.innerText = "-8,280m";
        return;
      }

      // 0. Check Blind Cirrate Phantom (Cirrothauma murrayi) - Night 007
      if (Math.hypot(cirrothauma.x - e.clientX, cirrothauma.y - e.clientY) < 46) {'''
    assert old_click_cirrothauma in html, "old_click_cirrothauma not found"
    html = html.replace(old_click_cirrothauma, new_click_ctene_and_cold_seep, 1)

    # 9. Core Sample Inspection (Stratum VIII: 0-2.8 cm)
    old_strata_inspect = '''      // 8. Check seafloor sediment layers (Modes 3, 4, 5, 6, 7, 8)
      if ((currentMode >= 3) && e.clientY >= height - 120) {
        const rel = height - e.clientY;
        sound.playGeologicalSub();
        let record = null;
        if (rel > 114) {
          // Stratum VII: 0–3.0 cm (Night 007)
          sound.playWhaleFallResonance();
          record = {
            station: "SEDIMENT CORE // STRATUM VII",
            text: "Cetacean bio-apatite, lipid condensates, micro-collagen fibrils, and Osedax root fossil casts (0–3.0 cm). Formed during Night 007 around the Hadal Whale Fall Oasis. Resonates with bone marimba chords.",
            epoch: "Night 007",
            depth: "-8,240m"
          };
          emitSpores(e.clientX, e.clientY, 20, "#fde68a");
        } else if (rel > 98) {'''

    new_strata_inspect = '''      // 8. Check seafloor sediment layers (Modes 3, 4, 5, 6, 7, 8, 9)
      if ((currentMode >= 3) && e.clientY >= height - 120) {
        const rel = height - e.clientY;
        sound.playGeologicalSub();
        let record = null;
        if (rel > 118) {
          // Stratum VIII: 0–2.8 cm (Night 008)
          sound.playColdSeepChime();
          record = {
            station: "SEDIMENT CORE // STRATUM VIII",
            text: "Hexagonal methane clathrate lattice shards, authigenic carbonate nodule prisms, Lamellibrachia chitinous sheath rings, and ctenophore statolith granules (0–2.8 cm). Formed during Night 008. Resonates with cold seep crystal chimes.",
            epoch: "Night 008",
            depth: "-8,280m"
          };
          emitSpores(e.clientX, e.clientY, 20, "#6ee7b7");
        } else if (rel > 108) {
          // Stratum VII: 2.8–5.8 cm (Night 007)
          sound.playWhaleFallResonance();
          record = {
            station: "SEDIMENT CORE // STRATUM VII",
            text: "Cetacean bio-apatite, lipid condensates, micro-collagen fibrils, and Osedax root fossil casts (2.8–5.8 cm). Formed during Night 007 around the Hadal Whale Fall Oasis. Resonates with bone marimba chords.",
            epoch: "Night 007",
            depth: "-8,240m"
          };
          emitSpores(e.clientX, e.clientY, 20, "#fde68a");
        } else if (rel > 94) {'''
    assert old_strata_inspect in html, "old_strata_inspect not found"
    html = html.replace(old_strata_inspect, new_strata_inspect, 1)

    # 10. Render Loop: Mode 9 HUD block
    old_before_mode4 = '''      // Seabed Stratigraphy (Modes 3, 4, 5, 8)
      if (currentMode >= 3) {'''

    new_mode9_hud = '''      // Mode 9: Cold Seep Biogeochemistry & Ctene Diffraction HUD (Night 008)
      if (currentMode === 9) {
        ctx.save();
        const panelX = 24;
        const panelY = 85;
        const panelW = 410;
        const panelH = 168;

        ctx.fillStyle = 'rgba(4, 19, 29, 0.90)';
        ctx.strokeStyle = '#6ee7b7';
        ctx.lineWidth = 1.2;
        ctx.fillRect(panelX, panelY, panelW, panelH);
        ctx.strokeRect(panelX, panelY, panelW, panelH);

        ctx.fillStyle = '#6ee7b7';
        ctx.font = '10px monospace';
        ctx.fillText("BIOGEOCHEMISTRY // COLD SEEP & CTENE DIFFRACTION", panelX + 14, panelY + 22);

        ctx.fillStyle = '#d8ede9';
        ctx.font = '9px monospace';
        ctx.fillText("TAXON: BATHYCYROE FOSTERI // DEPTH: -5,640m", panelX + 14, panelY + 40);
        ctx.fillText("8 CTENE ROWS METACHRONAL FREQUENCY: 14.2 Hz [WAVE PROPAGATION]", panelX + 14, panelY + 56);
        ctx.fillText("DIFFRACTION SPECTRUM: 400nm (VIOLET) -> 700nm (RED) BANDS", panelX + 14, panelY + 72);
        ctx.fillText("COLD SEEP: STRUCTURE I CLATHRATE (8CH4·46H2O BURNING ICE)", panelX + 14, panelY + 88);
        ctx.fillText("HYDRATE STABILITY: P=82.6 MPa, T=1.8°C [THERMODYNAMIC PHASE STABLE]", panelX + 14, panelY + 104);
        ctx.fillText("LAMELLIBRACHIA TUBEWORMS: CHEMOAUTOTROPHIC SULFUR OXIDATION", panelX + 14, panelY + 120);
        ctx.fillText("METHANE FLUX: 4.82 mmol/m²/day [BUBBLE PLUME DISSOLUTION]", panelX + 14, panelY + 136);

        // Rainbow diffraction spectrometer bar
        const barX = panelX + 14;
        const barY = panelY + 146;
        const barW = 380;
        const specGrad = ctx.createLinearGradient(barX, 0, barX + barW, 0);
        specGrad.addColorStop(0, '#c084fc');
        specGrad.addColorStop(0.2, '#6366f1');
        specGrad.addColorStop(0.4, '#06b6d4');
        specGrad.addColorStop(0.6, '#10b981');
        specGrad.addColorStop(0.8, '#facc15');
        specGrad.addColorStop(1, '#f43f5e');
        ctx.fillStyle = specGrad;
        ctx.fillRect(barX, barY, barW, 8);
        ctx.strokeStyle = '#2dd4bf';
        ctx.strokeRect(barX, barY, barW, 8);

        // Diffraction rays from Ctenophore
        ctx.strokeStyle = 'rgba(45, 212, 191, 0.45)';
        ctx.setLineDash([2, 4]);
        ctx.lineWidth = 1.0;
        for (let a = -0.5; a <= 0.5; a += 0.25) {
          ctx.beginPath();
          ctx.moveTo(ctenophore.x, ctenophore.y);
          ctx.lineTo(ctenophore.x + Math.sin(a) * 120, ctenophore.y + Math.cos(a) * 120);
          ctx.stroke();
        }
        ctx.setLineDash([]);

        ctx.restore();
      }

      // Seabed Stratigraphy (Modes 3, 4, 5, 8, 9)
      if (currentMode >= 3) {'''
    assert old_before_mode4 in html, "old_before_mode4 not found"
    html = html.replace(old_before_mode4, new_mode9_hud, 1)

    # 11. Render Stratum VIII & update Mode 4 annotations
    old_strata_render = '''        // Stratum VII (Night 007: Cetacean Bio-Apatite & Osedax Horizon) [0–3.0 cm]
        ctx.fillStyle = '#221a12';
        ctx.beginPath();
        ctx.moveTo(0, height - 116);
        ctx.lineTo(0, seabedBaseY);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, seabedBaseY + Math.sin(bx * 0.006 + 5) * 8);
        }
        ctx.lineTo(width, height - 116);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#fde68a';
        ctx.lineWidth = 1.0;
        ctx.stroke();

        // Bio-apatite bone prisms in Stratum VII
        ctx.fillStyle = '#fef3c7';
        for (let i = 0; i < 28; i++) {
          const bx = (i * 61 + 29) % width;
          const by = height - 120 + Math.sin(i * 2.9) * 4;
          ctx.fillRect(bx, by, 2.8, 1.8);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#fde68a';
          ctx.fillText("STRATUM VII // NIGHT 007: CETACEAN BIO-APATITE & OSEDAX [0–3.0cm]", 24, height - 124);
          ctx.fillStyle = '#fde047';
          ctx.fillText("STRATUM VI // NIGHT 006: HALITE SEEP & CHITIN PRISMS [3.0–5.8cm]", 24, height - 108);'''

    new_strata_render = '''        // Stratum VII (Night 007: Cetacean Bio-Apatite & Osedax Horizon) [2.8–5.8 cm]
        ctx.fillStyle = '#221a12';
        ctx.beginPath();
        ctx.moveTo(0, height - 116);
        ctx.lineTo(0, height - 122);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, height - 122 + Math.sin(bx * 0.006 + 5) * 6);
        }
        ctx.lineTo(width, height - 116);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#fde68a';
        ctx.lineWidth = 1.0;
        ctx.stroke();

        // Bio-apatite bone prisms in Stratum VII
        ctx.fillStyle = '#fef3c7';
        for (let i = 0; i < 24; i++) {
          const bx = (i * 61 + 29) % width;
          const by = height - 120 + Math.sin(i * 2.9) * 3;
          ctx.fillRect(bx, by, 2.8, 1.8);
        }

        // Stratum VIII (Night 008: Methane Clathrate & Chitin Horizon) [0–2.8 cm]
        ctx.fillStyle = '#06202a';
        ctx.beginPath();
        ctx.moveTo(0, height - 122);
        ctx.lineTo(0, seabedBaseY);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, seabedBaseY + Math.sin(bx * 0.007 + 2) * 8);
        }
        ctx.lineTo(width, height - 122);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#6ee7b7';
        ctx.lineWidth = 1.0;
        ctx.stroke();

        // Hexagonal clathrate micro-crystals & chitin needles in Stratum VIII
        ctx.fillStyle = '#a7f3d0';
        for (let i = 0; i < 28; i++) {
          const mx = (i * 53 + 19) % width;
          const my = height - 124 + Math.sin(i * 2.5) * 3;
          ctx.fillRect(mx, my, 2.5, 2.2);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#6ee7b7';
          ctx.fillText("STRATUM VIII // NIGHT 008: METHANE CLATHRATE & CHITIN [0–2.8cm]", 24, height - 138);
          ctx.fillStyle = '#fde68a';
          ctx.fillText("STRATUM VII // NIGHT 007: CETACEAN BIO-APATITE & OSEDAX [2.8–5.8cm]", 24, height - 122);
          ctx.fillStyle = '#fde047';
          ctx.fillText("STRATUM VI // NIGHT 006: HALITE SEEP & CHITIN PRISMS [5.8–8.6cm]", 24, height - 106);'''
    assert old_strata_render in html, "old_strata_render not found"
    html = html.replace(old_strata_render, new_strata_render, 1)

    # 12. Render Entities: update & draw calls in main loop
    old_seabed_render = '''      // Update & Draw Hadal Whale Fall Oasis (Night 007)
      whaleFall.update(timestamp, tideCurrent);
      whaleFall.draw(ctx, width, height, timestamp, tideCurrent);'''

    new_seabed_render = '''      // Update & Draw Hadal Whale Fall Oasis (Night 007)
      whaleFall.update(timestamp, tideCurrent);
      whaleFall.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Hadal Cold Seep & Methane Clathrate Spire (Night 008)
      coldSeep.update(timestamp, tideCurrent);
      coldSeep.draw(ctx, width, height, timestamp, tideCurrent);'''
    assert old_seabed_render in html, "old_seabed_render not found"
    html = html.replace(old_seabed_render, new_seabed_render, 1)

    old_pelagic_render = '''      // Update & Draw Living Blind Cirrate Phantom (Night 007)
      cirrothauma.update(timestamp, tideCurrent);
      cirrothauma.draw(ctx, timestamp);'''

    new_pelagic_render = '''      // Update & Draw Living Blind Cirrate Phantom (Night 007)
      cirrothauma.update(timestamp, tideCurrent);
      cirrothauma.draw(ctx, timestamp);

      // Update & Draw Living Hadal Aurora Comb Jelly (Night 008)
      ctenophore.update(timestamp, tideCurrent, width, height);
      ctenophore.draw(ctx, width, height, timestamp, tideCurrent);'''
    assert old_pelagic_render in html, "old_pelagic_render not found"
    html = html.replace(old_pelagic_render, new_pelagic_render, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Successfully patched index.html for Night 008!")

if __name__ == "__main__":
    patch_index()
