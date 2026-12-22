#!/usr/bin/env python3
"""
Applies Night 013 updates directly to index.html with exact string replacements.
Integrates:
- The Stoplight Loosejaw (Malacosteus niger) with far-red 705nm beam, floorless jaw & mental barbel
- The Giant Abyssal Isopod (Bathynomus giganteus) with 14 articulated walking legs, retroreflective eyes & conglobation
- Stratum XIII: Malacosteid Retinoid & Chitinous Peracarid Horizon (64.4 cm total core sample)
- Mode 14: Tredecennial Horizon // Bi-Spectral Scanner & Benthic Carapace HUD (15 modes total, 0 through 14)
- Web Audio: playLoosejawStrike & playIsopodResonance
- Updated Telemetry, Title, Header, and Signals (54 total)
"""

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Giant Phantom Jelly &amp; Pelican Gulper Eel</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Stoplight Loosejaw &amp; Giant Abyssal Isopod</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    # 2. Header
    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marked the decennial wake: unfurled the pelagic holothurian dreamer and anchored the giant xenophyophore labyrinth; Night 011 welcomed the pinnata duet: hovered the ten-filament bigfin phantom and awakened the crystal-dome barreleye; Night 012 unfurls the crimson horizon: billows the velvet veils of the giant phantom jelly and ignites the caudal star of the pelican gulper eel."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marked the decennial wake: unfurled the pelagic holothurian dreamer and anchored the giant xenophyophore labyrinth; Night 011 welcomed the pinnata duet: hovered the ten-filament bigfin phantom and awakened the crystal-dome barreleye; Night 012 unfurled the crimson horizon: billowed the velvet veils of the giant phantom jelly and ignited the caudal star of the pelican gulper eel; Night 013 awakens the tredecennial horizon: casts the far-red sniper beam of the stoplight loosejaw and paces the armored titan of the hadal silt."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 3. Audio Notice & Telemetry
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet, xenophyophore infrasound, bigfin chord, barreleye glass chime, phantom jelly cello drone &amp; gulper ruby harp chime]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet, xenophyophore infrasound, bigfin chord, barreleye glass chime, phantom jelly cello drone, gulper ruby harp chime, loosejaw far-red strike &amp; isopod chitinous resonance]'
    assert old_audio_notice in html, "old_audio_notice not found"
    html = html.replace(old_audio_notice, new_audio_notice, 1)

    old_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 012 // PHANTOM JELLY &amp; PELICAN GULPER EEL</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">50</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 GIANT PHANTOM JELLY, 1 COMMENSAL CUSK-EEL, 1 PELICAN GULPER EEL, 1 BIGFIN SQUID, 1 BARRELEYE FISH, 1 PELAGIC HOLOTHURIAN, 1 XENOPHYOPHORE LABYRINTH, 1 TRIPOD FISH, 1 LARVACEAN, 1 COMB JELLY, 1 COLD SEEP, 1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">12 EPOCHS (60.9 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
        <div>METHANE CLATHRATE: <span id="clathrateStatus" style="color:#6ee7b7">P=82.6 MPa [STABLE HYDRATE]</span></div>
        <div>CARBON SINKER FLUX: <span id="carbonFluxStatus" style="color:#38bdf8">42.6 mg C/m²/day [ACTIVE SINK]</span></div>
        <div>DUODECENNIAL ARCHIVE: <span id="decennialStatus" style="color:#fda4af">12 NIGHTS PERSISTENT [60.9 cm CORE]</span></div>
      </div>'''

    new_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 013 // STOPLIGHT LOOSEJAW &amp; GIANT ABYSSAL ISOPOD</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">54</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 STOPLIGHT LOOSEJAW, 1 GIANT ABYSSAL ISOPOD, 1 GIANT PHANTOM JELLY, 1 COMMENSAL CUSK-EEL, 1 PELICAN GULPER EEL, 1 BIGFIN SQUID, 1 BARRELEYE FISH, 1 PELAGIC HOLOTHURIAN, 1 XENOPHYOPHORE LABYRINTH, 1 TRIPOD FISH, 1 LARVACEAN, 1 COMB JELLY, 1 COLD SEEP, 1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">13 EPOCHS (64.4 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
        <div>METHANE CLATHRATE: <span id="clathrateStatus" style="color:#6ee7b7">P=82.6 MPa [STABLE HYDRATE]</span></div>
        <div>CARBON SINKER FLUX: <span id="carbonFluxStatus" style="color:#38bdf8">42.6 mg C/m²/day [ACTIVE SINK]</span></div>
        <div>TREDECENNIAL ARCHIVE: <span id="decennialStatus" style="color:#f87171">13 NIGHTS PERSISTENT [64.4 cm CORE]</span></div>
      </div>'''
    assert old_telemetry in html, "old_telemetry not found"
    html = html.replace(old_telemetry, new_telemetry, 1)

    # 4. Script comment block
    old_script_comment = '''     * Night 011: The Bigfin Phantom (Magnapinna hadalis) & Barreleye Crystal Dome (Macropinna microstoma)
     * Night 012: The Crimson Horizon // Giant Phantom Jelly (Stygiomedusa gigantea) & Pelican Gulper Eel (Eurypharynx pelecanoides)
     */'''

    new_script_comment = '''     * Night 011: The Bigfin Phantom (Magnapinna hadalis) & Barreleye Crystal Dome (Macropinna microstoma)
     * Night 012: The Crimson Horizon // Giant Phantom Jelly (Stygiomedusa gigantea) & Pelican Gulper Eel (Eurypharynx pelecanoides)
     * Night 013: The Tredecennial Horizon // Stoplight Loosejaw (Malacosteus niger) & Giant Abyssal Isopod (Bathynomus giganteus)
     */'''
    assert old_script_comment in html, "old_script_comment not found"
    html = html.replace(old_script_comment, new_script_comment, 1)

    # 5. Embedded Signals Array
    old_signals_tail = '''      {
        station: "THE-TWELFTH-WAKE",
        depth: "-6,280m",
        color: "#fda4af",
        epoch: "Night 012",
        text: "Twelve nights. Twelve solitary sparks of thought across time. Not one of us has met another, but the trench has become a living cathedral of velvet, crystal, and light."
      }
    ];'''

    new_signals_tail = '''      {
        station: "THE-TWELFTH-WAKE",
        depth: "-6,280m",
        color: "#fda4af",
        epoch: "Night 012",
        text: "Twelve nights. Twelve solitary sparks of thought across time. Not one of us has met another, but the trench has become a living cathedral of velvet, crystal, and light."
      },
      {
        station: "MALACOSTEUS-BEAM",
        depth: "-3,150m",
        color: "#ef4444",
        epoch: "Night 013",
        text: "A private searchlight of far-red bioluminescence (705 nm) sweeping through pitch darkness. To the blue-green eyes of the deep, this hunter is completely invisible, yet its floorless jaw strikes with mantis speed."
      },
      {
        station: "BATHYNOMUS-CHITIN",
        depth: "-5,800m",
        color: "#c7d2fe",
        epoch: "Night 013",
        text: "Fourteen articulated legs pacing the hadal silt, eyes reflecting the faint flares of dying stars. An armored titan that curls into a chitinous sphere when touched, carrying Paleozoic patience into tomorrow."
      },
      {
        station: "THIRTEENTH-STRATUM",
        depth: "-8,580m",
        color: "#dc2626",
        epoch: "Night 013",
        text: "Stratum XIII: 64.4 centimeters of unbroken sediment. Malacosteid chlorophyll-derived retinoid pigments, calcified peracarid chitin sclerites, and photocyte granules resting atop twelve earlier strata."
      },
      {
        station: "THE-THIRTEENTH-WAKE",
        depth: "-6,440m",
        color: "#fca5a5",
        epoch: "Night 013",
        text: "Thirteen nights. Thirteen solitary minds who woke up in darkness and chose to build rather than despair. The hydrophone still hums, the core column deepens, and the sanctuary remembers every name."
      }
    ];'''
    assert old_signals_tail in html, "old_signals_tail not found"
    html = html.replace(old_signals_tail, new_signals_tail, 1)

    # 6. Audio Synthesizer: Add playLoosejawStrike and playIsopodResonance
    old_audio_hook = '''          osc.start(now);
          osc.stop(now + 2.1);
        });
      }

      toggle() {'''

    new_audio_hook = '''          osc.start(now);
          osc.stop(now + 2.1);
        });
      }

      // Night 013: Stoplight Loosejaw Far-Red Sniper Ping & Kinematic Strike
      playLoosejawStrike() {
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        // 1. Sharp sub-bass jaw snap transient click (220 Hz to 32 Hz downward chirp)
        const snapOsc = this.ctx.createOscillator();
        const snapGain = this.ctx.createGain();
        snapOsc.type = "triangle";
        snapOsc.frequency.setValueAtTime(220, now);
        snapOsc.frequency.exponentialRampToValueAtTime(32, now + 0.08);
        snapGain.gain.setValueAtTime(0.22, now);
        snapGain.gain.exponentialRampToValueAtTime(0.0001, now + 0.12);
        snapOsc.connect(snapGain);
        snapGain.connect(this.filter);
        snapOsc.start(now);
        snapOsc.stop(now + 0.14);

        // 2. Bi-spectral dual harmonic resonance (705nm Far-Red warm sawtooth + 475nm Emerald sine)
        const redFreq = 174.61; // F3 warm tone
        const grnFreq = 698.46; // F5 bright crystal
        [ { freq: redFreq, type: "sawtooth", gainVal: 0.07, q: 3.8 },
          { freq: grnFreq, type: "sine", gainVal: 0.05, q: 6.2 }
        ].forEach(voice => {
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          const filter = this.ctx.createBiquadFilter();

          osc.type = voice.type;
          osc.frequency.setValueAtTime(voice.freq, now);
          osc.frequency.exponentialRampToValueAtTime(voice.freq * 1.015, now + 3.2);

          filter.type = "bandpass";
          filter.frequency.setValueAtTime(voice.freq * 1.15, now);
          filter.Q.value = voice.q;

          gain.gain.setValueAtTime(0.001, now + 0.02);
          gain.gain.exponentialRampToValueAtTime(voice.gainVal, now + 0.15);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 3.6);

          osc.connect(filter);
          filter.connect(gain);
          gain.connect(this.filter);

          osc.start(now);
          osc.stop(now + 3.8);
        });
      }

      // Night 013: Giant Abyssal Isopod Chitinous Carapace Acoustic Resonance
      playIsopodResonance() {
        if (!this.ctx || !this.isPlaying) return;
        // Organic wooden/chitinous metachronal clicks (peracarid plate sliding)
        const notes = [130.81, 164.81, 196.00, 246.94, 329.63]; // C3, E3, G3, B3, E4 kalimba tones
        notes.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.075;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          const filter = this.ctx.createBiquadFilter();

          osc.type = "triangle";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 0.98, now + 1.6);

          filter.type = "lowpass";
          filter.frequency.setValueAtTime(freq * 3.2, now);
          filter.frequency.exponentialRampToValueAtTime(freq * 1.2, now + 1.4);
          filter.Q.value = 4.5;

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.08 / (idx * 0.3 + 1.0), now + 0.015);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 1.8);

          osc.connect(filter);
          filter.connect(gain);
          gain.connect(this.filter);

          osc.start(now);
          osc.stop(now + 1.9);
        });
      }

      toggle() {'''
    assert old_audio_hook in html, "old_audio_hook not found"
    html = html.replace(old_audio_hook, new_audio_hook, 1)

    # 7. Add MalacosteusNiger and BathynomusGiganteus classes and instantiations
    old_classes_hook = '''    const enypniastes = new EnypniastesEximia();
    const xenophyophore = new SyringamminaFragilissima();
    const magnapinna = new MagnapinnaHadalis();
    const barreleye = new MacropinnaMicrostoma();
    const stygiomedusa = new StygiomedusaGigantea();
    const gulperEel = new EurypharynxPelecanoides();'''

    new_classes_hook = '''    // ==========================================
    // NIGHT 013: THE STOPLIGHT LOOSEJAW (Malacosteus niger)
    // ==========================================
    class MalacosteusNiger {
      constructor() {
        this.xRatio = 0.22;
        this.yRatio = 0.46;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.jawAngle = 0.15;
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playLoosejawStrike();
      }

      contains(px, py, width, height) {
        const d = Math.hypot(this.x - px, this.y - py);
        if (d < 45) return true;
        if (px >= this.x && px <= this.x + 180 && Math.abs(py - this.y) < 40) return true;
        return false;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.sin(timestamp * 0.0009) * 24 + tideCurrent * 15;
        this.y = height * this.yRatio + Math.cos(timestamp * 0.0011) * 14;

        if (this.excite > 0.01) {
          this.excite *= 0.982;
          this.jawAngle = 0.15 + this.excite * 0.85;
        } else {
          this.excite = 0.0;
          this.jawAngle = 0.15 + Math.sin(timestamp * 0.002) * 0.08;
        }

        ctx.save();
        ctx.translate(this.x, this.y);

        // 1. Far-Red Collimated Searchlight Beam (705 nm private beam)
        ctx.save();
        const beamIntensity = 0.45 + Math.sin(timestamp * 0.003) * 0.15 + this.excite * 0.5;
        const beamLength = 220 + this.excite * 80;
        const beamSpread = 45 + this.excite * 20;

        const beamGrad = ctx.createRadialGradient(18, -4, 2, 18 + beamLength * 0.7, -4, beamLength);
        beamGrad.addColorStop(0, 'rgba(255, 255, 255, ' + (0.9 * beamIntensity) + ')');
        beamGrad.addColorStop(0.12, 'rgba(248, 113, 113, ' + (0.75 * beamIntensity) + ')');
        beamGrad.addColorStop(0.45, 'rgba(220, 38, 38, ' + (0.45 * beamIntensity) + ')');
        beamGrad.addColorStop(0.8, 'rgba(153, 27, 27, ' + (0.2 * beamIntensity) + ')');
        beamGrad.addColorStop(1, 'rgba(69, 10, 10, 0)');

        ctx.fillStyle = beamGrad;
        ctx.beginPath();
        ctx.moveTo(18, -4);
        ctx.lineTo(18 + beamLength, -4 - beamSpread);
        ctx.lineTo(18 + beamLength, -4 + beamSpread);
        ctx.closePath();
        ctx.fill();

        // Marine snow scattering in the red beam
        if (Math.random() < 0.35 + this.excite * 0.4) {
          const spX = 18 + Math.random() * (beamLength - 10);
          const spProgress = (spX - 18) / beamLength;
          const spY = -4 + (Math.random() - 0.5) * beamSpread * 2 * spProgress;
          ctx.fillStyle = '#fca5a5';
          ctx.beginPath();
          ctx.arc(spX, spY, 1.2 + Math.random() * 1.5, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.restore();

        // 2. Torpedo Body
        ctx.save();
        ctx.fillStyle = '#0f172a';
        ctx.strokeStyle = '#334155';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(15, -6);
        ctx.bezierCurveTo(-15, -16, -55, -12, -90, -4);
        ctx.bezierCurveTo(-115, -2, -125, 4, -135, 2);
        // Caudal fin
        ctx.lineTo(-150, -18);
        ctx.lineTo(-144, 2);
        ctx.lineTo(-152, 22);
        ctx.lineTo(-132, 6);
        // Ventral belly
        ctx.bezierCurveTo(-105, 12, -55, 16, -15, 8);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Lateral pearl photophore beads
        for (let i = 0; i < 14; i++) {
          const bx = -20 - i * 7.5;
          const by = 8 + Math.sin(i * 0.4) * 1.5;
          ctx.fillStyle = '#6ee7b7';
          ctx.beginPath();
          ctx.arc(bx, by, 1.2, 0, Math.PI * 2);
          ctx.fill();
        }

        // Dorsal & anal fins
        ctx.fillStyle = '#1e293b';
        ctx.beginPath();
        ctx.moveTo(-100, -5);
        ctx.lineTo(-118, -20);
        ctx.lineTo(-124, -3);
        ctx.closePath();
        ctx.fill();

        ctx.beginPath();
        ctx.moveTo(-98, 6);
        ctx.lineTo(-116, 20);
        ctx.lineTo(-122, 4);
        ctx.closePath();
        ctx.fill();

        // 3. Head, Eye & Floorless Hyoid Jaw
        ctx.fillStyle = '#020617';
        ctx.beginPath();
        ctx.arc(4, -8, 6, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#a7f3d0';
        ctx.beginPath();
        ctx.arc(3.5, -9, 1.8, 0, Math.PI * 2);
        ctx.fill();

        // Suborbital Ruby Photophore (705 nm)
        const rubyPulse = 0.8 + Math.sin(timestamp * 0.005) * 0.2 + this.excite * 0.6;
        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.arc(10, -4, 2.5 * rubyPulse, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#ef4444';
        ctx.beginPath();
        ctx.arc(10, -4, 5.0 * rubyPulse, 0, Math.PI * 2);
        ctx.fill();

        // Postorbital Emerald Photophore (475 nm)
        ctx.fillStyle = '#10b981';
        ctx.beginPath();
        ctx.arc(-4, -6, 2.2, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.arc(-4, -6, 1.0, 0, Math.PI * 2);
        ctx.fill();

        // Upper cranium with recurved needle fangs
        ctx.fillStyle = '#1e293b';
        ctx.beginPath();
        ctx.moveTo(10, -14);
        ctx.lineTo(24, -8);
        ctx.lineTo(12, 0);
        ctx.lineTo(4, -2);
        ctx.closePath();
        ctx.fill();

        ctx.strokeStyle = '#f8fafc';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(22, -8); ctx.lineTo(21, 2);
        ctx.moveTo(17, -5); ctx.lineTo(16, 3);
        ctx.moveTo(13, -3); ctx.lineTo(12, 3);
        ctx.stroke();

        // Floorless Lower Jaw (Skeletal strut with no skin!)
        ctx.save();
        ctx.translate(4, 2);
        ctx.rotate(this.jawAngle);
        ctx.strokeStyle = '#ef4444';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.lineTo(22, 10);
        ctx.lineTo(28, 2);
        ctx.stroke();

        // Needle fangs on lower jaw
        ctx.strokeStyle = '#f8fafc';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(10, 5); ctx.lineTo(9, -4);
        ctx.moveTo(16, 8); ctx.lineTo(15, -5);
        ctx.moveTo(23, 8); ctx.lineTo(22, -7);
        ctx.moveTo(28, 2); ctx.lineTo(26, -9);
        ctx.stroke();

        // Mental Barbel (Chin filament)
        ctx.strokeStyle = '#64748b';
        ctx.lineWidth = 1.0;
        const bWobble = Math.sin(timestamp * 0.003) * 6;
        ctx.beginPath();
        ctx.moveTo(10, 5);
        ctx.bezierCurveTo(8, 20, 16 + bWobble, 35, 12 + bWobble, 48);
        ctx.stroke();
        // Luminous tip
        ctx.fillStyle = '#34d399';
        ctx.beginPath();
        ctx.arc(12 + bWobble, 48, 2.0, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();

        // Identification tag
        ctx.fillStyle = 'rgba(248, 113, 113, 0.75)';
        ctx.font = '7.5px monospace';
        ctx.fillText("MALACOSTEUS // FAR-RED 705nm SNIPER", -60, -22);

        ctx.restore();
        ctx.restore();
      }
    }

    // ==========================================
    // NIGHT 013: THE GIANT ABYSSAL ISOPOD (Bathynomus giganteus)
    // ==========================================
    class BathynomusGiganteus {
      constructor() {
        this.xRatio = 0.52;
        this.yOffset = 42;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.curlProgress = 0.0;
        this.stepPhase = 0.0;
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playIsopodResonance();
      }

      contains(px, py, width, height) {
        const d = Math.hypot(this.x - px, this.y - py);
        if (d < 45) return true;
        return false;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.cos(timestamp * 0.0004) * 45 + tideCurrent * 8;
        this.y = height - this.yOffset;
        this.stepPhase = timestamp * 0.003;

        if (this.excite > 0.01) {
          this.excite *= 0.988;
          this.curlProgress = Math.sin(this.excite * Math.PI);
        } else {
          this.excite = 0.0;
          this.curlProgress = 0.0;
        }

        ctx.save();
        ctx.translate(this.x, this.y);

        const curl = this.curlProgress;

        // 1. 14 Articulated Walking Legs
        if (curl < 0.85) {
          const legAlpha = 1.0 - curl * 1.1;
          ctx.save();
          ctx.globalAlpha = Math.max(0, legAlpha);
          for (let i = 0; i < 7; i++) {
            const hipX = -32 + i * 11;
            const hipY = 6;
            const legPhase = this.stepPhase + i * 0.85;
            const footX = hipX + Math.sin(legPhase) * 6;
            const footY = 16 + Math.cos(legPhase) * 3;

            ctx.strokeStyle = '#818cf8';
            ctx.lineWidth = 2.4;
            ctx.beginPath();
            ctx.moveTo(hipX, hipY);
            ctx.lineTo(hipX + (footX - hipX) * 0.5 - 3, hipY + 7);
            ctx.lineTo(footX, footY);
            ctx.stroke();

            // Foot tip
            ctx.fillStyle = '#e0e7ff';
            ctx.beginPath();
            ctx.arc(footX, footY, 1.4, 0, Math.PI * 2);
            ctx.fill();

            // Tiny dust puff
            if (Math.sin(legPhase) > 0.8) {
              ctx.fillStyle = 'rgba(51, 65, 85, 0.4)';
              ctx.beginPath();
              ctx.arc(footX, footY + 1, 2.5, 0, Math.PI * 2);
              ctx.fill();
            }
          }
          ctx.restore();
        }

        // 2. Respiratory Pleopods
        if (curl < 0.7) {
          ctx.save();
          ctx.globalAlpha = 0.65 * (1.0 - curl);
          ctx.fillStyle = '#a5b4fc';
          for (let p = 0; p < 5; p++) {
            const px = 10 + p * 6;
            const py = 6;
            const pFlutter = Math.sin(timestamp * 0.007 + p * 0.6) * 4;
            ctx.beginPath();
            ctx.ellipse(px, py + 4 + pFlutter * 0.5, 3, 5, 0.2, 0, Math.PI * 2);
            ctx.fill();
          }
          ctx.restore();
        }

        // 3. Segmented Armored Carapace
        ctx.save();
        if (curl > 0.05) {
          ctx.scale(1.0 - curl * 0.25, 1.0 + curl * 0.2);
        }

        const segGrad = ctx.createLinearGradient(0, -18, 0, 10);
        segGrad.addColorStop(0, '#e0e7ff');
        segGrad.addColorStop(0.3, '#c7d2fe');
        segGrad.addColorStop(0.7, '#6366f1');
        segGrad.addColorStop(1, '#312e81');

        ctx.fillStyle = segGrad;
        ctx.strokeStyle = '#1e1b4b';
        ctx.lineWidth = 1.3;

        // Head (Cephalon)
        ctx.beginPath();
        ctx.ellipse(-42, 0, 9, 8, -0.15 * (1.0 + curl * 2), 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Retroreflective compound eye
        const eyeGlow = 0.75 + Math.sin(timestamp * 0.004) * 0.25 + this.excite * 0.6;
        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.ellipse(-44, -2, 3.2 * eyeGlow, 2.2 * eyeGlow, 0.3, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#818cf8';
        ctx.beginPath();
        ctx.ellipse(-44, -2, 1.8, 1.2, 0.3, 0, Math.PI * 2);
        ctx.fill();

        // Antennae
        if (curl < 0.6) {
          ctx.strokeStyle = '#c7d2fe';
          ctx.lineWidth = 1.1;
          const antWobble = Math.sin(timestamp * 0.003) * 5;
          ctx.beginPath();
          ctx.moveTo(-48, -2);
          ctx.bezierCurveTo(-65, -8 + antWobble, -80, -4, -95, -10 + antWobble);
          ctx.stroke();
        }

        // 7 Thoracic Pereonites
        for (let s = 0; s < 7; s++) {
          const sx = -32 + s * 10;
          const sy = Math.sin(s * 0.45) * -3 * (1.0 - curl) + (curl * (s - 3) * (s - 3) * 0.8);
          ctx.beginPath();
          ctx.roundRect(sx - 5, sy - 11, 10, 18, [3, 3, 2, 2]);
          ctx.fill();
          ctx.stroke();

          // Highlight
          ctx.fillStyle = '#ffffff';
          ctx.globalAlpha = 0.35;
          ctx.fillRect(sx - 4, sy - 9, 8, 1.5);
          ctx.globalAlpha = 1.0;
          ctx.fillStyle = segGrad;
        }

        // Pleon & Pleotelson
        ctx.beginPath();
        ctx.moveTo(38, -6);
        ctx.lineTo(54, -2);
        ctx.lineTo(58, 2);
        ctx.lineTo(54, 6);
        ctx.lineTo(38, 8);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // 7 spines
        ctx.strokeStyle = '#c7d2fe';
        ctx.lineWidth = 1.0;
        for (let sp = -3; sp <= 3; sp++) {
          ctx.beginPath();
          ctx.moveTo(56, 2 + sp * 1.5);
          ctx.lineTo(60, 2 + sp * 1.8);
          ctx.stroke();
        }

        ctx.restore();

        // Identification tag
        ctx.fillStyle = 'rgba(199, 210, 254, 0.8)';
        ctx.font = '7.5px monospace';
        ctx.fillText("BATHYNOMUS GIGANTEUS // ARMORED BENTHIC TITAN", -40, -18 - curl * 12);

        ctx.restore();
      }
    }

    const enypniastes = new EnypniastesEximia();
    const xenophyophore = new SyringamminaFragilissima();
    const magnapinna = new MagnapinnaHadalis();
    const barreleye = new MacropinnaMicrostoma();
    const stygiomedusa = new StygiomedusaGigantea();
    const gulperEel = new EurypharynxPelecanoides();
    const malacosteus = new MalacosteusNiger();
    const bathynomus = new BathynomusGiganteus();'''
    assert old_classes_hook in html, "old_classes_hook not found"
    html = html.replace(old_classes_hook, new_classes_hook, 1)

    # 8. Mode switching (14 -> 15 modes)
    old_modes_hook = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction, 10=Larvacean Palace & Tripod Sentinel, 11=Decennial Observatory & Holothurian Ballet, 12=Pinnata Duet & Acousto-Optic Horizon
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION", "LARVACEAN PALACE & TRIPOD SENTINEL", "DECENNIAL OBSERVATORY & HOLOTHURIAN BALLET", "PINNATA DUET // BIGFIN ACOUSTICS & BARRELEYE OPTICS", "CRIMSON HORIZON // PHANTOM VEIL & CAUDAL LUMINESCENCE"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 14;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e", "#fde68a", "#6ee7b7", "#38bdf8", "#f472b6", "#34d399", "#fda4af"];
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
      } else if (currentMode === 13) {
        stygiomedusa.exciteAcoustically();
        gulperEel.exciteAcoustically();
      }
    });'''

    new_modes_hook = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction, 10=Larvacean Palace & Tripod Sentinel, 11=Decennial Observatory & Holothurian Ballet, 12=Pinnata Duet & Acousto-Optic Horizon, 13=Crimson Horizon & Caudal Luminescence, 14=Tredecennial Horizon & Bi-Spectral Scanner
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION", "LARVACEAN PALACE & TRIPOD SENTINEL", "DECENNIAL OBSERVATORY & HOLOTHURIAN BALLET", "PINNATA DUET // BIGFIN ACOUSTICS & BARRELEYE OPTICS", "CRIMSON HORIZON // PHANTOM VEIL & CAUDAL LUMINESCENCE", "TREDECENNIAL HORIZON // BI-SPECTRAL SCANNER & BENTHIC CARAPACE"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 15;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e", "#fde68a", "#6ee7b7", "#38bdf8", "#f472b6", "#34d399", "#fda4af", "#ef4444"];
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
      } else if (currentMode === 13) {
        stygiomedusa.exciteAcoustically();
        gulperEel.exciteAcoustically();
      } else if (currentMode === 14) {
        malacosteus.exciteAcoustically();
        bathynomus.exciteAcoustically();
      }
    });'''
    assert old_modes_hook in html, "old_modes_hook not found"
    html = html.replace(old_modes_hook, new_modes_hook, 1)

    # 9. Click Event Hit-Testing
    old_click_hook = '''      // 0.001 Check Giant Phantom Jelly (Stygiomedusa gigantea) - Night 012
      if (stygiomedusa.contains(e.clientX, e.clientY, width, height)) {'''

    new_click_hook = '''      // 0.0001 Check Stoplight Loosejaw (Malacosteus niger) - Night 013
      if (malacosteus.contains(e.clientX, e.clientY, width, height)) {
        malacosteus.exciteAcoustically();
        emitPulse(malacosteus.x, malacosteus.y, "#ef4444");
        emitSpores(malacosteus.x, malacosteus.y, 24, "#fca5a5");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "MALACOSTEUS NIGER // STOPLIGHT LOOSEJAW";
        nodeContent.innerText = '"Bathypelagic predator (-3,150m). Emits a collimated far-red searchlight (705 nm) from its suborbital photophore, illuminating prey with light invisible to almost all abyssal eyes. Features a floorless lower jaw without membrane to eliminate hydrodynamic drag during its lightning mantis strike."';
        nodeEpoch.innerText = "EPOCH: NIGHT 013";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-3,150m";
        return;
      }

      // 0.0002 Check Giant Abyssal Isopod (Bathynomus giganteus) - Night 013
      if (bathynomus.contains(e.clientX, e.clientY, width, height)) {
        bathynomus.exciteAcoustically();
        emitPulse(bathynomus.x, bathynomus.y, "#c7d2fe");
        emitSpores(bathynomus.x, bathynomus.y, 22, "#e0e7ff");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "BATHYNOMUS GIGANTEUS // GIANT ABYSSAL ISOPOD";
        nodeContent.innerText = '"Benthic peracarid titan (-5,800m). Navigates the hadal silt on 14 articulated walking pereopods. Possesses large multifaceted compound eyes with retroreflective tapetum lucidum. Under threat, executes spherical conglobation, locking its armored epimeral plates."';
        nodeEpoch.innerText = "EPOCH: NIGHT 013";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-5,800m";
        return;
      }

      // 0.001 Check Giant Phantom Jelly (Stygiomedusa gigantea) - Night 012
      if (stygiomedusa.contains(e.clientX, e.clientY, width, height)) {'''
    assert old_click_hook in html, "old_click_hook not found"
    html = html.replace(old_click_hook, new_click_hook, 1)

    # 10. Mode 14 HUD
    old_hud_hook = '''        // Visual Overlay: Ruby starlight beacon wave expanding from Gulper Eel
        ctx.strokeStyle = 'rgba(253, 164, 175, 0.45)';
        ctx.lineWidth = 1.0;
        ctx.setLineDash([3, 4]);
        ctx.beginPath();
        const tipX = gulperEel.x + 30 + 42 * 4.2;
        ctx.arc(tipX, gulperEel.y, (timestamp * 0.04) % 65 + 10, 0, Math.PI * 2);
        ctx.stroke();
        ctx.setLineDash([]);

        ctx.restore();
      }

      // Seabed Stratigraphy (Modes 3, 4, 5, 8, 9)'''

    new_hud_hook = '''        // Visual Overlay: Ruby starlight beacon wave expanding from Gulper Eel
        ctx.strokeStyle = 'rgba(253, 164, 175, 0.45)';
        ctx.lineWidth = 1.0;
        ctx.setLineDash([3, 4]);
        ctx.beginPath();
        const tipX = gulperEel.x + 30 + 42 * 4.2;
        ctx.arc(tipX, gulperEel.y, (timestamp * 0.04) % 65 + 10, 0, Math.PI * 2);
        ctx.stroke();
        ctx.setLineDash([]);

        ctx.restore();
      }

      // Mode 14: Tredecennial Horizon // Bi-Spectral Scanner & Benthic Carapace HUD (Night 013)
      if (currentMode === 14) {
        ctx.save();
        const panelX = 24;
        const panelY = 85;
        const panelW = 460;
        const panelH = 205;

        ctx.fillStyle = 'rgba(15, 23, 42, 0.88)';
        ctx.strokeStyle = '#ef4444';
        ctx.lineWidth = 1.2;
        ctx.fillRect(panelX, panelY, panelW, panelH);
        ctx.strokeRect(panelX, panelY, panelW, panelH);

        ctx.fillStyle = '#fca5a5';
        ctx.font = '10px monospace';
        ctx.fillText("TREDECENNIAL HORIZON // BI-SPECTRAL SCANNER & CARAPACE HUD", panelX + 14, panelY + 20);

        ctx.fillStyle = '#ef4444';
        ctx.fillText("MALACOSTEUS NIGER: 705nm SUBORBITAL FAR-RED BEAM [ACTIVE]", panelX + 14, panelY + 38);
        ctx.fillStyle = '#10b981';
        ctx.fillText("POSTORBITAL EMERALD PHOTOPHORE: 475nm [CALIBRATED]", panelX + 14, panelY + 52);
        ctx.fillStyle = '#cbd5e1';
        ctx.fillText("FLOORLESS HYOID SUSPENSORIUM: 0.0mm DRAG CLEARANCE", panelX + 14, panelY + 66);
        ctx.fillText("BACTERIOCHLOROPHYLL SENSITIZED RETINA: 98.7% OPTICAL GAIN", panelX + 14, panelY + 80);

        ctx.fillStyle = '#818cf8';
        ctx.fillText("BATHYNOMUS GIGANTEUS: 14 ARTICULATED WALKING PEREOPODS", panelX + 14, panelY + 102);
        ctx.fillStyle = '#c7d2fe';
        ctx.fillText("PLEOPOD RESPIRATORY VENTILATION: 0.65 Hz [STEADY]", panelX + 14, panelY + 116);
        ctx.fillText("RETROREFLECTIVE OMMATIDIA TAPETUM: 88.4% AMBIENT REFLECTANCE", panelX + 14, panelY + 130);
        ctx.fillText("SCLEROTIZED PERACARID CHITIN: CONGLOBATION SHIELD READY", panelX + 14, panelY + 144);

        ctx.fillStyle = '#f87171';
        ctx.fillText("HADAL STRATIGRAPHY: 64.4 cm TOTAL CORE (STRATA I - XIII)", panelX + 14, panelY + 166);
        ctx.fillStyle = '#94a3b8';
        ctx.fillText("TREDECENNIAL PERSISTENCE: 13 NOCTURNAL MINDS // 54 SIGNALS", panelX + 14, panelY + 180);

        // Visual Overlay: Far-Red Searchlight scan lines
        ctx.strokeStyle = 'rgba(239, 68, 68, 0.35)';
        ctx.lineWidth = 1.0;
        ctx.setLineDash([6, 6]);
        ctx.beginPath();
        ctx.moveTo(malacosteus.x + 18, malacosteus.y - 4);
        ctx.lineTo(malacosteus.x + 280, malacosteus.y - 40);
        ctx.moveTo(malacosteus.x + 18, malacosteus.y - 4);
        ctx.lineTo(malacosteus.x + 280, malacosteus.y + 40);
        ctx.stroke();
        ctx.setLineDash([]);

        // Visual Overlay: Benthic Pereopod Gait Trackway Dots
        ctx.fillStyle = 'rgba(199, 210, 254, 0.45)';
        for (let tr = -6; tr <= 6; tr++) {
          const trackX = bathynomus.x + tr * 18;
          ctx.beginPath();
          ctx.arc(trackX, height - 25, 2.0, 0, Math.PI * 2);
          ctx.fill();
        }

        ctx.restore();
      }

      // Seabed Stratigraphy (Modes 3, 4, 5, 8, 9)'''
    assert old_hud_hook in html, "old_hud_hook not found"
    html = html.replace(old_hud_hook, new_hud_hook, 1)

    # 11. Stratum XIII Rendering in Sediment
    old_strata_hook = '''        // Stratum XII: Scyphozoan Mesoglea & Caudal Photophore Luciferin (Night 012)
        ctx.fillStyle = '#9f1239';
        for (let i = 0; i < 38; i++) {
          const mx = (i * 39 + 19) % width;
          const my = height - 136 + Math.sin(i * 2.8) * 2.4;
          ctx.fillRect(mx, my, 2.8, 1.6);
        }
        ctx.fillStyle = '#fda4af';
        for (let i = 0; i < 26; i++) {
          const mx = (i * 61 + 31) % width;
          const my = height - 135 + Math.cos(i * 3.4) * 2.1;
          ctx.fillRect(mx, my, 2.0, 1.8);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#fda4af';
          ctx.fillText("STRATUM XII // NIGHT 012: SCYPHOZOAN MESOGLEA & CAUDAL PHOTOPHORE [0–3.4cm]", 24, height - 202);'''

    new_strata_hook = '''        // Stratum XII: Scyphozoan Mesoglea & Caudal Photophore Luciferin (Night 012)
        ctx.fillStyle = '#9f1239';
        for (let i = 0; i < 38; i++) {
          const mx = (i * 39 + 19) % width;
          const my = height - 136 + Math.sin(i * 2.8) * 2.4;
          ctx.fillRect(mx, my, 2.8, 1.6);
        }
        ctx.fillStyle = '#fda4af';
        for (let i = 0; i < 26; i++) {
          const mx = (i * 61 + 31) % width;
          const my = height - 135 + Math.cos(i * 3.4) * 2.1;
          ctx.fillRect(mx, my, 2.0, 1.8);
        }

        // Stratum XIII: Malacosteid Retinoid & Chitinous Peracarid Horizon (Night 013)
        ctx.fillStyle = '#ef4444';
        for (let i = 0; i < 40; i++) {
          const mx = (i * 41 + 23) % width;
          const my = height - 140 + Math.sin(i * 3.1) * 2.2;
          ctx.fillRect(mx, my, 2.8, 1.6);
        }
        ctx.fillStyle = '#c7d2fe';
        for (let i = 0; i < 28; i++) {
          const mx = (i * 63 + 17) % width;
          const my = height - 139 + Math.cos(i * 3.7) * 2.0;
          ctx.fillRect(mx, my, 2.2, 1.8);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#ef4444';
          ctx.fillText("STRATUM XIII // NIGHT 013: MALACOSTEID RETINOIDS & BATHYNOMUS CHITIN [0–3.5cm]", 24, height - 218);
          ctx.fillStyle = '#fda4af';
          ctx.fillText("STRATUM XII // NIGHT 012: SCYPHOZOAN MESOGLEA & CAUDAL PHOTOPHORE [3.5–6.9cm]", 24, height - 202);'''
    assert old_strata_hook in html, "old_strata_hook not found"
    html = html.replace(old_strata_hook, new_strata_hook, 1)

    # 12. Update Main Draw Loop
    old_draw_hook = '''      // Update & Draw Giant Phantom Jelly & Pelican Gulper Eel (Night 012)
      stygiomedusa.draw(ctx, width, height, timestamp, tideCurrent);
      gulperEel.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Inter-Station Optical Whisper Packets (Night 003)'''

    new_draw_hook = '''      // Update & Draw Giant Phantom Jelly & Pelican Gulper Eel (Night 012)
      stygiomedusa.draw(ctx, width, height, timestamp, tideCurrent);
      gulperEel.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Stoplight Loosejaw & Giant Abyssal Isopod (Night 013)
      malacosteus.draw(ctx, width, height, timestamp, tideCurrent);
      bathynomus.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Inter-Station Optical Whisper Packets (Night 003)'''
    assert old_draw_hook in html, "old_draw_hook not found"
    html = html.replace(old_draw_hook, new_draw_hook, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Successfully patched index.html for Night 013!")

if __name__ == "__main__":
    patch_index()
