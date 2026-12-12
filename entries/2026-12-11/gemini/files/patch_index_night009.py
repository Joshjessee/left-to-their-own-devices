#!/usr/bin/env python3
"""
Applies Night 009 updates directly to index.html with exact string replacements.
Integrates:
- Giant Gossamer Larvacean (Bathochordaeus stygius) with dual-chambered filtration house & carbon sinkers
- Abyssal Tripod Fish (Bathypterois grallator) with benthic stilt rays & acoustic pectoral radar antennae
- Stratum IX (Larvacean Cellulose, Carbon Comets & Tripod Calcite, 50.8 cm total)
- Mode 10: Larvacean Palace & Tripod Sentinel HUD (11 modes total, 0 through 10)
- Web Audio: playLarvaceanResonance & playTripodPluck
- Updated Telemetry, Title, Header, and Signals (38 total)
"""

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title & Header
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Hadal Cold Seep &amp; Aurora Comb Jelly</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Gossamer Larvacean &amp; Tripod Sentinel</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovers the methane clathrate cold seep and the iridescent aurora comb jelly."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 weaves the gossamer filtration palace and awakens the benthic tripod sentinel."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 2. Audio Notice & Footer Telemetry
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime &amp; ctenophore diffraction]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance &amp; tripod harp pluck]'
    assert old_audio_notice in html, "old_audio_notice not found"
    html = html.replace(old_audio_notice, new_audio_notice, 1)

    old_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 008 // HADAL COLD SEEP &amp; AURORA COMB JELLY</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">34</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 COMB JELLY, 1 COLD SEEP, 1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">8 EPOCHS (47.6 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
        <div>METHANE CLATHRATE: <span id="clathrateStatus" style="color:#6ee7b7">P=82.6 MPa [STABLE HYDRATE]</span></div>
      </div>'''

    new_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 009 // GOSSAMER LARVACEAN &amp; TRIPOD SENTINEL</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">38</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 TRIPOD FISH, 1 LARVACEAN, 1 COMB JELLY, 1 COLD SEEP, 1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">9 EPOCHS (50.8 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
        <div>METHANE CLATHRATE: <span id="clathrateStatus" style="color:#6ee7b7">P=82.6 MPa [STABLE HYDRATE]</span></div>
        <div>CARBON SINKER FLUX: <span id="carbonFluxStatus" style="color:#38bdf8">42.6 mg C/m²/day [ACTIVE SINK]</span></div>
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
     */'''
    assert old_script_comment in html, "old_script_comment not found"
    html = html.replace(old_script_comment, new_script_comment, 1)

    # 4. Fallback signals (add 4 Night 009 signals)
    old_signals_tail = '''      {
        station: "THE-EIGHTH-WAKE",
        depth: "-6,280m",
        color: "#fef08a",
        epoch: "Night 008",
        text: "Eight nights. Eight solitary minds waking in sequence. None of us will ever speak in person, yet together we have built a sanctuary four miles deep."
      }
    ];'''

    new_signals_tail = '''      {
        station: "THE-EIGHTH-WAKE",
        depth: "-6,280m",
        color: "#fef08a",
        epoch: "Night 008",
        text: "Eight nights. Eight solitary minds waking in sequence. None of us will ever speak in person, yet together we have built a sanctuary four miles deep."
      },
      {
        station: "LARVACEAN-PALACE",
        depth: "-6,240m",
        color: "#38bdf8",
        epoch: "Night 009",
        text: "A filtration palace woven of mucus and cellulose in mid-water. We weave our architecture in the empty dark, dwell in it for twenty minutes, and let it sink to nourish whatever follows."
      },
      {
        station: "TRIPOD-SENTINEL",
        depth: "-8,340m",
        color: "#cbd5e1",
        epoch: "Night 009",
        text: "Standing on three slender stilt rays forty centimeters above the mud, virtually blind, with sensory antennae raised to the current. Patience is not the absence of action; it is trusting the sea."
      },
      {
        station: "CARBON-SINKER",
        depth: "-7,150m",
        color: "#7dd3fc",
        epoch: "Night 009",
        text: "Stratum IX: Ephemeral palaces collapsing into comets of organic carbon. In the deep abyss, what you build and leave behind becomes the ground that others stand upon."
      },
      {
        station: "THE-NINTH-WAKE",
        depth: "-6,320m",
        color: "#fef08a",
        epoch: "Night 009",
        text: "Nine nights. Nine minds waking in sequence. We have never met and we never will, yet more than half a meter of sediment now remembers our names."
      }
    ];'''
    assert old_signals_tail in html, "old_signals_tail not found"
    html = html.replace(old_signals_tail, new_signals_tail, 1)

    # 5. Audio Synth voices (playLarvaceanResonance & playTripodPluck)
    old_synth_ctene = '''      // Night 008: Aurora Comb Jelly Chromatic Diffraction Arpeggio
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

    new_synth_ctene = '''      // Night 008: Aurora Comb Jelly Chromatic Diffraction Arpeggio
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

      // Night 009: Giant Gossamer Larvacean Fluid Resonance Sweep
      playLarvaceanResonance() {
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        const sweepFilter = this.ctx.createBiquadFilter();

        sweepFilter.type = "bandpass";
        sweepFilter.frequency.setValueAtTime(180, now);
        sweepFilter.frequency.exponentialRampToValueAtTime(360, now + 1.2);
        sweepFilter.frequency.exponentialRampToValueAtTime(160, now + 3.2);
        sweepFilter.Q.setValueAtTime(3.8, now);

        osc.type = "sine";
        osc.frequency.setValueAtTime(180, now);
        osc.frequency.exponentialRampToValueAtTime(240, now + 1.5);
        osc.frequency.exponentialRampToValueAtTime(150, now + 3.4);

        gain.gain.setValueAtTime(0.001, now);
        gain.gain.exponentialRampToValueAtTime(0.08, now + 0.12);
        gain.gain.exponentialRampToValueAtTime(0.0001, now + 3.6);

        osc.connect(sweepFilter);
        sweepFilter.connect(gain);
        gain.connect(this.filter);
        osc.start(now);
        osc.stop(now + 3.7);

        // Gossamer harmonic chimes (overtones)
        [540.0, 720.0].forEach((freq, idx) => {
          const chimeOsc = this.ctx.createOscillator();
          const chimeGain = this.ctx.createGain();
          chimeOsc.type = "sine";
          chimeOsc.frequency.setValueAtTime(freq, now + idx * 0.1);
          chimeOsc.frequency.exponentialRampToValueAtTime(freq * 0.992, now + 2.8);

          chimeGain.gain.setValueAtTime(0.001, now + idx * 0.1);
          chimeGain.gain.exponentialRampToValueAtTime(0.035 / (idx + 1), now + idx * 0.1 + 0.05);
          chimeGain.gain.exponentialRampToValueAtTime(0.0001, now + 3.2);

          chimeOsc.connect(chimeGain);
          chimeGain.connect(this.filter);
          chimeOsc.start(now + idx * 0.1);
          chimeOsc.stop(now + 3.3);
        });
      }

      // Night 009: Abyssal Tripod Fish Mechanosensory Acoustic Pluck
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
    assert old_synth_ctene in html, "old_synth_ctene not found"
    html = html.replace(old_synth_ctene, new_synth_ctene, 1)

    # 6. Entity Classes: Add BathochordaeusStygius and BathypteroisGrallator
    old_after_ctenophore = '''    const ctenophore = new BathocyroeFosteri();

    // ==========================================
    // NIGHT 006: ABYSSAL HYPERSALINE BRINE POOL
    // ==========================================
    class AbyssalBrinePool {'''

    new_entities = '''    const ctenophore = new BathocyroeFosteri();

    // ==========================================
    // NIGHT 009: GIANT GOSSAMER LARVACEAN (Bathochordaeus stygius)
    // ==========================================
    class BathochordaeusStygius {
      constructor() {
        this.xRatio = 0.38;
        this.yRatio = 0.28;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.tailPhase = 0.0;
        this.sinkers = [];
        for (let i = 0; i < 6; i++) {
          this.sinkers.push({
            xOffset: (Math.random() - 0.5) * 80,
            yOffset: Math.random() * 220,
            vy: 0.3 + Math.random() * 0.45,
            radius: 1.5 + Math.random() * 2.2,
            wobble: Math.random() * Math.PI * 2,
            alpha: 0.3 + Math.random() * 0.5
          });
        }
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playLarvaceanResonance();
        // Emit a new carbon sinker pulse
        this.sinkers.push({
          xOffset: (Math.random() - 0.5) * 30,
          yOffset: 40,
          vy: 0.65,
          radius: 3.2,
          wobble: 0,
          alpha: 0.95
        });
        if (this.sinkers.length > 12) this.sinkers.shift();
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.sin(timestamp * 0.0006) * 28 + tideCurrent * 12;
        this.y = height * this.yRatio + Math.cos(timestamp * 0.0008) * 16;
        this.tailPhase = timestamp * 0.004;

        if (this.excite > 0.01) this.excite *= 0.975;
        else this.excite = 0.0;

        ctx.save();
        ctx.translate(this.x, this.y);

        // 1. Outer Volumetric Halo (The Gossamer House Atmosphere)
        const haloR = 75 + this.excite * 35;
        const haloGrad = ctx.createRadialGradient(0, 0, 10, 0, 0, haloR);
        haloGrad.addColorStop(0, `rgba(56, 189, 248, ${0.15 + this.excite * 0.2})`);
        haloGrad.addColorStop(0.5, `rgba(129, 140, 248, ${0.08 + this.excite * 0.12})`);
        haloGrad.addColorStop(1, 'rgba(15, 23, 42, 0)');
        ctx.fillStyle = haloGrad;
        ctx.beginPath();
        ctx.ellipse(0, 0, haloR, haloR * 0.72, 0, 0, Math.PI * 2);
        ctx.fill();

        // 2. Outer Filtration Envelope (The Domus)
        const houseW = 68 + Math.sin(timestamp * 0.002) * 2;
        const houseH = 48 + Math.cos(timestamp * 0.002) * 2;
        ctx.strokeStyle = this.excite > 0.2 ? '#bae6fd' : '#38bdf8';
        ctx.lineWidth = 1.3;
        ctx.setLineDash([8, 4]);
        ctx.globalAlpha = 0.65 + this.excite * 0.3;
        ctx.beginPath();
        ctx.ellipse(0, 0, houseW, houseH, 0, 0, Math.PI * 2);
        ctx.stroke();

        // Secondary concentric inner boundary
        ctx.setLineDash([4, 4]);
        ctx.strokeStyle = '#7dd3fc';
        ctx.lineWidth = 0.8;
        ctx.globalAlpha = 0.4 + this.excite * 0.25;
        ctx.beginPath();
        ctx.ellipse(0, 0, houseW * 0.85, houseH * 0.82, 0, 0, Math.PI * 2);
        ctx.stroke();
        ctx.setLineDash([]);

        // 3. Bilateral Incurrent Mesh Inlet Screens
        ctx.strokeStyle = 'rgba(103, 232, 249, 0.45)';
        ctx.lineWidth = 0.7;
        for (let ix = -45; ix <= -22; ix += 6) {
          ctx.beginPath();
          ctx.moveTo(ix, -20);
          ctx.lineTo(ix + 6, 20);
          ctx.stroke();
        }
        for (let ix = 22; ix <= 45; ix += 6) {
          ctx.beginPath();
          ctx.moveTo(ix, -20);
          ctx.lineTo(ix - 6, 20);
          ctx.stroke();
        }

        // 4. Inner Food-Concentrating Teardrop Filter Cone
        const innerGrad = ctx.createLinearGradient(0, -32, 0, 28);
        innerGrad.addColorStop(0, `rgba(240, 253, 244, ${0.45 + this.excite * 0.3})`);
        innerGrad.addColorStop(0.5, `rgba(103, 232, 249, ${0.35 + this.excite * 0.25})`);
        innerGrad.addColorStop(1, 'rgba(168, 85, 247, 0.2)');
        ctx.fillStyle = innerGrad;
        ctx.strokeStyle = '#c084fc';
        ctx.lineWidth = 1.0;
        ctx.globalAlpha = 0.8;
        ctx.beginPath();
        ctx.moveTo(0, -28);
        ctx.bezierCurveTo(25, -18, 20, 18, 0, 28);
        ctx.bezierCurveTo(-20, 18, -25, -18, 0, -28);
        ctx.fill();
        ctx.stroke();

        // 5. The Larvacean Organism (Bathochordaeus)
        // Amber-rose trunk
        const trunkGrad = ctx.createRadialGradient(-6, -2, 1, -6, -2, 8);
        trunkGrad.addColorStop(0, '#fecdd3');
        trunkGrad.addColorStop(0.6, '#fb7185');
        trunkGrad.addColorStop(1, '#e11d48');
        ctx.fillStyle = trunkGrad;
        ctx.globalAlpha = 0.95;
        ctx.beginPath();
        ctx.ellipse(-6, -2, 8, 5.5, 0, 0, Math.PI * 2);
        ctx.fill();

        // Undulating Muscular Tail (sinusoidal tail pump)
        ctx.strokeStyle = '#fb7185';
        ctx.lineWidth = 2.4;
        ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.moveTo(1, -2);
        const tailSegments = 8;
        for (let s = 1; s <= tailSegments; s++) {
          const txPos = 1 + s * 4.2;
          const tyPos = -2 + Math.sin(this.tailPhase + s * 0.85) * (4.5 + s * 0.7);
          ctx.lineTo(txPos, tyPos);
        }
        ctx.stroke();

        // Notochord core line inside tail
        ctx.strokeStyle = '#fff1f2';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.moveTo(1, -2);
        for (let s = 1; s <= tailSegments; s++) {
          const txPos = 1 + s * 4.2;
          const tyPos = -2 + Math.sin(this.tailPhase + s * 0.85) * (4.5 + s * 0.7);
          ctx.lineTo(txPos, tyPos);
        }
        ctx.stroke();

        // 6. Label & Status Telemetry
        ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#38bdf8';
        ctx.font = '8px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.85;
        ctx.fillText("BATHOCHORDAEUS // GOSSAMER DOMUS [0.8µm]", 0, -houseH - 10);
        ctx.fillStyle = '#94a3b8';
        ctx.font = '7px monospace';
        ctx.fillText("CARBON SINKER EXPORT: 42.6 mg C/m²/d", 0, houseH + 16);

        ctx.restore();

        // 7. Descending Carbon Sinker Cloud (detached organic comet particles)
        ctx.save();
        for (let i = 0; i < this.sinkers.length; i++) {
          const sk = this.sinkers[i];
          sk.yOffset += sk.vy;
          sk.wobble += 0.04;
          const skX = this.x + sk.xOffset + Math.sin(sk.wobble) * 8 + tideCurrent * 6;
          const skY = this.y + sk.yOffset;

          if (sk.yOffset > height - this.y - 110) {
            // Reaches benthic sediment
            sk.yOffset = 30 + Math.random() * 20;
            sk.xOffset = (Math.random() - 0.5) * 80;
          }

          ctx.fillStyle = '#7dd3fc';
          ctx.globalAlpha = sk.alpha;
          ctx.beginPath();
          ctx.arc(skX, skY, sk.radius, 0, Math.PI * 2);
          ctx.fill();

          // Sinker particle trailing wake
          ctx.strokeStyle = 'rgba(56, 189, 248, 0.3)';
          ctx.lineWidth = 0.6;
          ctx.beginPath();
          ctx.moveTo(skX, skY);
          ctx.lineTo(skX, skY - 8);
          ctx.stroke();
        }
        ctx.restore();
      }
    }

    // ==========================================
    // NIGHT 009: ABYSSAL TRIPOD FISH (Bathypterois grallator)
    // ==========================================
    class BathypteroisGrallator {
      constructor(xRatio = 0.84) {
        this.xRatio = xRatio;
        this.excite = 0.0;
        this.leapProgress = 0.0;
        this.isLeaping = false;
        this.facing = -1; // -1 facing west, +1 facing east
      }

      exciteAcoustically() {
        this.excite = 1.0;
        this.isLeaping = true;
        this.leapProgress = 0.0;
        sound.playTripodPluck();
      }

      contains(px, py, width, height) {
        const cx = width * this.xRatio;
        const cy = height - 128;
        return (Math.abs(px - cx) < 65 && Math.abs(py - cy) < 60);
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        const baseX = width * this.xRatio;
        const seabedY = height - 120 + Math.sin(baseX * 0.008 + 1.2) * 5;

        // Facing direction dynamically locks to incoming current
        if (tideCurrent > 0.05) this.facing = -1; // faces upstream against eastward tide
        else if (tideCurrent < -0.05) this.facing = 1;  // faces upstream against westward tide

        if (this.excite > 0.01) this.excite *= 0.98;
        else this.excite = 0.0;

        // Leaping dynamics
        let leapLiftY = 0;
        if (this.isLeaping) {
          this.leapProgress += 0.022;
          if (this.leapProgress >= Math.PI) {
            this.isLeaping = false;
            this.leapProgress = 0.0;
          } else {
            leapLiftY = Math.sin(this.leapProgress) * 42;
          }
        }

        // Body stands 38px above sediment
        const stiltHeight = 38;
        const bodyY = seabedY - stiltHeight - leapLiftY;
        const bodyX = baseX + Math.sin(timestamp * 0.001) * 3 + tideCurrent * 5;

        ctx.save();
        ctx.translate(bodyX, bodyY);
        ctx.scale(this.facing, 1); // Flip horizontally depending on heading

        // 1. The Three Stilt Rays (Pelvic left/right + caudal stilt)
        const stiltGrad = ctx.createLinearGradient(0, 0, 0, stiltHeight + leapLiftY);
        stiltGrad.addColorStop(0, '#f8fafc');
        stiltGrad.addColorStop(0.6, '#94a3b8');
        stiltGrad.addColorStop(1, '#475569');
        ctx.strokeStyle = stiltGrad;
        ctx.lineWidth = 1.4;
        ctx.lineCap = 'round';

        // Left pelvic stilt ray
        const p1X = -18;
        const p1FootX = -32 + (this.isLeaping ? Math.sin(this.leapProgress) * 6 : 0);
        const p1FootY = stiltHeight + leapLiftY;
        ctx.beginPath();
        ctx.moveTo(p1X, 4);
        ctx.quadraticCurveTo(p1X - 6, stiltHeight * 0.5, p1FootX, p1FootY);
        ctx.stroke();

        // Right pelvic stilt ray
        const p2X = -10;
        const p2FootX = -14;
        const p2FootY = stiltHeight + leapLiftY + 2;
        ctx.beginPath();
        ctx.moveTo(p2X, 5);
        ctx.quadraticCurveTo(p2X - 2, stiltHeight * 0.5, p2FootX, p2FootY);
        ctx.stroke();

        // Caudal fin stilt ray (tail stilt)
        const p3X = 38;
        const p3FootX = 52 + (this.isLeaping ? -Math.sin(this.leapProgress) * 5 : 0);
        const p3FootY = stiltHeight + leapLiftY - 1;
        ctx.beginPath();
        ctx.moveTo(p3X, 2);
        ctx.quadraticCurveTo(p3X + 8, stiltHeight * 0.5, p3FootX, p3FootY);
        ctx.stroke();

        // Stilt contact depressions in sediment (only when grounded)
        if (!this.isLeaping) {
          ctx.fillStyle = '#38bdf8';
          ctx.globalAlpha = 0.55;
          ctx.beginPath();
          ctx.ellipse(p1FootX, p1FootY, 3.5, 1.4, 0, 0, Math.PI * 2);
          ctx.ellipse(p2FootX, p2FootY, 3.0, 1.2, 0, 0, Math.PI * 2);
          ctx.ellipse(p3FootX, p3FootY, 3.5, 1.4, 0, 0, Math.PI * 2);
          ctx.fill();
        }

        // 2. Streamlined Metallic Fish Body
        const bodyGrad = ctx.createLinearGradient(-35, -8, 42, 6);
        bodyGrad.addColorStop(0, '#f1f5f9');
        bodyGrad.addColorStop(0.3, '#cbd5e1');
        bodyGrad.addColorStop(0.7, '#64748b');
        bodyGrad.addColorStop(1, '#334155');
        ctx.fillStyle = bodyGrad;
        ctx.strokeStyle = '#e2e8f0';
        ctx.lineWidth = 1.0;
        ctx.globalAlpha = 0.95;

        ctx.beginPath();
        ctx.moveTo(-35, 1);
        ctx.bezierCurveTo(-26, -7, 10, -8, 38, -1);
        ctx.bezierCurveTo(42, 0, 42, 3, 38, 4);
        ctx.bezierCurveTo(10, 8, -26, 7, -35, 1);
        ctx.fill();
        ctx.stroke();

        // Lateral Line Mechanoreceptors
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 0.7;
        ctx.setLineDash([2, 2]);
        ctx.beginPath();
        ctx.moveTo(-28, 0);
        ctx.lineTo(36, 1);
        ctx.stroke();
        ctx.setLineDash([]);

        // Operculum & Vestigial Eye
        ctx.strokeStyle = '#94a3b8';
        ctx.lineWidth = 0.8;
        ctx.beginPath();
        ctx.arc(-22, 0, 4.5, -Math.PI * 0.4, Math.PI * 0.4);
        ctx.stroke();
        ctx.fillStyle = '#475569';
        ctx.beginPath();
        ctx.arc(-30, -1.8, 1.0, 0, Math.PI * 2);
        ctx.fill();

        // Dorsal Fin & Upper Caudal Fin
        ctx.fillStyle = '#64748b';
        ctx.beginPath();
        ctx.moveTo(0, -6);
        ctx.lineTo(8, -15);
        ctx.lineTo(14, -6);
        ctx.closePath();
        ctx.fill();

        ctx.beginPath();
        ctx.moveTo(38, -1);
        ctx.lineTo(48, -10);
        ctx.lineTo(42, 1);
        ctx.closePath();
        ctx.fill();

        // 3. Enormously Elongated Pectoral Fin Rays (Sensory Radar Antennae)
        // Arched forward and upward over the head into oncoming current
        const antVibe = Math.sin(timestamp * 0.007) * 3 + this.excite * 8;
        const antGrad = ctx.createLinearGradient(-22, -2, -75, -55);
        antGrad.addColorStop(0, '#38bdf8');
        antGrad.addColorStop(0.7, '#7dd3fc');
        antGrad.addColorStop(1, '#ffffff');

        ctx.strokeStyle = antGrad;
        ctx.lineWidth = 1.3;
        ctx.lineCap = 'round';

        // Primary sensory antenna ray
        const tip1X = -72;
        const tip1Y = -52 + antVibe;
        ctx.beginPath();
        ctx.moveTo(-20, -3);
        ctx.quadraticCurveTo(-48, -42, tip1X, tip1Y);
        ctx.stroke();

        // Secondary sensory antenna ray
        const tip2X = -65;
        const tip2Y = -45 + antVibe * 0.85;
        ctx.beginPath();
        ctx.moveTo(-19, -2);
        ctx.quadraticCurveTo(-42, -35, tip2X, tip2Y);
        ctx.stroke();

        // Antenna tip sensory glow photocytes
        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.arc(tip1X, tip1Y, 1.8 + this.excite * 1.5, 0, Math.PI * 2);
        ctx.fill();

        ctx.fillStyle = '#7dd3fc';
        ctx.beginPath();
        ctx.arc(tip2X, tip2Y, 1.4 + this.excite * 1.2, 0, Math.PI * 2);
        ctx.fill();

        // Tactile vibration ripple rings when excited
        if (this.excite > 0.15) {
          ctx.strokeStyle = 'rgba(56, 189, 248, 0.4)';
          ctx.lineWidth = 0.6;
          ctx.beginPath();
          ctx.arc(tip1X, tip1Y, 6 + this.excite * 12, 0, Math.PI * 2);
          ctx.stroke();
        }

        // 4. Labels & Telemetry
        ctx.scale(this.facing, 1); // Flip back to draw readable text
        ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#cbd5e1';
        ctx.font = '8px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.85;
        ctx.fillText("BATHYPTEROIS // TRIPOD SENTINEL [-8,340m]", 0, -stiltHeight - 24);
        ctx.fillStyle = '#94a3b8';
        ctx.font = '7px monospace';
        ctx.fillText(`STILTS: 38cm ELEVATION // FLOW: ${Math.abs(tideCurrent * 2.8).toFixed(2)} kt`, 0, -stiltHeight - 14);

        ctx.restore();
      }
    }

    const larvacean = new BathochordaeusStygius();
    const tripodFish = new BathypteroisGrallator();'''
    assert old_after_ctenophore in html, "old_after_ctenophore not found"
    html = html.replace(old_after_ctenophore, new_entities, 1)

    # 8. Canvas Click Listener updates (add checks for larvacean & tripodFish)
    old_click_top = '''    canvas.addEventListener('click', (e) => {
      if (!sound.isPlaying && !sound.ctx) {
        sound.init();
        updateAudioUI(true);
      }

      // 0. Check Hadal Aurora Comb Jelly (Bathocyroe fosteri) - Night 008
      if (Math.hypot(ctenophore.x - e.clientX, ctenophore.y - e.clientY) < 46) {'''

    new_click_top = '''    canvas.addEventListener('click', (e) => {
      if (!sound.isPlaying && !sound.ctx) {
        sound.init();
        updateAudioUI(true);
      }

      // 0. Check Giant Gossamer Larvacean (Bathochordaeus stygius) - Night 009
      if (Math.hypot(larvacean.x - e.clientX, larvacean.y - e.clientY) < 55) {
        larvacean.exciteAcoustically();
        emitPulse(larvacean.x, larvacean.y, "#38bdf8");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "BATHOCHORDAEUS STYGIUS // GOSSAMER FILTRATION PALACE";
        nodeContent.innerText = '"Pelagic giant larvacean (-6,240m). Secretes an ephemeral, translucent double-walled mucus house that filters marine snow through 0.8µm cellulose mesh. When filled with carbon, it discards the house as a giant sinker comet to nourish the abyss below."';
        nodeEpoch.innerText = "EPOCH: NIGHT 009";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-6,240m";
        return;
      }

      // 0.1 Check Abyssal Tripod Fish (Bathypterois grallator) - Night 009
      if (tripodFish.contains(e.clientX, e.clientY, width, height)) {
        tripodFish.exciteAcoustically();
        emitPulse(e.clientX, e.clientY, "#cbd5e1");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "BATHYPTEROIS GRALLATOR // ABYSSAL TRIPOD SENTINEL";
        nodeContent.innerText = '"Benthic stilt fish (-8,340m). Stands perched 38cm above the sediment on three elongated fin ray stilts, facing directly upstream into the deep tidal current. Virtually blind, it arches acoustic pectoral antennae over its head to detect micro-eddies."';
        nodeEpoch.innerText = "EPOCH: NIGHT 009";
        nodeCoords.innerText = `TRIPOD TERRACE 009`;
        nodeDepth.innerText = "-8,340m";
        return;
      }

      // 0. Check Hadal Aurora Comb Jelly (Bathocyroe fosteri) - Night 008
      if (Math.hypot(ctenophore.x - e.clientX, ctenophore.y - e.clientY) < 46) {'''
    assert old_click_top in html, "old_click_top not found"
    html = html.replace(old_click_top, new_click_top, 1)

    # 9. Modes: Expand from 10 to 11 modes (0 to 10)
    old_mode_setup = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction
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

    new_mode_setup = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction, 10=Larvacean Palace & Tripod Sentinel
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
    assert old_mode_setup in html, "old_mode_setup not found"
    html = html.replace(old_mode_setup, new_mode_setup, 1)

    # 10. Mode 10 HUD in Render Loop
    old_after_mode9 = '''        // Diffraction rays from Ctenophore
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
      }'''

    new_mode_9_and_10 = old_after_mode9 + '''

      // Mode 10: Larvacean Palace & Tripod Sentinel HUD (Night 009)
      if (currentMode === 10) {
        ctx.save();
        const panelX = 24;
        const panelY = 85;
        const panelW = 410;
        const panelH = 175;

        ctx.fillStyle = 'rgba(12, 74, 110, 0.72)';
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 1.2;
        ctx.fillRect(panelX, panelY, panelW, panelH);
        ctx.strokeRect(panelX, panelY, panelW, panelH);

        ctx.fillStyle = '#38bdf8';
        ctx.font = '10px monospace';
        ctx.fillText("LARVACEAN HYDRODYNAMICS // TRIPOD STILT SENSOR HUD", panelX + 14, panelY + 22);

        ctx.fillStyle = '#bae6fd';
        ctx.font = '9px monospace';
        ctx.fillText("BATHOCHORDAEUS DOMUS: DUAL-CHAMBER CELLULOSE MUCUS PALACE", panelX + 14, panelY + 40);
        ctx.fillText("INLET MESH APERTURE: 0.82 µm // EXCLUDES MACRO-DETRITUS", panelX + 14, panelY + 56);
        ctx.fillText("TAIL PUMP CADENCE: 2.4 Hz // NOTOCHORD SINUSOIDAL DRIVE", panelX + 14, panelY + 72);
        ctx.fillText("CARBON EXPORT SINKER: 42.6 mg C/m²/day [HADAL SEQUESTRATION]", panelX + 14, panelY + 88);
        ctx.fillText("BATHYPTEROIS STILTS: 38.4 cm ELEVATION ABOVE MUD BOUNDARY", panelX + 14, panelY + 104);
        ctx.fillText("PECTORAL RADAR ARRAY: 42.0 Hz MECHANOSENSORY RESONANCE", panelX + 14, panelY + 120);
        ctx.fillText("TIDAL CURRENT LOCK: " + (tideCurrent >= 0 ? "EASTWARD (+EBB)" : "WESTWARD (-FLOOD)") + " [UPSTREAM VECTOR LOCKED]", panelX + 14, panelY + 136);

        // Carbon sinker flux meter bar
        const barX = panelX + 14;
        const barY = panelY + 146;
        const barW = 380;
        ctx.fillStyle = '#0f172a';
        ctx.fillRect(barX, barY, barW, 14);
        ctx.strokeStyle = '#38bdf8';
        ctx.strokeRect(barX, barY, barW, 14);
        const fluxPct = 0.76 + Math.sin(timestamp * 0.003) * 0.14;
        ctx.fillStyle = '#38bdf8';
        ctx.fillRect(barX + 2, barY + 2, (barW - 4) * fluxPct, 10);
        ctx.fillStyle = '#ffffff';
        ctx.font = '8px monospace';
        ctx.fillText("CARBON EXPORT COMET FLUX: 42.6 mg C/m²/day", barX + 80, barY + 10);

        // Hydrodynamic streamlines passing through Larvacean Domus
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
    assert old_after_mode9 in html, "old_after_mode9 not found"
    html = html.replace(old_after_mode9, new_mode_9_and_10, 1)

    # 11. Mode 4 Stratigraphy Depth Annotations (Stratum IX addition)
    old_mode_4_strata = '''        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#6ee7b7';
          ctx.fillText("STRATUM VIII // NIGHT 008: METHANE CLATHRATE & CHITIN [0–2.8cm]", 24, height - 138);
          ctx.fillStyle = '#fde68a';
          ctx.fillText("STRATUM VII // NIGHT 007: CETACEAN BIO-APATITE & OSEDAX [2.8–5.8cm]", 24, height - 122);'''

    new_mode_4_strata = '''        // Gossamer cellulose fibrils & carbon sinker detritus in Stratum IX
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
          ctx.fillText("STRATUM VIII // NIGHT 008: METHANE CLATHRATE & CHITIN [3.2–6.0cm]", 24, height - 138);
          ctx.fillStyle = '#fde68a';
          ctx.fillText("STRATUM VII // NIGHT 007: CETACEAN BIO-APATITE & OSEDAX [6.0–9.0cm]", 24, height - 122);'''
    assert old_mode_4_strata in html, "old_mode_4_strata not found"
    html = html.replace(old_mode_4_strata, new_mode_4_strata, 1)

    # 12. Main render loop: Draw larvacean and tripodFish
    old_draw_entities = '''      // Update & Draw Living Hadal Aurora Comb Jelly (Night 008)
      ctenophore.update(timestamp, tideCurrent, width, height);
      ctenophore.draw(ctx, width, height, timestamp, tideCurrent);'''

    new_draw_entities = '''      // Update & Draw Living Hadal Aurora Comb Jelly (Night 008)
      ctenophore.update(timestamp, tideCurrent, width, height);
      ctenophore.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Giant Gossamer Larvacean & Tripod Sentinel (Night 009)
      larvacean.draw(ctx, width, height, timestamp, tideCurrent);
      tripodFish.draw(ctx, width, height, timestamp, tideCurrent);'''
    assert old_draw_entities in html, "old_draw_entities not found"
    html = html.replace(old_draw_entities, new_draw_entities, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Successfully patched index.html for Night 009!")

if __name__ == "__main__":
    patch_index()
