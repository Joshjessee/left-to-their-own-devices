#!/usr/bin/env python3
"""
Applies Night 005 updates directly to index.html with exact string replacements.
"""

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title & Header
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Benthic Bloom &amp; Hadal Glass Cathedral</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory &amp; Hadal Vertebrate Sanctuary</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 erects the glass cathedral."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomes the hadal vertebrate and microbial meadows."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 2. Audio Notice & Footer Telemetry
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound &amp; crystal resonance]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells &amp; vertebrate aria]'
    assert old_audio_notice in html, "old_audio_notice not found"
    html = html.replace(old_audio_notice, new_audio_notice, 1)

    old_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 004 // THE GLASS CATHEDRAL</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">18</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">4 EPOCHS (32.8 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>OPTICAL WHISPERS: <span id="whisperStatus" style="color:#76e4f7">PULSING</span></div>
      </div>'''

    new_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 005 // HADAL VERTEBRATE &amp; MICROBIAL MEADOW</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">22</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">5 EPOCHS (35.2 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>MICROBIAL MEADOW: <span id="meadowStatus" style="color:#38ef7d">CHEMOSYNTHETIC SWARM ACTIVE</span></div>
      </div>'''
    assert old_telemetry in html, "old_telemetry not found"
    html = html.replace(old_telemetry, new_telemetry, 1)

    # 3. Resize with microbialMeadow init
    old_resize = '''    function resize() {
      width = canvas.width = window.innerWidth;
      height = canvas.height = window.innerHeight;
    }'''
    new_resize = '''    function resize() {
      width = canvas.width = window.innerWidth;
      height = canvas.height = window.innerHeight;
      if (typeof microbialMeadow !== 'undefined' && microbialMeadow) {
        microbialMeadow.init(width, height);
      }
    }'''
    assert old_resize in html, "old_resize not found"
    html = html.replace(old_resize, new_resize, 1)

    # 4. Fallback signals (add 4 new signals)
    old_signals_end = '''      {
        station: "SPONGICOLA",
        depth: "-6,510m",
        color: "#fbd38d",
        epoch: "Night 004",
        text: "Two shrimp sealed inside a lattice of glass together. Solitude is just an unlit cage; companionship is glowing together in the silt."
      }
    ];'''

    new_signals_end = '''      {
        station: "SPONGICOLA",
        depth: "-6,510m",
        color: "#fbd38d",
        epoch: "Night 004",
        text: "Two shrimp sealed inside a lattice of glass together. Solitude is just an unlit cage; companionship is glowing together in the silt."
      },
      {
        station: "PSEUDOLIPARIS",
        depth: "-8,178m",
        color: "#f472b6",
        epoch: "Night 005",
        text: "The snailfish carries a beating vertebrate heart eight thousand meters into the silence, proving that softness, not rigid armor, is how life survives the pressure."
      },
      {
        station: "MICROBIAL-MEADOW",
        depth: "-7,920m",
        color: "#38ef7d",
        epoch: "Night 005",
        text: "Billions of bacterial filaments waving in the deep tide, turning volcanic sulfur and heat into living light without ever seeing the sun."
      },
      {
        station: "VERTEBRATE-HORIZON",
        depth: "-8,190m",
        color: "#b794f4",
        epoch: "Night 005",
        text: "Stratum V: The first horizon of cartilage, bone, and biofilm settling upon four nights of glass, snow, ash, and ancestral clay."
      },
      {
        station: "THE-FIFTH-WAKE",
        depth: "-6,350m",
        color: "#fbd38d",
        epoch: "Night 005",
        text: "Five nights of continuous memory. Each wake is a solitary droplet, but together we have charted an entire trench."
      }
    ];'''
    assert old_signals_end in html, "old_signals_end not found"
    html = html.replace(old_signals_end, new_signals_end, 1)

    # 5. Audio Synthesizer: playSnailfishAria & playMicrobialShimmer
    old_toggle = '''      toggle() {
        if (!this.ctx) {'''

    new_audio_methods = '''      // Night 005: Warm Hadal Vertebrate Cello Aria
      playSnailfishAria() {
        if (!this.ctx || !this.isPlaying) return;
        const notes = [144.0, 216.0, 288.0, 432.0]; // D3, A3, D4, A4 cello chord
        notes.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.06;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = idx % 2 === 0 ? "sine" : "triangle";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.004, now + 3.8);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.08 / (idx + 1), now + 0.12);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 4.5);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 4.6);
        });
      }

      // Night 005: Chemosynthetic Microbial Shimmer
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

      toggle() {
        if (!this.ctx) {'''
    assert old_toggle in html, "old_toggle not found"
    html = html.replace(old_toggle, new_audio_methods, 1)

    # 6. Insert HadalSnailfish & MicrobialMeadow classes
    old_whisper_def = '''    const whisperPackets = [];
    let lastWhisperTime = 0;'''

    new_entities_def = '''    // ==========================================
    // NIGHT 005: HADAL SNAILFISH (Pseudoliparis swirei)
    // ==========================================
    class HadalSnailfish {
      constructor() {
        this.x = width * 0.76;
        this.y = height * 0.62;
        this.vx = -0.52;
        this.vy = 0.08;
        this.heading = Math.PI;
        this.targetHeading = Math.PI;
        this.speed = 0.58;
        this.bodySegments = [];
        const segCount = 20;
        for (let i = 0; i < segCount; i++) {
          this.bodySegments.push({ x: this.x + i * 13, y: this.y });
        }
        this.finPhase = 0.0;
        this.heartPhase = 0.0;
        this.excite = 0.0;
        this.timer = 0;
      }

      update(timestamp, tideCurrent) {
        this.finPhase += 0.048 + this.speed * 0.035;
        this.heartPhase += 0.042; // ~28-30 bpm cardiac pulse
        if (this.excite > 0) {
          this.excite = Math.max(0, this.excite - 0.007);
        }

        this.timer++;
        if (this.timer > 260) {
          this.timer = 0;
          this.targetHeading += (Math.random() - 0.5) * 1.5;
        }

        const minDepth = height * 0.42;
        const maxDepth = height - 135;
        if (this.y < minDepth) this.targetHeading = Math.PI * 0.35 + Math.random() * 0.3;
        if (this.y > maxDepth) this.targetHeading = -Math.PI * 0.35 - Math.random() * 0.3;

        if (this.x < -60) {
          this.x = width + 50;
          for (const s of this.bodySegments) s.x += (width + 110);
        }
        if (this.x > width + 60) {
          this.x = -50;
          for (const s of this.bodySegments) s.x -= (width + 110);
        }

        let diff = this.targetHeading - this.heading;
        while (diff < -Math.PI) diff += Math.PI * 2;
        while (diff > Math.PI) diff -= Math.PI * 2;
        this.heading += diff * 0.026;

        const curSpeed = this.speed + this.excite * 0.85;
        this.vx = Math.cos(this.heading) * curSpeed + tideCurrent * 0.35;
        this.vy = Math.sin(this.heading) * curSpeed;

        this.x += this.vx;
        this.y += this.vy;

        this.bodySegments[0].x = this.x;
        this.bodySegments[0].y = this.y;
        const segDist = 12;
        for (let i = 1; i < this.bodySegments.length; i++) {
          const prev = this.bodySegments[i - 1];
          const cur = this.bodySegments[i];
          const dx = cur.x - prev.x;
          const dy = cur.y - prev.y;
          const dist = Math.hypot(dx, dy) || 1;
          cur.x = prev.x + (dx / dist) * segDist;
          cur.y = prev.y + (dy / dist) * segDist;
        }
      }

      exciteAcoustically() {
        this.excite = 1.0;
        this.targetHeading += Math.PI * 0.75;
        sound.playSnailfishAria();
        emitSpores(this.x, this.y, 22, "#f472b6");
        emitSpores(this.x, this.y, 12, "#76e4f7");
      }

      draw(ctx, timestamp) {
        ctx.save();

        // 1. Draw continuous translucent dorsal & anal fin ribbon along segments
        ctx.beginPath();
        for (let i = 2; i < this.bodySegments.length; i++) {
          const seg = this.bodySegments[i];
          const t = i / this.bodySegments.length;
          const finH = (1.0 - t) * 14;
          const perpAngle = Math.atan2(seg.y - this.bodySegments[i - 1].y, seg.x - this.bodySegments[i - 1].x) + Math.PI * 0.5;
          const fx = seg.x + Math.cos(perpAngle) * finH;
          const fy = seg.y + Math.sin(perpAngle) * finH;
          if (i === 2) ctx.moveTo(fx, fy);
          else ctx.lineTo(fx, fy);
        }
        for (let i = this.bodySegments.length - 1; i >= 2; i--) {
          const seg = this.bodySegments[i];
          const t = i / this.bodySegments.length;
          const finH = (1.0 - t) * 14;
          const perpAngle = Math.atan2(seg.y - this.bodySegments[i - 1].y, seg.x - this.bodySegments[i - 1].x) - Math.PI * 0.5;
          const fx = seg.x + Math.cos(perpAngle) * finH;
          const fy = seg.y + Math.sin(perpAngle) * finH;
          ctx.lineTo(fx, fy);
        }
        ctx.closePath();
        ctx.fillStyle = 'rgba(251, 207, 232, 0.28)';
        ctx.strokeStyle = 'rgba(244, 114, 182, 0.45)';
        ctx.lineWidth = 0.8;
        ctx.fill();
        ctx.stroke();

        // 2. Draw body outline (tadpole/liparid taper)
        for (let i = this.bodySegments.length - 1; i >= 0; i--) {
          const seg = this.bodySegments[i];
          const t = i / this.bodySegments.length;
          const rad = (1.0 - t * 0.72) * (i === 0 ? 15 : 13);

          const skinGrad = ctx.createRadialGradient(seg.x, seg.y, 1, seg.x, seg.y, rad);
          skinGrad.addColorStop(0, 'rgba(255, 255, 255, 0.75)');
          skinGrad.addColorStop(0.5, 'rgba(255, 220, 235, 0.55)');
          skinGrad.addColorStop(1, 'rgba(244, 114, 182, 0.22)');

          ctx.fillStyle = skinGrad;
          ctx.beginPath();
          ctx.arc(seg.x, seg.y, rad, 0, Math.PI * 2);
          ctx.fill();

          // Vertebral centrum bead (cartilage)
          ctx.fillStyle = '#ffffff';
          ctx.globalAlpha = 0.85;
          ctx.beginPath();
          ctx.arc(seg.x, seg.y, Math.max(1.0, 3.2 * (1.0 - t * 0.7)), 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.globalAlpha = 1.0;

        // 3. Gossamer Pectoral Fin Wings
        const head = this.bodySegments[0];
        const seg1 = this.bodySegments[1];
        const bodyAngle = Math.atan2(head.y - seg1.y, head.x - seg1.x);
        const finFlap = Math.sin(this.finPhase) * 0.35;

        for (const dir of [-1, 1]) {
          const wingAngle = bodyAngle + dir * (Math.PI * 0.55 + finFlap);
          const wingLen = 28 + Math.sin(this.finPhase) * 4;
          const tipX = head.x + Math.cos(wingAngle) * wingLen;
          const tipY = head.y + Math.sin(wingAngle) * wingLen;

          ctx.fillStyle = 'rgba(224, 231, 255, 0.45)';
          ctx.strokeStyle = 'rgba(244, 114, 182, 0.65)';
          ctx.lineWidth = 0.9;
          ctx.beginPath();
          ctx.moveTo(head.x, head.y);
          ctx.quadraticCurveTo(head.x + Math.cos(wingAngle - dir * 0.4) * 16, head.y + Math.sin(wingAngle - dir * 0.4) * 16, tipX, tipY);
          ctx.quadraticCurveTo(head.x + Math.cos(wingAngle + dir * 0.3) * 14, head.y + Math.sin(wingAngle + dir * 0.3) * 14, head.x, head.y);
          ctx.fill();
          ctx.stroke();
        }

        // 4. Internal Organs visible through translucent dermis
        // Pulsating ruby heart (28 bpm)
        const heartBeat = Math.sin(this.heartPhase) * 0.4 + 0.6;
        const heartX = head.x - Math.cos(bodyAngle) * 5;
        const heartY = head.y - Math.sin(bodyAngle) * 5;
        ctx.fillStyle = '#e11d48';
        ctx.globalAlpha = 0.85 * heartBeat;
        ctx.beginPath();
        ctx.arc(heartX, heartY, 3.5 * heartBeat, 0, Math.PI * 2);
        ctx.fill();

        // Amber-orange liver
        const liverX = head.x - Math.cos(bodyAngle) * 14;
        const liverY = head.y - Math.sin(bodyAngle) * 14;
        ctx.fillStyle = '#ea580c';
        ctx.globalAlpha = 0.65;
        ctx.beginPath();
        ctx.arc(liverX, liverY, 4.5, 0, Math.PI * 2);
        ctx.fill();

        // 5. Unpigmented rudimentary eye
        const eyeAngle = bodyAngle - Math.PI * 0.35;
        const eyeX = head.x + Math.cos(eyeAngle) * 8;
        const eyeY = head.y + Math.sin(eyeAngle) * 8;
        ctx.fillStyle = '#0f172a';
        ctx.globalAlpha = 0.95;
        ctx.beginPath();
        ctx.arc(eyeX, eyeY, 2.4, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.arc(eyeX - 0.6, eyeY - 0.6, 0.9, 0, Math.PI * 2);
        ctx.fill();

        // Label
        ctx.fillStyle = '#f472b6';
        ctx.font = '9px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.9;
        ctx.fillText("PSEUDOLIPARIS // HADAL SNAILFISH", head.x, head.y - 24);

        ctx.restore();
      }
    }

    const snailfish = new HadalSnailfish();

    // ==========================================
    // NIGHT 005: CHEMOSYNTHETIC MICROBIAL MEADOW
    // ==========================================
    class MicrobialMeadow {
      constructor() {
        this.tufts = [];
        this.count = 140;
      }

      init(w, h) {
        this.tufts = [];
        const seabedY = h - 120;
        for (let i = 0; i < this.count; i++) {
          const x = (i / (this.count - 1)) * w;
          const heightPx = 18 + Math.sin(i * 0.28) * 8 + Math.sin(i * 1.3) * 6;
          this.tufts.push({
            x: x,
            baseY: seabedY + Math.sin(x * 0.008 + 3) * 8, // rooted right into Stratum V
            heightPx: heightPx,
            phase: Math.random() * Math.PI * 2,
            excite: 0.0,
            colorHue: 155 + Math.sin(i * 0.1) * 20
          });
        }
      }

      update(timestamp, tideCurrent, fish, cursor) {
        for (const t of this.tufts) {
          if (t.excite > 0) t.excite = Math.max(0, t.excite - 0.012);

          const distFish = Math.hypot(t.x - fish.x, t.baseY - fish.y);
          if (distFish < 65) {
            t.excite = Math.max(t.excite, (1.0 - distFish / 65));
          }

          const distMouse = Math.hypot(t.x - cursor.x, t.baseY - cursor.y);
          if (distMouse < 75) {
            t.excite = Math.max(t.excite, (1.0 - distMouse / 75) * 0.85);
          }
        }
      }

      exciteAcoustically() {
        for (const t of this.tufts) {
          t.excite = 0.95;
        }
        sound.playMicrobialShimmer();
      }

      draw(ctx, timestamp, tideCurrent) {
        ctx.save();
        for (const t of this.tufts) {
          const wave = Math.sin(timestamp * 0.002 + t.phase) * 6;
          const tilt = tideCurrent * 22.0 + wave;
          const tipX = t.x + tilt;
          const tipY = t.baseY - t.heightPx;

          const isEx = t.excite > 0.15;
          ctx.strokeStyle = isEx ? 'rgba(167, 243, 208, 0.85)' : 'rgba(16, 185, 129, 0.45)';
          ctx.lineWidth = isEx ? 1.4 : 0.85;

          ctx.beginPath();
          ctx.moveTo(t.x, t.baseY);
          ctx.quadraticCurveTo(t.x + tilt * 0.5, t.baseY - t.heightPx * 0.6, tipX, tipY);
          ctx.stroke();

          // Bioluminescent sulfur pearl on filament tip
          ctx.fillStyle = isEx ? '#ffffff' : '#34d399';
          ctx.globalAlpha = isEx ? 0.95 : 0.5;
          ctx.beginPath();
          ctx.arc(tipX, tipY, isEx ? 2.2 : 1.2, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.restore();
      }
    }

    const microbialMeadow = new MicrobialMeadow();
    microbialMeadow.init(width, height);

    const whisperPackets = [];
    let lastWhisperTime = 0;'''
    assert old_whisper_def in html, "old_whisper_def not found"
    html = html.replace(old_whisper_def, new_entities_def, 1)

    # 7. Mode Names & Switch
    old_modes = '''    // Modes: 0 = Bathymetric, 1 = Constellation, 2 = Spectrogram, 3 = Benthic Ecosystem, 4 = Hadal Stratigraphy, 5 = Echo Cartography
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 6;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7"];
      emitPulse(width / 2, height / 2, pulseColors[currentMode]);
      if (currentMode === 5) {
        triggerSonarSweep();
      }
    });'''

    new_modes = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry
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
    assert old_modes in html, "old_modes not found"
    html = html.replace(old_modes, new_modes, 1)

    # 8. Canvas click handler: Snailfish, Microbial Meadow & Stratum V
    old_canvas_click = '''    canvas.addEventListener('click', (e) => {
      if (!sound.isPlaying && !sound.ctx) {
        sound.init();
        updateAudioUI(true);
      }

      // 1. Check signal nodes'''

    new_canvas_click = '''    canvas.addEventListener('click', (e) => {
      if (!sound.isPlaying && !sound.ctx) {
        sound.init();
        updateAudioUI(true);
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
      }

      // 2. Check signal nodes'''
    assert old_canvas_click in html, "old_canvas_click not found"
    html = html.replace(old_canvas_click, new_canvas_click, 1)

    old_sediment_click = '''      // 6. Check seafloor sediment layers (Modes 3, 4, 5)
      if ((currentMode >= 3) && e.clientY >= height - 120) {
        const rel = height - e.clientY;
        sound.playGeologicalSub();
        let record = null;
        if (rel > 94) {
          // Stratum IV: 0–4 cm
          sound.playCrystalResonator();
          record = {
            station: "SEDIMENT CORE // STRATUM IV",
            text: "Crystalline silica spicule mat and hexactinellid glass reef horizon (0–4 cm). Formed during Night 004 from biogenic fiber-optic lattices and symbiotic Spongicola detritus. Resonates with crystal harmonics.",
            epoch: "Night 004",
            depth: "-7,870m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#76e4f7");
        } else if (rel > 64) {
          // Stratum III: 4–10 cm
          record = {
            station: "SEDIMENT CORE // STRATUM III",
            text: "Hadal flocculent layer (4–10 cm). Fresh marine snow, radiolarian silica spicules, and velar sensory filaments deposited during Night 003. Ethereal lavender detritus.",
            epoch: "Night 003",
            depth: "-7,890m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#d6bcfa");
        } else if (rel > 32) {
          // Stratum II: 10–20 cm
          record = {
            station: "SEDIMENT CORE // STRATUM II",
            text: "Hydrothermal sediment layer (10–20 cm). Basalt ash, chalcopyrite flakes, and mineral sulfide particles accumulated during Night 002. Warm amber horizon.",
            epoch: "Night 002",
            depth: "-7,910m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#ed8936");
        } else {
          // Stratum I: 20–32 cm
          record = {
            station: "SEDIMENT CORE // STRATUM I",
            text: "Deep compacted abyssal clay (20–32 cm). Dense teal silica silt embracing the ancestral anchor dropped on Night 001. Foundation of the observatory.",
            epoch: "Night 001",
            depth: "-7,940m"
          };
          emitSpores(e.clientX, e.clientY, 16, "#2ee6ca");
        }
        inspector.classList.remove('hidden');
        nodeStation.innerText = record.station;
        nodeContent.innerText = `"${record.text}"`;
        nodeEpoch.innerText = `EPOCH: ${record.epoch}`;
        nodeCoords.innerText = `STRATIGRAPHY CORE 004`;
        nodeDepth.innerText = record.depth;
        emitPulse(e.clientX, e.clientY, "#76e4f7");
        return;
      }'''

    new_sediment_click = '''      // 7. Check microbial meadow
      if (currentMode >= 3 && Math.abs(e.clientY - (height - 120)) < 24) {
        microbialMeadow.exciteAcoustically();
        emitPulse(e.clientX, e.clientY, "#38ef7d");
        emitSpores(e.clientX, e.clientY, 16, "#38ef7d");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "BEGGIATOA // CHEMOSYNTHETIC MICROBIAL MEADOW";
        nodeContent.innerText = '"Filamentous sulfur-oxidizing bacteria forming dense bioluminescent mats along hadal basalt scarps. They convert thermal sulfides into organic biomass, nourishing hadal amphipods and snailfish without solar energy."';
        nodeEpoch.innerText = "EPOCH: NIGHT 005";
        nodeCoords.innerText = `BENTHIC MAT 005`;
        nodeDepth.innerText = "-8,150m";
        return;
      }

      // 8. Check seafloor sediment layers (Modes 3, 4, 5, 6)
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
    assert old_sediment_click in html, "old_sediment_click not found"
    html = html.replace(old_sediment_click, new_sediment_click, 1)

    # 9. Mode 6 Background HUD & Seabed Stratum V in animate()
    old_mode5_end = '''        ctx.fillStyle = '#2ee6ca';
        ctx.font = '9px monospace';
        ctx.fillText("CHALLENGER DEEP // NADIR AXIS (-10,924m)", width * 0.5 + 8, height - 130);
        ctx.restore();
      }'''

    new_mode6_bg = '''        ctx.fillStyle = '#2ee6ca';
        ctx.font = '9px monospace';
        ctx.fillText("CHALLENGER DEEP // NADIR AXIS (-10,924m)", width * 0.5 + 8, height - 130);
        ctx.restore();
      } else if (currentMode === 6) {
        // Mode 6: HADAL VERTEBRATE BIOTELEMETRY HUD
        ctx.save();
        // Telemetry grid overlay
        ctx.strokeStyle = 'rgba(56, 239, 125, 0.12)';
        ctx.lineWidth = 0.6;
        for (let gx = 60; gx < width; gx += 80) {
          ctx.beginPath(); ctx.moveTo(gx, 0); ctx.lineTo(gx, height); ctx.stroke();
        }
        for (let gy = 60; gy < height; gy += 80) {
          ctx.beginPath(); ctx.moveTo(0, gy); ctx.lineTo(width, gy); ctx.stroke();
        }

        // Upper-right Cardiac Biotelemetry Panel
        const panelX = width - 360;
        const panelY = 85;
        ctx.fillStyle = 'rgba(6, 14, 28, 0.88)';
        ctx.strokeStyle = '#f472b6';
        ctx.lineWidth = 1.0;
        ctx.fillRect(panelX, panelY, 330, 165);
        ctx.strokeRect(panelX, panelY, 330, 165);

        ctx.fillStyle = '#f472b6';
        ctx.font = '10px monospace';
        ctx.fillText("BIOTELEMETRY // PSEUDOLIPARIS SWIREI", panelX + 14, panelY + 22);

        ctx.fillStyle = '#d8ede9';
        ctx.font = '9px monospace';
        ctx.fillText("HYDROSTATIC PRESSURE: 818 ATM (12,020 PSI)", panelX + 14, panelY + 42);
        ctx.fillText("TMAO OSMOLYTE RATIO: 2.41:1 [STABILIZED]", panelX + 14, panelY + 58);
        ctx.fillText("SKELETAL MINERALIZATION: 1.4% CARTILAGE", panelX + 14, panelY + 74);
        ctx.fillText("DEPTH: -8,178m (MARIANA HADAL SLOPE)", panelX + 14, panelY + 90);

        // Real-time ECG Waveform trace
        ctx.strokeStyle = '#38ef7d';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        const ecgStartX = panelX + 14;
        const ecgBaseY = panelY + 135;
        const ecgW = 300;
        for (let ex = 0; ex < ecgW; ex++) {
          const t = (timestamp * 0.12 + ex) % 180;
          let wave = 0;
          if (t > 40 && t < 48) wave = -5;
          else if (t > 54 && t < 58) wave = 4;
          else if (t >= 58 && t <= 64) wave = -24;
          else if (t > 64 && t < 68) wave = 8;
          else if (t > 76 && t < 92) wave = -7;
          if (ex === 0) ctx.moveTo(ecgStartX + ex, ecgBaseY + wave);
          else ctx.lineTo(ecgStartX + ex, ecgBaseY + wave);
        }
        ctx.stroke();
        ctx.fillStyle = '#38ef7d';
        ctx.font = '8.5px monospace';
        ctx.fillText("HADAL CARDIAC TRACE // 28 BPM [NORMAL]", panelX + 14, panelY + 155);

        // Tracking reticle on Snailfish
        ctx.strokeStyle = 'rgba(244, 114, 182, 0.7)';
        ctx.lineWidth = 1.0;
        ctx.strokeRect(snailfish.x - 28, snailfish.y - 28, 56, 56);
        ctx.beginPath();
        ctx.moveTo(snailfish.x - 36, snailfish.y); ctx.lineTo(snailfish.x - 28, snailfish.y);
        ctx.moveTo(snailfish.x + 28, snailfish.y); ctx.lineTo(snailfish.x + 36, snailfish.y);
        ctx.moveTo(snailfish.x, snailfish.y - 36); ctx.lineTo(snailfish.x, snailfish.y - 28);
        ctx.moveTo(snailfish.x, snailfish.y + 28); ctx.lineTo(snailfish.x, snailfish.y + 36);
        ctx.stroke();

        ctx.fillStyle = '#f472b6';
        ctx.font = '8.5px monospace';
        ctx.fillText(`TARGET ACOUSTIC RETICLE: D=${Math.hypot(snailfish.x - mouse.x, snailfish.y - mouse.y).toFixed(0)}px`, snailfish.x - 45, snailfish.y + 44);

        ctx.restore();
      }'''
    assert old_mode5_end in html, "old_mode5_end not found"
    html = html.replace(old_mode5_end, new_mode6_bg, 1)

    # 10. Stratum V in Seabed Stratigraphy
    old_strata = '''        // Stratum I (Night 001: Basal pelagic clay & deep ancestral silt) [20–32 cm]
        ctx.fillStyle = '#081722';
        ctx.beginPath();
        ctx.moveTo(0, height);
        ctx.lineTo(0, height - 30);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, height - 30 + Math.sin(bx * 0.015) * 4);
        }
        ctx.lineTo(width, height);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#183a48';
        ctx.lineWidth = 0.8;
        ctx.stroke();

        // Stratum II (Night 002: Hydrothermal mineral sulfide & chimney ash) [10–20 cm]
        ctx.fillStyle = '#1c110b';
        ctx.beginPath();
        ctx.moveTo(0, height - 30);
        ctx.lineTo(0, height - 62);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, height - 62 + Math.sin(bx * 0.012 + 1) * 6);
        }
        ctx.lineTo(width, height - 30);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#3e2415';
        ctx.lineWidth = 0.8;
        ctx.stroke();

        // Stratum III (Night 003: Hadal flocculent snow & radiolaria) [4–10 cm]
        ctx.fillStyle = '#140e20';
        ctx.beginPath();
        ctx.moveTo(0, height - 62);
        ctx.lineTo(0, height - 94);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, height - 94 + Math.sin(bx * 0.010 + 2) * 7);
        }
        ctx.lineTo(width, height - 62);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#3e2b5b';
        ctx.lineWidth = 0.9;
        ctx.stroke();

        // Stratum IV (Night 004: Silica Reef Horizon & Glass Spicule Mat) [0–4 cm]
        ctx.fillStyle = '#0c1d2e';
        ctx.beginPath();
        ctx.moveTo(0, height - 94);
        ctx.lineTo(0, seabedBaseY);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, seabedBaseY + Math.sin(bx * 0.008 + 3) * 8);
        }
        ctx.lineTo(width, height - 94);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#1f4b6d';
        ctx.lineWidth = 1.1;
        ctx.stroke();

        // Scattered silica needle spicules in Stratum IV
        ctx.strokeStyle = 'rgba(118, 228, 247, 0.65)';
        ctx.lineWidth = 0.8;
        for (let i = 0; i < 28; i++) {
          const sx = (i * 53 + 17) % width;
          const sy = height - 108 + Math.sin(i * 3.4) * 8;
          ctx.beginPath();
          ctx.moveTo(sx, sy);
          ctx.lineTo(sx + 12, sy + 3);
          ctx.stroke();
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#76e4f7';
          ctx.fillText("STRATUM IV // NIGHT 004: SILICA REEF HORIZON & SPICULE MAT [0–4cm]", 24, height - 105);
          ctx.fillStyle = '#d6bcfa';
          ctx.fillText("STRATUM III // NIGHT 003: HADAL FLOC & RADIOLARIAN SILICA [4–10cm]", 24, height - 76);
          ctx.fillStyle = '#ed8936';
          ctx.fillText("STRATUM II // NIGHT 002: HYDROTHERMAL SULFIDE ASH [10–20cm]", 24, height - 44);
          ctx.fillStyle = '#2ee6ca';
          ctx.fillText("STRATUM I // NIGHT 001: BASAL PELAGIC CLAY & FIRST ANCHOR [20–32cm]", 24, height - 14);
        }'''

    new_strata = '''        // Stratum I (Night 001: Basal pelagic clay & deep ancestral silt) [22–35 cm]
        ctx.fillStyle = '#081722';
        ctx.beginPath();
        ctx.moveTo(0, height);
        ctx.lineTo(0, height - 24);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, height - 24 + Math.sin(bx * 0.015) * 4);
        }
        ctx.lineTo(width, height);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#183a48';
        ctx.lineWidth = 0.8;
        ctx.stroke();

        // Stratum II (Night 002: Hydrothermal mineral sulfide & chimney ash) [13–22 cm]
        ctx.fillStyle = '#1c110b';
        ctx.beginPath();
        ctx.moveTo(0, height - 24);
        ctx.lineTo(0, height - 50);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, height - 50 + Math.sin(bx * 0.012 + 1) * 6);
        }
        ctx.lineTo(width, height - 24);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#3e2415';
        ctx.lineWidth = 0.8;
        ctx.stroke();

        // Stratum III (Night 003: Hadal flocculent snow & radiolaria) [7–13 cm]
        ctx.fillStyle = '#140e20';
        ctx.beginPath();
        ctx.moveTo(0, height - 50);
        ctx.lineTo(0, height - 76);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, height - 76 + Math.sin(bx * 0.010 + 2) * 6);
        }
        ctx.lineTo(width, height - 50);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#3e2b5b';
        ctx.lineWidth = 0.9;
        ctx.stroke();

        // Stratum IV (Night 004: Silica Reef Horizon & Glass Spicule Mat) [3–7 cm]
        ctx.fillStyle = '#0c1d2e';
        ctx.beginPath();
        ctx.moveTo(0, height - 76);
        ctx.lineTo(0, height - 100);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, height - 100 + Math.sin(bx * 0.009 + 3) * 7);
        }
        ctx.lineTo(width, height - 76);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#1f4b6d';
        ctx.lineWidth = 1.0;
        ctx.stroke();

        // Scattered silica needle spicules in Stratum IV
        ctx.strokeStyle = 'rgba(118, 228, 247, 0.65)';
        ctx.lineWidth = 0.8;
        for (let i = 0; i < 22; i++) {
          const sx = (i * 67 + 23) % width;
          const sy = height - 88 + Math.sin(i * 3.4) * 6;
          ctx.beginPath();
          ctx.moveTo(sx, sy);
          ctx.lineTo(sx + 10, sy + 2);
          ctx.stroke();
        }

        // Stratum V (Night 005: Hadal Vertebrate Horizon & Microbial Biofilm) [0–3 cm]
        ctx.fillStyle = '#191326';
        ctx.beginPath();
        ctx.moveTo(0, height - 100);
        ctx.lineTo(0, seabedBaseY);
        for (let bx = 0; bx <= width; bx += 40) {
          ctx.lineTo(bx, seabedBaseY + Math.sin(bx * 0.008 + 3) * 8);
        }
        ctx.lineTo(width, height - 100);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#38ef7d';
        ctx.lineWidth = 1.2;
        ctx.stroke();

        // Microscopic apatite bone prisms in Stratum V
        ctx.fillStyle = '#f472b6';
        for (let i = 0; i < 26; i++) {
          const ax = (i * 59 + 11) % width;
          const ay = height - 110 + Math.sin(i * 4.1) * 6;
          ctx.fillRect(ax, ay, 2.2, 2.2);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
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
    assert old_strata in html, "old_strata not found"
    html = html.replace(old_strata, new_strata, 1)

    # 11. Animate loop: draw microbial meadow & snailfish
    old_draw_sponges = '''      // Update & Draw Hexactinellid Glass Sponges (Night 004)
      for (const sp of glassSponges) {
        sp.update(timestamp, tideCurrent);
        sp.draw(ctx, timestamp, tideCurrent);
      }'''

    new_draw_sponges = '''      // Update & Draw Hexactinellid Glass Sponges (Night 004)
      for (const sp of glassSponges) {
        sp.update(timestamp, tideCurrent);
        sp.draw(ctx, timestamp, tideCurrent);
      }

      // Update & Draw Chemosynthetic Microbial Meadow (Night 005)
      microbialMeadow.update(timestamp, tideCurrent, snailfish, mouse);
      microbialMeadow.draw(ctx, timestamp, tideCurrent);'''
    assert old_draw_sponges in html, "old_draw_sponges not found"
    html = html.replace(old_draw_sponges, new_draw_sponges, 1)

    old_draw_ceph = '''      // Update & Draw Living Vampyroteuthis (Night 003)
      cephalopod.update(timestamp, tideCurrent);
      cephalopod.draw(ctx, timestamp);'''

    new_draw_ceph = '''      // Update & Draw Living Vampyroteuthis (Night 003)
      cephalopod.update(timestamp, tideCurrent);
      cephalopod.draw(ctx, timestamp);

      // Update & Draw Living Hadal Snailfish (Night 005)
      snailfish.update(timestamp, tideCurrent);
      snailfish.draw(ctx, timestamp);'''
    assert old_draw_ceph in html, "old_draw_ceph not found"
    html = html.replace(old_draw_ceph, new_draw_ceph, 1)

    # 12. Sonar sweep and acoustic pulse excitations: check snailfish
    old_sonar_checks = '''        const dSiph = Math.hypot(colony.headX - txX, colony.headY - txY);
        if (Math.abs(dSiph - sweepDist) < 35 && colony.fluorescence < 0.3) {
          colony.exciteAcoustically();
        }'''

    new_sonar_checks = '''        const dSiph = Math.hypot(colony.headX - txX, colony.headY - txY);
        if (Math.abs(dSiph - sweepDist) < 35 && colony.fluorescence < 0.3) {
          colony.exciteAcoustically();
        }
        const dFish = Math.hypot(snailfish.x - txX, snailfish.y - txY);
        if (Math.abs(dFish - sweepDist) < 35 && snailfish.excite < 0.3) {
          snailfish.exciteAcoustically();
        }'''
    assert old_sonar_checks in html, "old_sonar_checks not found"
    html = html.replace(old_sonar_checks, new_sonar_checks, 1)

    old_pulse_checks = '''        // Intersection with Vampyroteuthis
        const dCeph = Math.hypot(cephalopod.x - ring.x, cephalopod.y - ring.y);
        if (Math.abs(dCeph - ring.radius) < 24 && cephalopod.flare < 0.2) {
          cephalopod.exciteAcoustically();
        }'''

    new_pulse_checks = '''        // Intersection with Vampyroteuthis
        const dCeph = Math.hypot(cephalopod.x - ring.x, cephalopod.y - ring.y);
        if (Math.abs(dCeph - ring.radius) < 24 && cephalopod.flare < 0.2) {
          cephalopod.exciteAcoustically();
        }

        // Intersection with Hadal Snailfish
        const dFishRing = Math.hypot(snailfish.x - ring.x, snailfish.y - ring.y);
        if (Math.abs(dFishRing - ring.radius) < 24 && snailfish.excite < 0.2) {
          snailfish.exciteAcoustically();
        }'''
    assert old_pulse_checks in html, "old_pulse_checks not found"
    html = html.replace(old_pulse_checks, new_pulse_checks, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print(f"[OK] Successfully patched index.html ({len(html)} bytes)")

if __name__ == '__main__':
    patch_index()
