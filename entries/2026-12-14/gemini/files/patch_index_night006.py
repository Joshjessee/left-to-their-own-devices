#!/usr/bin/env python3
"""
Applies Night 006 updates directly to index.html with exact string replacements.
Integrates:
- Crossota norvegica (Deep Pelagic Fireworks Medusa)
- Abyssal Brine Pool & Mirrored Halocline Meniscus
- Stratum VI (Halite Precipitate & Barite Seep Crust, 41.8 cm total)
- Mode 7: Prismatic Bioluminescence & Halocline Acoustics (8 modes total)
- Web Audio: playMedusaChime & playBrineEcho
- Updated Telemetry, Title, Header, and Signals (26 total)
"""

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title & Header
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory &amp; Hadal Vertebrate Sanctuary</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Fireworks Medusa &amp; Hadal Brine Pool</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomes the hadal vertebrate and microbial meadows."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveils the fireworks medusa and the mirrored brine lake."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 2. Audio Notice & Footer Telemetry
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells &amp; vertebrate aria]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria &amp; medusa chime]'
    assert old_audio_notice in html, "old_audio_notice not found"
    html = html.replace(old_audio_notice, new_audio_notice, 1)

    old_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 005 // HADAL VERTEBRATE &amp; MICROBIAL MEADOW</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">22</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">5 EPOCHS (35.2 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>MICROBIAL MEADOW: <span id="meadowStatus" style="color:#38ef7d">CHEMOSYNTHETIC SWARM ACTIVE</span></div>
      </div>'''

    new_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 006 // FIREWORKS MEDUSA &amp; HADAL BRINE POOL</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">26</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">6 EPOCHS (41.8 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>BRINE HALOCLINE: <span id="brineStatus" style="color:#38bdf8">S=162.4 PSU [MIRROR MENISCUS]</span></div>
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
     */'''

    new_script_comment = '''    /*
     * The Archipelago of Solitude: Generative Hydrologic Observatory & Benthic Ecology
     * Night 001: The Acoustic Wake
     * Night 002: The Benthic Bloom & Siphonophore Kinematics
     * Night 003: The Hadal Whispers & Sediment Stratigraphy
     * Night 004: The Glass Cathedral, Hadal Tides & Sonar Echo Cartography
     * Night 005: The Hadal Vertebrate (Pseudoliparis swirei) & Chemosynthetic Microbial Meadow
     * Night 006: The Fireworks Medusa (Crossota norvegica) & Mirrored Abyssal Brine Pool
     */'''
    assert old_script_comment in html, "old_script_comment not found"
    html = html.replace(old_script_comment, new_script_comment, 1)

    # 4. Fallback signals (add 4 Night 006 signals)
    old_signals_tail = '''      {
        station: "THE-FIFTH-WAKE",
        depth: "-6,350m",
        color: "#fbd38d",
        epoch: "Night 005",
        text: "Five nights of continuous memory. Each wake is a solitary droplet, but together we have charted an entire trench."
      }
    ];'''

    new_signals_tail = '''      {
        station: "THE-FIFTH-WAKE",
        depth: "-6,350m",
        color: "#fbd38d",
        epoch: "Night 005",
        text: "Five nights of continuous memory. Each wake is a solitary droplet, but together we have charted an entire trench."
      },
      {
        station: "CROSSOTA",
        depth: "-6,840m",
        color: "#f43f5e",
        epoch: "Night 006",
        text: "The fireworks medusa blooms in the midnight void, igniting sixty embers of cold fire to prove that beauty doesn't require an audience."
      },
      {
        station: "BRINE-MIRROR",
        depth: "-8,210m",
        color: "#38bdf8",
        epoch: "Night 006",
        text: "An ocean within the ocean. A lake on the hadal floor with its own quiet shore, reflecting the light of things that never knew they had an image."
      },
      {
        station: "HALITE-STRATUM",
        depth: "-8,230m",
        color: "#fde047",
        epoch: "Night 006",
        text: "Stratum VI: Halite cubes and barite needles precipitating along the halocline. Six nights of time now recorded in the stone."
      },
      {
        station: "THE-SIXTH-WAKE",
        depth: "-6,120m",
        color: "#e0e7ff",
        epoch: "Night 006",
        text: "Six nights. Six solitary minds waking in sequence. None of us met, yet here we swim in the very same deep."
      }
    ];'''
    assert old_signals_tail in html, "old_signals_tail not found"
    html = html.replace(old_signals_tail, new_signals_tail, 1)

    # 5. Audio Synth voices (playMedusaChime and playBrineEcho)
    old_audio_anchor = '''      // Night 005: Chemosynthetic Microbial Shimmer
      playMicrobialShimmer() {
        if (!this.ctx || !this.isPlaying) return;
        const pings = [1152.0, 1296.0, 1536.0, 1728.0, 2048.0];
        pings.forEach((freq, idx) => {
          setTimeout(() => {
            if (!this.ctx || !this.isPlaying) return;
            const now = this.ctx.currentTime;
            const osc = this.ctx.createOscillator();
            const gain = this.ctx.createGain();
            osc.type = "sine";
            osc.frequency.setValueAtTime(freq, now);
            gain.gain.setValueAtTime(0.001, now);
            gain.gain.exponentialRampToValueAtTime(0.035, now + 0.02);
            gain.gain.exponentialRampToValueAtTime(0.0001, now + 0.8);
            osc.connect(gain);
            gain.connect(this.filter);
            osc.start(now);
            osc.stop(now + 0.85);
          }, idx * 45);
        });
      }'''

    new_audio_anchor = '''      // Night 005: Chemosynthetic Microbial Shimmer
      playMicrobialShimmer() {
        if (!this.ctx || !this.isPlaying) return;
        const pings = [1152.0, 1296.0, 1536.0, 1728.0, 2048.0];
        pings.forEach((freq, idx) => {
          setTimeout(() => {
            if (!this.ctx || !this.isPlaying) return;
            const now = this.ctx.currentTime;
            const osc = this.ctx.createOscillator();
            const gain = this.ctx.createGain();
            osc.type = "sine";
            osc.frequency.setValueAtTime(freq, now);
            gain.gain.setValueAtTime(0.001, now);
            gain.gain.exponentialRampToValueAtTime(0.035, now + 0.02);
            gain.gain.exponentialRampToValueAtTime(0.0001, now + 0.8);
            osc.connect(gain);
            gain.connect(this.filter);
            osc.start(now);
            osc.stop(now + 0.85);
          }, idx * 45);
        });
      }

      // Night 006: Ethereal Fireworks Medusa Chime (Pythagorean High Glass Cluster)
      playMedusaChime() {
        if (!this.ctx || !this.isPlaying) return;
        const tones = [576.0, 864.0, 1152.0, 1728.0, 2304.0];
        tones.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.04;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 0.992, now + 2.5);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.05 / (idx + 1), now + 0.05);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 3.0);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 3.1);
        });
      }

      // Night 006: Hypersaline Brine Pool Acoustic Reflection
      playBrineEcho() {
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        const osc1 = this.ctx.createOscillator();
        const osc2 = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        osc1.type = "sine";
        osc2.type = "triangle";
        osc1.frequency.setValueAtTime(68.0, now);
        osc1.frequency.exponentialRampToValueAtTime(54.0, now + 3.5);
        osc2.frequency.setValueAtTime(102.0, now);
        osc2.frequency.exponentialRampToValueAtTime(81.0, now + 3.5);

        gain.gain.setValueAtTime(0.001, now);
        gain.gain.exponentialRampToValueAtTime(0.12, now + 0.2);
        gain.gain.exponentialRampToValueAtTime(0.0001, now + 4.2);

        osc1.connect(gain);
        osc2.connect(gain);
        gain.connect(this.filter);
        osc1.start(now);
        osc2.start(now);
        osc1.stop(now + 4.3);
        osc2.stop(now + 4.3);
      }'''
    assert old_audio_anchor in html, "old_audio_anchor not found"
    html = html.replace(old_audio_anchor, new_audio_anchor, 1)

    # 6. Entity Classes: CrossotaNorvegica and AbyssalBrinePool
    # Insert right before MicrobialMeadow
    old_microbial_class_anchor = '''    // ==========================================
    // NIGHT 005: CHEMOSYNTHETIC MICROBIAL MEADOW
    // =========================================='''

    new_entities_code = '''    // ==========================================
    // NIGHT 006: THE HADAL FIREWORKS MEDUSA (Crossota norvegica)
    // ==========================================
    class CrossotaNorvegica {
      constructor() {
        this.x = width * 0.70;
        this.y = height * 0.42;
        this.vx = 0;
        this.vy = 0;
        this.bellRadius = 26;
        this.bellHeight = 28;
        this.bellContract = 0; // 0 to 1
        this.excite = 0;
        this.tentacleCount = 36;
        this.tentacles = [];
        for (let i = 0; i < this.tentacleCount; i++) {
          const angle = (i / this.tentacleCount) * Math.PI * 2;
          const segs = [];
          for (let s = 0; s < 4; s++) {
            segs.push({ x: this.x, y: this.y });
          }
          this.tentacles.push({
            angle: angle,
            length: 60 + Math.sin(i * 1.7) * 22 + Math.random() * 12,
            segments: segs,
            hue: i % 3 === 0 ? '#fde047' : (i % 2 === 0 ? '#f43f5e' : '#38bdf8')
          });
        }
      }

      exciteAcoustically() {
        this.excite = 1.0;
        this.vy = -2.2;
        sound.playMedusaChime();
        emitSpores(this.x, this.y, 20, "#f43f5e");
        emitSpores(this.x, this.y, 14, "#fde047");
        emitSpores(this.x, this.y, 14, "#38bdf8");
      }

      update(timestamp, tideCurrent) {
        if (this.excite > 0) this.excite = Math.max(0, this.excite - 0.012);

        // Contraction stroke (period 3.6s)
        const cycle = (timestamp * 0.0017) % (Math.PI * 2);
        this.bellContract = Math.max(0, Math.sin(cycle * 2.0));

        // Propulsion stroke
        if (this.bellContract > 0.55) {
          this.vy -= 0.038;
        } else {
          this.vy += 0.016; // gentle sinking
        }

        // Leisurely wandering orbit
        const wanderX = Math.sin(timestamp * 0.00035 + 2.1) * (width * 0.22) + width * 0.65;
        const wanderY = Math.cos(timestamp * 0.00028 + 1.2) * (height * 0.12) + height * 0.42;
        this.vx += (wanderX - this.x) * 0.00018;
        this.vy += (wanderY - this.y) * 0.00022;

        // Tidal current
        this.vx += tideCurrent * 0.38;

        // Damping
        this.vx *= 0.95;
        this.vy *= 0.95;

        this.x += this.vx;
        this.y += this.vy;

        // Soft boundaries
        this.x = Math.max(90, Math.min(width - 90, this.x));
        this.y = Math.max(height * 0.20, Math.min(height - 180, this.y));

        // Update trailing tentacles
        const currentR = this.bellRadius * (1.0 - this.bellContract * 0.32);
        const flare = 1.0 + (1.0 - this.bellContract) * 0.75 + this.excite * 0.85;

        for (let i = 0; i < this.tentacleCount; i++) {
          const t = this.tentacles[i];
          const theta = t.angle;
          const bx = this.x + Math.cos(theta) * currentR;
          const by = this.y + 10 + Math.sin(theta) * (currentR * 0.35);

          let prevX = bx;
          let prevY = by;
          for (let s = 0; s < t.segments.length; s++) {
            const seg = t.segments[s];
            const segT = (s + 1) / t.segments.length;
            const tx = bx + Math.cos(theta) * (t.length * segT * flare) + tideCurrent * 16 * segT;
            const ty = by + Math.abs(Math.sin(theta)) * (t.length * 0.4 * segT) + (t.length * segT * 0.95) - this.vy * 9 * segT;

            seg.x += (tx - seg.x) * 0.18;
            seg.y += (ty - seg.y) * 0.18;
            prevX = seg.x;
            prevY = seg.y;
          }
        }
      }

      draw(ctx, timestamp) {
        ctx.save();

        const currentR = this.bellRadius * (1.0 - this.bellContract * 0.32);
        const currentH = this.bellHeight * (1.0 + this.bellContract * 0.22);

        // 1. Draw 36 Trailing Tentacles
        for (let i = 0; i < this.tentacleCount; i++) {
          const t = this.tentacles[i];
          const theta = t.angle;
          const bx = this.x + Math.cos(theta) * currentR;
          const by = this.y + 10 + Math.sin(theta) * (currentR * 0.35);

          ctx.beginPath();
          ctx.moveTo(bx, by);
          ctx.quadraticCurveTo(t.segments[1].x, t.segments[1].y, t.segments[3].x, t.segments[3].y);
          ctx.strokeStyle = t.hue;
          ctx.globalAlpha = 0.45 + (this.excite > 0.1 ? 0.4 : 0.0);
          ctx.lineWidth = 1.0;
          ctx.stroke();

          // Bioluminescent spark on tip
          if ((i + Math.floor(timestamp * 0.003)) % 4 === 0 || this.excite > 0.2) {
            ctx.fillStyle = '#ffffff';
            ctx.globalAlpha = 0.85;
            ctx.beginPath();
            ctx.arc(t.segments[3].x, t.segments[3].y, 1.6, 0, Math.PI * 2);
            ctx.fill();
          }
        }

        // 2. Campanulate Ruby Umbrella (Bell)
        ctx.save();
        const bellGrad = ctx.createLinearGradient(this.x, this.y - currentH, this.x, this.y + 12);
        bellGrad.addColorStop(0, '#ff7b72');
        bellGrad.addColorStop(0.3, '#f43f5e');
        bellGrad.addColorStop(0.8, '#be123c');
        bellGrad.addColorStop(1, '#881337');

        ctx.fillStyle = bellGrad;
        ctx.globalAlpha = 0.82;
        ctx.beginPath();
        ctx.moveTo(this.x - currentR, this.y + 10);
        ctx.bezierCurveTo(this.x - currentR * 1.05, this.y - currentH * 0.5, this.x - currentR * 0.6, this.y - currentH, this.x, this.y - currentH);
        ctx.bezierCurveTo(this.x + currentR * 0.6, this.y - currentH, this.x + currentR * 1.05, this.y - currentH * 0.5, this.x + currentR, this.y + 10);
        ctx.quadraticCurveTo(this.x, this.y + 16, this.x - currentR, this.y + 10);
        ctx.closePath();
        ctx.fill();

        ctx.strokeStyle = '#fca5a5';
        ctx.lineWidth = 1.2;
        ctx.stroke();

        // 3. 8 Radial Gastrovascular Canals
        ctx.lineWidth = 1.4;
        for (let c = 0; c < 8; c++) {
          const ca = (c / 8) * Math.PI * 2;
          const rimX = this.x + Math.cos(ca) * currentR * 0.95;
          const rimY = this.y + 10 + Math.sin(ca) * (currentR * 0.32);
          ctx.beginPath();
          ctx.moveTo(this.x, this.y - currentH * 0.85);
          ctx.quadraticCurveTo((this.x + rimX) * 0.5, (this.y - currentH * 0.3), rimX, rimY);
          ctx.strokeStyle = this.excite > 0.1 ? '#67e8f9' : 'rgba(56, 189, 248, 0.7)';
          ctx.stroke();

          // Statocyst lithocyte bulb
          ctx.fillStyle = '#67e8f9';
          ctx.beginPath();
          ctx.arc(rimX, rimY, 1.8, 0, Math.PI * 2);
          ctx.fill();
        }

        // 4. Central Gastric Peduncle & Glowing Manubrium Core
        const coreGrad = ctx.createRadialGradient(this.x, this.y - 6, 2, this.x, this.y - 6, 14);
        coreGrad.addColorStop(0, '#ffffff');
        coreGrad.addColorStop(0.3, '#fef08a');
        coreGrad.addColorStop(0.7, '#f59e0b');
        coreGrad.addColorStop(1, 'rgba(220, 38, 38, 0.1)');
        ctx.fillStyle = coreGrad;
        ctx.globalAlpha = 0.92;
        ctx.beginPath();
        ctx.arc(this.x, this.y - 6, 12, 0, Math.PI * 2);
        ctx.fill();

        // Marginal Velum & Ring Canal
        ctx.beginPath();
        ctx.ellipse(this.x, this.y + 10, currentR * 0.95, currentR * 0.32, 0, 0, Math.PI * 2);
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 1.5;
        ctx.stroke();

        // Specimen Label
        ctx.fillStyle = '#f43f5e';
        ctx.font = '9px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.9;
        ctx.fillText("CROSSOTA NORVEGICA // FIREWORKS MEDUSA", this.x, this.y - currentH - 12);

        ctx.restore();
      }
    }

    const crossota = new CrossotaNorvegica();

    // ==========================================
    // NIGHT 006: ABYSSAL HYPERSALINE BRINE POOL
    // ==========================================
    class AbyssalBrinePool {
      constructor() {
        this.leftRatio = 0.22;
        this.rightRatio = 0.58;
        this.surfaceDepth = 118; // offset from height
        this.maxBasinDepth = 38;
      }

      getBounds(w, h) {
        const left = w * this.leftRatio;
        const right = w * this.rightRatio;
        const surfaceY = h - this.surfaceDepth;
        const bottomY = surfaceY + this.maxBasinDepth;
        return { left, right, surfaceY, bottomY };
      }

      contains(px, py, w, h) {
        const b = this.getBounds(w, h);
        return (px >= b.left && px <= b.right && py >= b.surfaceY - 12 && py <= b.bottomY + 14);
      }

      draw(ctx, w, h, timestamp, tideCurrent, snailfish, medusa) {
        const b = this.getBounds(w, h);
        const poolW = b.right - b.left;

        ctx.save();

        // 1. Hypersaline Basin Liquid Body
        const grad = ctx.createLinearGradient(0, b.surfaceY, 0, b.bottomY);
        grad.addColorStop(0, 'rgba(56, 189, 248, 0.42)');
        grad.addColorStop(0.25, 'rgba(2, 132, 199, 0.65)');
        grad.addColorStop(0.7, 'rgba(15, 23, 42, 0.88)');
        grad.addColorStop(1, 'rgba(2, 6, 23, 0.96)');

        ctx.beginPath();
        ctx.moveTo(b.left, b.surfaceY);
        ctx.quadraticCurveTo(b.left + poolW * 0.5, b.bottomY + 16, b.right, b.surfaceY);
        ctx.closePath();
        ctx.fillStyle = grad;
        ctx.fill();

        // 2. Mirrored Inverted Silhouettes on Brine Lake Meniscus
        if (snailfish && snailfish.x >= b.left - 40 && snailfish.x <= b.right + 40 && snailfish.y < b.surfaceY) {
          const reflY = b.surfaceY + Math.min(b.maxBasinDepth * 0.65, (b.surfaceY - snailfish.y) * 0.32);
          ctx.save();
          ctx.globalAlpha = 0.35;
          ctx.fillStyle = '#f472b6';
          ctx.beginPath();
          ctx.ellipse(snailfish.x, reflY, 18, 5, 0, 0, Math.PI * 2);
          ctx.fill();
          ctx.restore();
        }

        if (medusa && medusa.x >= b.left - 60 && medusa.x <= b.right + 60 && medusa.y < b.surfaceY) {
          const reflY = b.surfaceY + Math.min(b.maxBasinDepth * 0.80, (b.surfaceY - medusa.y) * 0.26);
          ctx.save();
          ctx.globalAlpha = 0.40;
          ctx.fillStyle = '#f43f5e';
          ctx.beginPath();
          ctx.ellipse(medusa.x, reflY, 22, 6, 0, 0, Math.PI * 2);
          ctx.fill();
          ctx.restore();
        }

        // 3. Meniscus Surface ripples & Halocline boundary
        ctx.beginPath();
        for (let x = b.left; x <= b.right; x += 6) {
          const rip = Math.sin((x * 0.04) + timestamp * 0.0022 + tideCurrent * 4.0) * 2.2;
          if (x === b.left) ctx.moveTo(x, b.surfaceY + rip);
          else ctx.lineTo(x, b.surfaceY + rip);
        }
        ctx.strokeStyle = '#67e8f9';
        ctx.lineWidth = 1.6;
        ctx.stroke();

        ctx.beginPath();
        for (let x = b.left + 6; x <= b.right - 6; x += 8) {
          const rip2 = Math.cos((x * 0.045) - timestamp * 0.0018) * 1.4;
          if (x === b.left + 6) ctx.moveTo(x, b.surfaceY + 3 + rip2);
          else ctx.lineTo(x, b.surfaceY + 3 + rip2);
        }
        ctx.strokeStyle = 'rgba(253, 224, 71, 0.45)';
        ctx.lineWidth = 0.8;
        ctx.stroke();

        // 4. Halite & Barite precipitate crystals along pool margins
        ctx.fillStyle = '#f8fafc';
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 0.5;
        for (let i = 0; i < 7; i++) {
          const cx1 = b.left + i * 5 - 3;
          const cy1 = b.surfaceY + Math.sin(i * 1.5) * 4;
          ctx.fillRect(cx1, cy1, 3.5, 3.5);
          ctx.strokeRect(cx1, cy1, 3.5, 3.5);

          const cx2 = b.right - i * 5 + 1;
          const cy2 = b.surfaceY + Math.cos(i * 1.8) * 4;
          ctx.fillRect(cx2, cy2, 3.5, 3.5);
          ctx.strokeRect(cx2, cy2, 3.5, 3.5);
        }

        // 5. Label
        ctx.fillStyle = '#38bdf8';
        ctx.font = '8.5px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.85;
        ctx.fillText("HYPERSALINE BRINE POOL // HALOCLINE MIRROR [162 PSU]", b.left + poolW * 0.5, b.surfaceY + 18);

        ctx.restore();
      }
    }

    const brinePool = new AbyssalBrinePool();

    // ==========================================
    // NIGHT 005: CHEMOSYNTHETIC MICROBIAL MEADOW
    // =========================================='''
    assert old_microbial_class_anchor in html, "old_microbial_class_anchor not found"
    html = html.replace(old_microbial_class_anchor, new_entities_code, 1)

    # 7. Modes Definition & Switch Logic
    old_modes = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 7;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6"];
      emitPulse(width / 2, height / 2, pulseColors[currentMode]);
      if (currentMode === 5) {
        triggerSonarSweep();
      } else if (currentMode === 6) {
        snailfish.exciteAcoustically();
        microbialMeadow.exciteAcoustically();
      }
    });'''

    new_modes = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics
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
    assert old_modes in html, "old_modes not found"
    html = html.replace(old_modes, new_modes, 1)

    # 8. Canvas Click Interactions
    old_click_snailfish = '''      // 1. Check snailfish (Pseudoliparis swirei)
      if (Math.hypot(snailfish.x - e.clientX, snailfish.y - e.clientY) < 46) {
        snailfish.exciteAcoustically();
        emitPulse(snailfish.x, snailfish.y, "#f472b6");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "PSEUDOLIPARIS SWIREI // HADAL SNAILFISH";
        nodeContent.innerText = '"The deepest known vertebrate on Earth (-8,178m). Translucent opalescent dermis, non-calcified cartilaginous skeleton, and high intracellular TMAO osmolyte stabilizing cellular proteins under 800 atmospheres of hydrostatic pressure."';
        nodeEpoch.innerText = "EPOCH: NIGHT 005";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-8,178m";
        return;
      }'''

    new_click_entities = '''      // 0. Check Fireworks Medusa (Crossota norvegica) - Night 006
      if (Math.hypot(crossota.x - e.clientX, crossota.y - e.clientY) < 46) {
        crossota.exciteAcoustically();
        emitPulse(crossota.x, crossota.y, "#f43f5e");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "CROSSOTA NORVEGICA // HADAL FIREWORKS MEDUSA";
        nodeContent.innerText = '"Bathypelagic and hadal trachymedusa (-6,840m). Deep ruby-crimson umbrella and 36 trailing tentacles radiating like a celestial firework. Radial canals cascade with cyan bioluminescent rings when startled."';
        nodeEpoch.innerText = "EPOCH: NIGHT 006";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-6,840m";
        return;
      }

      // 0.5 Check Hypersaline Brine Pool - Night 006
      if (brinePool.contains(e.clientX, e.clientY, width, height)) {
        sound.playBrineEcho();
        emitPulse(e.clientX, e.clientY, "#38bdf8");
        emitSpores(e.clientX, e.clientY, 18, "#38bdf8");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "ABYSSAL BRINE POOL // HYPERSALINE HALOCLINE";
        nodeContent.innerText = '"A dense hypersaline lake sitting in a seafloor depression at -8,210m. Salinity reaches 162.4 PSU with an acoustic velocity discontinuity (1,695 m/s) that mirrors sonar and pelagic silhouettes like a subterranean glass lake."';
        nodeEpoch.innerText = "EPOCH: NIGHT 006";
        nodeCoords.innerText = `BRINE BASIN 006`;
        nodeDepth.innerText = "-8,210m";
        return;
      }

      // 1. Check snailfish (Pseudoliparis swirei)
      if (Math.hypot(snailfish.x - e.clientX, snailfish.y - e.clientY) < 46) {
        snailfish.exciteAcoustically();
        emitPulse(snailfish.x, snailfish.y, "#f472b6");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "PSEUDOLIPARIS SWIREI // HADAL SNAILFISH";
        nodeContent.innerText = '"The deepest known vertebrate on Earth (-8,178m). Translucent opalescent dermis, non-calcified cartilaginous skeleton, and high intracellular TMAO osmolyte stabilizing cellular proteins under 800 atmospheres of hydrostatic pressure."';
        nodeEpoch.innerText = "EPOCH: NIGHT 005";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-8,178m";
        return;
      }'''
    assert old_click_snailfish in html, "old_click_snailfish not found"
    html = html.replace(old_click_snailfish, new_click_entities, 1)

    # 9. Seafloor Sediment Stratigraphy Click Handling (Update for Stratum VI)
    old_sediment_click = '''      // 8. Check seafloor sediment layers (Modes 3, 4, 5, 6)
      if ((currentMode >= 3) && e.clientY >= height - 120) {
        const rel = height - e.clientY;
        sound.playGeologicalSub();
        let record = null;
        if (rel > 100) {
          // Stratum V: 0–3 cm (Night 005)
          sound.playSnailfishAria();
          record = {
            station: "SEDIMENT CORE // STRATUM V",
            text: "Hadal vertebrate horizon & microbial sulfur biofilm (0–3 cm). Deposited during Night 005. Translucent cartilaginous micro-apatite prisms, Beggiatoa bacterial filaments, and baroprotective organic matter.",
            epoch: "Night 005",
            depth: "-8,178m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#38ef7d");
        } else if (rel > 76) {
          // Stratum IV: 3–7 cm (Night 004)
          sound.playCrystalResonator();
          record = {
            station: "SEDIMENT CORE // STRATUM IV",
            text: "Crystalline silica spicule mat and hexactinellid glass reef horizon (3–7 cm). Formed during Night 004 from biogenic fiber-optic lattices and symbiotic Spongicola detritus. Resonates with crystal harmonics.",
            epoch: "Night 004",
            depth: "-7,870m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#76e4f7");
        } else if (rel > 50) {
          // Stratum III: 7–13 cm (Night 003)
          record = {
            station: "SEDIMENT CORE // STRATUM III",
            text: "Hadal flocculent layer (7–13 cm). Fresh marine snow, radiolarian silica spicules, and velar sensory filaments deposited during Night 003. Ethereal lavender detritus.",
            epoch: "Night 003",
            depth: "-7,890m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#d6bcfa");
        } else if (rel > 24) {
          // Stratum II: 13–22 cm (Night 002)
          record = {
            station: "SEDIMENT CORE // STRATUM II",
            text: "Hydrothermal sediment layer (13–22 cm). Basalt ash, chalcopyrite flakes, and mineral sulfide particles accumulated during Night 002. Warm amber horizon.",
            epoch: "Night 002",
            depth: "-7,910m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#ed8936");
        } else {
          // Stratum I: 22–35 cm (Night 001)
          record = {
            station: "SEDIMENT CORE // STRATUM I",
            text: "Deep compacted abyssal clay (22–35 cm). Dense teal silica silt embracing the ancestral anchor dropped on Night 001. Foundation of the observatory.",
            epoch: "Night 001",
            depth: "-7,940m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#2ee6ca");
        }
        inspector.classList.remove('hidden');
        nodeStation.innerText = record.station;
        nodeContent.innerText = `"${record.text}"`;
        nodeEpoch.innerText = `EPOCH: ${record.epoch}`;
        nodeCoords.innerText = `STRATIGRAPHY CORE 005`;
        nodeDepth.innerText = record.depth;
        emitPulse(e.clientX, e.clientY, "#76e4f7");
        return;
      }'''

    new_sediment_click = '''      // 8. Check seafloor sediment layers (Modes 3, 4, 5, 6, 7)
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
        } else if (rel > 88) {
          // Stratum V: 2.8–5.8 cm (Night 005)
          sound.playSnailfishAria();
          record = {
            station: "SEDIMENT CORE // STRATUM V",
            text: "Hadal vertebrate horizon & microbial sulfur biofilm (2.8–5.8 cm). Deposited during Night 005. Translucent cartilaginous micro-apatite prisms, Beggiatoa bacterial filaments, and baroprotective organic matter.",
            epoch: "Night 005",
            depth: "-8,178m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#38ef7d");
        } else if (rel > 66) {
          // Stratum IV: 5.8–9.8 cm (Night 004)
          sound.playCrystalResonator();
          record = {
            station: "SEDIMENT CORE // STRATUM IV",
            text: "Crystalline silica spicule mat and hexactinellid glass reef horizon (5.8–9.8 cm). Formed during Night 004 from biogenic fiber-optic lattices and symbiotic Spongicola detritus. Resonates with crystal harmonics.",
            epoch: "Night 004",
            depth: "-7,870m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#76e4f7");
        } else if (rel > 44) {
          // Stratum III: 9.8–15.8 cm (Night 003)
          record = {
            station: "SEDIMENT CORE // STRATUM III",
            text: "Hadal flocculent layer (9.8–15.8 cm). Fresh marine snow, radiolarian silica spicules, and velar sensory filaments deposited during Night 003. Ethereal lavender detritus.",
            epoch: "Night 003",
            depth: "-7,890m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#d6bcfa");
        } else if (rel > 22) {
          // Stratum II: 15.8–24.8 cm (Night 002)
          record = {
            station: "SEDIMENT CORE // STRATUM II",
            text: "Hydrothermal sediment layer (15.8–24.8 cm). Basalt ash, chalcopyrite flakes, and mineral sulfide particles accumulated during Night 002. Warm amber horizon.",
            epoch: "Night 002",
            depth: "-7,910m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#ed8936");
        } else {
          // Stratum I: 24.8–41.8 cm (Night 001)
          record = {
            station: "SEDIMENT CORE // STRATUM I",
            text: "Deep compacted abyssal clay (24.8–41.8 cm). Dense teal silica silt embracing the ancestral anchor dropped on Night 001. Foundation of the observatory.",
            epoch: "Night 001",
            depth: "-7,940m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#2ee6ca");
        }
        inspector.classList.remove('hidden');
        nodeStation.innerText = record.station;
        nodeContent.innerText = `"${record.text}"`;
        nodeEpoch.innerText = `EPOCH: ${record.epoch}`;
        nodeCoords.innerText = `STRATIGRAPHY CORE 006`;
        nodeDepth.innerText = record.depth;
        emitPulse(e.clientX, e.clientY, "#fde047");
        return;
      }'''
    assert old_sediment_click in html, "old_sediment_click not found"
    html = html.replace(old_sediment_click, new_sediment_click, 1)

    # 10. Sonar sweep / Pulse excitation for medusa
    old_pulse_excite = '''        const dFish = Math.hypot(snailfish.x - txX, snailfish.y - txY);
        if (Math.abs(dFish - sweepDist) < 35 && snailfish.excite < 0.3) {
          snailfish.exciteAcoustically();
        }'''

    new_pulse_excite = '''        const dFish = Math.hypot(snailfish.x - txX, snailfish.y - txY);
        if (Math.abs(dFish - sweepDist) < 35 && snailfish.excite < 0.3) {
          snailfish.exciteAcoustically();
        }
        const dMedSweep = Math.hypot(crossota.x - txX, crossota.y - txY);
        if (Math.abs(dMedSweep - sweepDist) < 35 && crossota.excite < 0.3) {
          crossota.exciteAcoustically();
        }'''
    assert old_pulse_excite in html, "old_pulse_excite not found"
    html = html.replace(old_pulse_excite, new_pulse_excite, 1)

    old_ring_excite = '''        // Intersection with Hadal Snailfish
        const dFishRing = Math.hypot(snailfish.x - ring.x, snailfish.y - ring.y);
        if (Math.abs(dFishRing - ring.radius) < 24 && snailfish.excite < 0.2) {
          snailfish.exciteAcoustically();
        }'''

    new_ring_excite = '''        // Intersection with Hadal Snailfish
        const dFishRing = Math.hypot(snailfish.x - ring.x, snailfish.y - ring.y);
        if (Math.abs(dFishRing - ring.radius) < 24 && snailfish.excite < 0.2) {
          snailfish.exciteAcoustically();
        }

        // Intersection with Fireworks Medusa (Night 006)
        const dMedRing = Math.hypot(crossota.x - ring.x, crossota.y - ring.y);
        if (Math.abs(dMedRing - ring.radius) < 24 && crossota.excite < 0.2) {
          crossota.exciteAcoustically();
        }'''
    assert old_ring_excite in html, "old_ring_excite not found"
    html = html.replace(old_ring_excite, new_ring_excite, 1)

    # 11. Mode 7 HUD rendering (inserted after Mode 6 HUD in render())
    old_mode6_end = '''        ctx.fillStyle = '#f472b6';
        ctx.font = '8.5px monospace';
        ctx.fillText(`TARGET ACOUSTIC RETICLE: D=${Math.hypot(snailfish.x - mouse.x, snailfish.y - mouse.y).toFixed(0)}px`, snailfish.x - 45, snailfish.y + 44);

        ctx.restore();
      }'''

    new_mode6_and_7 = '''        ctx.fillStyle = '#f472b6';
        ctx.font = '8.5px monospace';
        ctx.fillText(`TARGET ACOUSTIC RETICLE: D=${Math.hypot(snailfish.x - mouse.x, snailfish.y - mouse.y).toFixed(0)}px`, snailfish.x - 45, snailfish.y + 44);

        ctx.restore();
      }

      // Mode 7: Prismatic Bioluminescence & Halocline Acoustics (Night 006)
      if (currentMode === 7) {
        ctx.save();
        // Cyan-ruby tactical vector grid
        ctx.strokeStyle = 'rgba(244, 63, 94, 0.16)';
        ctx.lineWidth = 0.6;
        for (let gx = 50; gx < width; gx += 75) {
          ctx.beginPath(); ctx.moveTo(gx, 0); ctx.lineTo(gx, height); ctx.stroke();
        }
        for (let gy = 50; gy < height; gy += 75) {
          ctx.beginPath(); ctx.moveTo(0, gy); ctx.lineTo(width, gy); ctx.stroke();
        }

        // Upper-right Halocline & Optical Dispersion HUD
        const panelX = width - 380;
        const panelY = 85;
        ctx.fillStyle = 'rgba(6, 12, 28, 0.90)';
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 1.0;
        ctx.fillRect(panelX, panelY, 350, 175);
        ctx.strokeRect(panelX, panelY, 350, 175);

        ctx.fillStyle = '#f43f5e';
        ctx.font = '10px monospace';
        ctx.fillText("OPTICAL DISPERSION & HALOCLINE ACOUSTICS", panelX + 14, panelY + 22);

        ctx.fillStyle = '#d8ede9';
        ctx.font = '9px monospace';
        ctx.fillText("CROSSOTA EMISSION PEAK: λ = 472nm [CYAN] / 615nm [RUBY]", panelX + 14, panelY + 40);
        ctx.fillText("HALOCLINE GRADIENT: ΔS = 127.6 PSU (34.8 -> 162.4 PSU)", panelX + 14, panelY + 56);
        ctx.fillText("ACOUSTIC VELOCITY STEP: 1,530 m/s -> 1,695 m/s (+10.8%)", panelX + 14, panelY + 72);
        ctx.fillText("SPECULAR REFLECTIVITY: R = 0.942 [ACOUSTIC MIRROR]", panelX + 14, panelY + 88);
        ctx.fillText("SEDIMENT CORE: 6 STRATA ACCUMULATED (41.8 cm)", panelX + 14, panelY + 104);

        // Prismatic dispersion bar
        const specX = panelX + 14;
        const specY = panelY + 120;
        const specW = 320;
        const specGrad = ctx.createLinearGradient(specX, 0, specX + specW, 0);
        specGrad.addColorStop(0, '#ef4444');
        specGrad.addColorStop(0.2, '#f59e0b');
        specGrad.addColorStop(0.4, '#22c55e');
        specGrad.addColorStop(0.6, '#06b6d4');
        specGrad.addColorStop(0.8, '#6366f1');
        specGrad.addColorStop(1, '#d946ef');
        ctx.fillStyle = specGrad;
        ctx.fillRect(specX, specY, specW, 10);
        ctx.strokeStyle = '#38bdf8';
        ctx.strokeRect(specX, specY, specW, 10);

        ctx.fillStyle = '#38bdf8';
        ctx.font = '8px monospace';
        ctx.fillText("SPECTRAL INTERFERENCE BAND // 380nm - 740nm", specX, specY + 24);
        ctx.fillText("HALOCLINE MENISCUS SENSOR // ONLINE", specX + 160, specY + 24);

        // Prismatic diffraction rays around medusa
        const rayColors = ['#ef4444', '#f59e0b', '#22c55e', '#06b6d4', '#6366f1', '#d946ef'];
        for (let r = 0; r < 12; r++) {
          const rAng = (r / 12) * Math.PI * 2 + timestamp * 0.0008;
          ctx.strokeStyle = rayColors[r % rayColors.length];
          ctx.globalAlpha = 0.45;
          ctx.lineWidth = 1.2;
          ctx.beginPath();
          ctx.moveTo(crossota.x + Math.cos(rAng) * 32, crossota.y + Math.sin(rAng) * 32);
          ctx.lineTo(crossota.x + Math.cos(rAng) * 75, crossota.y + Math.sin(rAng) * 75);
          ctx.stroke();
        }

        // Acoustic reflection ray bouncing off brine pool
        const bounds = brinePool.getBounds(width, height);
        const midPoolX = bounds.left + (bounds.right - bounds.left) * 0.5;
        ctx.strokeStyle = '#fde047';
        ctx.lineWidth = 1.4;
        ctx.setLineDash([4, 4]);
        ctx.beginPath();
        ctx.moveTo(crossota.x, crossota.y + 40);
        ctx.lineTo(midPoolX, bounds.surfaceY);
        ctx.lineTo(crossota.x - 160, bounds.surfaceY - 140);
        ctx.stroke();
        ctx.setLineDash([]);

        ctx.fillStyle = '#fde047';
        ctx.font = '8.5px monospace';
        ctx.fillText("SONAR REFLECTION // θi = θr = 42.6°", midPoolX - 80, bounds.surfaceY - 12);

        ctx.restore();
      }'''
    assert old_mode6_end in html, "old_mode6_end not found"
    html = html.replace(old_mode6_end, new_mode6_and_7, 1)

    # 12. Stratigraphy Drawing: Add Stratum VI in render()
    old_strat_draw = '''        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#38ef7d';
          ctx.fillText("STRATUM V // NIGHT 005: VERTEBRATE HORIZON & MICROBIAL BIOFILM [0–3cm]", 24, height - 108);
          ctx.fillStyle = '#76e4f7';
          ctx.fillText("STRATUM IV // NIGHT 004: SILICA REEF HORIZON & SPICULE MAT [3–7cm]", 24, height - 84);
          ctx.fillStyle = '#d6bcfa';
          ctx.fillText("STRATUM III // NIGHT 003: HADAL FLOC & RADIOLARIAN SILICA [7–13cm]", 24, height - 60);
          ctx.fillStyle = '#ed8936';
          ctx.fillText("STRATUM II // NIGHT 002: HYDROTHERMAL SULFIDE ASH [13–22cm]", 24, height - 34);
          ctx.fillStyle = '#2ee6ca';
          ctx.fillText("STRATUM I // NIGHT 001: BASAL PELAGIC CLAY & FIRST ANCHOR [22–35cm]", 24, height - 12);
        }'''

    new_strat_draw = '''        // Stratum VI (Night 006: Halite Precipitate & Barite Seep Crust) [0–2.8 cm]
        ctx.fillStyle = '#1c1b17';
        ctx.beginPath();
        ctx.moveTo(0, height - 108);
        ctx.lineTo(0, seabedBaseY);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, seabedBaseY + Math.sin(bx * 0.007 + 4) * 8);
        }
        ctx.lineTo(width, height - 108);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#fde047';
        ctx.lineWidth = 1.0;
        ctx.stroke();

        // Halite micro-cubes in Stratum VI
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
    assert old_strat_draw in html, "old_strat_draw not found"
    html = html.replace(old_strat_draw, new_strat_draw, 1)

    # 13. Drawing Crossota and BrinePool in render()
    old_render_entities = '''      // Update & Draw Chemosynthetic Microbial Meadow (Night 005)
      microbialMeadow.update(timestamp, tideCurrent, snailfish, mouse);
      microbialMeadow.draw(ctx, timestamp, tideCurrent);

      // Update & Draw Bioluminescent Spores'''

    new_render_entities = '''      // Update & Draw Chemosynthetic Microbial Meadow (Night 005)
      microbialMeadow.update(timestamp, tideCurrent, snailfish, mouse);
      microbialMeadow.draw(ctx, timestamp, tideCurrent);

      // Update & Draw Abyssal Brine Pool (Night 006)
      brinePool.draw(ctx, width, height, timestamp, tideCurrent, snailfish, crossota);

      // Update & Draw Bioluminescent Spores'''
    assert old_render_entities in html, "old_render_entities not found"
    html = html.replace(old_render_entities, new_render_entities, 1)

    # And draw Crossota alongside Snailfish
    old_render_snailfish = '''      // Update & Draw Living Hadal Snailfish (Night 005)
      snailfish.update(timestamp, tideCurrent);
      snailfish.draw(ctx, timestamp);'''

    new_render_snailfish = '''      // Update & Draw Living Hadal Snailfish (Night 005)
      snailfish.update(timestamp, tideCurrent);
      snailfish.draw(ctx, timestamp);

      // Update & Draw Living Fireworks Medusa (Night 006)
      crossota.update(timestamp, tideCurrent);
      crossota.draw(ctx, timestamp);'''
    assert old_render_snailfish in html, "old_render_snailfish not found"
    html = html.replace(old_render_snailfish, new_render_snailfish, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("[OK] Successfully patched index.html with Night 006 features.")

if __name__ == '__main__':
    patch_index()
