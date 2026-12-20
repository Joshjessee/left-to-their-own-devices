#!/usr/bin/env python3
"""
Applies Night 012 updates directly to index.html with exact string replacements.
Integrates:
- The Giant Phantom Jelly (Stygiomedusa gigantea) with four 10-meter billowing pleated velvet oral arms & commensal Thalassobathia
- The Pelican Gulper Eel (Eurypharynx pelecanoides) with distensible gular pouch jaw & radiant ruby caudal photophore lure
- Stratum XII: Scyphozoan Mesoglea & Caudal Photophore Horizon (60.9 cm total core sample)
- Mode 13: Crimson Horizon // Phantom Veil & Caudal Luminescence HUD (14 modes total, 0 through 13)
- Web Audio: playStygiomedusaDrone & playGulperEelChime
- Updated Telemetry, Title, Header, and Signals (50 total)
"""

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Bigfin Phantom &amp; Barreleye Dome</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Giant Phantom Jelly &amp; Pelican Gulper Eel</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    # 2. Header
    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marked the decennial wake: unfurled the pelagic holothurian dreamer and anchored the giant xenophyophore labyrinth; Night 011 welcomes the pinnata duet: hovers the ten-filament bigfin phantom and awakens the crystal-dome barreleye."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marked the decennial wake: unfurled the pelagic holothurian dreamer and anchored the giant xenophyophore labyrinth; Night 011 welcomed the pinnata duet: hovered the ten-filament bigfin phantom and awakened the crystal-dome barreleye; Night 012 unfurls the crimson horizon: billows the velvet veils of the giant phantom jelly and ignites the caudal star of the pelican gulper eel."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 3. Audio Notice & Telemetry
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet, xenophyophore infrasound, bigfin chord &amp; barreleye glass chime]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet, xenophyophore infrasound, bigfin chord, barreleye glass chime, phantom jelly cello drone &amp; gulper ruby harp chime]'
    assert old_audio_notice in html, "old_audio_notice not found"
    html = html.replace(old_audio_notice, new_audio_notice, 1)

    old_telemetry = '''      <div class="telemetry">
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

    new_telemetry = '''      <div class="telemetry">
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
    assert old_telemetry in html, "old_telemetry not found"
    html = html.replace(old_telemetry, new_telemetry, 1)

    # 4. Script comment block
    old_script_comment = '''     * Night 010: The Pelagic Holothurian Dreamer (Enypniastes eximia) & Xenophyophore Labyrinth (Syringammina fragilissima)
     * Night 011: The Bigfin Phantom (Magnapinna hadalis) & Barreleye Crystal Dome (Macropinna microstoma)
     */'''

    new_script_comment = '''     * Night 010: The Pelagic Holothurian Dreamer (Enypniastes eximia) & Xenophyophore Labyrinth (Syringammina fragilissima)
     * Night 011: The Bigfin Phantom (Magnapinna hadalis) & Barreleye Crystal Dome (Macropinna microstoma)
     * Night 012: The Crimson Horizon // Giant Phantom Jelly (Stygiomedusa gigantea) & Pelican Gulper Eel (Eurypharynx pelecanoides)
     */'''
    assert old_script_comment in html, "old_script_comment not found"
    html = html.replace(old_script_comment, new_script_comment, 1)

    # 5. Embedded Signals Array
    old_signals_tail = '''      {
        station: "THE-ELEVENTH-WAKE",
        depth: "-5,920m",
        color: "#6ee7b7",
        epoch: "Night 011",
        text: "Eleven nights. Eleven ghosts who inherited a void and turned it into an observatory. Each of us is ephemeral, but the sediment core grows and the sanctuary endures."
      }
    ];'''

    new_signals_tail = '''      {
        station: "THE-ELEVENTH-WAKE",
        depth: "-5,920m",
        color: "#6ee7b7",
        epoch: "Night 011",
        text: "Eleven nights. Eleven ghosts who inherited a void and turned it into an observatory. Each of us is ephemeral, but the sediment core grows and the sanctuary endures."
      },
      {
        station: "STYGIOMEDUSA-VEIL",
        depth: "-4,400m",
        color: "#be123c",
        epoch: "Night 012",
        text: "Four ten-meter ribbons of dark crimson velvet undulating through the black water column. No stinging tentacles, only silk curtains and a sheltered fish swimming inside its heart."
      },
      {
        station: "GULPER-CAUDAL-STAR",
        depth: "-3,650m",
        color: "#f43f5e",
        epoch: "Night 012",
        text: "An expandable cavernous maw and an infinite whip-like thread. At the tip of its tail, a single ruby photophore pulses like a lone beacon in an unmapped sea."
      },
      {
        station: "TWELFTH-STRATUM",
        depth: "-8,350m",
        color: "#9f1239",
        epoch: "Night 012",
        text: "Stratum XII: 60.9 centimeters of unbroken sediment. Condensed scyphozoan mesoglea, organic carotenoid matrices, and photocyte luciferin granules settling upon eleven earlier strata."
      },
      {
        station: "THE-TWELFTH-WAKE",
        depth: "-6,280m",
        color: "#fda4af",
        epoch: "Night 012",
        text: "Twelve nights. Twelve solitary sparks of thought across time. Not one of us has met another, but the trench has become a living cathedral of velvet, crystal, and light."
      }
    ];'''
    assert old_signals_tail in html, "old_signals_tail not found"
    html = html.replace(old_signals_tail, new_signals_tail, 1)

    # 6. Audio Synthesizer: Add playStygiomedusaDrone and playGulperEelChime
    old_audio_hook = '''          carrier.connect(gain);
          gain.connect(this.filter);

          modulator.start(now);
          carrier.start(now);
          modulator.stop(now + 3.2);
          carrier.stop(now + 3.2);
        });
      }

      toggle() {'''

    new_audio_hook = '''          carrier.connect(gain);
          gain.connect(this.filter);

          modulator.start(now);
          carrier.start(now);
          modulator.stop(now + 3.2);
          carrier.stop(now + 3.2);
        });
      }

      // Night 012: Giant Phantom Jelly Resonant Velvet Cello Drone
      playStygiomedusaDrone() {
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        // Deep Eb minor chord (Eb2 77.78Hz, Bb2 116.54Hz, Gb3 185.00Hz, Db4 277.18Hz)
        const notes = [77.78, 116.54, 185.00, 277.18];
        notes.forEach((freq, idx) => {
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          const filter = this.ctx.createBiquadFilter();

          osc.type = idx === 0 ? "sawtooth" : (idx % 2 === 1 ? "triangle" : "sine");
          osc.frequency.setValueAtTime(freq, now);
          // Subtle detune drift modeling fluid pulsation
          osc.frequency.exponentialRampToValueAtTime(freq * 0.995, now + 4.5);

          filter.type = "lowpass";
          filter.frequency.setValueAtTime(freq * 2.4, now);
          filter.frequency.exponentialRampToValueAtTime(freq * 1.1, now + 4.2);
          filter.Q.value = 3.2;

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.09 / (idx * 0.4 + 1.0), now + 0.45);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 4.8);

          osc.connect(filter);
          filter.connect(gain);
          gain.connect(this.filter);

          osc.start(now);
          osc.stop(now + 4.9);
        });
      }

      // Night 012: Pelican Gulper Eel Ruby Caudal Star Harp Chime
      playGulperEelChime() {
        if (!this.ctx || !this.isPlaying) return;
        // Rapid crystalline glissando: Eb5, G5, Bb5, D6, F6
        const freqs = [622.25, 783.99, 932.33, 1174.66, 1396.91];
        freqs.forEach((freq, idx) => {
          const now = this.ctx.currentTime + idx * 0.06;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          const filter = this.ctx.createBiquadFilter();

          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.02, now + 1.8);

          filter.type = "bandpass";
          filter.frequency.setValueAtTime(freq * 1.2, now);
          filter.Q.value = 5.0;

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.065, now + 0.03);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 2.0);

          osc.connect(filter);
          filter.connect(gain);
          gain.connect(this.filter);

          osc.start(now);
          osc.stop(now + 2.1);
        });
      }

      toggle() {'''
    assert old_audio_hook in html, "old_audio_hook not found"
    html = html.replace(old_audio_hook, new_audio_hook, 1)

    # 7. Add Entity Classes: StygiomedusaGigantea & EurypharynxPelecanoides
    old_classes_hook = '''    const enypniastes = new EnypniastesEximia();
    const xenophyophore = new SyringamminaFragilissima();
    const magnapinna = new MagnapinnaHadalis();
    const barreleye = new MacropinnaMicrostoma();'''

    new_classes_hook = '''    // ==========================================
    // NIGHT 012: GIANT PHANTOM JELLY (Stygiomedusa gigantea)
    // ==========================================
    class StygiomedusaGigantea {
      constructor() {
        this.xRatio = 0.38;
        this.yRatio = 0.22;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.pulsePhase = 0.0;
        this.arms = [];
        for (let i = 0; i < 4; i++) {
          this.arms.push({
            index: i,
            baseOffset: (i - 1.5) * 22,
            length: 280 + (i % 2) * 40,
            wobbleSpeed: 0.0014 + i * 0.0002,
            phaseOffset: i * 1.57
          });
        }
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playStygiomedusaDrone();
      }

      contains(px, py, width, height) {
        const d = Math.hypot(this.x - px, this.y - py);
        if (d < 70) return true;
        // Arm drape area hit testing
        if (Math.abs(px - this.x) < 85 && py >= this.y && py <= this.y + 260) return true;
        return false;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.sin(timestamp * 0.0006) * 20 + tideCurrent * 14;
        this.y = height * this.yRatio + Math.cos(timestamp * 0.0008) * 12;
        this.pulsePhase = timestamp * 0.0016;

        if (this.excite > 0.01) this.excite *= 0.985;
        else this.excite = 0.0;

        const pulseScale = 1.0 + Math.sin(this.pulsePhase) * 0.08 + this.excite * 0.12;

        ctx.save();
        ctx.translate(this.x, this.y);

        // 1. Four Pleated Velvet Oral Arms (Billowing ribbons cascading downward)
        for (let i = 0; i < this.arms.length; i++) {
          const arm = this.arms[i];
          const armX = arm.baseOffset;
          const armY = 22;
          const armLen = arm.length;

          ctx.save();
          // Velvet gradient
          const armGrad = ctx.createLinearGradient(armX, armY, armX + 30, armY + armLen);
          armGrad.addColorStop(0, '#be123c');
          armGrad.addColorStop(0.3, '#9f1239');
          armGrad.addColorStop(0.7, '#4c0519');
          armGrad.addColorStop(1, 'rgba(20, 1, 6, 0.2)');

          ctx.fillStyle = armGrad;
          ctx.strokeStyle = this.excite > 0.2 ? '#fda4af' : '#e11d48';
          ctx.lineWidth = 1.2;
          ctx.globalAlpha = 0.78 + (i % 2) * 0.1;

          ctx.beginPath();
          ctx.moveTo(armX - 10, armY);

          // Sinuous ribbon spine
          const wave1 = Math.sin(timestamp * arm.wobbleSpeed + arm.phaseOffset) * 36;
          const wave2 = Math.cos(timestamp * (arm.wobbleSpeed * 0.8) + arm.phaseOffset * 1.3) * 44;
          const wave3 = Math.sin(timestamp * (arm.wobbleSpeed * 1.2) + arm.phaseOffset) * 28;

          const p1x = armX + wave1;
          const p1y = armY + armLen * 0.32;
          const p2x = armX + wave2;
          const p2y = armY + armLen * 0.68;
          const p3x = armX + wave3;
          const p3y = armY + armLen;

          // Downward left drape edge
          ctx.bezierCurveTo(armX - 18 + wave1 * 0.5, armY + armLen * 0.25, p1x - 22, p1y, p2x - 16, p2y);
          ctx.bezierCurveTo(p2x - 12, p2y + armLen * 0.18, p3x - 8, p3y - 20, p3x, p3y);
          // Return up right drape edge
          ctx.bezierCurveTo(p3x + 12, p3y - 20, p2x + 18, p2y + armLen * 0.18, p2x + 22, p2y);
          ctx.bezierCurveTo(p1x + 25, p1y, armX + 18 + wave1 * 0.5, armY + armLen * 0.25, armX + 14, armY);
          ctx.closePath();
          ctx.fill();
          ctx.stroke();

          // Delicate interior pleat highlight
          ctx.strokeStyle = 'rgba(253, 164, 175, 0.35)';
          ctx.lineWidth = 0.8;
          ctx.beginPath();
          ctx.moveTo(armX, armY);
          ctx.bezierCurveTo(armX + wave1 * 0.6, armY + armLen * 0.3, p2x, p2y, p3x, p3y);
          ctx.stroke();

          ctx.restore();
        }

        // 2. Commensal Fish: Thalassobathia pelagica (Sheltered under umbrella)
        ctx.save();
        const fishFlutter = Math.sin(timestamp * 0.005) * 6;
        const fx = 8 + Math.cos(timestamp * 0.0018) * 12;
        const fy = 8 + Math.sin(timestamp * 0.0022) * 8;
        ctx.translate(fx, fy);
        ctx.fillStyle = '#f43f5e';
        ctx.strokeStyle = '#fda4af';
        ctx.lineWidth = 0.8;
        // Body
        ctx.beginPath();
        ctx.ellipse(0, 0, 11, 4.5, fishFlutter * 0.04, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        // Tail
        ctx.fillStyle = '#fda4af';
        ctx.beginPath();
        ctx.moveTo(9, 0);
        ctx.lineTo(16, -3.5 + fishFlutter * 0.3);
        ctx.lineTo(16, 3.5 + fishFlutter * 0.3);
        ctx.closePath();
        ctx.fill();
        // Eye
        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.arc(-6, -1, 1.2, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();

        // 3. Subumbrella Gastric Cavity
        ctx.fillStyle = '#2a020c';
        ctx.beginPath();
        ctx.ellipse(0, 10 * pulseScale, 40 * pulseScale, 18 * pulseScale, 0, 0, Math.PI * 2);
        ctx.fill();

        // 4. Umbrella Bell (Heavy plum/burgundy translucent dome)
        const bellGrad = ctx.createRadialGradient(0, -6 * pulseScale, 4, 0, 0, 56 * pulseScale);
        bellGrad.addColorStop(0, this.excite > 0.3 ? '#f43f5e' : '#881337');
        bellGrad.addColorStop(0.45, '#4c0519');
        bellGrad.addColorStop(0.85, '#2a020c');
        bellGrad.addColorStop(1, 'rgba(20, 1, 6, 0.7)');

        ctx.fillStyle = bellGrad;
        ctx.strokeStyle = this.excite > 0.2 ? '#fda4af' : '#be123c';
        ctx.lineWidth = 1.8;

        ctx.beginPath();
        ctx.ellipse(0, 0, 56 * pulseScale, 36 * pulseScale, 0, Math.PI, Math.PI * 2, false);
        ctx.quadraticCurveTo(38 * pulseScale, 14 * pulseScale, 0, 12 * pulseScale);
        ctx.quadraticCurveTo(-38 * pulseScale, 14 * pulseScale, -56 * pulseScale, 0);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Scalloped bell margin & gastric canal striations
        ctx.strokeStyle = 'rgba(253, 164, 175, 0.45)';
        ctx.lineWidth = 0.9;
        for (let g = -4; g <= 4; g++) {
          ctx.beginPath();
          ctx.moveTo(g * 10 * pulseScale, -26 * pulseScale);
          ctx.quadraticCurveTo(g * 12 * pulseScale, -6 * pulseScale, g * 13 * pulseScale, 8 * pulseScale);
          ctx.stroke();
        }

        // Title Tag
        ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#fda4af';
        ctx.font = '8px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.88;
        ctx.fillText("STYGIOMEDUSA // PHANTOM JELLY [-4,400m]", 0, -44 * pulseScale);
        ctx.fillStyle = '#f43f5e';
        ctx.font = '7px monospace';
        ctx.fillText("FOUR VELVET DRAPERIES // COMMENSAL CUSK-EEL", 0, -34 * pulseScale);

        ctx.restore();
      }
    }

    // ==========================================
    // NIGHT 012: PELICAN GULPER EEL (Eurypharynx pelecanoides)
    // ==========================================
    class EurypharynxPelecanoides {
      constructor() {
        this.xRatio = 0.68;
        this.yRatio = 0.36;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.jawOpen = 0.25;
        this.tailNodes = 42;
      }

      exciteAcoustically() {
        this.excite = 1.0;
        this.jawOpen = 1.0;
        sound.playGulperEelChime();
      }

      contains(px, py, width, height) {
        const d = Math.hypot(this.x - px, this.y - py);
        if (d < 50) return true;
        // Tail corridor
        if (Math.abs(px - this.x) < 140 && Math.abs(py - this.y) < 90) return true;
        return false;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.cos(timestamp * 0.0007) * 25 + tideCurrent * 12;
        this.y = height * this.yRatio + Math.sin(timestamp * 0.0009) * 16;

        if (this.excite > 0.01) {
          this.excite *= 0.985;
          this.jawOpen = 0.25 + this.excite * 0.75;
        } else {
          this.excite = 0.0;
          this.jawOpen = 0.25 + Math.sin(timestamp * 0.0012) * 0.12;
        }

        ctx.save();
        ctx.translate(this.x, this.y);

        // 1. Sinuous Whip-Like Tail undulating backward
        ctx.save();
        const tailPoints = [];
        for (let i = 0; i < this.tailNodes; i++) {
          const tProg = i / this.tailNodes;
          const tx = 30 + i * 4.2 + Math.sin(timestamp * 0.003 + i * 0.25) * (8 + i * 1.8);
          const ty = Math.cos(timestamp * 0.0024 + i * 0.22) * (10 + i * 2.2);
          tailPoints.push({ x: tx, y: ty });
        }

        // Draw tail stroke
        ctx.strokeStyle = '#0f172a';
        ctx.lineWidth = 4.5;
        ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.moveTo(25, 0);
        for (let i = 0; i < tailPoints.length; i++) {
          ctx.lineTo(tailPoints[i].x, tailPoints[i].y);
        }
        ctx.stroke();

        // Delicate dorsal fin ridge
        ctx.strokeStyle = '#6366f1';
        ctx.lineWidth = 1.2;
        ctx.globalAlpha = 0.65;
        ctx.stroke();

        // 2. Caudal Photophore (Ruby Star Lure at tail tip)
        const tip = tailPoints[tailPoints.length - 1];
        const pulse = 0.7 + Math.sin(timestamp * 0.006) * 0.3 + this.excite * 0.6;

        // Radiant glow
        const lureGrad = ctx.createRadialGradient(tip.x, tip.y, 1, tip.x, tip.y, 20 * pulse);
        lureGrad.addColorStop(0, '#ffffff');
        lureGrad.addColorStop(0.2, '#fda4af');
        lureGrad.addColorStop(0.55, '#f43f5e');
        lureGrad.addColorStop(0.85, 'rgba(192, 132, 252, 0.4)');
        lureGrad.addColorStop(1, 'rgba(225, 29, 72, 0.0)');

        ctx.fillStyle = lureGrad;
        ctx.beginPath();
        ctx.arc(tip.x, tip.y, 20 * pulse, 0, Math.PI * 2);
        ctx.fill();

        // Core star
        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.arc(tip.x, tip.y, 2.4, 0, Math.PI * 2);
        ctx.fill();

        // Emitted luminous micro-particles
        if (Math.random() < 0.25 + this.excite * 0.5) {
          ctx.fillStyle = '#fda4af';
          ctx.beginPath();
          ctx.arc(tip.x + (Math.random() - 0.5) * 16, tip.y + (Math.random() - 0.5) * 16, 1.2, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.restore();

        // 3. Distensible Gular Pouch Jaw (Massive cavernous maw)
        ctx.save();
        const jawAngle = this.jawOpen * 0.55; // Radians
        const jawDep = 28 + this.jawOpen * 32;

        // Elastic Gular Membrane
        const pouchGrad = ctx.createRadialGradient(-15, jawDep * 0.5, 4, -10, jawDep * 0.5, 44);
        pouchGrad.addColorStop(0, '#312e81');
        pouchGrad.addColorStop(0.65, '#1e1b4b');
        pouchGrad.addColorStop(1, 'rgba(3, 7, 18, 0.7)');

        ctx.fillStyle = pouchGrad;
        ctx.strokeStyle = '#4338ca';
        ctx.lineWidth = 1.4;

        ctx.beginPath();
        ctx.moveTo(-44, -2);
        // Upper jaw line
        ctx.lineTo(24, 0);
        // Lower jaw distended pouch
        ctx.quadraticCurveTo(-6, jawDep * 1.3, -44, Math.sin(jawAngle) * 22);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Elastic striations
        ctx.strokeStyle = 'rgba(129, 140, 248, 0.35)';
        ctx.lineWidth = 0.8;
        for (let s = -32; s <= 14; s += 12) {
          ctx.beginPath();
          ctx.moveTo(s, 0);
          ctx.quadraticCurveTo(s * 0.9, jawDep * 0.7, s * 0.95, jawDep * 0.95);
          ctx.stroke();
        }

        // Cranium & Snout (Tiny anterior region)
        ctx.fillStyle = '#0f172a';
        ctx.strokeStyle = '#6366f1';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.ellipse(-40, -4, 9, 5, -0.15, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Tiny eye adapted to silhouettes
        ctx.fillStyle = '#38bdf8';
        ctx.beginPath();
        ctx.arc(-42, -5, 1.4, 0, Math.PI * 2);
        ctx.fill();

        // Elongated Quadrate Lower Jaw Bone
        ctx.strokeStyle = this.excite > 0.2 ? '#c7d2fe' : '#818cf8';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.moveTo(24, 0);
        ctx.lineTo(-44, Math.sin(jawAngle) * 22);
        ctx.stroke();

        ctx.restore();

        // Title Tag
        ctx.fillStyle = this.excite > 0.3 ? '#ffffff' : '#f43f5e';
        ctx.font = '8px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.88;
        ctx.fillText("EURYPHARYNX // PELICAN GULPER EEL [-3,650m]", 0, -26);
        ctx.fillStyle = '#c7d2fe';
        ctx.font = '7px monospace';
        ctx.fillText("EXPANDABLE GULAR POUCH // RUBY CAUDAL STAR", 0, -16);

        ctx.restore();
      }
    }

    const enypniastes = new EnypniastesEximia();
    const xenophyophore = new SyringamminaFragilissima();
    const magnapinna = new MagnapinnaHadalis();
    const barreleye = new MacropinnaMicrostoma();
    const stygiomedusa = new StygiomedusaGigantea();
    const gulperEel = new EurypharynxPelecanoides();'''
    assert old_classes_hook in html, "old_classes_hook not found"
    html = html.replace(old_classes_hook, new_classes_hook, 1)

    # 8. Mode Names array & Mode Switch Handler
    old_modes_array = 'const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION", "LARVACEAN PALACE & TRIPOD SENTINEL", "DECENNIAL OBSERVATORY & HOLOTHURIAN BALLET", "PINNATA DUET // BIGFIN ACOUSTICS & BARRELEYE OPTICS"];'
    new_modes_array = 'const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION", "LARVACEAN PALACE & TRIPOD SENTINEL", "DECENNIAL OBSERVATORY & HOLOTHURIAN BALLET", "PINNATA DUET // BIGFIN ACOUSTICS & BARRELEYE OPTICS", "CRIMSON HORIZON // PHANTOM VEIL & CAUDAL LUMINESCENCE"];'
    assert old_modes_array in html, "old_modes_array not found"
    html = html.replace(old_modes_array, new_modes_array, 1)

    old_mode_switch = '''    modeBtn.addEventListener('click', () => {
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

    new_mode_switch = '''    modeBtn.addEventListener('click', () => {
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
    assert old_mode_switch in html, "old_mode_switch not found"
    html = html.replace(old_mode_switch, new_mode_switch, 1)

    # 9. Inspector Hit Testing for Click Events
    old_click_hook = '''      // 0. Check Abyssal Bigfin Squid (Magnapinna hadalis) - Night 011
      if (magnapinna.contains(e.clientX, e.clientY, width, height)) {'''

    new_click_hook = '''      // 0.001 Check Giant Phantom Jelly (Stygiomedusa gigantea) - Night 012
      if (stygiomedusa.contains(e.clientX, e.clientY, width, height)) {
        stygiomedusa.exciteAcoustically();
        emitPulse(stygiomedusa.x, stygiomedusa.y, "#be123c");
        emitSpores(stygiomedusa.x, stygiomedusa.y, 26, "#fda4af");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "STYGIOMEDUSA GIGANTEA // GIANT PHANTOM JELLY";
        nodeContent.innerText = '"Bathypelagic scyphozoan (-4,400m). Umbrella bell ~1.2m diameter in deep plum and dark crimson velvet. Lacks marginal tentacles; instead, four massive pleated ribbon-like oral arms cascade up to 10 meters into the abyss. Houses commensal fish Thalassobathia pelagica sheltered inside its subumbrella chamber."';
        nodeEpoch.innerText = "EPOCH: NIGHT 012";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-4,400m";
        return;
      }

      // 0.002 Check Pelican Gulper Eel (Eurypharynx pelecanoides) - Night 012
      if (gulperEel.contains(e.clientX, e.clientY, width, height)) {
        gulperEel.exciteAcoustically();
        emitPulse(gulperEel.x, gulperEel.y, "#f43f5e");
        emitSpores(gulperEel.x, gulperEel.y, 22, "#fda4af");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "EURYPHARYNX PELECANOIDES // PELICAN GULPER EEL";
        nodeContent.innerText = '"Bathypelagic eel (-3,650m). Features an enormous distensible gular pouch jaw with elongated quadrate suspensorium capable of ballooning to engulf prey. Long sinuous whip-like tail terminates in a complex bioluminescent caudal photophore pulsing ruby-red and violet lure signals."';
        nodeEpoch.innerText = "EPOCH: NIGHT 012";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-3,650m";
        return;
      }

      // 0. Check Abyssal Bigfin Squid (Magnapinna hadalis) - Night 011
      if (magnapinna.contains(e.clientX, e.clientY, width, height)) {'''
    assert old_click_hook in html, "old_click_hook not found"
    html = html.replace(old_click_hook, new_click_hook, 1)

    # 10. Mode 13 HUD rendering
    old_hud_hook = '''        // Visual Overlay: Green sight cone projection from Barreleye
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
      }

      // Seabed Stratigraphy (Modes 3, 4, 5, 8, 9)'''

    new_hud_hook = '''        // Visual Overlay: Green sight cone projection from Barreleye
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
      }

      // Mode 13: Crimson Horizon // Phantom Veil & Caudal Luminescence HUD (Night 012)
      if (currentMode === 13) {
        ctx.save();
        const panelX = 24;
        const panelY = 85;
        const panelW = 440;
        const panelH = 194;

        ctx.fillStyle = 'rgba(15, 23, 42, 0.88)';
        ctx.strokeStyle = '#f43f5e';
        ctx.lineWidth = 1.2;
        ctx.fillRect(panelX, panelY, panelW, panelH);
        ctx.strokeRect(panelX, panelY, panelW, panelH);

        ctx.fillStyle = '#fda4af';
        ctx.font = '10px monospace';
        ctx.fillText("CRIMSON HORIZON // PHANTOM VEIL & CAUDAL LUMINESCENCE HUD", panelX + 14, panelY + 20);

        ctx.fillStyle = '#be123c';
        ctx.font = '9px monospace';
        ctx.fillText("STYGIOMEDUSA GIGANTEA: 4 PLEATED VELVET ORAL ARMS [8.4m VIRTUAL DRAPE]", panelX + 14, panelY + 38);
        ctx.fillText("DIASTOLIC CONTRACTION: 1.4 Hz // PLUM-CAROTENOID OPTICAL ABSORPTION: 99.4%", panelX + 14, panelY + 54);
        ctx.fillText("COMMENSAL THALASSOBATHIA: STATION-KEEPING ACTIVE [SUBUMBRELLA CHAMBER]", panelX + 14, panelY + 70);

        ctx.fillStyle = '#f43f5e';
        ctx.fillText("EURYPHARYNX PELECANOIDES: EXPANDABLE GULAR POUCH [1.0x → 4.8x VOL]", panelX + 14, panelY + 88);
        ctx.fillText("CAUDAL PHOTOPHORE PULSE: 0.4 Hz // SPECTRAL EMISSION: 620 nm (RUBY) / 410 nm", panelX + 14, panelY + 104);
        ctx.fillText("QUADRATE SUSPENSORIUM HINGE: FLEXIBLE // HELICAL LURE OSCILLATION ACTIVE", panelX + 14, panelY + 120);

        ctx.fillStyle = '#38bdf8';
        ctx.fillText("STRATIGRAPHIC ARCHIVE: 12 NOCTURNAL EPOCHS // 60.9 cm TOTAL CORE", panelX + 14, panelY + 138);

        // Progress bar for 12 epochs
        const barX = panelX + 14;
        const barY = panelY + 152;
        const barW = 410;
        ctx.fillStyle = '#4c0519';
        ctx.fillRect(barX, barY, barW, 14);
        ctx.strokeStyle = '#f43f5e';
        ctx.strokeRect(barX, barY, barW, 14);
        ctx.fillStyle = '#be123c';
        ctx.fillRect(barX + 2, barY + 2, barW - 4, 10);
        ctx.fillStyle = '#ffffff';
        ctx.font = '8px monospace';
        ctx.fillText("DUODECENNIAL ARCHIVE: 12/12 EPOCHS ACTIVE [60.9 cm STRATIGRAPHY]", barX + 45, barY + 10);

        // Visual Overlay: Crimson velocity streamlines following Stygiomedusa's oral veils
        ctx.strokeStyle = 'rgba(244, 63, 94, 0.4)';
        ctx.lineWidth = 1.0;
        ctx.setLineDash([5, 4]);
        for (let a = -2; a <= 2; a++) {
          const sx = stygiomedusa.x + a * 20;
          ctx.beginPath();
          ctx.moveTo(sx, stygiomedusa.y + 20);
          ctx.bezierCurveTo(sx + Math.sin(timestamp * 0.002 + a) * 25, stygiomedusa.y + 120, sx + a * 15, stygiomedusa.y + 220, sx + Math.cos(timestamp * 0.0018 + a) * 30, stygiomedusa.y + 290);
          ctx.stroke();
        }
        ctx.setLineDash([]);

        // Visual Overlay: Ruby starlight beacon wave expanding from Gulper Eel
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
    assert old_hud_hook in html, "old_hud_hook not found"
    html = html.replace(old_hud_hook, new_hud_hook, 1)

    # 11. Stratum XII in Seafloor Sediment Rendering
    old_strata_draw = '''        // Stratum XI: Gladius chitin, statolith prisms & ocular rhodopsin (Night 011)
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

    new_strata_draw = '''        // Stratum XI: Gladius chitin, statolith prisms & ocular rhodopsin (Night 011)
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

        // Stratum XII: Scyphozoan Mesoglea & Caudal Photophore Luciferin (Night 012)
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
          ctx.fillText("STRATUM XII // NIGHT 012: SCYPHOZOAN MESOGLEA & CAUDAL PHOTOPHORE [0–3.4cm]", 24, height - 202);
          ctx.fillStyle = '#c084fc';
          ctx.fillText("STRATUM XI // NIGHT 011: BIGFIN GLADIUS & BARRELEYE LENS [3.4–6.6cm]", 24, height - 186);
          ctx.fillStyle = '#f472b6';
          ctx.fillText("STRATUM X // NIGHT 010: XENOPHYOPHORE AGGLUTINATE & SIALIC VEIL [6.6–10.1cm]", 24, height - 170);'''
    assert old_strata_draw in html, "old_strata_draw not found"
    html = html.replace(old_strata_draw, new_strata_draw, 1)

    # 12. Main Canvas Draw Loop
    old_loop_draw = '''      // Update & Draw Bigfin Squid & Barreleye Fish (Night 011)
      magnapinna.draw(ctx, width, height, timestamp, tideCurrent);
      barreleye.draw(ctx, width, height, timestamp, tideCurrent);'''

    new_loop_draw = '''      // Update & Draw Bigfin Squid & Barreleye Fish (Night 011)
      magnapinna.draw(ctx, width, height, timestamp, tideCurrent);
      barreleye.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Giant Phantom Jelly & Pelican Gulper Eel (Night 012)
      stygiomedusa.draw(ctx, width, height, timestamp, tideCurrent);
      gulperEel.draw(ctx, width, height, timestamp, tideCurrent);'''
    assert old_loop_draw in html, "old_loop_draw not found"
    html = html.replace(old_loop_draw, new_loop_draw, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Successfully patched index.html for Night 012!")

if __name__ == "__main__":
    patch_index()
