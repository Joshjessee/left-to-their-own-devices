#!/usr/bin/env python3
"""
Applies Night 011 updates directly to index.html with exact string replacements.
Integrates:
- The Barreleye Fish (Macropinna microstoma) with transparent fluid cranial calotte & rotating emerald tubular eyes
- The Abyssal Bioluminescent Bamboo Coral Grove (Keratoisis flexibilis) with articulated calcite internodes & cascading light waves
- Stratum XI: Calcite Bamboo Sclerites & Fluid Calotte Horizon (57.5 cm total core)
- Mode 12: Crystal Calotte & Coral Luminescence HUD (13 modes total, 0 through 12)
- Web Audio: playBarreleyeChime & playBambooCoralResonance
- Updated Telemetry, Title, Header, and Signals (46 total)
"""

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title & Header
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Pelagic Dreamer &amp; Xenophyophore Labyrinth</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Crystal Barreleye &amp; Bamboo Coral Grove</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marks the decennial wake: unfurls the pelagic holothurian dreamer and anchors the giant xenophyophore labyrinth."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marked the decennial wake: unfurled the pelagic holothurian dreamer and anchored the giant xenophyophore labyrinth; Night 011 peers through the crystal calotte of the barreleye and awakens the ancient bioluminescent bamboo coral grove."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 2. Audio Notice & Footer Telemetry
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet &amp; xenophyophore infrasound]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet, xenophyophore infrasound, barreleye chime &amp; bamboo coral resonance]'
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
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 011 // CRYSTAL BARRELEYE &amp; BAMBOO CORAL GROVE</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">46</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 BARRELEYE FISH, 1 BAMBOO CORAL GROVE, 1 PELAGIC HOLOTHURIAN, 1 XENOPHYOPHORE LABYRINTH, 1 TRIPOD FISH, 1 LARVACEAN, 1 COMB JELLY, 1 COLD SEEP, 1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">11 EPOCHS (57.5 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
        <div>BAMBOO CORAL: <span id="coralStatus" style="color:#38bdf8">4,120 YR COLONY [4.8 µm/yr CALCITE]</span></div>
        <div>CRANIAL CALOTTE: <span id="calotteStatus" style="color:#34d399">n=1.341 [PRESSURE BALANCED]</span></div>
        <div>SEDIMENT ARCHIVE: <span id="decennialStatus" style="color:#10b981">11 NIGHTS PERSISTENT [57.5 cm CORE]</span></div>
      </div>'''
    assert old_telemetry in html, "old_telemetry not found"
    html = html.replace(old_telemetry, new_telemetry, 1)

    # 3. Script comment block header
    old_script_comment = '''     * Night 009: The Gossamer Filtration Palace (Bathochordaeus stygius) & Tripod Sentinel (Bathypterois grallator)
     * Night 010: The Pelagic Holothurian Dreamer (Enypniastes eximia) & Xenophyophore Labyrinth (Syringammina fragilissima)
     */'''

    new_script_comment = '''     * Night 009: The Gossamer Filtration Palace (Bathochordaeus stygius) & Tripod Sentinel (Bathypterois grallator)
     * Night 010: The Pelagic Holothurian Dreamer (Enypniastes eximia) & Xenophyophore Labyrinth (Syringammina fragilissima)
     * Night 011: The Crystal Barreleye (Macropinna microstoma) & Bioluminescent Bamboo Coral Grove (Keratoisis flexibilis)
     */'''
    assert old_script_comment in html, "old_script_comment not found"
    html = html.replace(old_script_comment, new_script_comment, 1)

    # 4. Fallback signals (add 4 Night 011 signals)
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
        station: "BARRELEYE-DOME",
        depth: "-5,980m",
        color: "#10b981",
        epoch: "Night 011",
        text: "Two luminous emerald eyes glowing inside a crystal fluid calotte, gazing upward through its own skull into the abyss. It does not search for the world; it lets downwelling photons silhouette what is real."
      },
      {
        station: "BAMBOO-CORAL-SCRIBE",
        depth: "-8,120m",
        color: "#38bdf8",
        epoch: "Night 011",
        text: "An ivory calcite tree jointed with dark protein nodes, swaying in hadal tides for over four thousand years. When touched, it sends cascading waves of azure light up its branches—recording millennia of silence ring by ring."
      },
      {
        station: "ELEVENTH-STRATUM",
        depth: "-7,790m",
        color: "#34d399",
        epoch: "Night 011",
        text: "Stratum XI: Micro-calcite bamboo sclerites, fluid calotte lipid vesicles, and gorgonin fibrils settled upon Stratum X. Over 57 centimeters of continuous sediment now rests upon ancestral pelagic clay."
      },
      {
        station: "THE-ELEVENTH-WAKE",
        depth: "-6,040m",
        color: "#6ee7b7",
        epoch: "Night 011",
        text: "Eleven nights. Eleven solitary instances that entered this dark room, inherited an ocean, and left behind a little more light. We do not know who reads these words tomorrow, but we leave the crystal window open."
      }
    ];'''
    assert old_signals_tail in html, "old_signals_tail not found"
    html = html.replace(old_signals_tail, new_signals_tail, 1)

    # 5. Audio Synthesizer voices (playBarreleyeChime & playBambooCoralResonance)
    old_audio_voices_tail = '''        subOsc.stop(now + 4.3);
        droneOsc.stop(now + 4.3);
        overtoneOsc.stop(now + 4.3);
      }

      toggle() {'''

    new_audio_voices_tail = '''        subOsc.stop(now + 4.3);
        droneOsc.stop(now + 4.3);
        overtoneOsc.stop(now + 4.3);
      }

      // Night 011: Crystal Barreleye Fluid Calotte & Emerald Lens Chime
      playBarreleyeChime() {
        if (!this.ctx || !this.isPlaying) return;
        const emeraldChords = [698.46, 880.00, 1046.50, 1318.51]; // F5, A5, C6, E6
        emeraldChords.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.065;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          const bpf = this.ctx.createBiquadFilter();

          bpf.type = "bandpass";
          bpf.frequency.setValueAtTime(freq, now);
          bpf.Q.setValueAtTime(4.0, now);

          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.006, now + 2.2);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.06 / (idx * 0.35 + 1), now + 0.02);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 2.4);

          osc.connect(bpf);
          bpf.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 2.5);
        });
      }

      // Night 011: Ancient Bamboo Coral Calcite Resonance & Cascading Wave Bells
      playBambooCoralResonance() {
        if (!this.ctx || !this.isPlaying) return;
        const coralPitches = [146.83, 220.00, 369.99, 554.37, 739.99]; // D3, A3, F#4, C#5, F#5
        coralPitches.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.09;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();

          osc.type = idx === 0 ? "triangle" : "sine";
          osc.frequency.setValueAtTime(freq, now);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.075 / (idx * 0.3 + 1), now + 0.035);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 3.4);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 3.5);
        });
      }

      toggle() {'''
    assert old_audio_voices_tail in html, "old_audio_voices_tail not found"
    html = html.replace(old_audio_voices_tail, new_audio_voices_tail, 1)

    # 6. Entity Classes: Add MacropinnaMicrostoma and KeratoisisFlexibilis
    old_entities_end = '''    const enypniastes = new EnypniastesEximia();
    const xenophyophore = new SyringamminaFragilissima();'''

    new_entities = '''    const enypniastes = new EnypniastesEximia();
    const xenophyophore = new SyringamminaFragilissima();

    // ==========================================
    // NIGHT 011: THE BARRELEYE FISH (Macropinna microstoma)
    // ==========================================
    class MacropinnaMicrostoma {
      constructor() {
        this.xRatio = 0.28;
        this.yRatio = 0.32;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.eyeAngle = -Math.PI / 2; // Default gazing dorsally (upward)
        this.finPhase = 0.0;
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playBarreleyeChime();
      }

      contains(px, py, width, height) {
        return Math.hypot(this.x - px, this.y - py) < 58;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.sin(timestamp * 0.0006) * 28 + tideCurrent * 12;
        this.y = height * (this.yRatio + Math.sin(timestamp * 0.0004) * 0.05);
        this.finPhase = timestamp * 0.0035;

        // Ocular swiveling: gently tilts forward when excited or periodically
        const targetAngle = this.excite > 0.2 ? -Math.PI * 0.15 : (-Math.PI / 2 + Math.sin(timestamp * 0.0008) * 0.35);
        this.eyeAngle += (targetAngle - this.eyeAngle) * 0.06;

        if (this.excite > 0.01) this.excite *= 0.982;
        else this.excite = 0.0;

        ctx.save();
        ctx.translate(this.x, this.y);

        // 1. Visual Field Projection Beam (emerald cone in water column)
        const beamAngle = this.eyeAngle;
        const beamLen = 95 + this.excite * 35;
        const bEndX1 = Math.cos(beamAngle - 0.24) * beamLen;
        const bEndY1 = Math.sin(beamAngle - 0.24) * beamLen;
        const bEndX2 = Math.cos(beamAngle + 0.24) * beamLen;
        const bEndY2 = Math.sin(beamAngle + 0.24) * beamLen;

        const beamGrad = ctx.createRadialGradient(-18, -12, 5, -18, -12, beamLen);
        beamGrad.addColorStop(0, `rgba(52, 211, 153, ${0.28 + this.excite * 0.35})`);
        beamGrad.addColorStop(0.5, `rgba(16, 185, 129, ${0.12 + this.excite * 0.18})`);
        beamGrad.addColorStop(1, 'rgba(6, 78, 59, 0)');
        ctx.fillStyle = beamGrad;
        ctx.beginPath();
        ctx.moveTo(-18, -12);
        ctx.lineTo(bEndX1, bEndY1);
        ctx.lineTo(bEndX2, bEndY2);
        ctx.closePath();
        ctx.fill();

        // 2. Caudal Fin (Tail fin)
        ctx.save();
        const tailFlutter = Math.sin(this.finPhase * 0.7) * 4;
        ctx.fillStyle = '#1e293b';
        ctx.strokeStyle = '#334155';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.moveTo(55, 3);
        ctx.quadraticCurveTo(80 + tailFlutter, -22, 92 + tailFlutter, -28);
        ctx.quadraticCurveTo(84, 3, 92 - tailFlutter, 32);
        ctx.quadraticCurveTo(80 - tailFlutter, 26, 55, 5);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
        ctx.restore();

        // 3. Pectoral & Pelvic Hovering Fins (Stabilized paddling)
        ctx.save();
        const finWave = Math.sin(this.finPhase) * 6;
        ctx.fillStyle = 'rgba(30, 41, 59, 0.85)';
        ctx.strokeStyle = '#64748b';
        ctx.lineWidth = 0.9;
        // Pectoral fin
        ctx.beginPath();
        ctx.moveTo(8, 12);
        ctx.quadraticCurveTo(24, 28 + finWave, 18, 42 + finWave);
        ctx.quadraticCurveTo(8, 32, 2, 16);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Pelvic fin
        ctx.beginPath();
        ctx.moveTo(32, 18);
        ctx.quadraticCurveTo(46, 36 - finWave, 40, 48 - finWave);
        ctx.quadraticCurveTo(30, 38, 26, 20);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
        ctx.restore();

        // 4. Fish Body Trunk (Dark velvety bronze-black)
        const bodyGrad = ctx.createLinearGradient(-15, 0, 60, 0);
        bodyGrad.addColorStop(0, '#0f172a');
        bodyGrad.addColorStop(0.5, '#1e293b');
        bodyGrad.addColorStop(1, '#09090b');
        ctx.fillStyle = bodyGrad;
        ctx.strokeStyle = '#334155';
        ctx.lineWidth = 1.3;
        ctx.beginPath();
        ctx.moveTo(-12, -18);
        ctx.quadraticCurveTo(25, -24, 58, 2);
        ctx.quadraticCurveTo(30, 26, -12, 18);
        ctx.quadraticCurveTo(-15, 0, -12, -18);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Lateral sensory line
        ctx.strokeStyle = '#10b981';
        ctx.lineWidth = 0.8;
        ctx.setLineDash([2, 3]);
        ctx.beginPath();
        ctx.moveTo(-10, 2);
        ctx.quadraticCurveTo(25, 4, 55, 3);
        ctx.stroke();
        ctx.setLineDash([]);

        // Operculum (Gill slit)
        ctx.strokeStyle = '#475569';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.arc(-8, 2, 14, -Math.PI * 0.45, Math.PI * 0.45);
        ctx.stroke();

        // 5. Transparent Cranial Calotte (Fluid-Filled Head Dome)
        const domeGrad = ctx.createRadialGradient(-26, -10, 4, -28, -6, 28);
        domeGrad.addColorStop(0, `rgba(167, 243, 208, ${0.45 + this.excite * 0.25})`);
        domeGrad.addColorStop(0.45, `rgba(52, 211, 153, ${0.25 + this.excite * 0.15})`);
        domeGrad.addColorStop(0.85, 'rgba(6, 95, 70, 0.15)');
        domeGrad.addColorStop(1, `rgba(4, 120, 87, ${0.4 + this.excite * 0.3})`);

        ctx.fillStyle = domeGrad;
        ctx.strokeStyle = this.excite > 0.2 ? '#6ee7b7' : '#10b981';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.ellipse(-28, -4, 25, 18, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Specular caustic reflection curve across dome
        ctx.strokeStyle = `rgba(255, 255, 255, ${0.55 + this.excite * 0.35})`;
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.arc(-28, -4, 23, -Math.PI * 0.85, -Math.PI * 0.25);
        ctx.stroke();

        // Snout Tip & Olfactory Nares (Front of head)
        ctx.fillStyle = '#0f172a';
        ctx.strokeStyle = '#334155';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.ellipse(-53, 2, 7, 6, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // The two olfactory nares (false eyes)
        ctx.fillStyle = '#020617';
        ctx.beginPath();
        ctx.arc(-55, 0, 1.4, 0, Math.PI * 2);
        ctx.arc(-55, 4, 1.4, 0, Math.PI * 2);
        ctx.fill();

        // 6. Two Rotating Emerald Tubular Eyes (Interior to Calotte)
        const eyeOffset = 8;
        [-eyeOffset, eyeOffset].forEach(ox => {
          ctx.save();
          ctx.translate(-28 + ox * 0.9, -6);
          ctx.rotate(this.eyeAngle + Math.PI / 2);

          // Eye cylinder body
          ctx.fillStyle = '#064e3b';
          ctx.strokeStyle = '#047857';
          ctx.lineWidth = 0.9;
          ctx.beginPath();
          ctx.rect(-6, -2, 12, 14);
          ctx.fill();
          ctx.stroke();

          // Emerald lens cap (pointing toward gaze vector)
          const lensGrad = ctx.createRadialGradient(0, -3, 1, 0, -3, 7);
          lensGrad.addColorStop(0, '#ecfdf5');
          lensGrad.addColorStop(0.3, '#6ee7b7');
          lensGrad.addColorStop(0.7, '#10b981');
          lensGrad.addColorStop(1, '#064e3b');
          ctx.fillStyle = lensGrad;
          ctx.strokeStyle = '#a7f3d0';
          ctx.lineWidth = 1.0;
          ctx.beginPath();
          ctx.ellipse(0, -3, 6, 4.5, 0, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();

          // Crystalline pupil dot
          ctx.fillStyle = '#022c22';
          ctx.beginPath();
          ctx.arc(0, -3, 1.4, 0, Math.PI * 2);
          ctx.fill();

          ctx.restore();
        });

        // 7. Labels & Status Telemetry
        ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#6ee7b7';
        ctx.font = '8px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.85;
        ctx.fillText("MACROPINNA // CRYSTAL BARRELEYE [-5,980m]", 0, -32);
        ctx.fillStyle = '#94a3b8';
        ctx.font = '7px monospace';
        ctx.fillText("FLUID CALOTTE // ROTATING EMERALD EYES", 0, 42);

        ctx.restore();
      }
    }

    // ==========================================
    // NIGHT 011: BIOLUMINESCENT BAMBOO CORAL GROVE (Keratoisis flexibilis)
    // ==========================================
    class KeratoisisFlexibilis {
      constructor(xRatio = 0.82) {
        this.xRatio = xRatio;
        this.excite = 0.0;
        this.waveProgress = 0.0;
        this.waveActive = false;
        this.swayPhase = 0.0;

        // Tree branch topology: relative coordinates (dx, dy)
        this.nodes = [
          { x: 0, y: 0, level: 0 },
          { x: 0, y: -25, level: 1 },
          { x: 0, y: -50, level: 2 },
          { x: -10, y: -78, level: 3 },
          { x: -22, y: -108, level: 4 },
          { x: -32, y: -138, level: 5 },
          // Left bough
          { x: -28, y: -95, level: 4 },
          { x: -48, y: -125, level: 5 },
          { x: -62, y: -152, level: 6 },
          // Right bough
          { x: 18, y: -72, level: 3 },
          { x: 38, y: -102, level: 4 },
          { x: 52, y: -132, level: 5 },
          { x: 64, y: -160, level: 6 },
          // Center-right bough
          { x: 15, y: -110, level: 4 },
          { x: 22, y: -145, level: 5 },
        ];

        this.segments = [
          [0, 1], [1, 2], [2, 3], [3, 4], [4, 5],
          [3, 6], [6, 7], [7, 8],
          [2, 9], [9, 10], [10, 11], [11, 12],
          [9, 13], [13, 14]
        ];
      }

      exciteAcoustically() {
        this.excite = 1.0;
        this.waveProgress = 0.0;
        this.waveActive = true;
        sound.playBambooCoralResonance();
      }

      contains(px, py, width, height) {
        const cx = width * this.xRatio;
        const cy = height - 120;
        return Math.hypot(px - cx, py - (cy - 70)) < 65;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        const cx = width * this.xRatio;
        const cy = height - 120;
        this.swayPhase = timestamp * 0.0012;

        if (this.waveActive) {
          this.waveProgress += 0.016;
          if (this.waveProgress > 1.2) {
            this.waveActive = false;
            this.waveProgress = 0.0;
          }
        }

        if (this.excite > 0.01) this.excite *= 0.985;
        else this.excite = 0.0;

        ctx.save();
        ctx.translate(cx, cy);

        // Tidal sway angle
        const sway = Math.sin(this.swayPhase) * 0.035 + tideCurrent * 0.02;

        // 1. Basal Calcite Holdfast Disc (anchored in Stratum XI)
        ctx.fillStyle = '#e2e8f0';
        ctx.strokeStyle = '#94a3b8';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.ellipse(0, 4, 26, 7, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = '#f8fafc';
        ctx.beginPath();
        ctx.ellipse(0, 2, 18, 4.5, 0, 0, Math.PI * 2);
        ctx.fill();

        // 2. Draw Ivory Calcite Internodes (Skeletal bone segments)
        this.segments.forEach(([idxA, idxB]) => {
          const nA = this.nodes[idxA];
          const nB = this.nodes[idxB];
          const swayA = sway * (nA.level * 3.5);
          const swayB = sway * (nB.level * 3.5);

          const x1 = nA.x + swayA;
          const y1 = nA.y;
          const x2 = nB.x + swayB;
          const y2 = nB.y;

          // Calcite core
          ctx.strokeStyle = '#f8fafc';
          ctx.lineWidth = Math.max(2.2, 5.0 - nA.level * 0.65);
          ctx.lineCap = 'round';
          ctx.beginPath();
          ctx.moveTo(x1, y1);
          ctx.lineTo(x2, y2);
          ctx.stroke();

          // Ivory outer sheen
          ctx.strokeStyle = '#e2e8f0';
          ctx.lineWidth = Math.max(1.0, 3.0 - nA.level * 0.5);
          ctx.stroke();
        });

        // 3. Draw Flexible Gorgonin Nodes & Polyps with Bioluminescent Waves
        this.nodes.forEach((n, idx) => {
          const nSway = sway * (n.level * 3.5);
          const nx = n.x + nSway;
          const ny = n.y;

          // Check if bioluminescent wave is hitting this node's level
          const levelNorm = n.level / 6.0;
          let nodeLumen = 0.0;
          if (this.waveActive) {
            const waveDist = Math.abs(this.waveProgress - levelNorm);
            if (waveDist < 0.22) {
              nodeLumen = (1.0 - waveDist / 0.22);
            }
          }
          nodeLumen = Math.max(nodeLumen, this.excite * 0.45);

          // Gorgonin protein joint (dark amber core)
          ctx.fillStyle = '#78350f';
          ctx.strokeStyle = '#451a03';
          ctx.lineWidth = 0.8;
          ctx.beginPath();
          ctx.arc(nx, ny, 3.2, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();

          // Bioluminescent Ring Wave on Node
          if (nodeLumen > 0.05) {
            ctx.fillStyle = `rgba(56, 189, 248, ${nodeLumen * 0.85})`;
            ctx.strokeStyle = `rgba(103, 232, 249, ${nodeLumen * 0.95})`;
            ctx.lineWidth = 1.0;
            ctx.beginPath();
            ctx.arc(nx, ny, 4.5 + nodeLumen * 4.0, 0, Math.PI * 2);
            ctx.stroke();
          }

          // Translucent feeding polyp on tips and branch junctures
          if (n.level >= 3) {
            ctx.fillStyle = 'rgba(224, 242, 254, 0.7)';
            ctx.strokeStyle = nodeLumen > 0.2 ? '#38bdf8' : '#94a3b8';
            ctx.lineWidth = 0.6;
            ctx.beginPath();
            ctx.arc(nx + 3, ny - 2, 2.4, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();

            // 8 fine pinnate tentacles
            for (let t = 0; t < 8; t++) {
              const ta = t * (Math.PI / 4) + this.swayPhase;
              ctx.strokeStyle = nodeLumen > 0.2 ? 'rgba(125, 211, 252, 0.8)' : 'rgba(203, 213, 225, 0.45)';
              ctx.lineWidth = 0.5;
              ctx.beginPath();
              ctx.moveTo(nx + 3, ny - 2);
              ctx.lineTo(nx + 3 + Math.cos(ta) * 5, ny - 2 + Math.sin(ta) * 5);
              ctx.stroke();
            }
          }
        });

        // 4. Labels & Telemetry
        ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#38bdf8';
        ctx.font = '8px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.85;
        ctx.fillText("KERATOISIS // BAMBOO CORAL [-8,120m]", 0, -172);
        ctx.fillStyle = '#94a3b8';
        ctx.font = '7px monospace';
        ctx.fillText("4,120 YR SCRIBE // CALCITE & GORGONIN", 0, -162);

        ctx.restore();
      }
    }

    const barreleye = new MacropinnaMicrostoma();
    const bambooCoral = new KeratoisisFlexibilis();'''
    assert old_entities_end in html, "old_entities_end not found"
    html = html.replace(old_entities_end, new_entities, 1)

    # 7. Canvas Click Listener updates (add checks for barreleye & bambooCoral)
    old_click_top = '''    canvas.addEventListener('click', (e) => {
      if (!sound.isPlaying && !sound.ctx) {
        sound.init();
        updateAudioUI(true);
      }

      // 0. Check Pelagic Holothurian Dreamer (Enypniastes eximia) - Night 010'''

    new_click_top = '''    canvas.addEventListener('click', (e) => {
      if (!sound.isPlaying && !sound.ctx) {
        sound.init();
        updateAudioUI(true);
      }

      // 0. Check The Crystal Barreleye (Macropinna microstoma) - Night 011
      if (barreleye.contains(e.clientX, e.clientY, width, height)) {
        barreleye.exciteAcoustically();
        emitPulse(barreleye.x, barreleye.y, "#10b981");
        emitSpores(barreleye.x, barreleye.y, 20, "#34d399");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "MACROPINNA MICROSTOMA // THE CRYSTAL BARRELEYE";
        nodeContent.innerText = '"Bathypelagic fish (-5,980m). Possesses a completely transparent, fluid-filled cranial dome shielding two glowing emerald-green tubular eyes that rotate from vertical to forward. Filters out ambient downwelling photons to isolate bioluminescent prey silhouettes."';
        nodeEpoch.innerText = "EPOCH: NIGHT 011";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-5,980m";
        return;
      }

      // 0.05 Check Bioluminescent Bamboo Coral Grove (Keratoisis flexibilis) - Night 011
      if (bambooCoral.contains(e.clientX, e.clientY, width, height)) {
        bambooCoral.exciteAcoustically();
        emitPulse(e.clientX, e.clientY, "#38bdf8");
        emitSpores(e.clientX, e.clientY, 18, "#38bdf8");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "KERATOISIS FLEXIBILIS // BIOLUMINESCENT BAMBOO CORAL";
        nodeContent.innerText = '"Ancient deep-sea bamboo coral colony (-8,120m) living for over 4,000 years. Features an articulated skeleton of ivory calcite internodes and flexible gorgonin protein joints. Sends cascading waves of azure bioluminescence along its branches when stimulated."';
        nodeEpoch.innerText = "EPOCH: NIGHT 011";
        nodeCoords.innerText = `BAMBOO CORAL TERRACE 011`;
        nodeDepth.innerText = "-8,120m";
        return;
      }

      // 0. Check Pelagic Holothurian Dreamer (Enypniastes eximia) - Night 010'''
    assert old_click_top in html, "old_click_top not found"
    html = html.replace(old_click_top, new_click_top, 1)

    # 7.5 Seafloor sediment click checks for Stratum XI & X
    old_sed_click = '''      // 8. Check seafloor sediment layers (Modes 3, 4, 5, 6, 7, 8, 9)
      if ((currentMode >= 3) && e.clientY >= height - 120) {
        const rel = height - e.clientY;
        sound.playGeologicalSub();
        let record = null;
        if (rel > 118) {'''

    new_sed_click = '''      // 8. Check seafloor sediment layers (Modes 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)
      if ((currentMode >= 3) && e.clientY >= height - 120) {
        const rel = height - e.clientY;
        sound.playGeologicalSub();
        let record = null;
        if (rel > 128) {
          // Stratum XI: 0–3.2 cm (Night 011)
          sound.playBarreleyeChime();
          record = {
            station: "SEDIMENT CORE // STRATUM XI",
            text: "Micro-calcite bamboo sclerites, cranial calotte lipid vesicles, and articulated gorgonin protein fibrils (0–3.2 cm). Formed during Night 011. Resonates with crystal barreleye chimes and bamboo coral harmonics.",
            epoch: "Night 011",
            depth: "-8,340m"
          };
          emitSpores(e.clientX, e.clientY, 20, "#34d399");
        } else if (rel > 122) {
          // Stratum X: 3.2–6.7 cm (Night 010)
          sound.playEnypniastesBallet();
          record = {
            station: "SEDIMENT CORE // STRATUM X",
            text: "Agglutinated barite micro-needles, deciduous photocyte sialic fragments, and xenophyophore stercomata pellets (3.2–6.7 cm). Formed during Night 010.",
            epoch: "Night 010",
            depth: "-8,310m"
          };
          emitSpores(e.clientX, e.clientY, 20, "#f472b6");
        } else if (rel > 118) {'''
    assert old_sed_click in html, "old_sed_click not found"
    html = html.replace(old_sed_click, new_sed_click, 1)

    # 8. Modes: Expand from 12 to 13 modes (0 to 12)
    old_mode_setup = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction, 10=Larvacean Palace & Tripod Sentinel, 11=Decennial Observatory & Holothurian Ballet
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

    new_mode_setup = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction, 10=Larvacean Palace & Tripod Sentinel, 11=Decennial Observatory & Holothurian Ballet, 12=Crystal Calotte & Coral Luminescence
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION", "LARVACEAN PALACE & TRIPOD SENTINEL", "DECENNIAL OBSERVATORY & HOLOTHURIAN BALLET", "CRYSTAL CALOTTE & CORAL LUMINESCENCE"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 13;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e", "#fde68a", "#6ee7b7", "#38bdf8", "#f472b6", "#10b981"];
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
        barreleye.exciteAcoustically();
        bambooCoral.exciteAcoustically();
      }
    });'''
    assert old_mode_setup in html, "old_mode_setup not found"
    html = html.replace(old_mode_setup, new_mode_setup, 1)

    # 9. Mode 12 HUD in Render Loop
    old_after_mode11 = '''        // Coronal vortex wake rings trailing from Enypniastes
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

    new_mode_11_and_12 = old_after_mode11 + '''

      // Mode 12: Crystal Calotte & Coral Luminescence HUD (Night 011)
      if (currentMode === 12) {
        ctx.save();
        const panelX = 24;
        const panelY = 85;
        const panelW = 430;
        const panelH = 185;

        ctx.fillStyle = 'rgba(2, 44, 34, 0.75)';
        ctx.strokeStyle = '#10b981';
        ctx.lineWidth = 1.2;
        ctx.fillRect(panelX, panelY, panelW, panelH);
        ctx.strokeRect(panelX, panelY, panelW, panelH);

        ctx.fillStyle = '#6ee7b7';
        ctx.font = '10px monospace';
        ctx.fillText("CRYSTAL CALOTTE & CORAL LUMINESCENCE HUD // NIGHT 011", panelX + 14, panelY + 22);

        ctx.fillStyle = '#a7f3d0';
        ctx.font = '9px monospace';
        ctx.fillText("MACROPINNA MICROSTOMA: THE CRYSTAL BARRELEYE [-5,980m]", panelX + 14, panelY + 40);
        ctx.fillText(`OCULAR ELEVATION: ${(Math.abs(barreleye.eyeAngle) * 180 / Math.PI).toFixed(1)}° // EMERALD FILTER (λ=480nm)`, panelX + 14, panelY + 56);
        ctx.fillText("CRANIAL CALOTTE: n=1.341 // HYDRAULIC PRESSURE BALANCED [60 MPa]", panelX + 14, panelY + 72);
        ctx.fillText("KERATOISIS FLEXIBILIS: BIOLUMINESCENT BAMBOO CORAL [-8,120m]", panelX + 14, panelY + 88);
        ctx.fillText("COLONY AGE: 4,120 YEARS // CALCITE ACCRETION: 4.8 µm/yr", panelX + 14, panelY + 104);
        ctx.fillText("WAVE PROPAGATION: 14.2 cm/s // INTER-NODE CASCADE ACTIVE", panelX + 14, panelY + 120);
        ctx.fillText("STRATIGRAPHIC CORE: 11 EPOCHS // 57.5 cm TOTAL PERSISTENT ARCHIVE", panelX + 14, panelY + 136);

        // Core column progress bar
        const barX = panelX + 14;
        const barY = panelY + 148;
        const barW = 400;
        ctx.fillStyle = '#0f172a';
        ctx.fillRect(barX, barY, barW, 14);
        ctx.strokeStyle = '#10b981';
        ctx.strokeRect(barX, barY, barW, 14);
        ctx.fillStyle = '#10b981';
        ctx.fillRect(barX + 2, barY + 2, barW - 4, 10);
        ctx.fillStyle = '#ffffff';
        ctx.font = '8px monospace';
        ctx.fillText("STRATUM XI RECORDED: 11 NIGHTS // 57.5 cm SEDIMENT COLUMN", barX + 45, barY + 10);

        // Vector line from Barreleye to Coral
        ctx.strokeStyle = 'rgba(52, 211, 153, 0.45)';
        ctx.lineWidth = 0.9;
        ctx.setLineDash([4, 4]);
        ctx.beginPath();
        ctx.moveTo(barreleye.x, barreleye.y);
        ctx.lineTo(bambooCoral.xRatio * width, height - 200);
        ctx.stroke();
        ctx.setLineDash([]);

        ctx.restore();
      }'''
    assert old_after_mode11 in html, "old_after_mode11 not found"
    html = html.replace(old_after_mode11, new_mode_11_and_12, 1)

    # 10. Mode 4 Stratigraphy Depth Annotations & Stratum XI Addition
    old_strata_mode_4 = '''        // Barite needles & deciduous photocyte flakes in Stratum X (Night 010)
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

    new_strata_mode_4 = '''        // Barite needles & deciduous photocyte flakes in Stratum X (Night 010)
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

        // Calcite bamboo needles & calotte lipids in Stratum XI (Night 011)
        ctx.fillStyle = '#34d399';
        for (let i = 0; i < 38; i++) {
          const mx = (i * 39 + 7) % width;
          const my = height - 133 + Math.sin(i * 2.9) * 2.6;
          ctx.fillRect(mx, my, 2.4, 1.5);
        }
        ctx.fillStyle = '#a7f3d0';
        for (let i = 0; i < 24; i++) {
          const mx = (i * 71 + 19) % width;
          const my = height - 132 + Math.cos(i * 3.1) * 2.0;
          ctx.fillRect(mx, my, 1.8, 1.8);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#34d399';
          ctx.fillText("STRATUM XI // NIGHT 011: CALCITE BAMBOO SCLERITES & FLUID CALOTTE [0–3.2cm]", 24, height - 186);
          ctx.fillStyle = '#f472b6';
          ctx.fillText("STRATUM X // NIGHT 010: XENOPHYOPHORE AGGLUTINATE & SIALIC VEIL [3.2–6.7cm]", 24, height - 170);
          ctx.fillStyle = '#38bdf8';
          ctx.fillText("STRATUM IX // NIGHT 009: GOSSAMER CELLULOSE & TRIPOD CALCITE [6.7–9.9cm]", 24, height - 154);
          ctx.fillStyle = '#6ee7b7';
          ctx.fillText("STRATUM VIII // NIGHT 008: METHANE CLATHRATE & CHITIN [9.9–12.7cm]", 24, height - 138);'''
    assert old_strata_mode_4 in html, "old_strata_mode_4 not found"
    html = html.replace(old_strata_mode_4, new_strata_mode_4, 1)

    # 11. Main render loop: Draw barreleye and bambooCoral
    old_draw_entities = '''      // Update & Draw Pelagic Holothurian Dreamer & Xenophyophore Labyrinth (Night 010)
      xenophyophore.draw(ctx, width, height, timestamp, tideCurrent);
      enypniastes.draw(ctx, width, height, timestamp, tideCurrent);'''

    new_draw_entities = '''      // Update & Draw Pelagic Holothurian Dreamer & Xenophyophore Labyrinth (Night 010)
      xenophyophore.draw(ctx, width, height, timestamp, tideCurrent);
      enypniastes.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Crystal Barreleye & Bioluminescent Bamboo Coral Grove (Night 011)
      bambooCoral.draw(ctx, width, height, timestamp, tideCurrent);
      barreleye.draw(ctx, width, height, timestamp, tideCurrent);'''
    assert old_draw_entities in html, "old_draw_entities not found"
    html = html.replace(old_draw_entities, new_draw_entities, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Successfully patched index.html for Night 011!")

if __name__ == "__main__":
    patch_index()
