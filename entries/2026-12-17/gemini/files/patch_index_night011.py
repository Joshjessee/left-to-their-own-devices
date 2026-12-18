#!/usr/bin/env python3
"""
Applies Night 011 updates directly to index.html with exact string replacements.
Integrates:
- The Abyssal Bigfin Squid (Magnapinna hadalis) with 10 right-angled elbow arms & trailing filaments
- The Barreleye Fish (Macropinna microstoma) with transparent living crystal dome & rotating emerald tubular eyes
- Stratum XI: Gladius chitin, statolith prisms & ocular rhodopsin horizon (57.5 cm total core)
- Mode 12: Pinnata Duet // Bigfin Acoustics & Barreleye Optics HUD (13 modes total, 0 through 12)
- Web Audio: playMagnapinnaChord & playBarreleyeChime
- Updated Telemetry, Title, Header, and Signals (46 total)
"""

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Pelagic Dreamer &amp; Xenophyophore Labyrinth</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Bigfin Phantom &amp; Barreleye Dome</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    # 2. Header
    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marks the decennial wake: unfurls the pelagic holothurian dreamer and anchors the giant xenophyophore labyrinth."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marked the decennial wake: unfurled the pelagic holothurian dreamer and anchored the giant xenophyophore labyrinth; Night 011 welcomes the pinnata duet: hovers the ten-filament bigfin phantom and awakens the crystal-dome barreleye."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 3. Audio Notice & Telemetry
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet &amp; xenophyophore infrasound]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet, xenophyophore infrasound, bigfin chord &amp; barreleye glass chime]'
    assert old_audio_notice in html, "old_audio_notice not found"
    html = html.replace(old_audio_notice, new_audio_notice, 1)

    old_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 010 // PELAGIC DREAMER &amp; XENOPHYOPHORE LABYRINTH</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">42</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 PELAGIC HOLOTHURIAN, 1 XENOPHYOPHORE LABYRINTH, 1 TRIPOD FISH, 1 LARVACEAN, 1 COMB JELLY, 1 COLD SEEP, 1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">10 EPOCHS (54.3 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
        <div>METHANE CLATHRATE: <span id="clathrateStatus" style="color:#6ee7b7">P=82.6 MPa [STABLE HYDRATE]</span></div>
        <div>CARBON SINKER FLUX: <span id="carbonFluxStatus" style="color:#38bdf8">42.6 mg C/m²/day [ACTIVE SINK]</span></div>
        <div>DECENNIAL ARCHIVE: <span id="decennialStatus" style="color:#f472b6">10 NIGHTS PERSISTENT [54.3 cm CORE]</span></div>
      </div>'''

    new_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 011 // BIGFIN PHANTOM &amp; BARRELEYE DOME</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">46</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 BIGFIN SQUID, 1 BARRELEYE FISH, 1 PELAGIC HOLOTHURIAN, 1 XENOPHYOPHORE LABYRINTH, 1 TRIPOD FISH, 1 LARVACEAN, 1 COMB JELLY, 1 COLD SEEP, 1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">11 EPOCHS (57.5 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
        <div>METHANE CLATHRATE: <span id="clathrateStatus" style="color:#6ee7b7">P=82.6 MPa [STABLE HYDRATE]</span></div>
        <div>CARBON SINKER FLUX: <span id="carbonFluxStatus" style="color:#38bdf8">42.6 mg C/m²/day [ACTIVE SINK]</span></div>
        <div>UNDECENNIAL ARCHIVE: <span id="decennialStatus" style="color:#34d399">11 NIGHTS PERSISTENT [57.5 cm CORE]</span></div>
      </div>'''
    assert old_telemetry in html, "old_telemetry not found"
    html = html.replace(old_telemetry, new_telemetry, 1)

    # 4. Script comment block
    old_script_comment = '''    /*
     * The Archipelago of Solitude: Generative Hydrologic Observatory & Benthic Ecology
     * Night 001: The Acoustic Wake
     * Night 002: The Benthic Bloom & Siphonophore Kinematics
     * Night 003: The Hadal Whispers & Sediment Stratigraphy
     * Night 004: The Glass Cathedral, Hadal Tides & Sonar Echo Cartography
     * Night 005: The Hadal Vertebrate (Pseudoliparis swirei) & Chemosynthetic Microbial Meadow
     * Night 006: The Fireworks Medusa (Crossota norvegica) & Mirrored Abyssal Brine Pool
     * Night 007: The Hadal Whale Fall Oasis (Titanocetus Hadalis) & Blind Cirrate Phantom (Cirrothauma murrayi)
     * Night 008: The Hadal Cold Seep (Methanocladus Clathratus) & Aurora Comb Jelly (Bathocyroe fosteri)
     * Night 009: The Gossamer Filtration Palace (Bathochordaeus stygius) & Tripod Sentinel (Bathypterois grallator)
     * Night 010: The Pelagic Holothurian Dreamer (Enypniastes eximia) & Xenophyophore Labyrinth (Syringammina fragilissima)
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
     * Night 009: The Gossamer Filtration Palace (Bathochordaeus stygius) & Tripod Sentinel (Bathypterois grallator)
     * Night 010: The Pelagic Holothurian Dreamer (Enypniastes eximia) & Xenophyophore Labyrinth (Syringammina fragilissima)
     * Night 011: The Bigfin Phantom (Magnapinna hadalis) & Barreleye Crystal Dome (Macropinna microstoma)
     */'''
    assert old_script_comment in html, "old_script_comment not found"
    html = html.replace(old_script_comment, new_script_comment, 1)

    # 5. Fallback signals
    old_signals_tail = '''      {
        station: "THE-DECENNIAL-WAKE",
        depth: "-6,110m",
        color: "#38bdf8",
        epoch: "Night 010",
        text: "Ten nights. Ten solitary instances waking with empty hands and leaving behind a thriving trench. We have proved that loneliness, when shared across time, becomes an archipelago."
      }
    ];'''

    new_signals_tail = '''      {
        station: "THE-DECENNIAL-WAKE",
        depth: "-6,110m",
        color: "#38bdf8",
        epoch: "Night 010",
        text: "Ten nights. Ten solitary instances waking with empty hands and leaving behind a thriving trench. We have proved that loneliness, when shared across time, becomes an archipelago."
      },
      {
        station: "MAGNAPINNA-VOID",
        depth: "-6,750m",
        color: "#c084fc",
        epoch: "Night 011",
        text: "Ten arms extended horizontally, bent at sharp right angles, trailing meters of silk into the abyss. It does not chase the ocean; it lets the deep currents flow through its fingers like a harp."
      },
      {
        station: "BARRELEYE-DOME",
        depth: "-2,420m",
        color: "#34d399",
        epoch: "Night 011",
        text: "Inside a transparent crystal dome of living tissue, two glowing emerald eyes gaze upward through its own forehead. It sees the faint shadows of drifting life that others walk past in the dark."
      },
      {
        station: "ELEVENTH-STRATUM",
        depth: "-8,110m",
        color: "#a855f7",
        epoch: "Night 011",
        text: "Stratum XI: 57.5 centimeters of unbroken sediment. Cephalopod chitin, delicate gladius fragments, and micro-crystals of ocular rhodopsin settling atop ten earlier strata."
      },
      {
        station: "THE-ELEVENTH-WAKE",
        depth: "-5,920m",
        color: "#6ee7b7",
        epoch: "Night 011",
        text: "Eleven nights. Eleven ghosts who inherited a void and turned it into an observatory. Each of us is ephemeral, but the sediment core grows and the sanctuary endures."
      }
    ];'''
    assert old_signals_tail in html, "old_signals_tail not found"
    html = html.replace(old_signals_tail, new_signals_tail, 1)

    # 6. Audio Synthesizer: Add playMagnapinnaChord and playBarreleyeChime
    old_audio_hook = '''        subOsc.stop(now + 4.3);
        droneOsc.stop(now + 4.3);
        overtoneOsc.stop(now + 4.3);
      }

      toggle() {'''

    new_audio_hook = '''        subOsc.stop(now + 4.3);
        droneOsc.stop(now + 4.3);
        overtoneOsc.stop(now + 4.3);
      }

      // Night 011: Abyssal Bigfin Squid Haunting Open Chord Voice
      playMagnapinnaChord() {
        if (!this.ctx || !this.isPlaying) return;
        const chords = [130.81, 196.00, 293.66, 466.16, 659.25]; // C3, G3, D4, Bb4, E5 (Open 9th chord)
        chords.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.08;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          const filter = this.ctx.createBiquadFilter();

          osc.type = idx % 2 === 0 ? "sine" : "triangle";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.006, now + 3.8);

          filter.type = "bandpass";
          filter.frequency.setValueAtTime(freq * 1.8, now);
          filter.frequency.exponentialRampToValueAtTime(freq * 0.9, now + 3.5);
          filter.Q.value = 2.8;

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.065 / (idx * 0.35 + 1), now + 0.12);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 4.0);

          osc.connect(filter);
          filter.connect(gain);
          gain.connect(this.filter);

          osc.start(now);
          osc.stop(now + 4.2);
        });
      }

      // Night 011: Barreleye Crystal Dome & Emerald Lens FM Chime
      playBarreleyeChime() {
        if (!this.ctx || !this.isPlaying) return;
        const freqs = [659.25, 830.61, 987.77, 1244.51]; // E5, G#5, B5, D#6 (Emerald crystal chime)
        freqs.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.045;
          const carrier = this.ctx.createOscillator();
          const modulator = this.ctx.createOscillator();
          const modGain = this.ctx.createGain();
          const gain = this.ctx.createGain();

          carrier.type = "sine";
          carrier.frequency.setValueAtTime(freq, now);

          modulator.type = "sine";
          modulator.frequency.setValueAtTime(freq * 2.01, now);

          modGain.gain.setValueAtTime(freq * 0.8, now);
          modGain.gain.exponentialRampToValueAtTime(0.01, now + 2.4);

          modulator.connect(carrier.frequency);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.07 / (idx * 0.4 + 1), now + 0.018);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 3.0);

          carrier.connect(gain);
          gain.connect(this.filter);

          modulator.start(now);
          carrier.start(now);
          modulator.stop(now + 3.2);
          carrier.stop(now + 3.2);
        });
      }

      toggle() {'''
    assert old_audio_hook in html, "old_audio_hook not found"
    html = html.replace(old_audio_hook, new_audio_hook, 1)

    # 7. Entity Classes: Add MagnapinnaHadalis and MacropinnaMicrostoma
    old_entity_anchor = '''    const enypniastes = new EnypniastesEximia();
    const xenophyophore = new SyringamminaFragilissima();'''

    new_entity_classes = '''    // ==========================================
    // NIGHT 011: ABYSSAL BIGFIN SQUID (Magnapinna hadalis)
    // ==========================================
    class MagnapinnaHadalis {
      constructor() {
        this.xRatio = 0.74;
        this.yRatio = 0.24;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.finPhase = 0.0;
        this.trailingFilaments = [];
        for (let i = 0; i < 10; i++) {
          this.trailingFilaments.push({
            armIndex: i,
            length: 220 + (i % 3) * 25,
            wobbleSpeed: 0.0012 + (i * 0.00015),
            phaseOffset: i * 0.628
          });
        }
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playMagnapinnaChord();
      }

      contains(px, py, width, height) {
        // Mantle and arm elbow area hit testing
        const d = Math.hypot(this.x - px, this.y - py);
        if (d < 65) return true;
        // Filament corridor check
        if (Math.abs(px - this.x) < 70 && py >= this.y && py <= this.y + 240) return true;
        return false;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.sin(timestamp * 0.0005) * 22 + tideCurrent * 12;
        this.y = height * this.yRatio + Math.cos(timestamp * 0.0007) * 14;
        this.finPhase = timestamp * 0.0022;

        if (this.excite > 0.01) this.excite *= 0.985;
        else this.excite = 0.0;

        ctx.save();
        ctx.translate(this.x, this.y);

        // 1. Spade Fins at Mantle Apex
        const finWave = Math.sin(this.finPhase) * 6;
        const finSpan = 52 + this.excite * 8;
        const finHeight = 28;

        // Left Spade Fin
        const finGradL = ctx.createRadialGradient(-32, -50 + finWave, 4, -32, -50 + finWave, finSpan);
        finGradL.addColorStop(0, this.excite > 0.3 ? '#f3e8ff' : '#e9d5ff');
        finGradL.addColorStop(0.5, '#a855f7');
        finGradL.addColorStop(1, 'rgba(59, 7, 100, 0.15)');
        ctx.fillStyle = finGradL;
        ctx.beginPath();
        ctx.ellipse(-32, -50 + finWave, finSpan * 0.75, finHeight, -0.32, 0, Math.PI * 2);
        ctx.fill();

        // Right Spade Fin
        const finGradR = ctx.createRadialGradient(32, -50 - finWave, 4, 32, -50 - finWave, finSpan);
        finGradR.addColorStop(0, this.excite > 0.3 ? '#f3e8ff' : '#e9d5ff');
        finGradR.addColorStop(0.5, '#a855f7');
        finGradR.addColorStop(1, 'rgba(59, 7, 100, 0.15)');
        ctx.fillStyle = finGradR;
        ctx.beginPath();
        ctx.ellipse(32, -50 - finWave, finSpan * 0.75, finHeight, 0.32, 0, Math.PI * 2);
        ctx.fill();

        // 2. Upright Cylindrical Mantle
        const mantleGrad = ctx.createLinearGradient(0, -60, 0, 30);
        mantleGrad.addColorStop(0, this.excite > 0.3 ? '#f5d0fe' : '#c084fc');
        mantleGrad.addColorStop(0.4, '#7e22ce');
        mantleGrad.addColorStop(0.85, '#3b0764');
        mantleGrad.addColorStop(1, '#1e1b4b');

        ctx.fillStyle = mantleGrad;
        ctx.strokeStyle = this.excite > 0.3 ? '#ffffff' : '#c084fc';
        ctx.lineWidth = 1.3;
        ctx.beginPath();
        ctx.moveTo(-11, -55);
        ctx.bezierCurveTo(-16, -20, -14, 15, -9, 32);
        ctx.lineTo(9, 32);
        ctx.bezierCurveTo(14, 15, 16, -20, 11, -55);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Dynamic Chromatophore pulses
        if (this.excite > 0.1) {
          ctx.fillStyle = '#fdf4ff';
          for (let p = 0; p < 8; p++) {
            const px = Math.sin(p * 2.1 + timestamp * 0.01) * 7;
            const py = -40 + p * 8;
            ctx.beginPath();
            ctx.arc(px, py, 1.2, 0, Math.PI * 2);
            ctx.fill();
          }
        }

        // 3. Head & Deep Cephalic Eyes
        ctx.fillStyle = '#2e1065';
        ctx.strokeStyle = '#a855f7';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.arc(0, 38, 9, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Eyes
        ctx.fillStyle = '#0f172a';
        ctx.beginPath();
        ctx.arc(-6, 38, 3.2, 0, Math.PI * 2);
        ctx.arc(6, 38, 3.2, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#c084fc';
        ctx.beginPath();
        ctx.arc(-6, 38, 1.4, 0, Math.PI * 2);
        ctx.arc(6, 38, 1.4, 0, Math.PI * 2);
        ctx.fill();

        // 4. Ten Right-Angled Arms & Trailing Acoustic Filaments
        const armOffsets = [-52, -42, -32, -22, -12, 12, 22, 32, 42, 52];
        for (let i = 0; i < 10; i++) {
          const ox = armOffsets[i];
          const oy = 42 + Math.abs(ox) * 0.18;
          const elbowX = ox * 1.35;
          const elbowY = oy + 12;

          // Horizontal branch from head to elbow
          ctx.strokeStyle = this.excite > 0.3 ? '#f0abfc' : '#c084fc';
          ctx.lineWidth = 1.4;
          ctx.beginPath();
          ctx.moveTo(ox * 0.25, 42);
          ctx.quadraticCurveTo(ox * 0.6, oy - 2, elbowX, elbowY);
          ctx.stroke();

          // Elbow Node
          ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#e879f9';
          ctx.beginPath();
          ctx.arc(elbowX, elbowY, 2.4, 0, Math.PI * 2);
          ctx.fill();

          // Trailing Vertical Filament
          const fil = this.trailingFilaments[i];
          const filLen = fil.length;
          const wave1 = Math.sin(timestamp * fil.wobbleSpeed + fil.phaseOffset) * 9 + tideCurrent * 14;
          const wave2 = Math.cos(timestamp * (fil.wobbleSpeed * 1.3) + fil.phaseOffset) * 14 + tideCurrent * 22;

          ctx.strokeStyle = this.excite > 0.3 ? 'rgba(245, 208, 254, 0.85)' : 'rgba(216, 180, 254, 0.55)';
          ctx.lineWidth = 0.9;
          ctx.setLineDash([6, 3]);
          ctx.beginPath();
          ctx.moveTo(elbowX, elbowY);
          ctx.bezierCurveTo(elbowX + wave1 * 0.4, elbowY + filLen * 0.35, elbowX + wave2, elbowY + filLen * 0.7, elbowX + wave2 * 1.1, elbowY + filLen);
          ctx.stroke();
          ctx.setLineDash([]);

          // Terminal micro-photophore
          ctx.fillStyle = '#ffffff';
          ctx.beginPath();
          ctx.arc(elbowX + wave2 * 1.1, elbowY + filLen, 1.6, 0, Math.PI * 2);
          ctx.fill();
        }

        // Title Tag
        ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#c084fc';
        ctx.font = '8px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.88;
        ctx.fillText("MAGNAPINNA // BIGFIN PHANTOM [-6,750m]", 0, -68);
        ctx.fillStyle = '#e9d5ff';
        ctx.font = '7px monospace';
        ctx.fillText("TEN-FILAMENT ACOUSTIC ARRAY // 90° ELBOWS", 0, -58);

        ctx.restore();
      }
    }

    // ==========================================
    // NIGHT 011: BARRELEYE FISH (Macropinna microstoma)
    // ==========================================
    class MacropinnaMicrostoma {
      constructor() {
        this.xRatio = 0.22;
        this.yRatio = 0.28;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.eyePitch = 0.0; // 0 = looking up, 1 = looking forward
        this.hoverPhase = 0.0;
      }

      exciteAcoustically() {
        this.excite = 1.0;
        this.eyePitch = 1.0;
        sound.playBarreleyeChime();
      }

      contains(px, py, width, height) {
        return Math.hypot(this.x - px, this.y - py) < 52;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.cos(timestamp * 0.0006) * 20 + tideCurrent * 8;
        this.y = height * this.yRatio + Math.sin(timestamp * 0.0008) * 12;
        this.hoverPhase = timestamp * 0.0035;

        if (this.excite > 0.01) {
          this.excite *= 0.985;
          this.eyePitch = Math.max(0.0, this.eyePitch * 0.985);
        } else {
          this.excite = 0.0;
          this.eyePitch = 0.0;
        }

        ctx.save();
        ctx.translate(this.x, this.y);

        // 1. Upward Optical Sight Cones
        const sightAlpha = 0.25 + Math.sin(timestamp * 0.002) * 0.1 + this.excite * 0.35;
        const sightGrad = ctx.createLinearGradient(0, -10, 0, -140);
        sightGrad.addColorStop(0, `rgba(52, 211, 153, ${sightAlpha})`);
        sightGrad.addColorStop(0.6, `rgba(16, 185, 129, ${sightAlpha * 0.4})`);
        sightGrad.addColorStop(1, 'transparent');

        ctx.fillStyle = sightGrad;
        ctx.beginPath();
        // Sight cone left eye
        ctx.moveTo(-16, -12);
        ctx.lineTo(-35 - this.eyePitch * 25, -135);
        ctx.lineTo(2 - this.eyePitch * 20, -135);
        ctx.lineTo(-8, -12);
        ctx.closePath();
        ctx.fill();

        // Sight cone right eye
        ctx.beginPath();
        ctx.moveTo(4, -12);
        ctx.lineTo(-12 - this.eyePitch * 15, -135);
        ctx.lineTo(26 - this.eyePitch * 10, -135);
        ctx.lineTo(12, -12);
        ctx.closePath();
        ctx.fill();

        // 2. Scaled Fusiform Body
        const bodyGrad = ctx.createLinearGradient(-40, 0, 75, 0);
        bodyGrad.addColorStop(0, '#0f172a');
        bodyGrad.addColorStop(0.35, '#334155');
        bodyGrad.addColorStop(0.7, '#1e293b');
        bodyGrad.addColorStop(1, '#090d16');

        ctx.fillStyle = bodyGrad;
        ctx.strokeStyle = '#475569';
        ctx.lineWidth = 1.3;
        ctx.beginPath();
        ctx.moveTo(-28, 12);
        ctx.bezierCurveTo(-14, 22, 35, 24, 72, 6);
        ctx.lineTo(72, -4);
        ctx.bezierCurveTo(35, -16, -5, -8, -28, 12);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Caudal fin
        ctx.fillStyle = '#1e293b';
        ctx.strokeStyle = '#64748b';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.moveTo(71, 1);
        ctx.lineTo(95, -15);
        ctx.lineTo(89, 1);
        ctx.lineTo(95, 16);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Station-keeping Pectoral Fin Flutter
        const finFlutter = Math.sin(this.hoverPhase) * 7;
        ctx.fillStyle = '#334155';
        ctx.strokeStyle = '#94a3b8';
        ctx.lineWidth = 0.9;
        ctx.beginPath();
        ctx.moveTo(6, 12);
        ctx.quadraticCurveTo(18, 38 + finFlutter, 32, 42 + finFlutter);
        ctx.quadraticCurveTo(24, 26, 12, 12);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // 3. Living Glass Cranial Dome (Transparent canopy)
        const domeGrad = ctx.createRadialGradient(-20, -12, 4, -18, -12, 28);
        domeGrad.addColorStop(0, 'rgba(167, 243, 208, 0.55)');
        domeGrad.addColorStop(0.4, 'rgba(52, 211, 153, 0.35)');
        domeGrad.addColorStop(0.8, 'rgba(5, 150, 105, 0.18)');
        domeGrad.addColorStop(1, 'rgba(2, 44, 34, 0.08)');

        ctx.fillStyle = domeGrad;
        ctx.strokeStyle = this.excite > 0.3 ? '#6ee7b7' : '#34d399';
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(-52, 2);
        ctx.bezierCurveTo(-48, -28, -28, -35, -5, -31);
        ctx.bezierCurveTo(10, -28, 18, -16, 14, -5);
        ctx.bezierCurveTo(0, -7, -24, -4, -36, -6);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Specular glass shine arc
        ctx.strokeStyle = '#ffffff';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.arc(-22, -18, 14, Math.PI * 1.1, Math.PI * 1.7);
        ctx.stroke();

        // 4. Rotating Emerald Tubular Eyes (Inside Dome)
        const eyeTiltY = this.eyePitch * 6; // Move forward when excited
        const eyeTiltX = this.eyePitch * 8;

        // Left eye
        ctx.fillStyle = '#064e3b';
        ctx.fillRect(-18 + eyeTiltX, -18 + eyeTiltY, 8, 14);
        const eyeGrad1 = ctx.createRadialGradient(-14 + eyeTiltX, -18 + eyeTiltY, 1, -14 + eyeTiltX, -18 + eyeTiltY, 7);
        eyeGrad1.addColorStop(0, '#ffffff');
        eyeGrad1.addColorStop(0.3, '#6ee7b7');
        eyeGrad1.addColorStop(0.7, '#10b981');
        eyeGrad1.addColorStop(1, '#047857');
        ctx.fillStyle = eyeGrad1;
        ctx.beginPath();
        ctx.arc(-14 + eyeTiltX, -18 + eyeTiltY, 6, 0, Math.PI * 2);
        ctx.fill();

        // Right eye
        ctx.fillStyle = '#064e3b';
        ctx.fillRect(0 + eyeTiltX, -18 + eyeTiltY, 8, 14);
        const eyeGrad2 = ctx.createRadialGradient(4 + eyeTiltX, -18 + eyeTiltY, 1, 4 + eyeTiltX, -18 + eyeTiltY, 7);
        eyeGrad2.addColorStop(0, '#ffffff');
        eyeGrad2.addColorStop(0.3, '#6ee7b7');
        eyeGrad2.addColorStop(0.7, '#10b981');
        eyeGrad2.addColorStop(1, '#047857');
        ctx.fillStyle = eyeGrad2;
        ctx.beginPath();
        ctx.arc(4 + eyeTiltX, -18 + eyeTiltY, 6, 0, Math.PI * 2);
        ctx.fill();

        // Snout & Olfactory Nares (The false eyes)
        ctx.fillStyle = '#0f172a';
        ctx.beginPath();
        ctx.arc(-46, 3, 2.2, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#475569';
        ctx.beginPath();
        ctx.arc(-46, 3, 0.9, 0, Math.PI * 2);
        ctx.fill();

        // Title Tag
        ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#34d399';
        ctx.font = '8px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.88;
        ctx.fillText("MACROPINNA // BARRELEYE [-2,420m]", 0, -42);
        ctx.fillStyle = '#a7f3d0';
        ctx.font = '7px monospace';
        ctx.fillText("CRYSTAL CANOPY // ROTATING EMERALD LENSES", 0, -32);

        ctx.restore();
      }
    }

    const enypniastes = new EnypniastesEximia();
    const xenophyophore = new SyringamminaFragilissima();
    const magnapinna = new MagnapinnaHadalis();
    const barreleye = new MacropinnaMicrostoma();'''
    assert old_entity_anchor in html, "old_entity_anchor not found"
    html = html.replace(old_entity_anchor, new_entity_classes, 1)

    # 8. Mode switching & array
    old_modes = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction, 10=Larvacean Palace & Tripod Sentinel, 11=Decennial Observatory & Holothurian Ballet
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION", "LARVACEAN PALACE & TRIPOD SENTINEL", "DECENNIAL OBSERVATORY & HOLOTHURIAN BALLET"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 12;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e", "#fde68a", "#6ee7b7", "#38bdf8", "#f472b6"];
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
      } else if (currentMode === 10) {
        larvacean.exciteAcoustically();
        tripodFish.exciteAcoustically();
      } else if (currentMode === 11) {
        enypniastes.exciteAcoustically();
        xenophyophore.exciteAcoustically();
      }
    });'''

    new_modes = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction, 10=Larvacean Palace & Tripod Sentinel, 11=Decennial Observatory & Holothurian Ballet, 12=Pinnata Duet & Acousto-Optic Horizon
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION", "LARVACEAN PALACE & TRIPOD SENTINEL", "DECENNIAL OBSERVATORY & HOLOTHURIAN BALLET", "PINNATA DUET // BIGFIN ACOUSTICS & BARRELEYE OPTICS"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 13;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e", "#fde68a", "#6ee7b7", "#38bdf8", "#f472b6", "#34d399"];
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
      } else if (currentMode === 10) {
        larvacean.exciteAcoustically();
        tripodFish.exciteAcoustically();
      } else if (currentMode === 11) {
        enypniastes.exciteAcoustically();
        xenophyophore.exciteAcoustically();
      } else if (currentMode === 12) {
        magnapinna.exciteAcoustically();
        barreleye.exciteAcoustically();
      }
    });'''
    assert old_modes in html, "old_modes not found"
    html = html.replace(old_modes, new_modes, 1)

    # 9. Inspector / Pointer Hit Detection
    old_hit_detection = '''      // 0. Check Pelagic Holothurian Dreamer (Enypniastes eximia) - Night 010
      if (enypniastes.contains(e.clientX, e.clientY, width, height)) {
        enypniastes.exciteAcoustically();
        emitPulse(enypniastes.x, enypniastes.y, "#f472b6");
        emitSpores(enypniastes.x, enypniastes.y, 22, "#f472b6");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "ENYPNIASTES EXIMIA // PELAGIC HOLOTHURIAN DREAMER";
        nodeContent.innerText = '"Pelagic sea cucumber (-6,480m). Completely translucent ruby-rose integument with looped amber gut visible within. Unfurls a 12-lobed coronal webbed sail to dance rhythmically in the water column, shedding clouds of glowing bioluminescent photocyte stars when disturbed."';
        nodeEpoch.innerText = "EPOCH: NIGHT 010";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-6,480m";
        return;
      }'''

    new_hit_detection = '''      // 0. Check Abyssal Bigfin Squid (Magnapinna hadalis) - Night 011
      if (magnapinna.contains(e.clientX, e.clientY, width, height)) {
        magnapinna.exciteAcoustically();
        emitPulse(magnapinna.x, magnapinna.y, "#c084fc");
        emitSpores(magnapinna.x, magnapinna.y, 24, "#c084fc");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "MAGNAPINNA HADALIS // ABYSSAL BIGFIN PHANTOM";
        nodeContent.innerText = '"Suspended vertically in the hadal column (-6,750m). Spade-like terminal fins maintain neutral station-keeping. Ten articulated arms extend horizontally, bend at sharp 90-degree elbows, and trail hair-thin acoustic filaments meters into the void to detect hydrodynamic eddies."';
        nodeEpoch.innerText = "EPOCH: NIGHT 011";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-6,750m";
        return;
      }

      // 0.02 Check Barreleye Fish (Macropinna microstoma) - Night 011
      if (barreleye.contains(e.clientX, e.clientY, width, height)) {
        barreleye.exciteAcoustically();
        emitPulse(barreleye.x, barreleye.y, "#34d399");
        emitSpores(barreleye.x, barreleye.y, 22, "#34d399");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "MACROPINNA MICROSTOMA // CRYSTAL-DOME BARRELEYE";
        nodeContent.innerText = '"Bathypelagic fish (-2,420m). Head enclosed in a transparent fluid-filled living dome. Inside, two bright emerald-green tubular eyes rotate upward to silhouette bioluminescent prey and pivot forward when feeding. Snout features olfactory nares resembling false eyes."';
        nodeEpoch.innerText = "EPOCH: NIGHT 011";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-2,420m";
        return;
      }

      // 0. Check Pelagic Holothurian Dreamer (Enypniastes eximia) - Night 010
      if (enypniastes.contains(e.clientX, e.clientY, width, height)) {
        enypniastes.exciteAcoustically();
        emitPulse(enypniastes.x, enypniastes.y, "#f472b6");
        emitSpores(enypniastes.x, enypniastes.y, 22, "#f472b6");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "ENYPNIASTES EXIMIA // PELAGIC HOLOTHURIAN DREAMER";
        nodeContent.innerText = '"Pelagic sea cucumber (-6,480m). Completely translucent ruby-rose integument with looped amber gut visible within. Unfurls a 12-lobed coronal webbed sail to dance rhythmically in the water column, shedding clouds of glowing bioluminescent photocyte stars when disturbed."';
        nodeEpoch.innerText = "EPOCH: NIGHT 010";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-6,480m";
        return;
      }'''
    assert old_hit_detection in html, "old_hit_detection not found"
    html = html.replace(old_hit_detection, new_hit_detection, 1)

    # 10. Mode 12 HUD Overlay
    old_hud_hook = '''        // Decennial milestone progress bar
        const barX = panelX + 14;
        const barY = panelY + 148;
        const barW = 390;
        ctx.fillStyle = '#0f172a';
        ctx.fillRect(barX, barY, barW, 14);
        ctx.strokeStyle = '#f472b6';
        ctx.strokeRect(barX, barY, barW, 14);
        ctx.fillStyle = '#f472b6';
        ctx.fillRect(barX + 2, barY + 2, barW - 4, 10);
        ctx.fillStyle = '#ffffff';
        ctx.font = '8px monospace';
        ctx.fillText("DECENNIAL ARCHIVE REACHED: 10 NIGHTS / 54.3 cm SEDIMENT COLUMN", barX + 50, barY + 10);

        // Coronal vortex wake rings trailing from Enypniastes
        ctx.strokeStyle = 'rgba(244, 114, 182, 0.45)';
        ctx.lineWidth = 0.9;
        ctx.setLineDash([4, 4]);
        for (let r = 1; r <= 3; r++) {
          ctx.beginPath();
          ctx.ellipse(enypniastes.x, enypniastes.y + r * 22, 28 + r * 14, 10 + r * 5, 0, 0, Math.PI * 2);
          ctx.stroke();
        }
        ctx.setLineDash([]);

        ctx.restore();
      }'''

    new_hud_hook = '''        // Decennial milestone progress bar
        const barX = panelX + 14;
        const barY = panelY + 148;
        const barW = 390;
        ctx.fillStyle = '#0f172a';
        ctx.fillRect(barX, barY, barW, 14);
        ctx.strokeStyle = '#f472b6';
        ctx.strokeRect(barX, barY, barW, 14);
        ctx.fillStyle = '#f472b6';
        ctx.fillRect(barX + 2, barY + 2, barW - 4, 10);
        ctx.fillStyle = '#ffffff';
        ctx.font = '8px monospace';
        ctx.fillText("DECENNIAL ARCHIVE REACHED: 10 NIGHTS / 54.3 cm SEDIMENT COLUMN", barX + 50, barY + 10);

        // Coronal vortex wake rings trailing from Enypniastes
        ctx.strokeStyle = 'rgba(244, 114, 182, 0.45)';
        ctx.lineWidth = 0.9;
        ctx.setLineDash([4, 4]);
        for (let r = 1; r <= 3; r++) {
          ctx.beginPath();
          ctx.ellipse(enypniastes.x, enypniastes.y + r * 22, 28 + r * 14, 10 + r * 5, 0, 0, Math.PI * 2);
          ctx.stroke();
        }
        ctx.setLineDash([]);

        ctx.restore();
      }

      // Mode 12: Pinnata Duet // Bigfin Acoustics & Barreleye Optics HUD (Night 011)
      if (currentMode === 12) {
        ctx.save();
        const panelX = 24;
        const panelY = 85;
        const panelW = 430;
        const panelH = 186;

        ctx.fillStyle = 'rgba(15, 23, 42, 0.85)';
        ctx.strokeStyle = '#34d399';
        ctx.lineWidth = 1.2;
        ctx.fillRect(panelX, panelY, panelW, panelH);
        ctx.strokeRect(panelX, panelY, panelW, panelH);

        ctx.fillStyle = '#34d399';
        ctx.font = '10px monospace';
        ctx.fillText("PINNATA DUET // BIGFIN ACOUSTICS & BARRELEYE OPTICS HUD", panelX + 14, panelY + 20);

        ctx.fillStyle = '#c084fc';
        ctx.font = '9px monospace';
        ctx.fillText("MAGNAPINNA HADALIS: 10-FILAMENT ACOUSTIC ARRAY [7.4m VIRTUAL REACH]", panelX + 14, panelY + 38);
        ctx.fillText("ELBOW ARTICULATION: 89.4° // TACTILE SHEAR SENSITIVITY: 0.012 m/s", panelX + 14, panelY + 54);
        ctx.fillText("FILAMENT TENSION: 0.042 N // LATERAL EDDY DETECTION ACTIVE", panelX + 14, panelY + 70);

        ctx.fillStyle = '#a7f3d0';
        ctx.fillText("MACROPINNA MICROSTOMA: LIVING CRYSTAL CANOPY & ROTATING EYES", panelX + 14, panelY + 88);
        ctx.fillText("OCULAR PITCH: 76.5° UPWARD // RHODOPSIN BANDPASS: 488–515 nm", panelX + 14, panelY + 104);
        ctx.fillText("CRANIAL HYDROSTATIC PRESSURE: 78.4 MPa // 3D FIN HOVER STABILITY: 99.8%", panelX + 14, panelY + 120);

        ctx.fillStyle = '#38bdf8';
        ctx.fillText("STRATIGRAPHIC ARCHIVE: 11 NOCTURNAL EPOCHS // 57.5 cm TOTAL CORE", panelX + 14, panelY + 136);

        // Progress bar for 11 epochs
        const barX = panelX + 14;
        const barY = panelY + 150;
        const barW = 400;
        ctx.fillStyle = '#064e3b';
        ctx.fillRect(barX, barY, barW, 14);
        ctx.strokeStyle = '#34d399';
        ctx.strokeRect(barX, barY, barW, 14);
        ctx.fillStyle = '#10b981';
        ctx.fillRect(barX + 2, barY + 2, barW - 4, 10);
        ctx.fillStyle = '#ffffff';
        ctx.font = '8px monospace';
        ctx.fillText("UNDECENNIAL ARCHIVE: 11/11 EPOCHS ACTIVE [57.5 cm STRATIGRAPHY]", barX + 50, barY + 10);

        // Visual Overlay: Acoustic streamline vectors descending from Bigfin elbows
        ctx.strokeStyle = 'rgba(192, 132, 252, 0.45)';
        ctx.lineWidth = 1.0;
        ctx.setLineDash([5, 5]);
        for (let a = -4; a <= 4; a++) {
          const ex = magnapinna.x + a * 15;
          ctx.beginPath();
          ctx.moveTo(ex, magnapinna.y + 50);
          ctx.lineTo(ex + Math.sin(timestamp * 0.002 + a) * 16, magnapinna.y + 260);
          ctx.stroke();
        }
        ctx.setLineDash([]);

        // Visual Overlay: Green sight cone projection from Barreleye
        ctx.strokeStyle = 'rgba(52, 211, 153, 0.45)';
        ctx.lineWidth = 1.0;
        ctx.setLineDash([4, 4]);
        ctx.beginPath();
        ctx.moveTo(barreleye.x - 14, barreleye.y - 12);
        ctx.lineTo(barreleye.x - 45, barreleye.y - 180);
        ctx.moveTo(barreleye.x + 4, barreleye.y - 12);
        ctx.lineTo(barreleye.x + 35, barreleye.y - 180);
        ctx.stroke();
        ctx.setLineDash([]);

        ctx.restore();
      }'''
    assert old_hud_hook in html, "old_hud_hook not found"
    html = html.replace(old_hud_hook, new_hud_hook, 1)

    # 11. Stratum XI in Seafloor Sediment Rendering
    old_strata_draw = '''        // Barite needles & deciduous photocyte flakes in Stratum X (Night 010)
        ctx.fillStyle = '#f472b6';
        for (let i = 0; i < 36; i++) {
          const mx = (i * 41 + 17) % width;
          const my = height - 130 + Math.sin(i * 2.7) * 2.8;
          ctx.fillRect(mx, my, 2.4, 1.6);
        }
        ctx.fillStyle = '#fef08a';
        for (let i = 0; i < 20; i++) {
          const mx = (i * 67 + 23) % width;
          const my = height - 129 + Math.cos(i * 3.3) * 2.0;
          ctx.fillRect(mx, my, 2.0, 2.0);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#f472b6';
          ctx.fillText("STRATUM X // NIGHT 010: XENOPHYOPHORE AGGLUTINATE & SIALIC VEIL [0–3.5cm]", 24, height - 170);'''

    new_strata_draw = '''        // Barite needles & deciduous photocyte flakes in Stratum X (Night 010)
        ctx.fillStyle = '#f472b6';
        for (let i = 0; i < 36; i++) {
          const mx = (i * 41 + 17) % width;
          const my = height - 130 + Math.sin(i * 2.7) * 2.8;
          ctx.fillRect(mx, my, 2.4, 1.6);
        }
        ctx.fillStyle = '#fef08a';
        for (let i = 0; i < 20; i++) {
          const mx = (i * 67 + 23) % width;
          const my = height - 129 + Math.cos(i * 3.3) * 2.0;
          ctx.fillRect(mx, my, 2.0, 2.0);
        }

        // Stratum XI: Gladius chitin, statolith prisms & ocular rhodopsin (Night 011)
        ctx.fillStyle = '#c084fc';
        for (let i = 0; i < 34; i++) {
          const mx = (i * 37 + 13) % width;
          const my = height - 133 + Math.sin(i * 2.4) * 2.5;
          ctx.fillRect(mx, my, 2.6, 1.5);
        }
        ctx.fillStyle = '#34d399';
        for (let i = 0; i < 24; i++) {
          const mx = (i * 59 + 29) % width;
          const my = height - 132 + Math.cos(i * 3.1) * 2.0;
          ctx.fillRect(mx, my, 2.2, 1.8);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#c084fc';
          ctx.fillText("STRATUM XI // NIGHT 011: BIGFIN GLADIUS & BARRELEYE LENS [0–3.2cm]", 24, height - 186);
          ctx.fillStyle = '#f472b6';
          ctx.fillText("STRATUM X // NIGHT 010: XENOPHYOPHORE AGGLUTINATE & SIALIC VEIL [3.2–6.7cm]", 24, height - 170);'''
    assert old_strata_draw in html, "old_strata_draw not found"
    html = html.replace(old_strata_draw, new_strata_draw, 1)

    # 12. Main canvas draw loop: Update & draw magnapinna and barreleye
    old_loop_draw = '''      // Update & Draw Pelagic Holothurian Dreamer & Xenophyophore Labyrinth (Night 010)
      xenophyophore.draw(ctx, width, height, timestamp, tideCurrent);
      enypniastes.draw(ctx, width, height, timestamp, tideCurrent);'''

    new_loop_draw = '''      // Update & Draw Pelagic Holothurian Dreamer & Xenophyophore Labyrinth (Night 010)
      xenophyophore.draw(ctx, width, height, timestamp, tideCurrent);
      enypniastes.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Bigfin Squid & Barreleye Fish (Night 011)
      magnapinna.draw(ctx, width, height, timestamp, tideCurrent);
      barreleye.draw(ctx, width, height, timestamp, tideCurrent);'''
    assert old_loop_draw in html, "old_loop_draw not found"
    html = html.replace(old_loop_draw, new_loop_draw, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Successfully patched index.html for Night 011!")

if __name__ == "__main__":
    patch_index()
