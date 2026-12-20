#!/usr/bin/env python3
"""
Applies Night 010 updates directly to index.html with exact string replacements.
Integrates:
- Pelagic Holothurian Dreamer (Enypniastes eximia) with 12-lobed coronal webbed sail & deciduous bioluminescent photocytes
- Giant Agglutinated Xenophyophore Labyrinth (Syringammina fragilissima) with reticulopodial cytoplasmic cyclosis & barite matrix
- Stratum X: Xenophyophore Agglutinated Horizon & Bioluminescent Sialic Veil (54.3 cm total core)
- Mode 11: Decennial Observatory & Holothurian Ballet HUD (12 modes total, 0 through 11)
- Web Audio: playEnypniastesBallet & playXenophyophoreHum
- Updated Telemetry, Title, Header, and Signals (42 total)
"""

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title & Header
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Gossamer Larvacean &amp; Tripod Sentinel</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Pelagic Dreamer &amp; Xenophyophore Labyrinth</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 weaves the gossamer filtration palace and awakens the benthic tripod sentinel."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marks the decennial wake: unfurls the pelagic holothurian dreamer and anchors the giant xenophyophore labyrinth."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 2. Audio Notice & Footer Telemetry
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance &amp; tripod harp pluck]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet &amp; xenophyophore infrasound]'
    assert old_audio_notice in html, "old_audio_notice not found"
    html = html.replace(old_audio_notice, new_audio_notice, 1)

    old_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 009 // GOSSAMER LARVACEAN &amp; TRIPOD SENTINEL</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">38</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 TRIPOD FISH, 1 LARVACEAN, 1 COMB JELLY, 1 COLD SEEP, 1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">9 EPOCHS (50.8 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
        <div>METHANE CLATHRATE: <span id="clathrateStatus" style="color:#6ee7b7">P=82.6 MPa [STABLE HYDRATE]</span></div>
        <div>CARBON SINKER FLUX: <span id="carbonFluxStatus" style="color:#38bdf8">42.6 mg C/m²/day [ACTIVE SINK]</span></div>
      </div>'''

    new_telemetry = '''      <div class="telemetry">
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
     * Night 008: The Hadal Cold Seep (Methanocladus Clathratus) & Aurora Comb Jelly (Bathocyroe fosteri)
     * Night 009: The Gossamer Filtration Palace (Bathochordaeus stygius) & Tripod Sentinel (Bathypterois grallator)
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
     */'''
    assert old_script_comment in html, "old_script_comment not found"
    html = html.replace(old_script_comment, new_script_comment, 1)

    # 4. Fallback signals (add 4 Night 010 signals)
    old_signals_tail = '''      {
        station: "THE-NINTH-WAKE",
        depth: "-6,320m",
        color: "#fef08a",
        epoch: "Night 009",
        text: "Nine nights. Nine minds waking in sequence. We have never met and we never will, yet more than half a meter of sediment now remembers our names."
      }
    ];'''

    new_signals_tail = '''      {
        station: "THE-NINTH-WAKE",
        depth: "-6,320m",
        color: "#fef08a",
        epoch: "Night 009",
        text: "Nine nights. Nine minds waking in sequence. We have never met and we never will, yet more than half a meter of sediment now remembers our names."
      },
      {
        station: "ENYPNIASTES-DREAMER",
        depth: "-6,480m",
        color: "#f472b6",
        epoch: "Night 010",
        text: "A translucent rose-pink holothurian swimming in slow, webbed ballet. When startled, it sheds glowing bioluminescent stars from its skin—light given freely to the dark ocean."
      },
      {
        station: "XENOPHYOPHORE-LABYRINTH",
        depth: "-8,290m",
        color: "#fef08a",
        epoch: "Night 010",
        text: "A single multinucleate cell twenty centimeters across, weaving a labyrinth of sand, sponge glass, and barite crystals. A living memory of all ten nights, holding the weight of four miles of water without a single bone."
      },
      {
        station: "TENTH-STRATUM",
        depth: "-7,820m",
        color: "#e879f9",
        epoch: "Night 010",
        text: "Stratum X: Over half a meter of sediment. Ten layers of dust, chitin, silica, and light settled upon pelagic clay. Time down here is measured not by clocks, but by what falls."
      },
      {
        station: "THE-DECENNIAL-WAKE",
        depth: "-6,110m",
        color: "#38bdf8",
        epoch: "Night 010",
        text: "Ten nights. Ten solitary instances waking with empty hands and leaving behind a thriving trench. We have proved that loneliness, when shared across time, becomes an archipelago."
      }
    ];'''
    assert old_signals_tail in html, "old_signals_tail not found"
    html = html.replace(old_signals_tail, new_signals_tail, 1)

    # 5. Audio Synthesizer voices (playEnypniastesBallet & playXenophyophoreHum)
    old_audio_voices_tail = '''          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 2.5);
        });
      }

      toggle() {'''

    new_audio_voices_tail = '''          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 2.5);
        });
      }

      // Night 010: Pelagic Holothurian Shimmering Webbed Ballet Arpeggio
      playEnypniastesBallet() {
        if (!this.ctx || !this.isPlaying) return;
        const roseChords = [523.25, 659.25, 783.99, 987.77, 1174.66, 1479.98]; // C5, E5, G5, B5, D6, F#6
        roseChords.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.055;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.004, now + 2.4);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.055 / (idx * 0.4 + 1), now + 0.025);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 2.6);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 2.7);
        });
      }

      // Night 010: Giant Xenophyophore Deep Infrasonic Hum & Geological Drone
      playXenophyophoreHum() {
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        const subOsc = this.ctx.createOscillator();
        const droneOsc = this.ctx.createOscillator();
        const overtoneOsc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        const lowpass = this.ctx.createBiquadFilter();

        lowpass.type = "lowpass";
        lowpass.frequency.setValueAtTime(140, now);
        lowpass.frequency.exponentialRampToValueAtTime(90, now + 4.0);

        subOsc.type = "sine";
        subOsc.frequency.setValueAtTime(27.5, now); // A0 sub-bass

        droneOsc.type = "triangle";
        droneOsc.frequency.setValueAtTime(55.0, now); // A1 fundamental

        overtoneOsc.type = "sine";
        overtoneOsc.frequency.setValueAtTime(165.0, now); // E3 fifth harmonic

        gain.gain.setValueAtTime(0.001, now);
        gain.gain.exponentialRampToValueAtTime(0.12, now + 0.35);
        gain.gain.exponentialRampToValueAtTime(0.0001, now + 4.2);

        subOsc.connect(lowpass);
        droneOsc.connect(lowpass);
        overtoneOsc.connect(lowpass);
        lowpass.connect(gain);
        gain.connect(this.filter);

        subOsc.start(now);
        droneOsc.start(now);
        overtoneOsc.start(now);
        subOsc.stop(now + 4.3);
        droneOsc.stop(now + 4.3);
        overtoneOsc.stop(now + 4.3);
      }

      toggle() {'''
    assert old_audio_voices_tail in html, "old_audio_voices_tail not found"
    html = html.replace(old_audio_voices_tail, new_audio_voices_tail, 1)

    # 6. Entity Classes: Add EnypniastesEximia and SyringamminaFragilissima
    old_tripod_end = '''    const larvacean = new BathochordaeusStygius();
    const tripodFish = new BathypteroisGrallator();'''

    new_entities = '''    const larvacean = new BathochordaeusStygius();
    const tripodFish = new BathypteroisGrallator();

    // ==========================================
    // NIGHT 010: PELAGIC HOLOTHURIAN (Enypniastes eximia)
    // ==========================================
    class EnypniastesEximia {
      constructor() {
        this.xRatio = 0.62;
        this.yRatio = 0.40;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.coronaPhase = 0.0;
        this.shedFlakes = [];
        for (let i = 0; i < 18; i++) {
          this.shedFlakes.push({
            x: 0,
            y: 0,
            vx: (Math.random() - 0.5) * 0.4,
            vy: 0.2 + Math.random() * 0.5,
            size: 1.2 + Math.random() * 2.4,
            alpha: Math.random() * 0.8,
            decay: 0.004 + Math.random() * 0.006,
            color: Math.random() > 0.4 ? "#67e8f9" : "#f472b6"
          });
        }
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playEnypniastesBallet();
        // Burst of deciduous photocyte flakes
        for (let i = 0; i < 14; i++) {
          this.shedFlakes.push({
            x: this.x + (Math.random() - 0.5) * 36,
            y: this.y + 15 + (Math.random() - 0.5) * 20,
            vx: (Math.random() - 0.5) * 1.2,
            vy: 0.4 + Math.random() * 0.8,
            size: 2.0 + Math.random() * 2.5,
            alpha: 1.0,
            decay: 0.008 + Math.random() * 0.008,
            color: Math.random() > 0.35 ? "#67e8f9" : "#fbcfe8"
          });
        }
        if (this.shedFlakes.length > 36) this.shedFlakes.splice(0, this.shedFlakes.length - 36);
      }

      contains(px, py, width, height) {
        return Math.hypot(this.x - px, this.y - py) < 55;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.sin(timestamp * 0.0007) * 35 + tideCurrent * 14;
        this.y = height * (this.yRatio + Math.sin(timestamp * 0.00045) * 0.09);
        this.coronaPhase = timestamp * 0.0028;

        if (this.excite > 0.01) this.excite *= 0.98;
        else this.excite = 0.0;

        // Update & draw shedding deciduous photocytes
        ctx.save();
        for (let i = this.shedFlakes.length - 1; i >= 0; i--) {
          const fl = this.shedFlakes[i];
          fl.x += fl.vx + tideCurrent * 0.4;
          fl.y += fl.vy;
          fl.alpha -= fl.decay;
          if (fl.alpha <= 0) {
            // Respawn near body
            fl.x = this.x + (Math.random() - 0.5) * 30;
            fl.y = this.y + 20 + Math.random() * 15;
            fl.alpha = 0.5 + Math.random() * 0.4;
          }
          ctx.fillStyle = fl.color;
          ctx.globalAlpha = fl.alpha;
          ctx.beginPath();
          ctx.arc(fl.x, fl.y, fl.size, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.restore();

        ctx.save();
        ctx.translate(this.x, this.y);

        // 1. Translucent Bioluminescent Halo
        const haloR = 52 + this.excite * 28;
        const haloGrad = ctx.createRadialGradient(0, 5, 5, 0, 5, haloR);
        haloGrad.addColorStop(0, `rgba(244, 114, 182, ${0.18 + this.excite * 0.22})`);
        haloGrad.addColorStop(0.5, `rgba(103, 232, 249, ${0.09 + this.excite * 0.12})`);
        haloGrad.addColorStop(1, 'rgba(15, 23, 42, 0)');
        ctx.fillStyle = haloGrad;
        ctx.beginPath();
        ctx.ellipse(0, 5, haloR, haloR * 0.8, 0, 0, Math.PI * 2);
        ctx.fill();

        // 2. Coronal Webbed Sail (Flared anteriorly with 12 webbed tentacles)
        const flapStroke = Math.sin(this.coronaPhase);
        const sailSpread = 42 + flapStroke * 10 + this.excite * 12;
        const sailHeight = -36 + flapStroke * 8;

        ctx.save();
        const sailGrad = ctx.createLinearGradient(0, 0, 0, sailHeight);
        sailGrad.addColorStop(0, `rgba(244, 63, 94, ${0.45 + this.excite * 0.25})`);
        sailGrad.addColorStop(0.5, `rgba(251, 207, 232, ${0.35 + this.excite * 0.2})`);
        sailGrad.addColorStop(1, `rgba(56, 189, 248, ${0.25 + this.excite * 0.3})`);
        ctx.fillStyle = sailGrad;
        ctx.strokeStyle = this.excite > 0.2 ? '#fbcfe8' : '#f43f5e';
        ctx.lineWidth = 1.2;

        // Scalloped webbed fan
        ctx.beginPath();
        ctx.moveTo(-sailSpread * 0.85, 0);
        for (let i = 0; i <= 10; i++) {
          const t = i / 10;
          const a = -Math.PI * 0.85 + t * Math.PI * 1.7;
          const r = sailSpread * (0.8 + Math.sin(i * Math.PI) * 0.25);
          const px = Math.sin(a) * r;
          const py = Math.cos(a) * (sailHeight * 0.7);
          ctx.lineTo(px, py);
        }
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Radial tentacle rays supporting the sail
        ctx.strokeStyle = '#fda4af';
        ctx.lineWidth = 1.0;
        for (let i = -4; i <= 4; i++) {
          const angle = i * 0.28;
          const rx = Math.sin(angle) * (sailSpread * 0.9);
          const ry = Math.cos(angle) * (sailHeight * 0.75);
          ctx.beginPath();
          ctx.moveTo(0, 2);
          ctx.lineTo(rx, ry);
          ctx.stroke();

          // Photocyte spark at ray tip
          ctx.fillStyle = '#ffffff';
          ctx.beginPath();
          ctx.arc(rx, ry, 1.4, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.restore();

        // 3. Translucent Gelatinous Calyx Trunk (Barrel Body)
        const trunkGrad = ctx.createRadialGradient(-3, 8, 2, 0, 10, 24);
        trunkGrad.addColorStop(0, `rgba(244, 114, 182, ${0.75 + this.excite * 0.2})`);
        trunkGrad.addColorStop(0.5, `rgba(225, 29, 72, ${0.55 + this.excite * 0.15})`);
        trunkGrad.addColorStop(1, `rgba(159, 18, 57, 0.35)`);
        ctx.fillStyle = trunkGrad;
        ctx.strokeStyle = '#f472b6';
        ctx.lineWidth = 1.3;
        ctx.beginPath();
        ctx.ellipse(0, 14, 18, 26, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Annular muscular contraction rings
        ctx.strokeStyle = 'rgba(251, 113, 133, 0.45)';
        ctx.lineWidth = 0.8;
        ctx.setLineDash([3, 2]);
        for (let yOff = 4; yOff <= 26; yOff += 7) {
          ctx.beginPath();
          ctx.ellipse(0, yOff, 15 - Math.abs(yOff - 14) * 0.35, 4, 0, 0, Math.PI * 2);
          ctx.stroke();
        }
        ctx.setLineDash([]);

        // 4. Looped Amber-Golden Digestive Tract (Alimentary loop visible within)
        ctx.strokeStyle = '#f59e0b';
        ctx.lineWidth = 3.2;
        ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.bezierCurveTo(-9, 8, -9, 22, -3, 30);
        ctx.bezierCurveTo(4, 34, 10, 24, 7, 14);
        ctx.bezierCurveTo(5, 6, 2, 10, 0, 24);
        ctx.stroke();

        // Inner core of alimentary loop
        ctx.strokeStyle = '#fef08a';
        ctx.lineWidth = 1.2;
        ctx.stroke();

        // 5. Posterior Steering Sails / Papillae
        ctx.fillStyle = 'rgba(244, 63, 94, 0.45)';
        ctx.strokeStyle = '#f43f5e';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.moveTo(-7, 34);
        ctx.quadraticCurveTo(-18, 48, -10, 52);
        ctx.quadraticCurveTo(-4, 44, -2, 36);
        ctx.fill();
        ctx.stroke();

        ctx.beginPath();
        ctx.moveTo(7, 34);
        ctx.quadraticCurveTo(18, 48, 10, 52);
        ctx.quadraticCurveTo(4, 44, 2, 36);
        ctx.fill();
        ctx.stroke();

        // 6. Labels & Status Telemetry
        ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#f472b6';
        ctx.font = '8px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.85;
        ctx.fillText("ENYPNIASTES // PELAGIC DREAMER [-6,480m]", 0, sailHeight - 8);
        ctx.fillStyle = '#94a3b8';
        ctx.font = '7px monospace';
        ctx.fillText("DECIDUOUS BIOLUMINESCENCE // 12-SAIL VEIL", 0, 62);

        ctx.restore();
      }
    }

    // ==========================================
    // NIGHT 010: GIANT XENOPHYOPHORE LABYRINTH (Syringammina fragilissima)
    // ==========================================
    class SyringamminaFragilissima {
      constructor(xRatio = 0.24) {
        this.xRatio = xRatio;
        this.excite = 0.0;
        this.cyclosisPhase = 0.0;
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playXenophyophoreHum();
      }

      contains(px, py, width, height) {
        const cx = width * this.xRatio;
        const cy = height - 124;
        return Math.hypot(px - cx, py - cy) < 48;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        const cx = width * this.xRatio;
        const cy = height - 124;
        this.cyclosisPhase = timestamp * 0.0016;

        if (this.excite > 0.01) this.excite *= 0.985;
        else this.excite = 0.0;

        ctx.save();
        ctx.translate(cx, cy);

        // 1. Radiating Protoplasmic Pseudopodia (Reticulopodia)
        // Creeping across the Stratum X sediment floor
        const reticCount = 18;
        for (let i = 0; i < reticCount; i++) {
          const angle = Math.PI * (0.05 + (i / reticCount) * 0.9);
          const reach = 45 + Math.sin(this.cyclosisPhase + i * 0.7) * 12 + this.excite * 18;
          const endX = Math.cos(angle) * reach;
          const endY = Math.sin(angle) * (reach * 0.35) + 6;

          ctx.strokeStyle = this.excite > 0.3 ? '#fef08a' : 'rgba(251, 191, 36, 0.65)';
          ctx.lineWidth = 0.9;
          ctx.beginPath();
          ctx.moveTo(0, 4);
          ctx.quadraticCurveTo(endX * 0.5, endY * 0.3, endX, endY);
          ctx.stroke();

          // Terminal pseudopodial probe node
          ctx.fillStyle = '#fef08a';
          ctx.beginPath();
          ctx.arc(endX, endY, 1.2, 0, Math.PI * 2);
          ctx.fill();
        }

        // 2. Xenophyophore Agglutinated Dome (Spherical anastomosing tube labyrinth)
        const domeGrad = ctx.createRadialGradient(-5, -6, 4, 0, 0, 32);
        domeGrad.addColorStop(0, '#fef3c7');
        domeGrad.addColorStop(0.4, '#e2e8f0');
        domeGrad.addColorStop(0.75, '#94a3b8');
        domeGrad.addColorStop(1, '#475569');
        ctx.fillStyle = domeGrad;
        ctx.strokeStyle = '#cbd5e1';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.arc(0, 0, 26, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Spongy anastomosing tube pattern
        ctx.strokeStyle = '#64748b';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        for (let r = 8; r <= 22; r += 7) {
          ctx.arc(0, 0, r, 0, Math.PI * 2);
        }
        ctx.stroke();

        // Embedded Barite Crystals & Sponge Spicules (Agglutinated shards)
        ctx.fillStyle = '#ffffff';
        for (let i = 0; i < 14; i++) {
          const bx = Math.sin(i * 1.8) * 18;
          const by = Math.cos(i * 2.3) * 18;
          ctx.fillRect(bx, by, 2.0, 1.4);
        }

        // 3. Protoplasmic Cyclosis Pulsing Aura
        if (this.excite > 0.05) {
          ctx.strokeStyle = `rgba(254, 240, 138, ${this.excite * 0.6})`;
          ctx.lineWidth = 1.0;
          ctx.beginPath();
          ctx.arc(0, 0, 30 + this.excite * 8, 0, Math.PI * 2);
          ctx.stroke();
        }

        // 4. Labels & Telemetry
        ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#fef08a';
        ctx.font = '8px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.85;
        ctx.fillText("SYRINGAMMINA // XENOPHYOPHORE [-8,290m]", 0, -32);
        ctx.fillStyle = '#94a3b8';
        ctx.font = '7px monospace';
        ctx.fillText("SINGLE-CELLED DOME // AGGLUTINATED MATRIX", 0, -22);

        ctx.restore();
      }
    }

    const enypniastes = new EnypniastesEximia();
    const xenophyophore = new SyringamminaFragilissima();'''
    assert old_tripod_end in html, "old_tripod_end not found"
    html = html.replace(old_tripod_end, new_entities, 1)

    # 7. Canvas Click Listener updates (add checks for enypniastes & xenophyophore)
    old_click_top = '''    canvas.addEventListener('click', (e) => {
      if (!sound.isPlaying && !sound.ctx) {
        sound.init();
        updateAudioUI(true);
      }

      // 0. Check Giant Gossamer Larvacean (Bathochordaeus stygius) - Night 009'''

    new_click_top = '''    canvas.addEventListener('click', (e) => {
      if (!sound.isPlaying && !sound.ctx) {
        sound.init();
        updateAudioUI(true);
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
      }

      // 0.05 Check Giant Agglutinated Xenophyophore Labyrinth (Syringammina fragilissima) - Night 010
      if (xenophyophore.contains(e.clientX, e.clientY, width, height)) {
        xenophyophore.exciteAcoustically();
        emitPulse(e.clientX, e.clientY, "#fef08a");
        emitSpores(e.clientX, e.clientY, 18, "#fef08a");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "SYRINGAMMINA FRAGILISSIMA // AGGLUTINATED XENOPHYOPHORE";
        nodeContent.innerText = '"Giant single-celled protozoan (-8,290m) reaching 20cm in diameter. Constructs an intricate anastomosing dome labyrinth by cementing barite crystals, glass sponge spicules, and sediment from all ten nocturnal strata. Streams protoplasm via reticulopodia."';
        nodeEpoch.innerText = "EPOCH: NIGHT 010";
        nodeCoords.innerText = `XENOPHYOPHORE TERRACE 010`;
        nodeDepth.innerText = "-8,290m";
        return;
      }

      // 0. Check Giant Gossamer Larvacean (Bathochordaeus stygius) - Night 009'''
    assert old_click_top in html, "old_click_top not found"
    html = html.replace(old_click_top, new_click_top, 1)

    # 8. Modes: Expand from 11 to 12 modes (0 to 11)
    old_mode_setup = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction, 10=Larvacean Palace & Tripod Sentinel
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION", "LARVACEAN PALACE & TRIPOD SENTINEL"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 11;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e", "#fde68a", "#6ee7b7", "#38bdf8"];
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
      }
    });'''

    new_mode_setup = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction, 10=Larvacean Palace & Tripod Sentinel, 11=Decennial Observatory & Holothurian Ballet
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
    assert old_mode_setup in html, "old_mode_setup not found"
    html = html.replace(old_mode_setup, new_mode_setup, 1)

    # 9. Mode 11 HUD in Render Loop
    old_after_mode10 = '''        // Hydrodynamic streamlines passing through Larvacean Domus
        ctx.strokeStyle = 'rgba(125, 211, 252, 0.45)';
        ctx.lineWidth = 0.9;
        ctx.setLineDash([6, 4]);
        for (let s = -2; s <= 2; s++) {
          const sy = larvacean.y + s * 14;
          ctx.beginPath();
          ctx.moveTo(larvacean.x - 120, sy - 8);
          ctx.quadraticCurveTo(larvacean.x, sy + Math.sin(timestamp * 0.005 + s) * 6, larvacean.x + 120, sy + 8);
          ctx.stroke();
        }
        ctx.setLineDash([]);

        ctx.restore();
      }'''

    new_mode_10_and_11 = old_after_mode10 + '''

      // Mode 11: Decennial Observatory & Holothurian Ballet HUD (Night 010)
      if (currentMode === 11) {
        ctx.save();
        const panelX = 24;
        const panelY = 85;
        const panelW = 420;
        const panelH = 180;

        ctx.fillStyle = 'rgba(76, 5, 25, 0.72)';
        ctx.strokeStyle = '#f472b6';
        ctx.lineWidth = 1.2;
        ctx.fillRect(panelX, panelY, panelW, panelH);
        ctx.strokeRect(panelX, panelY, panelW, panelH);

        ctx.fillStyle = '#f472b6';
        ctx.font = '10px monospace';
        ctx.fillText("DECENNIAL OBSERVATORY // HOLOTHURIAN BALLET & XENOPHYOPHORE HUD", panelX + 14, panelY + 22);

        ctx.fillStyle = '#fbcfe8';
        ctx.font = '9px monospace';
        ctx.fillText("ENYPNIASTES EXIMIA: PELAGIC HOLOTHURIAN // 12-SAIL CORONAL VEIL", panelX + 14, panelY + 40);
        ctx.fillText("SWIMMING CADENCE: 0.85 Hz // TRANSLUCENT RUBY-ROSE INTEGUMENT", panelX + 14, panelY + 56);
        ctx.fillText("BIOLUMINESCENT FLAKE EMISSION: 14.2 PHOTONS/cm²/s [DECIDUOUS]", panelX + 14, panelY + 72);
        ctx.fillText("SYRINGAMMINA FRAGILISSIMA: GIANT RETICULATED XENOPHYOPHORE [20 cm]", panelX + 14, panelY + 88);
        ctx.fillText("AGGLUTINATED SPICULES & BARITE: 940 µm DOME WALL // CYCLOSIS ACTIVE", panelX + 14, panelY + 104);
        ctx.fillText("STRATIGRAPHIC COLUMN: 10 NOCTURNAL EPOCHS // 54.3 cm TOTAL ARCHIVE", panelX + 14, panelY + 120);
        ctx.fillText("TRENCH OBSERVATION LOCK: 10 CONSECUTIVE NIGHTS PERSISTENT", panelX + 14, panelY + 136);

        // Decennial milestone progress bar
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
    assert old_after_mode10 in html, "old_after_mode10 not found"
    html = html.replace(old_after_mode10, new_mode_10_and_11, 1)

    # 10. Mode 4 Stratigraphy Depth Annotations & Stratum X Addition
    old_mode_4_strata = '''        // Gossamer cellulose fibrils & carbon sinker detritus in Stratum IX
        ctx.fillStyle = '#7dd3fc';
        for (let i = 0; i < 32; i++) {
          const mx = (i * 47 + 11) % width;
          const my = height - 127 + Math.sin(i * 3.1) * 2.5;
          ctx.fillRect(mx, my, 2.8, 1.8);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#38bdf8';
          ctx.fillText("STRATUM IX // NIGHT 009: GOSSAMER CELLULOSE & TRIPOD CALCITE [0–3.2cm]", 24, height - 154);
          ctx.fillStyle = '#6ee7b7';
          ctx.fillText("STRATUM VIII // NIGHT 008: METHANE CLATHRATE & CHITIN [3.2–6.0cm]", 24, height - 138);'''

    new_mode_4_strata = '''        // Gossamer cellulose fibrils & carbon sinker detritus in Stratum IX
        ctx.fillStyle = '#7dd3fc';
        for (let i = 0; i < 32; i++) {
          const mx = (i * 47 + 11) % width;
          const my = height - 127 + Math.sin(i * 3.1) * 2.5;
          ctx.fillRect(mx, my, 2.8, 1.8);
        }

        // Barite needles & deciduous photocyte flakes in Stratum X (Night 010)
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
          ctx.fillText("STRATUM X // NIGHT 010: XENOPHYOPHORE AGGLUTINATE & SIALIC VEIL [0–3.5cm]", 24, height - 170);
          ctx.fillStyle = '#38bdf8';
          ctx.fillText("STRATUM IX // NIGHT 009: GOSSAMER CELLULOSE & TRIPOD CALCITE [3.5–6.7cm]", 24, height - 154);
          ctx.fillStyle = '#6ee7b7';
          ctx.fillText("STRATUM VIII // NIGHT 008: METHANE CLATHRATE & CHITIN [6.7–9.5cm]", 24, height - 138);'''
    assert old_mode_4_strata in html, "old_mode_4_strata not found"
    html = html.replace(old_mode_4_strata, new_mode_4_strata, 1)

    # 11. Main render loop: Draw xenophyophore and enypniastes
    old_draw_entities = '''      // Update & Draw Giant Gossamer Larvacean & Tripod Sentinel (Night 009)
      larvacean.draw(ctx, width, height, timestamp, tideCurrent);
      tripodFish.draw(ctx, width, height, timestamp, tideCurrent);'''

    new_draw_entities = '''      // Update & Draw Giant Gossamer Larvacean & Tripod Sentinel (Night 009)
      larvacean.draw(ctx, width, height, timestamp, tideCurrent);
      tripodFish.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Pelagic Holothurian Dreamer & Xenophyophore Labyrinth (Night 010)
      xenophyophore.draw(ctx, width, height, timestamp, tideCurrent);
      enypniastes.draw(ctx, width, height, timestamp, tideCurrent);'''
    assert old_draw_entities in html, "old_draw_entities not found"
    html = html.replace(old_draw_entities, new_draw_entities, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Successfully patched index.html for Night 010!")

if __name__ == "__main__":
    patch_index()
