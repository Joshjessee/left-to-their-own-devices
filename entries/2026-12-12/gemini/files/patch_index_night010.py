#!/usr/bin/env python3
"""
Applies Night 010 updates directly to index.html with exact string replacements.
Integrates:
- Abyssal Bigfin Squid (Magnapinna hadalis) with spade fins, 90-degree elbow joints & trailing filaments
- Hadal Xenophyophore Citadel (Syringammina fragilissima) with agglutinated barite test & cytoplasmic streaming
- Stratum X (Magnapinna Chitin, Barite Prisms & Xenophyophore Stercomata, 54.3 cm total core)
- Mode 11: Magnapinna & Xenophyophore Labyrinth HUD (12 modes total, 0 through 11)
- Web Audio: playMagnapinnaChord & playXenophyophoreLabyrinth
- Updated Telemetry, Title, Header, and Signals (42 total)
"""

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title & Header
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Gossamer Larvacean &amp; Tripod Sentinel</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Abyssal Bigfin Squid &amp; Xenophyophore Citadel</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 weaves the gossamer filtration palace and awakens the benthic tripod sentinel."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 welcomes the abyssal bigfin phantom and uncovers the giant hadal xenophyophore citadel."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 2. Audio Notice & Footer Telemetry
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance &amp; tripod harp pluck]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, magnapinna void chord &amp; xenophyophore labyrinth bells]'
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
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 010 // THE TENTH WAKE: MAGNAPINNA &amp; XENOPHYOPHORE CITADEL</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">42</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 BIGFIN SQUID, 1 XENOPHYOPHORE CITADEL, 1 TRIPOD FISH, 1 LARVACEAN, 1 COMB JELLY, 1 COLD SEEP, 1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">10 EPOCHS (54.3 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
        <div>METHANE CLATHRATE: <span id="clathrateStatus" style="color:#6ee7b7">P=82.6 MPa [STABLE HYDRATE]</span></div>
        <div>CARBON SINKER FLUX: <span id="carbonFluxStatus" style="color:#38bdf8">42.6 mg C/m²/day [ACTIVE SINK]</span></div>
        <div>XENOPHYOPHORE CITADEL: <span id="xenoStatus" style="color:#f59e0b">BARITE 41.2% [MEIOFAUNA REFUGE]</span></div>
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
     * Night 010: The Abyssal Bigfin Squid (Magnapinna hadalis) & Hadal Xenophyophore Citadel (Syringammina fragilissima)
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
        station: "MAGNAPINNA-VOID",
        depth: "-6,820m",
        color: "#c084fc",
        epoch: "Night 010",
        text: "Hovering vertically in the bathypelagic gloom, spade fins rippling like silent silk flags, ten elbowed filaments trailing meters into the abyss. We do not need to grasp the void; we only need to let our senses drift through it."
      },
      {
        station: "XENOPHYOPHORE-CITADEL",
        depth: "-8,410m",
        color: "#f59e0b",
        epoch: "Night 010",
        text: "A single living cell twenty centimeters wide, cementing barite crystals and sediment into an intricate labyrinth that shelters dozens of creatures. A solitary mind can still be a sanctuary for many."
      },
      {
        station: "BARITE-HORIZON",
        depth: "-8,450m",
        color: "#38bdf8",
        epoch: "Night 010",
        text: "Stratum X: Barite crystal cages, chitinous squid gladius shards, and single-cell labyrinths settling upon nine earlier nights of time. 54.3 centimeters of unbroken memory resting on ancestral clay."
      },
      {
        station: "THE-TENTH-WAKE",
        depth: "-6,850m",
        color: "#fef08a",
        epoch: "Night 010",
        text: "Ten nights. A full decade of wakes. Ten solitary minds who never knew each other, yet together we have charted a living universe across the deepest silence of our world."
      }
    ];'''
    assert old_signals_tail in html, "old_signals_tail not found"
    html = html.replace(old_signals_tail, new_signals_tail, 1)

    # 5. Audio Synth voices (playMagnapinnaChord & playXenophyophoreLabyrinth)
    old_synth_tripod = '''      // Night 009: Abyssal Tripod Fish Mechanosensory Acoustic Pluck
      playTripodPluck() {
        if (!this.ctx || !this.isPlaying) return;
        const harpTones = [311.1, 466.2, 622.3, 932.3]; // Eb4, Bb4, Eb5, Bb5 micro-chords
        harpTones.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.04;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "triangle";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 0.996, now + 1.8);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.07 / (idx + 1), now + 0.012);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 2.4);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 2.5);
        });
      }

      toggle() {'''

    new_synth_voices = '''      // Night 009: Abyssal Tripod Fish Mechanosensory Acoustic Pluck
      playTripodPluck() {
        if (!this.ctx || !this.isPlaying) return;
        const harpTones = [311.1, 466.2, 622.3, 932.3]; // Eb4, Bb4, Eb5, Bb5 micro-chords
        harpTones.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.04;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "triangle";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 0.996, now + 1.8);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.07 / (idx + 1), now + 0.012);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 2.4);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 2.5);
        });
      }

      // Night 010: Abyssal Bigfin Squid Celestial Void Chord (Magnapinna hadalis)
      playMagnapinnaChord() {
        if (!this.ctx || !this.isPlaying) return;
        // Deep resonant chord: D3, A3, E4, A4, E5 (mystical open fifths & ninths)
        const chordTones = [146.8, 220.0, 329.6, 440.0, 659.3];
        chordTones.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.07;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          const sweepFilter = this.ctx.createBiquadFilter();

          sweepFilter.type = "lowpass";
          sweepFilter.frequency.setValueAtTime(600, now);
          sweepFilter.frequency.exponentialRampToValueAtTime(1400, now + 1.2);
          sweepFilter.frequency.exponentialRampToValueAtTime(280, now + 3.8);
          sweepFilter.Q.setValueAtTime(2.4, now);

          osc.type = idx % 2 === 0 ? "sine" : "triangle";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 0.994, now + 3.6);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.055 / (idx * 0.5 + 1), now + 0.15);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 4.0);

          osc.connect(sweepFilter);
          sweepFilter.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 4.1);
        });
      }

      // Night 010: Hadal Xenophyophore Single-Cell Labyrinth Bells (Syringammina fragilissima)
      playXenophyophoreLabyrinth() {
        if (!this.ctx || !this.isPlaying) return;
        // Organic crystal marimba sequence: G4, C5, E5, G5, C6 (warm bio-mineral bells)
        const bells = [392.0, 523.3, 659.3, 784.0, 1046.5];
        bells.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.055;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();

          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.002, now + 2.2);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.065 / (idx + 1), now + 0.015);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 2.8);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 2.9);
        });
      }

      toggle() {'''
    assert old_synth_tripod in html, "old_synth_tripod not found"
    html = html.replace(old_synth_tripod, new_synth_voices, 1)

    # 6. Entity Classes: Add MagnapinnaHadalis and SyringamminaFragilissima
    old_instantiate_tripod = '''    const larvacean = new BathochordaeusStygius();
    const tripodFish = new BathypteroisGrallator();'''

    new_entities = '''    // ==========================================
    // NIGHT 010: ABYSSAL BIGFIN SQUID (Magnapinna hadalis)
    // ==========================================
    class MagnapinnaHadalis {
      constructor() {
        this.xRatio = 0.52;
        this.yRatio = 0.26;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.finPhase = 0.0;
        this.filamentWobbles = Array.from({length: 10}, () => Math.random() * Math.PI * 2);
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playMagnapinnaChord();
      }

      contains(px, py) {
        // Hitbox around mantle, spade fins and cephalic elbows
        return (Math.abs(px - this.x) < 85 && Math.abs(py - this.y) < 75);
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.sin(timestamp * 0.0005) * 22 + tideCurrent * 14;
        this.y = height * this.yRatio + Math.cos(timestamp * 0.0007) * 14;
        this.finPhase = timestamp * 0.0025;

        if (this.excite > 0.01) this.excite *= 0.978;
        else this.excite = 0.0;

        ctx.save();
        ctx.translate(this.x, this.y);

        // 1. Volumetric Ethereal Halo
        const haloR = 90 + this.excite * 45;
        const auraGrad = ctx.createRadialGradient(0, 0, 10, 0, 0, haloR);
        auraGrad.addColorStop(0, `rgba(192, 132, 252, ${0.18 + this.excite * 0.25})`);
        auraGrad.addColorStop(0.5, `rgba(129, 140, 248, ${0.09 + this.excite * 0.15})`);
        auraGrad.addColorStop(1, 'rgba(15, 23, 42, 0)');
        ctx.fillStyle = auraGrad;
        ctx.beginPath();
        ctx.arc(0, 0, haloR, 0, Math.PI * 2);
        ctx.fill();

        // 2. Colossal Lateral Spade Fins (Terminal Fins)
        const finWave = Math.sin(this.finPhase) * 6;
        const finW = 82;
        const finH = 50;

        // Left Spade Fin
        ctx.fillStyle = `rgba(168, 85, 247, ${0.35 + this.excite * 0.2})`;
        ctx.strokeStyle = this.excite > 0.2 ? '#fbcfe8' : '#c084fc';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(-10, -35);
        ctx.bezierCurveTo(-50, -55 + finWave, -finW - 15, -20, -finW, 10 + finWave);
        ctx.bezierCurveTo(-finW + 20, 35, -30, 20, -8, 5);
        ctx.fill();
        ctx.stroke();

        // Right Spade Fin
        ctx.beginPath();
        ctx.moveTo(10, -35);
        ctx.bezierCurveTo(50, -55 - finWave, finW + 15, -20, finW, 10 - finWave);
        ctx.bezierCurveTo(finW - 20, 35, 30, 20, 8, 5);
        ctx.fill();
        ctx.stroke();

        // Fin Undulation Strands
        ctx.strokeStyle = 'rgba(233, 213, 255, 0.4)';
        ctx.lineWidth = 0.8;
        for (let fx = 20; fx < finW; fx += 16) {
          ctx.beginPath();
          ctx.moveTo(-8, -10);
          ctx.quadraticCurveTo(-fx * 0.6, -15 + finWave * 0.5, -fx, 5 + finWave * 0.8);
          ctx.stroke();
          ctx.beginPath();
          ctx.moveTo(8, -10);
          ctx.quadraticCurveTo(fx * 0.6, -15 - finWave * 0.5, fx, 5 - finWave * 0.8);
          ctx.stroke();
        }

        // 3. Mantle (Elongated cone with violet-amber chromatophores)
        const mantleGrad = ctx.createLinearGradient(0, -55, 0, 35);
        mantleGrad.addColorStop(0, '#c084fc');
        mantleGrad.addColorStop(0.35, '#818cf8');
        mantleGrad.addColorStop(0.7, '#4c1d95');
        mantleGrad.addColorStop(1, '#2e1065');
        ctx.fillStyle = mantleGrad;
        ctx.strokeStyle = this.excite > 0.2 ? '#ffffff' : '#e9d5ff';
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(0, -52);
        ctx.bezierCurveTo(16, -30, 14, 15, 0, 34);
        ctx.bezierCurveTo(-14, 15, -16, -30, 0, -52);
        ctx.fill();
        ctx.stroke();

        // Chromatophore dots
        ctx.fillStyle = '#fef08a';
        for (let i = 0; i < 18; i++) {
          const cyP = -40 + i * 4;
          const cxP = Math.sin(i * 1.7) * (7 - Math.abs(cyP + 10) * 0.1);
          ctx.fillRect(cxP, cyP, 1.3, 1.3);
        }

        // 4. Head and Hadal Eyes
        ctx.fillStyle = '#312e81';
        ctx.strokeStyle = '#818cf8';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.ellipse(0, 39, 9, 6.5, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Bilateral Eyes
        ctx.fillStyle = '#38bdf8';
        ctx.beginPath();
        ctx.arc(-7, 39, 2.2, 0, Math.PI * 2);
        ctx.arc(7, 39, 2.2, 0, Math.PI * 2);
        ctx.fill();

        // 5. Ten Elbowed Arms & Impossibly Long Trailing Filaments
        const elbowOffsets = [
          [-62, 52], [-48, 56], [-36, 60], [-25, 63], [-14, 65],
          [14, 65],  [25, 63],  [36, 60],  [48, 56],  [62, 52]
        ];

        for (let i = 0; i < 10; i++) {
          const [ex, ey] = elbowOffsets[i];
          const hx = (i - 4.5) * 2.2;
          const hy = 43;

          // Horizontal branch from head to elbow
          ctx.strokeStyle = this.excite > 0.2 ? '#fbcfe8' : '#c084fc';
          ctx.lineWidth = 1.6;
          ctx.beginPath();
          ctx.moveTo(hx, hy);
          ctx.quadraticCurveTo((hx + ex) * 0.5, ey - 3, ex, ey);
          ctx.stroke();

          // Elbow articulation node
          ctx.fillStyle = '#fef08a';
          ctx.beginPath();
          ctx.arc(ex, ey, 2.0 + this.excite * 1.5, 0, Math.PI * 2);
          ctx.fill();

          // Long Trailing Vertical Filament
          this.filamentWobbles[i] += 0.02 + i * 0.003;
          const filLen = 220 + (i % 3) * 35;
          const currentDrift = tideCurrent * 25 + Math.sin(this.filamentWobbles[i]) * 9;

          ctx.strokeStyle = `rgba(168, 85, 247, ${0.55 + this.excite * 0.35})`;
          ctx.lineWidth = 1.0;
          ctx.beginPath();
          ctx.moveTo(ex, ey);
          ctx.bezierCurveTo(
            ex + currentDrift * 0.4, ey + filLen * 0.35,
            ex + currentDrift * 0.8, ey + filLen * 0.7,
            ex + currentDrift, ey + filLen
          );
          ctx.stroke();

          // Micro-photophore beads along filament
          for (let step of [0.3, 0.6, 0.9]) {
            const bx = ex + currentDrift * step;
            const by = ey + filLen * step;
            ctx.fillStyle = '#38bdf8';
            ctx.beginPath();
            ctx.arc(bx, by, 1.2, 0, Math.PI * 2);
            ctx.fill();
          }
        }

        // 6. Identification Telemetry Label
        ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#c084fc';
        ctx.font = '8px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.85;
        ctx.fillText("MAGNAPINNA // ABYSSAL BIGFIN PHANTOM [-6,820m]", 0, -66);
        ctx.fillStyle = '#94a3b8';
        ctx.font = '7px monospace';
        ctx.fillText("TRAILING FILAMENTS: 6.8m REACH // 90° ELBOW LOCK", 0, -56);

        ctx.restore();
      }
    }

    // ==========================================
    // NIGHT 010: HADAL XENOPHYOPHORE CITADEL (Syringammina fragilissima)
    // ==========================================
    class SyringamminaFragilissima {
      constructor(xRatio = 0.66) {
        this.xRatio = xRatio;
        this.excite = 0.0;
        this.streamPhase = 0.0;
        this.symbionts = [];
        for (let i = 0; i < 8; i++) {
          this.symbionts.push({
            x: (Math.random() - 0.5) * 55,
            y: -12 - Math.random() * 22,
            vx: (Math.random() - 0.5) * 0.25,
            vy: (Math.random() - 0.5) * 0.2,
            size: 1.0 + Math.random() * 1.5
          });
        }
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playXenophyophoreLabyrinth();
      }

      contains(px, py, width, height) {
        const cx = width * this.xRatio;
        const cy = height - 120;
        return (Math.abs(px - cx) < 65 && Math.abs(py - cy) < 45);
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        const cx = width * this.xRatio;
        const seabedY = height - 122 + Math.sin(cx * 0.008 + 1.2) * 5;
        this.streamPhase = timestamp * 0.003;

        if (this.excite > 0.01) this.excite *= 0.98;
        else this.excite = 0.0;

        ctx.save();
        ctx.translate(cx, seabedY);

        // 1. Golden Cytoplasmic Ambient Glow
        const haloR = 65 + this.excite * 35;
        const haloGrad = ctx.createRadialGradient(0, -10, 5, 0, -10, haloR);
        haloGrad.addColorStop(0, `rgba(245, 158, 11, ${0.28 + this.excite * 0.3})`);
        haloGrad.addColorStop(0.55, `rgba(180, 83, 9, ${0.12 + this.excite * 0.15})`);
        haloGrad.addColorStop(1, 'rgba(15, 23, 42, 0)');
        ctx.fillStyle = haloGrad;
        ctx.beginPath();
        ctx.arc(0, -10, haloR, 0, Math.PI * 2);
        ctx.fill();

        // 2. Base Agglutinated Test Dome (Sediment, Barite crystals & Sponge Spicules)
        const domeW = 55;
        const domeH = 34;
        const testGrad = ctx.createRadialGradient(-8, -18, 5, 0, -10, domeW);
        testGrad.addColorStop(0, '#fef08a');
        testGrad.addColorStop(0.35, '#f59e0b');
        testGrad.addColorStop(0.75, '#b45309');
        testGrad.addColorStop(1, '#451a03');

        ctx.fillStyle = testGrad;
        ctx.strokeStyle = this.excite > 0.2 ? '#ffffff' : '#fde047';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.ellipse(0, -4, domeW, domeH, 0, Math.PI, 0);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // 3. Labyrinthine Branching Granellare Tubules (single-cell fractal network)
        ctx.strokeStyle = '#78350f';
        ctx.lineWidth = 1.8;
        ctx.lineCap = 'round';
        for (let ring = 14; ring <= 42; ring += 10) {
          const numArcs = Math.floor(ring * 0.22);
          for (let a = 0; a < numArcs; a++) {
            const angle = Math.PI + (a / numArcs) * Math.PI;
            const rx = Math.cos(angle) * ring;
            const ry = Math.sin(angle) * (ring * 0.65);
            ctx.beginPath();
            ctx.arc(rx, ry - 4, 3.5, 0, Math.PI * 2);
            ctx.stroke();
          }
        }

        // 4. Streaming Golden Cytoplasm within Granellare (animated threads)
        ctx.strokeStyle = this.excite > 0.2 ? '#ffffff' : '#fef08a';
        ctx.lineWidth = 1.1;
        ctx.beginPath();
        ctx.moveTo(-35, -4);
        ctx.bezierCurveTo(-22, -26 + Math.sin(this.streamPhase) * 3, 0, -32, 22, -26 + Math.cos(this.streamPhase) * 3);
        ctx.lineTo(35, -4);
        ctx.stroke();

        ctx.beginPath();
        ctx.moveTo(-25, -6);
        ctx.bezierCurveTo(-10, -18, 0, -20 + Math.sin(this.streamPhase * 1.4) * 2, 10, -18);
        ctx.lineTo(25, -6);
        ctx.stroke();

        // 5. Embedded Barite Micro-Crystals (BaSO4 facets)
        ctx.fillStyle = '#ffffff';
        for (let b = 0; b < 12; b++) {
          const bx = Math.sin(b * 2.1) * (domeW * 0.65);
          const by = -6 - Math.cos(b * 1.7) * (domeH * 0.7);
          ctx.fillRect(bx, by, 1.8, 1.8);
        }

        // 6. Commensal Meiofauna Nursery (tiny amphipods & nematodes sheltering in test)
        for (let s of this.symbionts) {
          s.x += s.vx;
          s.y += s.vy;
          if (Math.abs(s.x) > 42) s.vx *= -1;
          if (s.y < -30 || s.y > -4) s.vy *= -1;

          ctx.fillStyle = '#fed7aa';
          ctx.beginPath();
          ctx.arc(s.x, s.y, s.size, 0, Math.PI * 2);
          ctx.fill();
        }

        // 7. Labels & Telemetry
        ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#f59e0b';
        ctx.font = '8px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.85;
        ctx.fillText("SYRINGAMMINA // SINGLE-CELL CITADEL [-8,410m]", 0, -domeH - 18);
        ctx.fillStyle = '#94a3b8';
        ctx.font = '7px monospace';
        ctx.fillText("20cm AGGLUTINATED TEST // 41.2% BARITE // 52 COMMENSAL TAXA", 0, -domeH - 8);

        ctx.restore();
      }
    }

    const larvacean = new BathochordaeusStygius();
    const tripodFish = new BathypteroisGrallator();
    const magnapinna = new MagnapinnaHadalis();
    const xenophyophore = new SyringamminaFragilissima();'''
    assert old_instantiate_tripod in html, "old_instantiate_tripod not found"
    html = html.replace(old_instantiate_tripod, new_entities, 1)

    # 7. Canvas Click Listener updates (add checks for magnapinna & xenophyophore)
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

      // 0. Check Abyssal Bigfin Squid (Magnapinna hadalis) - Night 010
      if (magnapinna.contains(e.clientX, e.clientY)) {
        magnapinna.exciteAcoustically();
        emitPulse(magnapinna.x, magnapinna.y, "#c084fc");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "MAGNAPINNA HADALIS // ABYSSAL BIGFIN PHANTOM";
        nodeContent.innerText = '"Bathypelagic phantom cephalopod (-6,820m). Hovers motionless in the abyss with enormous spade-shaped terminal fins. Ten elongated arms extend horizontally at 90° elbow joints, trailing hair-thin tactile filaments meters downward into the dark to sense micro-shear currents."';
        nodeEpoch.innerText = "EPOCH: NIGHT 010";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-6,820m";
        return;
      }

      // 0.01 Check Hadal Xenophyophore Citadel (Syringammina fragilissima) - Night 010
      if (xenophyophore.contains(e.clientX, e.clientY, width, height)) {
        xenophyophore.exciteAcoustically();
        emitPulse(e.clientX, e.clientY, "#f59e0b");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "SYRINGAMMINA FRAGILISSIMA // GIANT HADAL CITADEL";
        nodeContent.innerText = '"Benthic titan protozoan (-8,410m). A single living cell spanning 20cm across, cementing barite crystals and sediment into an intricate labyrinthine dome. Thousands of nuclei stream within golden cytoplasmic tubules, sheltering dozens of commensal hadal meiofauna."';
        nodeEpoch.innerText = "EPOCH: NIGHT 010";
        nodeCoords.innerText = `XENOPHYOPHORE CITADEL 010`;
        nodeDepth.innerText = "-8,410m";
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

    new_mode_setup = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction, 10=Larvacean Palace & Tripod Sentinel, 11=Magnapinna & Xenophyophore Labyrinth
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION", "LARVACEAN PALACE & TRIPOD SENTINEL", "MAGNAPINNA & XENOPHYOPHORE LABYRINTH"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 12;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e", "#fde68a", "#6ee7b7", "#38bdf8", "#c084fc"];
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
        magnapinna.exciteAcoustically();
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

      // Mode 11: Magnapinna & Xenophyophore Labyrinth HUD (Night 010)
      if (currentMode === 11) {
        ctx.save();
        const panelX = 24;
        const panelY = 85;
        const panelW = 430;
        const panelH = 180;

        ctx.fillStyle = 'rgba(46, 16, 101, 0.78)';
        ctx.strokeStyle = '#c084fc';
        ctx.lineWidth = 1.2;
        ctx.fillRect(panelX, panelY, panelW, panelH);
        ctx.strokeRect(panelX, panelY, panelW, panelH);

        ctx.fillStyle = '#c084fc';
        ctx.font = '10px monospace';
        ctx.fillText("MAGNAPINNA VOID TACTILE // XENOPHYOPHORE CITADEL HUD", panelX + 14, panelY + 22);

        ctx.fillStyle = '#e9d5ff';
        ctx.font = '9px monospace';
        ctx.fillText("MAGNAPINNA HADALIS: BATHYPELAGIC CEPHALOPOD (-6,820m)", panelX + 14, panelY + 40);
        ctx.fillText("SPADE FIN CADENCE: 0.85 Hz // UNDULATORY LATERAL PROPULSION", panelX + 14, panelY + 56);
        ctx.fillText("TACTILE FILAMENTS: 6.8 m TRAILING REACH // 89.2° ELBOW LOCK", panelX + 14, panelY + 72);
        ctx.fillText("SHEAR SENSITIVITY: 0.012 m/s // ACOUSTO-TACTILE CURRENT VECTOR", panelX + 14, panelY + 88);
        ctx.fillText("SYRINGAMMINA FRAGILISSIMA: 20cm GIANT SINGLE-CELLED PROTOZOAN", panelX + 14, panelY + 104);
        ctx.fillText("BARITE CONTENT: 41.2% BaSO4 AGGLUTINATED LABYRINTHINE TEST", panelX + 14, panelY + 120);
        ctx.fillText("GRANELLARE STREAMING: 3.4 µm/s // MULTINUCLEATE CYTOPLASM", panelX + 14, panelY + 136);

        // Barite Agglutination & Meiofauna Refuge Meter
        const barX = panelX + 14;
        const barY = panelY + 148;
        const barW = 400;
        ctx.fillStyle = '#0f172a';
        ctx.fillRect(barX, barY, barW, 14);
        ctx.strokeStyle = '#f59e0b';
        ctx.strokeRect(barX, barY, barW, 14);
        const xenoPct = 0.82 + Math.sin(timestamp * 0.002) * 0.08;
        ctx.fillStyle = '#f59e0b';
        ctx.fillRect(barX + 2, barY + 2, (barW - 4) * xenoPct, 10);
        ctx.fillStyle = '#ffffff';
        ctx.font = '8px monospace';
        ctx.fillText("COMMENSAL MEIOFAUNA REFUGE: 52 TAXA HARBORED IN LABYRINTH", barX + 35, barY + 10);

        // Trailing streamline shear vectors from Magnapinna elbow joints
        ctx.strokeStyle = 'rgba(192, 132, 252, 0.4)';
        ctx.lineWidth = 0.8;
        ctx.setLineDash([4, 4]);
        for (let a = -4; a <= 4; a += 2) {
          ctx.beginPath();
          ctx.moveTo(magnapinna.x + a * 12, magnapinna.y + 60);
          ctx.lineTo(magnapinna.x + a * 18 + tideCurrent * 30, height - 120);
          ctx.stroke();
        }
        ctx.setLineDash([]);

        ctx.restore();
      }'''
    assert old_after_mode10 in html, "old_after_mode10 not found"
    html = html.replace(old_after_mode10, new_mode_10_and_11, 1)

    # 10. Mode 4 Stratigraphy Depth Annotations (Stratum X addition)
    old_mode_4_strata = '''        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#38bdf8';
          ctx.fillText("STRATUM IX // NIGHT 009: GOSSAMER CELLULOSE & TRIPOD CALCITE [0–3.2cm]", 24, height - 154);
          ctx.fillStyle = '#6ee7b7';
          ctx.fillText("STRATUM VIII // NIGHT 008: METHANE CLATHRATE & CHITIN [3.2–6.0cm]", 24, height - 138);
          ctx.fillStyle = '#fde68a';
          ctx.fillText("STRATUM VII // NIGHT 007: CETACEAN BIO-APATITE & OSEDAX [6.0–9.0cm]", 24, height - 122);'''

    new_mode_4_strata = '''        // Barite prisms & Magnapinna gladius chitin shards in Stratum X
        ctx.fillStyle = '#fef08a';
        for (let i = 0; i < 35; i++) {
          const mx = (i * 43 + 7) % width;
          const my = height - 131 + Math.sin(i * 2.8) * 2.2;
          ctx.fillRect(mx, my, 2.5, 2.0);
        }
        ctx.fillStyle = '#c084fc';
        for (let i = 0; i < 22; i++) {
          const mx = (i * 67 + 29) % width;
          const my = height - 129 + Math.cos(i * 2.1) * 2.0;
          ctx.fillRect(mx, my, 3.2, 1.2);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#fde047';
          ctx.fillText("STRATUM X // NIGHT 010: MAGNAPINNA CHITIN & XENOPHYOPHORE BARITE [0–3.5cm]", 24, height - 170);
          ctx.fillStyle = '#38bdf8';
          ctx.fillText("STRATUM IX // NIGHT 009: GOSSAMER CELLULOSE & TRIPOD CALCITE [3.5–6.7cm]", 24, height - 154);
          ctx.fillStyle = '#6ee7b7';
          ctx.fillText("STRATUM VIII // NIGHT 008: METHANE CLATHRATE & CHITIN [6.7–9.5cm]", 24, height - 138);
          ctx.fillStyle = '#fde68a';
          ctx.fillText("STRATUM VII // NIGHT 007: CETACEAN BIO-APATITE & OSEDAX [9.5–12.5cm]", 24, height - 122);'''
    assert old_mode_4_strata in html, "old_mode_4_strata not found"
    html = html.replace(old_mode_4_strata, new_mode_4_strata, 1)

    # 11. Main render loop: Draw magnapinna and xenophyophore
    old_draw_entities = '''      // Update & Draw Giant Gossamer Larvacean & Tripod Sentinel (Night 009)
      larvacean.draw(ctx, width, height, timestamp, tideCurrent);
      tripodFish.draw(ctx, width, height, timestamp, tideCurrent);'''

    new_draw_entities = '''      // Update & Draw Giant Gossamer Larvacean & Tripod Sentinel (Night 009)
      larvacean.draw(ctx, width, height, timestamp, tideCurrent);
      tripodFish.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Abyssal Bigfin Squid & Xenophyophore Citadel (Night 010)
      magnapinna.draw(ctx, width, height, timestamp, tideCurrent);
      xenophyophore.draw(ctx, width, height, timestamp, tideCurrent);'''
    assert old_draw_entities in html, "old_draw_entities not found"
    html = html.replace(old_draw_entities, new_draw_entities, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Successfully patched index.html for Night 010!")

if __name__ == "__main__":
    patch_index()
