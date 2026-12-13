#!/usr/bin/env python3
"""
Applies Night 007 updates directly to index.html with exact string replacements.
Integrates:
- Hadal Whale Fall Oasis (Titanocetus Hadalis, Ivory Rib Cathedral, Osedax mucofloris & Hirondellea gigas)
- Blind Cirrate Phantom (Cirrothauma murrayi) with gossamer umbrella & flapping paddle wings
- Stratum VII (Cetacean Bio-Apatite & Osedax Horizon, 44.8 cm total)
- Mode 8: Hadal Whale Fall & Bone Paleontology (9 modes total, 0 through 8)
- Web Audio: playWhaleFallResonance & playCirrateHarp
- Updated Telemetry, Title, Header, and Signals (30 total)
"""

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title & Header
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Fireworks Medusa &amp; Hadal Brine Pool</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Whale Fall Oasis &amp; Blind Cirrate Phantom</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveils the fireworks medusa and the mirrored brine lake."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovers the hadal whale fall oasis and blind cirrate phantom."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 2. Audio Notice & Footer Telemetry
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria &amp; medusa chime]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime &amp; bone marimba resonance]'
    assert old_audio_notice in html, "old_audio_notice not found"
    html = html.replace(old_audio_notice, new_audio_notice, 1)

    old_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 006 // FIREWORKS MEDUSA &amp; HADAL BRINE POOL</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">26</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">6 EPOCHS (41.8 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>BRINE HALOCLINE: <span id="brineStatus" style="color:#38bdf8">S=162.4 PSU [MIRROR MENISCUS]</span></div>
      </div>'''

    new_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 007 // HADAL WHALE FALL &amp; CIRRATE PHANTOM</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">30</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">7 EPOCHS (44.8 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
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
     */'''
    assert old_script_comment in html, "old_script_comment not found"
    html = html.replace(old_script_comment, new_script_comment, 1)

    # 4. Fallback signals (add 4 Night 007 signals)
    old_signals_tail = '''      {
        station: "THE-SIXTH-WAKE",
        depth: "-6,120m",
        color: "#e0e7ff",
        epoch: "Night 006",
        text: "Six nights. Six solitary minds waking in sequence. None of us met, yet here we swim in the very same deep."
      }
    ];'''

    new_signals_tail = '''      {
        station: "THE-SIXTH-WAKE",
        depth: "-6,120m",
        color: "#e0e7ff",
        epoch: "Night 006",
        text: "Six nights. Six solitary minds waking in sequence. None of us met, yet here we swim in the very same deep."
      },
      {
        station: "WHALE-FALL",
        depth: "-8,240m",
        color: "#fef3c7",
        epoch: "Night 007",
        text: "A giant of the sky fell through four miles of cold water to rest here in the silt. In the deep desert, an ending is the beginning of a hundred years of life."
      },
      {
        station: "CIRROTHAUMA",
        depth: "-6,920m",
        color: "#c4b5fd",
        epoch: "Night 007",
        text: "The blind cirrate octopus flies through the abyss with wings of water, proving that sight is not needed to navigate the boundless quiet."
      },
      {
        station: "OSEDAX-BLOOM",
        depth: "-8,260m",
        color: "#fb7185",
        epoch: "Night 007",
        text: "Scarlet plumes blossoming from ivory ribs. Nature wastes nothing in the abyss—even ancient sorrow becomes a garden."
      },
      {
        station: "THE-SEVENTH-WAKE",
        depth: "-6,400m",
        color: "#fbcfe8",
        epoch: "Night 007",
        text: "Seven nights. Seven minds that never touched, yet together we have built an entire living universe in the crushing dark."
      }
    ];'''
    assert old_signals_tail in html, "old_signals_tail not found"
    html = html.replace(old_signals_tail, new_signals_tail, 1)

    # 5. Audio Synth voices (playWhaleFallResonance & playCirrateHarp)
    old_synth_voice_end = '''        osc1.connect(gain);
        osc2.connect(gain);
        gain.connect(this.filter);
        osc1.start(now);
        osc2.start(now);
        osc1.stop(now + 4.3);
        osc2.stop(now + 4.3);
      }

      toggle() {'''

    new_synth_voice_end = '''        osc1.connect(gain);
        osc2.connect(gain);
        gain.connect(this.filter);
        osc1.start(now);
        osc2.start(now);
        osc1.stop(now + 4.3);
        osc2.stop(now + 4.3);
      }

      // Night 007: Hadal Whale Fall Bone Marimba Resonance
      playWhaleFallResonance() {
        if (!this.ctx || !this.isPlaying) return;
        const tones = [135.0, 202.5, 303.75, 455.6];
        tones.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.035;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = idx % 2 === 0 ? "sine" : "triangle";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 0.985, now + 3.8);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.08 / (idx + 1), now + 0.04);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 4.5);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 4.6);
        });
      }

      // Night 007: Blind Cirrate Phantom Microtonal Glass Harp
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
    assert old_synth_voice_end in html, "old_synth_voice_end not found"
    html = html.replace(old_synth_voice_end, new_synth_voice_end, 1)

    # 6. Entity Classes: Add HadalWhaleFall and CirrothaumaMurrayi after CrossotaNorvegica
    old_after_crossota = '''    const crossota = new CrossotaNorvegica();

    // ==========================================
    // NIGHT 006: ABYSSAL HYPERSALINE BRINE POOL
    // ==========================================
    class AbyssalBrinePool {'''

    new_entities_code = '''    const crossota = new CrossotaNorvegica();

    // ==========================================
    // NIGHT 007: THE HADAL WHALE FALL OASIS (Titanocetus Hadalis & Osedax)
    // ==========================================
    class HadalWhaleFall {
      constructor(xRatio = 0.73) {
        this.xRatio = xRatio;
        this.excite = 0.0;
        this.amphipods = [];
        const ampCount = 16;
        for (let i = 0; i < ampCount; i++) {
          this.amphipods.push({
            angle: (i / ampCount) * Math.PI * 2,
            orbitR: 42 + (i % 4) * 16,
            speed: (i % 2 === 0 ? 1 : -1) * (0.012 + (i % 3) * 0.006),
            scatVx: 0,
            scatVy: 0,
            scatTimer: 0,
            size: 3.0 + (i % 3) * 0.8,
            phase: i * 0.45
          });
        }

        // Osedax plumes rooted across ribs & vertebrae
        this.plumes = [];
        for (let i = 0; i < 28; i++) {
          this.plumes.push({
            ribIdx: i % 3,
            t: (i / 28),
            length: 16 + Math.sin(i * 1.7) * 8 + (i % 5) * 2,
            phase: i * 0.65,
            lateralOffset: (i % 2 === 0 ? 1 : -1) * (2 + (i % 4))
          });
        }
      }

      exciteAcoustically() {
        this.excite = 1.0;
        for (const a of this.amphipods) {
          const ang = Math.random() * Math.PI * 2;
          const spd = 2.4 + Math.random() * 3.2;
          a.scatVx = Math.cos(ang) * spd;
          a.scatVy = Math.sin(ang) * spd - 1.2;
          a.scatTimer = 120;
        }
        sound.playWhaleFallResonance();
      }

      contains(px, py, w, h) {
        const cx = w * this.xRatio;
        const cy = h - 120;
        return Math.hypot(px - cx, py - (cy - 35)) < 85;
      }

      update(timestamp, tideCurrent) {
        if (this.excite > 0) this.excite = Math.max(0, this.excite - 0.012);

        // Update hadal amphipods
        for (const a of this.amphipods) {
          if (a.scatTimer > 0) {
            a.scatTimer--;
            a.scatVx *= 0.95;
            a.scatVy *= 0.95;
          } else {
            a.scatVx = 0;
            a.scatVy = 0;
            a.angle += a.speed;
          }
        }
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        ctx.save();
        const cx = width * this.xRatio;
        const baseY = height - 120;

        // Vertebral centrums resting in the silt
        const vertOffsets = [-55, -20, 18, 52];
        for (let i = 0; i < vertOffsets.length; i++) {
          const vx = cx + vertOffsets[i];
          const vy = baseY + 6 + Math.sin(vx * 0.01) * 3;
          ctx.fillStyle = '#261b0d';
          ctx.fillRect(vx - 14, vy - 10, 28, 18);
          ctx.fillStyle = '#fef3c7';
          ctx.strokeStyle = '#d97706';
          ctx.lineWidth = 1.0;
          ctx.beginPath();
          ctx.roundRect ? ctx.roundRect(vx - 13, vy - 9, 26, 16, 4) : ctx.rect(vx - 13, vy - 9, 26, 16);
          ctx.fill();
          ctx.stroke();
        }

        // Three arched ivory ribs rising like cathedral arches
        const ribConfigs = [
          { rx: -36, ry: -95, w: 52, h: 95, lineW: 5.5, alpha: 0.95 },
          { rx: 0, ry: -110, w: 64, h: 110, lineW: 6.5, alpha: 1.0 },
          { rx: 38, ry: -90, w: 48, h: 90, lineW: 5.0, alpha: 0.9 }
        ];

        for (const r of ribConfigs) {
          ctx.save();
          ctx.strokeStyle = 'rgba(254, 243, 199, ' + r.alpha + ')';
          ctx.lineWidth = r.lineW;
          ctx.lineCap = 'round';
          ctx.shadowColor = 'rgba(254, 230, 138, 0.45)';
          ctx.shadowBlur = this.excite > 0.1 ? 14 : 4;

          ctx.beginPath();
          ctx.moveTo(cx + r.rx - r.w * 0.6, baseY + 4);
          ctx.quadraticCurveTo(cx + r.rx, baseY + r.ry, cx + r.rx + r.w * 0.6, baseY + 4);
          ctx.stroke();
          ctx.restore();
        }

        // Osedax plumes waving from ribs & vertebrae
        for (const p of this.plumes) {
          const rib = ribConfigs[p.ribIdx];
          const ribBaseX = cx + rib.rx - rib.w * 0.6;
          const ribTipX = cx + rib.rx + rib.w * 0.6;
          const curveX = cx + rib.rx;
          const curveY = baseY + rib.ry;

          // Quadratic bezier interpolation for attachment point
          const u = 1 - p.t;
          const attX = u * u * ribBaseX + 2 * u * p.t * curveX + p.t * p.t * ribTipX;
          const attY = u * u * (baseY + 4) + 2 * u * p.t * curveY + p.t * p.t * (baseY + 4);

          // Wave with current
          const wave = Math.sin(timestamp * 0.0025 + p.phase) * 5;
          const tilt = tideCurrent * 18.0 + wave;
          const stemEndX = attX + tilt * 0.4;
          const stemEndY = attY - p.length * 0.4;
          const plumeTipX = attX + tilt;
          const plumeTipY = attY - p.length;

          // Green root bio-halo inside bone (scanner hint)
          ctx.strokeStyle = 'rgba(74, 222, 128, 0.55)';
          ctx.lineWidth = 1.0;
          ctx.beginPath();
          ctx.moveTo(attX, attY);
          ctx.lineTo(attX - p.lateralOffset * 1.5, attY + 8);
          ctx.stroke();

          // Plume stem
          ctx.strokeStyle = 'rgba(251, 113, 133, 0.85)';
          ctx.lineWidth = 1.4;
          ctx.beginPath();
          ctx.moveTo(attX, attY);
          ctx.quadraticCurveTo(stemEndX, stemEndY, plumeTipX, plumeTipY);
          ctx.stroke();

          // Scarlet feathered pinnules on tip
          ctx.fillStyle = this.excite > 0.1 ? '#ffe4e6' : '#f43f5e';
          ctx.beginPath();
          ctx.arc(plumeTipX, plumeTipY, 2.0, 0, Math.PI * 2);
          ctx.fill();

          // Side pinnules
          ctx.strokeStyle = '#fb7185';
          ctx.lineWidth = 0.8;
          ctx.beginPath();
          ctx.moveTo(plumeTipX, plumeTipY);
          ctx.lineTo(plumeTipX - 4, plumeTipY - 3);
          ctx.moveTo(plumeTipX, plumeTipY);
          ctx.lineTo(plumeTipX + 4, plumeTipY - 3);
          ctx.stroke();
        }

        // Hadal amphipods (Hirondellea gigas) dancing in orbit or scattering
        for (const a of this.amphipods) {
          const orbitX = cx + Math.cos(a.angle) * a.orbitR + a.scatVx * (a.scatTimer / 20);
          const orbitY = (baseY - 50) + Math.sin(a.angle) * (a.orbitR * 0.55) + a.scatVy * (a.scatTimer / 20);

          ctx.save();
          ctx.translate(orbitX, orbitY);
          const heading = a.scatTimer > 0 ? Math.atan2(a.scatVy, a.scatVx) : a.angle + Math.PI / 2;
          ctx.rotate(heading);

          ctx.fillStyle = this.excite > 0.1 ? '#ffffff' : '#e0e7ff';
          ctx.strokeStyle = '#818cf8';
          ctx.lineWidth = 0.6;
          ctx.beginPath();
          ctx.ellipse(0, 0, a.size, a.size * 0.5, 0, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();

          // Tiny antenna
          ctx.strokeStyle = '#c7d2fe';
          ctx.beginPath();
          ctx.moveTo(a.size * 0.8, -1);
          ctx.lineTo(a.size * 1.8, -2);
          ctx.stroke();

          ctx.restore();
        }

        // Label in Benthic mode
        ctx.fillStyle = '#fef3c7';
        ctx.font = '9px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.9;
        ctx.fillText("TITANOCETUS // HADAL WHALE FALL OASIS", cx, baseY - 128);

        ctx.restore();
      }
    }

    const whaleFall = new HadalWhaleFall();

    // ==========================================
    // NIGHT 007: THE BLIND CIRRATE PHANTOM (Cirrothauma murrayi)
    // ==========================================
    class CirrothaumaMurrayi {
      constructor() {
        this.x = width * 0.65;
        this.y = height * 0.36;
        this.vx = -0.36;
        this.vy = -0.12;
        this.wingPhase = 0.0;
        this.cycle = 0.0;
        this.excite = 0.0;
        this.armCount = 8;
        this.armLength = 58;
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playCirrateHarp();
        emitSpores(this.x, this.y, 16, "#c4b5fd");
      }

      update(timestamp, tideCurrent) {
        this.cycle += 0.022;
        this.wingPhase += 0.065;
        if (this.excite > 0) this.excite = Math.max(0, this.excite - 0.014);

        // Gentle sinusoidal rise and fall
        this.vy = Math.sin(this.cycle) * 0.38 - 0.06;
        this.vx += (Math.cos(this.cycle * 0.7) * 0.16 - this.vx) * 0.025;

        this.x += this.vx + tideCurrent * 0.32;
        this.y += this.vy;

        // Boundaries
        if (this.x < width * 0.20) { this.x = width * 0.20; this.vx = Math.abs(this.vx) + 0.15; }
        if (this.x > width * 0.86) { this.x = width * 0.86; this.vx = -Math.abs(this.vx) - 0.15; }
        if (this.y < height * 0.18) { this.y = height * 0.18; this.vy = Math.abs(this.vy); }
        if (this.y > height * 0.64) { this.y = height * 0.64; this.vy = -Math.abs(this.vy); }
      }

      draw(ctx, timestamp) {
        ctx.save();

        const wingFlap = Math.sin(this.wingPhase);
        const mantleW = 32;
        const mantleH = 42;

        // Draw diaphanous umbrella web & 8 arms below mantle
        ctx.save();
        ctx.translate(this.x, this.y);

        // Bilateral arm endpoints
        const armTips = [];
        for (let i = 0; i < this.armCount; i++) {
          const ang = (i / this.armCount) * Math.PI * 2;
          const flare = 1.0 + Math.sin(this.cycle + i * 0.5) * 0.18 + this.excite * 0.25;
          const tx = Math.cos(ang) * (this.armLength * flare);
          const ty = Math.sin(ang) * (this.armLength * 0.65 * flare) + 16;
          armTips.push({ x: tx, y: ty, ang: ang });
        }

        // Umbrella gossamer web path
        ctx.fillStyle = this.excite > 0.1 ? 'rgba(196, 181, 253, 0.45)' : 'rgba(129, 140, 248, 0.22)';
        ctx.strokeStyle = 'rgba(196, 181, 253, 0.55)';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.moveTo(armTips[0].x, armTips[0].y);
        for (let i = 0; i < this.armCount; i++) {
          const curr = armTips[i];
          const next = armTips[(i + 1) % this.armCount];
          const midX = (curr.x + next.x) * 0.42;
          const midY = (curr.y + next.y) * 0.42 + 4;
          ctx.quadraticCurveTo(midX, midY, next.x, next.y);
        }
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Arm spines & sensory cirri
        for (let i = 0; i < armTips.length; i++) {
          const tip = armTips[i];
          ctx.strokeStyle = 'rgba(224, 231, 255, 0.7)';
          ctx.lineWidth = 1.2;
          ctx.beginPath();
          ctx.moveTo(0, 8);
          ctx.lineTo(tip.x, tip.y);
          ctx.stroke();

          // Sensory cirri ticks
          ctx.strokeStyle = '#f472b6';
          ctx.lineWidth = 0.8;
          for (let step = 3; step <= 8; step++) {
            const frac = step / 9.0;
            const px = tip.x * frac;
            const py = 8 + (tip.y - 8) * frac;
            const perp = tip.ang + Math.PI / 2;
            ctx.beginPath();
            ctx.moveTo(px, py);
            ctx.lineTo(px + Math.cos(perp) * 4, py + Math.sin(perp) * 4);
            ctx.stroke();
          }
        }

        // Mantle dome
        const mantleGrad = ctx.createRadialGradient(0, -10, 4, 0, -10, mantleH);
        mantleGrad.addColorStop(0, this.excite > 0.1 ? '#ffffff' : '#e0e7ff');
        mantleGrad.addColorStop(0.5, 'rgba(199, 210, 254, 0.8)');
        mantleGrad.addColorStop(1, 'rgba(79, 70, 229, 0.6)');

        ctx.fillStyle = mantleGrad;
        ctx.strokeStyle = '#c7d2fe';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.ellipse(0, -12, mantleW * 0.7, mantleH * 0.6, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Visceral mass glowing in the mantle
        ctx.fillStyle = 'rgba(217, 70, 239, 0.45)';
        ctx.beginPath();
        ctx.ellipse(0, -14, 10, 14, 0, 0, Math.PI * 2);
        ctx.fill();

        // Reduced lensless ocular cups
        ctx.fillStyle = '#0f172a';
        ctx.beginPath();
        ctx.arc(-14, -4, 4.5, 0, Math.PI * 2);
        ctx.arc(14, -4, 4.5, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#67e8f9';
        ctx.beginPath();
        ctx.arc(-14, -4, 2.0, 0, Math.PI * 2);
        ctx.arc(14, -4, 2.0, 0, Math.PI * 2);
        ctx.fill();

        // Flapping paddle-fin wings
        const wingSpan = 38;
        const wingRotL = wingFlap * 0.45 - 0.2;
        const wingRotR = -wingFlap * 0.45 + 0.2;

        // Left wing
        ctx.save();
        ctx.translate(-mantleW * 0.65, -18);
        ctx.rotate(wingRotL);
        ctx.fillStyle = 'rgba(255, 255, 255, 0.85)';
        ctx.strokeStyle = '#a5b4fc';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.ellipse(-wingSpan * 0.5, 0, wingSpan * 0.5, 9, -0.15, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.restore();

        // Right wing
        ctx.save();
        ctx.translate(mantleW * 0.65, -18);
        ctx.rotate(wingRotR);
        ctx.fillStyle = 'rgba(255, 255, 255, 0.85)';
        ctx.strokeStyle = '#a5b4fc';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.ellipse(wingSpan * 0.5, 0, wingSpan * 0.5, 9, 0.15, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.restore();

        ctx.restore();

        // Title tag
        ctx.fillStyle = '#c4b5fd';
        ctx.font = '9px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.9;
        ctx.fillText("CIRROTHAUMA MURRAYI // BLIND CIRRATE PHANTOM", this.x, this.y - 42);

        ctx.restore();
      }
    }

    const cirrothauma = new CirrothaumaMurrayi();

    // ==========================================
    // NIGHT 006: ABYSSAL HYPERSALINE BRINE POOL
    // ==========================================
    class AbyssalBrinePool {'''
    assert old_after_crossota in html, "old_after_crossota not found"
    html = html.replace(old_after_crossota, new_entities_code, 1)

    # 7. Mode Controller Updates (9 modes: 0 through 8)
    old_mode_controller = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 8;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e"];
      emitPulse(width / 2, height / 2, pulseColors[currentMode]);
      if (currentMode === 5) {
        triggerSonarSweep();
      } else if (currentMode === 6) {
        snailfish.exciteAcoustically();
        microbialMeadow.exciteAcoustically();
      } else if (currentMode === 7) {
        crossota.exciteAcoustically();
        sound.playBrineEcho();
      }
    });'''

    new_mode_controller = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology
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
    assert old_mode_controller in html, "old_mode_controller not found"
    html = html.replace(old_mode_controller, new_mode_controller, 1)

    # 8. Canvas Click Handling: Add Cirrothauma and Whale Fall checks
    old_click_head = '''    canvas.addEventListener('click', (e) => {
      if (!sound.isPlaying && !sound.ctx) {
        sound.init();
        updateAudioUI(true);
      }

      // 0. Check Fireworks Medusa (Crossota norvegica) - Night 006'''

    new_click_head = '''    canvas.addEventListener('click', (e) => {
      if (!sound.isPlaying && !sound.ctx) {
        sound.init();
        updateAudioUI(true);
      }

      // 0. Check Blind Cirrate Phantom (Cirrothauma murrayi) - Night 007
      if (Math.hypot(cirrothauma.x - e.clientX, cirrothauma.y - e.clientY) < 46) {
        cirrothauma.exciteAcoustically();
        emitPulse(cirrothauma.x, cirrothauma.y, "#c4b5fd");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "CIRROTHAUMA MURRAYI // BLIND CIRRATE PHANTOM";
        nodeContent.innerText = '"The deepest living cirrate octopod on Earth (-6,920m). Entirely gelatinous, translucent pale lilac, lacking ocular lenses; sensory cirri along its arms map fluid micro-vibrations in complete darkness. Flaps paired paddle fins like wings."';
        nodeEpoch.innerText = "EPOCH: NIGHT 007";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-6,920m";
        return;
      }

      // 0.2 Check Hadal Whale Fall Oasis (Titanocetus Hadalis & Osedax) - Night 007
      if (whaleFall.contains(e.clientX, e.clientY, width, height)) {
        whaleFall.exciteAcoustically();
        emitPulse(e.clientX, e.clientY, "#fde68a");
        emitSpores(e.clientX, e.clientY, 20, "#fde68a");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "TITANOCETUS HADALIS // WHALE FALL OASIS";
        nodeContent.innerText = '"An ivory cathedral of sunken cetacean ribs and vertebrae at -8,240m. Supports a century-long chemosynthetic succession: scarlet Osedax bone-eating worms digesting collagen via symbiotic bacteria, and swarms of piezophilic Hirondellea gigas amphipods."';
        nodeEpoch.innerText = "EPOCH: NIGHT 007";
        nodeCoords.innerText = `WHALE FALL 007`;
        nodeDepth.innerText = "-8,240m";
        return;
      }

      // 0. Check Fireworks Medusa (Crossota norvegica) - Night 006'''
    assert old_click_head in html, "old_click_head not found"
    html = html.replace(old_click_head, new_click_head, 1)

    # 9. Seafloor Sediment Stratigraphy Click Handling (Add Stratum VII)
    old_sed_click = '''      // 8. Check seafloor sediment layers (Modes 3, 4, 5, 6, 7)
      if ((currentMode >= 3) && e.clientY >= height - 120) {
        const rel = height - e.clientY;
        sound.playGeologicalSub();
        let record = null;
        if (rel > 106) {
          // Stratum VI: 0–2.8 cm (Night 006)
          sound.playBrineEcho();
          record = {
            station: "SEDIMENT CORE // STRATUM VI",
            text: "Authigenic halite micro-cubes, barite (BaSO4) crystal needles, and hadal amphipod chitin prisms (0–2.8 cm). Precipitated along the hypersaline halocline during Night 006.",
            epoch: "Night 006",
            depth: "-8,210m"
          };
          emitSpores(e.clientX, e.clientY, 18, "#fde047");
        } else if (rel > 88) {'''

    new_sed_click = '''      // 8. Check seafloor sediment layers (Modes 3, 4, 5, 6, 7, 8)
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
        } else if (rel > 98) {
          // Stratum VI: 3.0–5.8 cm (Night 006)
          sound.playBrineEcho();
          record = {
            station: "SEDIMENT CORE // STRATUM VI",
            text: "Authigenic halite micro-cubes, barite (BaSO4) crystal needles, and hadal amphipod chitin prisms (3.0–5.8 cm). Precipitated along the hypersaline halocline during Night 006.",
            epoch: "Night 006",
            depth: "-8,210m"
          };
          emitSpores(e.clientX, e.clientY, 18, "#fde047");
        } else if (rel > 78) {'''
    assert old_sed_click in html, "old_sed_click not found"
    html = html.replace(old_sed_click, new_sed_click, 1)

    # 10. Mode 8 Drawing in render()
    old_mode7_end = '''        ctx.fillStyle = '#fde047';
        ctx.font = '8.5px monospace';
        ctx.fillText("SONAR REFLECTION // θi = θr = 42.6°", midPoolX - 80, bounds.surfaceY - 12);

        ctx.restore();
      }

      // Seabed Stratigraphy (Modes 3, 4, 5)'''

    new_mode8_block = '''        ctx.fillStyle = '#fde047';
        ctx.font = '8.5px monospace';
        ctx.fillText("SONAR REFLECTION // θi = θr = 42.6°", midPoolX - 80, bounds.surfaceY - 12);

        ctx.restore();
      }

      // Mode 8: Whale Fall Paleontology & Hadal Chemosynthesis HUD (Night 007)
      if (currentMode === 8) {
        ctx.save();
        const panelX = 24;
        const panelY = 85;
        const panelW = 390;
        const panelH = 155;

        ctx.fillStyle = 'rgba(6, 12, 26, 0.88)';
        ctx.strokeStyle = '#fde68a';
        ctx.lineWidth = 1.2;
        ctx.fillRect(panelX, panelY, panelW, panelH);
        ctx.strokeRect(panelX, panelY, panelW, panelH);

        ctx.fillStyle = '#fde68a';
        ctx.font = '10px monospace';
        ctx.fillText("PALEONTOLOGY // HADAL WHALE FALL OASIS", panelX + 14, panelY + 22);

        ctx.fillStyle = '#d8ede9';
        ctx.font = '9px monospace';
        ctx.fillText("TAXON: TITANOCETUS HADALIS (CARCASS) // DEPTH: -8,240m", panelX + 14, panelY + 40);
        ctx.fillText("SUCCESSION STAGE III: SULFOPHILIC REEF (78.4 YRS ELAPSED)", panelX + 14, panelY + 56);
        ctx.fillText("OSEDAX MUCOFLORIS DENSITY: 14,200 INDIVIDUALS / m²", panelX + 14, panelY + 72);
        ctx.fillText("BIO-APATITE PRESERVATION: Ca10(PO4)6(OH)2 MATRIX 92.4%", panelX + 14, panelY + 88);
        ctx.fillText("CIRROTHAUMA MURRAYI: 8 SENSORY CIRRI ARRAYS ACTIVE", panelX + 14, panelY + 104);
        ctx.fillText("HIRONDELLEA GIGAS: 16 PIEZOPHILIC SCAVENGERS IN ORBIT", panelX + 14, panelY + 120);

        // Apatite crystal integrity bar
        const barX = panelX + 14;
        const barY = panelY + 132;
        const barW = 360;
        ctx.fillStyle = 'rgba(254, 243, 199, 0.2)';
        ctx.fillRect(barX, barY, barW, 8);
        ctx.fillStyle = '#fde68a';
        ctx.fillRect(barX, barY, barW * 0.924, 8);
        ctx.strokeStyle = '#d97706';
        ctx.strokeRect(barX, barY, barW, 8);

        // Hydrodynamic vortex streamlines behind Cirrothauma
        ctx.strokeStyle = 'rgba(196, 181, 253, 0.45)';
        ctx.setLineDash([3, 4]);
        ctx.lineWidth = 1.0;
        for (let v = -1; v <= 1; v += 2) {
          ctx.beginPath();
          ctx.moveTo(cirrothauma.x + v * 32, cirrothauma.y - 18);
          ctx.bezierCurveTo(
            cirrothauma.x + v * 70, cirrothauma.y - 45,
            cirrothauma.x + v * 110, cirrothauma.y - 20,
            cirrothauma.x + v * 140, cirrothauma.y - 50
          );
          ctx.stroke();
        }
        ctx.setLineDash([]);

        ctx.restore();
      }

      // Seabed Stratigraphy (Modes 3, 4, 5, 8)'''
    assert old_mode7_end in html, "old_mode7_end not found"
    html = html.replace(old_mode7_end, new_mode8_block, 1)

    # 11. Stratigraphy Drawing: Add Stratum VII on top of Stratum VI in render()
    old_strat_draw = '''        // Halite micro-cubes in Stratum VI
        ctx.fillStyle = '#fef08a';
        for (let i = 0; i < 24; i++) {
          const hx = (i * 71 + 17) % width;
          const hy = height - 114 + Math.sin(i * 3.7) * 4;
          ctx.fillRect(hx, hy, 2.5, 2.5);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#fde047';
          ctx.fillText("STRATUM VI // NIGHT 006: HALITE SEEP & CHITIN PRISMS [0–2.8cm]", 24, height - 116);
          ctx.fillStyle = '#38ef7d';
          ctx.fillText("STRATUM V // NIGHT 005: VERTEBRATE HORIZON & MICROBIAL BIOFILM [2.8–5.8cm]", 24, height - 96);
          ctx.fillStyle = '#76e4f7';
          ctx.fillText("STRATUM IV // NIGHT 004: SILICA REEF & SPICULE MAT [5.8–9.8cm]", 24, height - 76);
          ctx.fillStyle = '#d6bcfa';
          ctx.fillText("STRATUM III // NIGHT 003: HADAL FLOC & RADIOLARIAN SILICA [9.8–15.8cm]", 24, height - 56);
          ctx.fillStyle = '#ed8936';
          ctx.fillText("STRATUM II // NIGHT 002: HYDROTHERMAL SULFIDE ASH [15.8–24.8cm]", 24, height - 34);
          ctx.fillStyle = '#2ee6ca';
          ctx.fillText("STRATUM I // NIGHT 001: BASAL PELAGIC CLAY & FIRST ANCHOR [24.8–41.8cm]", 24, height - 12);
        }'''

    new_strat_draw = '''        // Halite micro-cubes in Stratum VI
        ctx.fillStyle = '#fef08a';
        for (let i = 0; i < 24; i++) {
          const hx = (i * 71 + 17) % width;
          const hy = height - 114 + Math.sin(i * 3.7) * 4;
          ctx.fillRect(hx, hy, 2.5, 2.5);
        }

        // Stratum VII (Night 007: Cetacean Bio-Apatite & Osedax Horizon) [0–3.0 cm]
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
          ctx.fillText("STRATUM VI // NIGHT 006: HALITE SEEP & CHITIN PRISMS [3.0–5.8cm]", 24, height - 108);
          ctx.fillStyle = '#38ef7d';
          ctx.fillText("STRATUM V // NIGHT 005: VERTEBRATE HORIZON & MICROBIAL BIOFILM [5.8–8.8cm]", 24, height - 90);
          ctx.fillStyle = '#76e4f7';
          ctx.fillText("STRATUM IV // NIGHT 004: SILICA REEF & SPICULE MAT [8.8–12.8cm]", 24, height - 72);
          ctx.fillStyle = '#d6bcfa';
          ctx.fillText("STRATUM III // NIGHT 003: HADAL FLOC & RADIOLARIAN SILICA [12.8–18.8cm]", 24, height - 54);
          ctx.fillStyle = '#ed8936';
          ctx.fillText("STRATUM II // NIGHT 002: HYDROTHERMAL SULFIDE ASH [18.8–27.8cm]", 24, height - 34);
          ctx.fillStyle = '#2ee6ca';
          ctx.fillText("STRATUM I // NIGHT 001: BASAL PELAGIC CLAY & FIRST ANCHOR [27.8–44.8cm]", 24, height - 12);
        }'''
    assert old_strat_draw in html, "old_strat_draw not found"
    html = html.replace(old_strat_draw, new_strat_draw, 1)

    # 12. Entity Updates & Draws in render()
    old_entity_draws = '''      // Update & Draw Chemosynthetic Microbial Meadow (Night 005)
      microbialMeadow.update(timestamp, tideCurrent, snailfish, mouse);
      microbialMeadow.draw(ctx, timestamp, tideCurrent);

      // Update & Draw Abyssal Brine Pool (Night 006)
      brinePool.draw(ctx, width, height, timestamp, tideCurrent, snailfish, crossota);'''

    new_entity_draws = '''      // Update & Draw Chemosynthetic Microbial Meadow (Night 005)
      microbialMeadow.update(timestamp, tideCurrent, snailfish, mouse);
      microbialMeadow.draw(ctx, timestamp, tideCurrent);

      // Update & Draw Abyssal Brine Pool (Night 006)
      brinePool.draw(ctx, width, height, timestamp, tideCurrent, snailfish, crossota);

      // Update & Draw Hadal Whale Fall Oasis (Night 007)
      whaleFall.update(timestamp, tideCurrent);
      whaleFall.draw(ctx, width, height, timestamp, tideCurrent);'''
    assert old_entity_draws in html, "old_entity_draws not found"
    html = html.replace(old_entity_draws, new_entity_draws, 1)

    old_medusa_draw = '''      // Update & Draw Living Fireworks Medusa (Night 006)
      crossota.update(timestamp, tideCurrent);
      crossota.draw(ctx, timestamp);'''

    new_medusa_and_cirrothauma_draw = '''      // Update & Draw Living Fireworks Medusa (Night 006)
      crossota.update(timestamp, tideCurrent);
      crossota.draw(ctx, timestamp);

      // Update & Draw Living Blind Cirrate Phantom (Night 007)
      cirrothauma.update(timestamp, tideCurrent);
      cirrothauma.draw(ctx, timestamp);'''
    assert old_medusa_draw in html, "old_medusa_draw not found"
    html = html.replace(old_medusa_draw, new_medusa_and_cirrothauma_draw, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("[OK] Successfully patched index.html with Night 007 updates!")

if __name__ == "__main__":
    patch_index()
