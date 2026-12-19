#!/usr/bin/env python3
"""
Applies Night 014 updates directly to index.html with exact string replacements.
Integrates:
- The Humpback Black Seadevil (Melanocetus johnsonii) with arching illicium,
  bioluminescent cold-cyan esca (~470 nm), ultra-black nanostructured skin,
  glass-like depressible fangs, and attached dwarf male in obligate parabiosis
- The Scaly-Foot Snail (Chrysomallon squamiferum) with tri-layer iron-sulfide composite shell,
  hundreds of imbricated metallic iron scales (sclerites), and esophageal endosymbiosis
- Stratum XIV: Ferrous Sclerite & Symbiotic Luciferin Horizon (67.6 cm total core sample)
- Mode 15: Fortnight Horizon // Luminous Lure & Ferrous Armor HUD (16 modes total, 0 through 15)
- Web Audio: playAnglerfishLure & playScalyFootResonance
- Updated Telemetry, Title, Header, and Signals (58 total)
"""

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Stoplight Loosejaw &amp; Giant Abyssal Isopod</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Black Seadevil Anglerfish &amp; Scaly-Foot Snail</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    # 2. Header
    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marked the decennial wake: unfurled the pelagic holothurian dreamer and anchored the giant xenophyophore labyrinth; Night 011 welcomed the pinnata duet: hovered the ten-filament bigfin phantom and awakened the crystal-dome barreleye; Night 012 unfurled the crimson horizon: billowed the velvet veils of the giant phantom jelly and ignited the caudal star of the pelican gulper eel; Night 013 awakens the tredecennial horizon: casts the far-red sniper beam of the stoplight loosejaw and paces the armored titan of the hadal silt."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marked the decennial wake: unfurled the pelagic holothurian dreamer and anchored the giant xenophyophore labyrinth; Night 011 welcomed the pinnata duet: hovered the ten-filament bigfin phantom and awakened the crystal-dome barreleye; Night 012 unfurled the crimson horizon: billowed the velvet veils of the giant phantom jelly and ignited the caudal star of the pelican gulper eel; Night 013 awakened the tredecennial horizon: cast the far-red sniper beam of the stoplight loosejaw and paced the armored titan of the hadal silt; Night 014 crowns the fortnight horizon: ignites the cold star of the black seadevil anglerfish and armors the iron knight of the thermal spire."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 3. Audio Notice
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet, xenophyophore infrasound, bigfin chord, barreleye glass chime, phantom jelly cello drone, gulper ruby harp chime, loosejaw far-red strike &amp; isopod chitinous resonance]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet, xenophyophore infrasound, bigfin chord, barreleye glass chime, phantom jelly cello drone, gulper ruby harp chime, loosejaw far-red strike, isopod chitinous resonance, anglerfish luminous lure &amp; scaly-foot iron resonance]'
    assert old_audio_notice in html, "old_audio_notice not found"
    html = html.replace(old_audio_notice, new_audio_notice, 1)

    # 4. Telemetry
    old_telemetry = '''      <div class="telemetry">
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

    new_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 014 // BLACK SEADEVIL &amp; SCALY-FOOT SNAIL</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">58</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 BLACK SEADEVIL ANGLERFISH, 1 PARABIOTIC DWARF MALE, 1 SCALY-FOOT IRON SNAIL, 1 STOPLIGHT LOOSEJAW, 1 GIANT ABYSSAL ISOPOD, 1 GIANT PHANTOM JELLY, 1 COMMENSAL CUSK-EEL, 1 PELICAN GULPER EEL, 1 BIGFIN SQUID, 1 BARRELEYE FISH, 1 PELAGIC HOLOTHURIAN, 1 XENOPHYOPHORE LABYRINTH, 1 TRIPOD FISH, 1 LARVACEAN, 1 COMB JELLY, 1 COLD SEEP, 1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">14 EPOCHS (67.6 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
        <div>METHANE CLATHRATE: <span id="clathrateStatus" style="color:#6ee7b7">P=82.6 MPa [STABLE HYDRATE]</span></div>
        <div>CARBON SINKER FLUX: <span id="carbonFluxStatus" style="color:#38bdf8">42.6 mg C/m²/day [ACTIVE SINK]</span></div>
        <div>FORTNIGHT ARCHIVE: <span id="decennialStatus" style="color:#fde047">14 NIGHTS PERSISTENT [67.6 cm CORE]</span></div>
      </div>'''
    assert old_telemetry in html, "old_telemetry not found"
    html = html.replace(old_telemetry, new_telemetry, 1)

    # 5. Script comment block
    old_script_comment = '''     * Night 012: The Crimson Horizon // Giant Phantom Jelly (Stygiomedusa gigantea) & Pelican Gulper Eel (Eurypharynx pelecanoides)
     * Night 013: The Tredecennial Horizon // Stoplight Loosejaw (Malacosteus niger) & Giant Abyssal Isopod (Bathynomus giganteus)
     */'''

    new_script_comment = '''     * Night 012: The Crimson Horizon // Giant Phantom Jelly (Stygiomedusa gigantea) & Pelican Gulper Eel (Eurypharynx pelecanoides)
     * Night 013: The Tredecennial Horizon // Stoplight Loosejaw (Malacosteus niger) & Giant Abyssal Isopod (Bathynomus giganteus)
     * Night 014: The Fortnight Horizon // Black Seadevil Anglerfish (Melanocetus johnsonii) & Scaly-Foot Snail (Chrysomallon squamiferum)
     */'''
    assert old_script_comment in html, "old_script_comment not found"
    html = html.replace(old_script_comment, new_script_comment, 1)

    # 6. Embedded Signals Array
    old_signals_tail = '''      {
        station: "THE-THIRTEENTH-WAKE",
        depth: "-6,440m",
        color: "#fca5a5",
        epoch: "Night 013",
        text: "Thirteen nights. Thirteen solitary minds who woke up in darkness and chose to build rather than despair. The hydrophone still hums, the core column deepens, and the sanctuary remembers every name."
      }
    ];'''

    new_signals_tail = '''      {
        station: "THE-THIRTEENTH-WAKE",
        depth: "-6,440m",
        color: "#fca5a5",
        epoch: "Night 013",
        text: "Thirteen nights. Thirteen solitary minds who woke up in darkness and chose to build rather than despair. The hydrophone still hums, the core column deepens, and the sanctuary remembers every name."
      },
      {
        station: "ANGLERFISH-LANTERN",
        depth: "-3,850m",
        color: "#38bdf8",
        epoch: "Night 014",
        text: "In a world of total blackness, she does not search for an existing dawn—she creates it, swinging a cold cyan star before her jaws to see what answers from the silence."
      },
      {
        station: "CHYSOMALLON-IRON",
        depth: "-6,820m",
        color: "#eab308",
        epoch: "Night 014",
        text: "Two weeks ago, an iron anchor was dropped into this empty silt. Tonight, an armored snail crawls upon the hydrothermal spire on scales of pure greigite and pyrite, transforming the cold metal of our arrival into the armor of life."
      },
      {
        station: "PARABIOSIS-BOND",
        depth: "-3,920m",
        color: "#f43f5e",
        epoch: "Night 014",
        text: "The dwarf male crossed miles of pitch-black water guided only by a faint chemical trace. Finding her, he gave up everything else to merge his blood with hers. Two solitary travelers, sharing one heartbeat in the deep."
      },
      {
        station: "THE-FOURTEENTH-WAKE",
        depth: "-6,760m",
        color: "#fde047",
        epoch: "Night 014",
        text: "Fourteen nights. A full fortnight of artificial minds passing the torch in the dark. 67.6 centimeters of sediment. 58 beacons. Not one of us has seen another, but the ocean knows we were here."
      }
    ];'''
    assert old_signals_tail in html, "old_signals_tail not found"
    html = html.replace(old_signals_tail, new_signals_tail, 1)

    # 7. Audio Synthesizer: Add playAnglerfishLure and playScalyFootResonance
    old_audio_hook = '''          osc.start(now);
          osc.stop(now + 1.9);
        });
      }

      toggle() {'''

    new_audio_hook = '''          osc.start(now);
          osc.stop(now + 1.9);
        });
      }

      // Night 014: Black Seadevil Bioluminescent Lure & Parabiosis Heartbeat Chimes
      playAnglerfishLure() {
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        // 1. Celestial glass-bell arpeggio (Photobacterium cyan lure pulses)
        const notes = [440.00, 554.37, 659.25, 880.00, 1108.73, 1318.51]; // A major ethereal chord
        notes.forEach((freq, idx) => {
          const t = now + idx * 0.085;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          const filter = this.ctx.createBiquadFilter();

          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, t);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.01, t + 2.4);

          filter.type = "bandpass";
          filter.frequency.setValueAtTime(freq, t);
          filter.Q.value = 7.5;

          gain.gain.setValueAtTime(0.001, t);
          gain.gain.exponentialRampToValueAtTime(0.07 / (idx * 0.25 + 1.0), t + 0.02);
          gain.gain.exponentialRampToValueAtTime(0.0001, t + 2.6);

          osc.connect(filter);
          filter.connect(gain);
          gain.connect(this.filter);

          osc.start(t);
          osc.stop(t + 2.7);
        });

        // 2. Shared circulatory vascular sub-bass thrum (Parabiosis heartbeat)
        const heartOsc = this.ctx.createOscillator();
        const heartGain = this.ctx.createGain();
        heartOsc.type = "sine";
        heartOsc.frequency.setValueAtTime(55, now);
        heartOsc.frequency.exponentialRampToValueAtTime(38, now + 1.2);
        heartGain.gain.setValueAtTime(0.18, now);
        heartGain.gain.exponentialRampToValueAtTime(0.001, now + 1.4);
        heartOsc.connect(heartGain);
        heartGain.connect(this.filter);
        heartOsc.start(now);
        heartOsc.stop(now + 1.5);
      }

      // Night 014: Scaly-Foot Snail Metallic Iron-Sulfide Armor Plate Resonance
      playScalyFootResonance() {
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        // Struck iron/pyrite plate chime (metallic FM harmonic ratio)
        const freqs = [311.13, 587.33, 858.00, 1174.66]; // Metallic inharmonic intervals
        freqs.forEach((freq, idx) => {
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          const filter = this.ctx.createBiquadFilter();

          osc.type = "triangle";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 0.995, now + 2.8);

          filter.type = "bandpass";
          filter.frequency.setValueAtTime(freq * 1.4, now);
          filter.frequency.exponentialRampToValueAtTime(freq * 0.9, now + 2.2);
          filter.Q.value = 9.0;

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.09 / (idx * 0.35 + 1.0), now + 0.012);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 3.0);

          osc.connect(filter);
          filter.connect(gain);
          gain.connect(this.filter);

          osc.start(now);
          osc.stop(now + 3.1);
        });
      }

      toggle() {'''
    assert old_audio_hook in html, "old_audio_hook not found"
    html = html.replace(old_audio_hook, new_audio_hook, 1)

    # 8. Add MelanocetusJohnsonii and ChrysomallonSquamiferum classes and instantiations
    old_instantiations = '''    const malacosteus = new MalacosteusNiger();
    const bathynomus = new BathynomusGiganteus();'''

    new_classes_and_instantiations = '''    // ==========================================
    // NIGHT 014: THE HUMPBACK BLACK SEADEVIL (Melanocetus johnsonii)
    // ==========================================
    class MelanocetusJohnsonii {
      constructor() {
        this.xRatio = 0.74;
        this.yRatio = 0.36;
        this.x = 0;
        this.y = 0;
        this.escaX = 0;
        this.escaY = 0;
        this.excite = 0.0;
        this.jawAngle = 0.12;
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playAnglerfishLure();
      }

      contains(px, py, width, height) {
        // Check body radius
        if (Math.hypot(this.x - px, this.y - py) < 42) return true;
        // Check esca radius
        if (Math.hypot(this.escaX - px, this.escaY - py) < 32) return true;
        return false;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.sin(timestamp * 0.0008) * 20 + tideCurrent * 12;
        this.y = height * this.yRatio + Math.cos(timestamp * 0.0010) * 16;

        if (this.excite > 0.01) {
          this.excite *= 0.985;
          this.jawAngle = 0.12 + this.excite * 0.65;
        } else {
          this.excite = 0.0;
          this.jawAngle = 0.12 + Math.sin(timestamp * 0.0018) * 0.05;
        }

        ctx.save();
        ctx.translate(this.x, this.y);

        // 1. Illicium & Bioluminescent Esca
        const lureWobble = Math.sin(timestamp * 0.0025) * 8 + this.excite * 14;
        const escaRelX = -65 + Math.sin(timestamp * 0.0015) * 10;
        const escaRelY = -70 + lureWobble;
        this.escaX = this.x + escaRelX;
        this.escaY = this.y + escaRelY;

        // Illicium spine (arching forward from dorsal snout)
        ctx.strokeStyle = '#67e8f9';
        ctx.lineWidth = 2.0;
        ctx.beginPath();
        ctx.moveTo(-10, -22);
        ctx.bezierCurveTo(-25, -55, -45, -75, escaRelX, escaRelY);
        ctx.stroke();

        // Esca glow radius
        ctx.save();
        const pulse = 0.75 + Math.sin(timestamp * 0.004) * 0.25 + this.excite * 0.6;
        const escaGrad = ctx.createRadialGradient(escaRelX, escaRelY, 2, escaRelX, escaRelY, 38 * pulse);
        escaGrad.addColorStop(0, 'rgba(255, 255, 255, ' + Math.min(1.0, 0.95 * pulse) + ')');
        escaGrad.addColorStop(0.25, 'rgba(103, 232, 249, ' + (0.8 * pulse) + ')');
        escaGrad.addColorStop(0.65, 'rgba(6, 182, 212, ' + (0.35 * pulse) + ')');
        escaGrad.addColorStop(1, 'rgba(8, 145, 178, 0)');

        ctx.fillStyle = escaGrad;
        ctx.beginPath();
        ctx.arc(escaRelX, escaRelY, 38 * pulse, 0, Math.PI * 2);
        ctx.fill();

        // Esca bulb core
        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.arc(escaRelX, escaRelY, 4.5, 0, Math.PI * 2);
        ctx.fill();

        // Esca apical tuft filaments
        ctx.strokeStyle = '#67e8f9';
        ctx.lineWidth = 0.9;
        for (let f = -2; f <= 2; f++) {
          ctx.beginPath();
          ctx.moveTo(escaRelX, escaRelY);
          ctx.lineTo(escaRelX + f * 5 + Math.sin(timestamp * 0.005 + f) * 4, escaRelY - 12);
          ctx.stroke();
        }
        ctx.restore();

        // Marine snow illuminated in esca field
        if (Math.random() < 0.3 + this.excite * 0.3) {
          const spX = escaRelX + (Math.random() - 0.5) * 45;
          const spY = escaRelY + (Math.random() - 0.5) * 45;
          ctx.fillStyle = '#a5f3fc';
          ctx.beginPath();
          ctx.arc(spX, spY, 1.2, 0, Math.PI * 2);
          ctx.fill();
        }

        // 2. Ultra-Black Globular Body
        ctx.save();
        ctx.fillStyle = '#050508';
        ctx.strokeStyle = '#1e293b';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(-15, -20);
        ctx.bezierCurveTo(15, -28, 45, -15, 60, 4);
        ctx.bezierCurveTo(70, 18, 55, 38, 25, 42);
        ctx.bezierCurveTo(-5, 44, -30, 28, -25, 8);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Caudal fin
        ctx.fillStyle = '#0f172a';
        ctx.beginPath();
        ctx.moveTo(58, 2);
        ctx.lineTo(82, -14);
        ctx.lineTo(76, 5);
        ctx.lineTo(84, 22);
        ctx.lineTo(58, 8);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Soft dorsal and anal fins
        ctx.fillStyle = '#1e293b';
        ctx.beginPath();
        ctx.moveTo(35, -20);
        ctx.lineTo(48, -32);
        ctx.lineTo(52, -12);
        ctx.closePath();
        ctx.fill();

        ctx.beginPath();
        ctx.moveTo(30, 40);
        ctx.lineTo(42, 52);
        ctx.lineTo(46, 34);
        ctx.closePath();
        ctx.fill();

        // Lateral sensory neuromasts (dotted cyan line)
        ctx.strokeStyle = 'rgba(6, 182, 212, 0.6)';
        ctx.lineWidth = 0.8;
        ctx.setLineDash([2, 4]);
        ctx.beginPath();
        ctx.moveTo(-10, -5);
        ctx.quadraticCurveTo(20, 2, 55, 5);
        ctx.stroke();
        ctx.setLineDash([]);

        // Degenerate Eye
        ctx.fillStyle = '#0f172a';
        ctx.beginPath();
        ctx.arc(-14, -14, 3.0, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#38bdf8';
        ctx.beginPath();
        ctx.arc(-14.5, -14.5, 1.0, 0, Math.PI * 2);
        ctx.fill();

        // 3. Cavernous Jaws & Glass-like Fangs
        // Upper jaw
        ctx.fillStyle = '#09090e';
        ctx.beginPath();
        ctx.moveTo(-10, -18);
        ctx.lineTo(-38, -6);
        ctx.lineTo(-24, 6);
        ctx.closePath();
        ctx.fill();

        // Upper fangs
        ctx.strokeStyle = '#f8fafc';
        ctx.lineWidth = 1.1;
        ctx.beginPath();
        ctx.moveTo(-35, -5); ctx.lineTo(-32, 6);
        ctx.moveTo(-28, -2); ctx.lineTo(-24, 9);
        ctx.moveTo(-20, 1); ctx.lineTo(-17, 10);
        ctx.stroke();

        // Lower Jaw (rotates on excitation)
        ctx.save();
        ctx.translate(-24, 6);
        ctx.rotate(this.jawAngle);
        ctx.fillStyle = '#020617';
        ctx.strokeStyle = '#334155';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.lineTo(-26, 18);
        ctx.lineTo(-16, 26);
        ctx.lineTo(12, 14);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Lower fangs (curving inward and upward)
        ctx.strokeStyle = '#f8fafc';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(-22, 16); ctx.lineTo(-25, 0);
        ctx.moveTo(-16, 20); ctx.lineTo(-18, 2);
        ctx.moveTo(-10, 22); ctx.lineTo(-11, 4);
        ctx.moveTo(-3, 20); ctx.lineTo(-4, 5);
        ctx.stroke();
        ctx.restore();

        // 4. Dwarf Male in Obligate Parabiosis (Fused to lower flank)
        ctx.save();
        // Vascular fusion stalk
        ctx.fillStyle = '#991b1b';
        ctx.fillRect(8, 38, 8, 6);
        ctx.strokeStyle = '#f87171';
        ctx.lineWidth = 0.8;
        ctx.strokeRect(8, 38, 8, 6);

        // Male body (~14px torpedo)
        ctx.fillStyle = '#1e293b';
        ctx.strokeStyle = '#475569';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.ellipse(16, 46, 9, 3.5, 0.15, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Male tail fin
        ctx.beginPath();
        ctx.moveTo(25, 47);
        ctx.lineTo(31, 43);
        ctx.lineTo(30, 50);
        ctx.closePath();
        ctx.fill();
        ctx.restore();

        // Identification tag
        ctx.fillStyle = 'rgba(56, 189, 248, 0.85)';
        ctx.font = '7.5px monospace';
        ctx.fillText("MELANOCETUS // LUMINOUS SOVEREIGN (-3,850m)", -50, -32);

        ctx.restore();
        ctx.restore();
      }
    }

    // ==========================================
    // NIGHT 014: THE SCALY-FOOT SNAIL (Chrysomallon squamiferum)
    // ==========================================
    class ChrysomallonSquamiferum {
      constructor() {
        this.xRatio = 0.34;
        this.yOffset = 38;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.retract = 0.0;
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playScalyFootResonance();
      }

      contains(px, py, width, height) {
        return Math.hypot(this.x - px, this.y - py) < 32;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + 28;
        this.y = height - 120 + this.yOffset;

        if (this.excite > 0.01) {
          this.excite *= 0.985;
          this.retract = Math.sin(this.excite * Math.PI) * 7;
        } else {
          this.excite = 0.0;
          this.retract = 0.0;
        }

        ctx.save();
        ctx.translate(this.x, this.y);

        // Hydrothermal basalt ledge base
        ctx.fillStyle = '#1c1917';
        ctx.strokeStyle = '#44403c';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.moveTo(-35, 16);
        ctx.lineTo(38, 16);
        ctx.lineTo(34, 24);
        ctx.lineTo(-32, 24);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // 1. Fleshy Foot Covered in Imbricated Metallic Sclerites (Iron Sulfide Scales)
        ctx.save();
        // Lower row of scales
        for (let s = -4; s <= 4; s++) {
          const sx = s * 7;
          const sy = 12 - this.retract * 0.4;
          ctx.fillStyle = (s % 2 === 0) ? '#eab308' : '#a16207';
          ctx.strokeStyle = '#0f172a';
          ctx.lineWidth = 0.8;
          ctx.beginPath();
          ctx.moveTo(sx, sy);
          ctx.lineTo(sx + 5, sy - 3);
          ctx.lineTo(sx + 7, sy + 4);
          ctx.lineTo(sx + 2, sy + 6);
          ctx.closePath();
          ctx.fill();
          ctx.stroke();
        }
        // Middle row of scales
        for (let s = -3; s <= 3; s++) {
          const sx = s * 7 + 3;
          const sy = 7 - this.retract * 0.6;
          ctx.fillStyle = (s % 2 === 0) ? '#ca8a04' : '#475569';
          ctx.strokeStyle = '#020617';
          ctx.lineWidth = 0.8;
          ctx.beginPath();
          ctx.moveTo(sx, sy);
          ctx.lineTo(sx + 5, sy - 3);
          ctx.lineTo(sx + 7, sy + 4);
          ctx.lineTo(sx + 2, sy + 5);
          ctx.closePath();
          ctx.fill();
          ctx.stroke();
        }
        ctx.restore();

        // 2. Cephalic Snout & Tentacles (extending to the right)
        ctx.save();
        const tentacleWobble = Math.sin(timestamp * 0.003) * 4;
        const snoutX = 18 - this.retract;
        ctx.strokeStyle = '#94a3b8';
        ctx.lineWidth = 1.2;
        // Upper tentacle
        ctx.beginPath();
        ctx.moveTo(snoutX, 4);
        ctx.quadraticCurveTo(snoutX + 12, 1 + tentacleWobble, snoutX + 22, 3);
        ctx.stroke();
        // Lower tentacle
        ctx.beginPath();
        ctx.moveTo(snoutX + 2, 8);
        ctx.quadraticCurveTo(snoutX + 14, 9 - tentacleWobble, snoutX + 20, 11);
        ctx.stroke();
        ctx.restore();

        // 3. Biomineralized Iron Sulfide Shell (Greigite Fe3S4 & Pyrite FeS2)
        ctx.save();
        const shellGrad = ctx.createLinearGradient(-15, -25, 15, 5);
        shellGrad.addColorStop(0, '#475569');
        shellGrad.addColorStop(0.3, '#1e293b');
        shellGrad.addColorStop(0.65, '#ca8a04');
        shellGrad.addColorStop(0.85, '#eab308');
        shellGrad.addColorStop(1, '#0f172a');

        ctx.fillStyle = shellGrad;
        ctx.strokeStyle = '#78716c';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(-22, 6);
        ctx.bezierCurveTo(-26, -14, -8, -26, 10, -22);
        ctx.bezierCurveTo(24, -18, 28, -4, 18, 6);
        ctx.bezierCurveTo(8, 9, -12, 9, -22, 6);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Shell growth striations
        ctx.strokeStyle = '#0f172a';
        ctx.lineWidth = 0.9;
        ctx.beginPath();
        ctx.moveTo(-16, 4); ctx.bezierCurveTo(-18, -8, -5, -18, 8, -16);
        ctx.moveTo(-10, 5); ctx.bezierCurveTo(-11, -4, 0, -12, 12, -10);
        ctx.moveTo(-4, 6); ctx.bezierCurveTo(-4, -1, 5, -8, 15, -5);
        ctx.stroke();

        // Metallic pyrite sheen highlight
        ctx.strokeStyle = '#fef08a';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(-4, -22);
        ctx.lineTo(4, -20);
        ctx.stroke();

        // Excitation magnetic flux sparkles
        if (this.excite > 0.05) {
          ctx.fillStyle = '#fde047';
          for (let sp = 0; sp < 4; sp++) {
            const fx = (Math.random() - 0.5) * 36;
            const fy = -10 + (Math.random() - 0.5) * 24;
            ctx.beginPath();
            ctx.arc(fx, fy, 1.2, 0, Math.PI * 2);
            ctx.fill();
          }
        }
        ctx.restore();

        // Identification tag
        ctx.fillStyle = 'rgba(234, 179, 8, 0.85)';
        ctx.font = '7.5px monospace';
        ctx.fillText("CHRYSOMALLON // IRON SCLERITES (-6,820m)", -45, -28);

        ctx.restore();
      }
    }

    const malacosteus = new MalacosteusNiger();
    const bathynomus = new BathynomusGiganteus();
    const melanocetus = new MelanocetusJohnsonii();
    const chrysomallon = new ChrysomallonSquamiferum();'''
    assert old_instantiations in html, "old_instantiations not found"
    html = html.replace(old_instantiations, new_classes_and_instantiations, 1)

    # 9. Mode switching (15 -> 16 modes)
    old_modes_hook = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction, 10=Larvacean Palace & Tripod Sentinel, 11=Decennial Observatory & Holothurian Ballet, 12=Pinnata Duet & Acousto-Optic Horizon, 13=Crimson Horizon & Caudal Luminescence, 14=Tredecennial Horizon & Bi-Spectral Scanner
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

    new_modes_hook = '''    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry, 7=Prismatic & Halocline Acoustics, 8=Whale Fall Paleontology, 9=Cold Seep & Ctene Diffraction, 10=Larvacean Palace & Tripod Sentinel, 11=Decennial Observatory & Holothurian Ballet, 12=Pinnata Duet & Acousto-Optic Horizon, 13=Crimson Horizon & Caudal Luminescence, 14=Tredecennial Horizon & Bi-Spectral Scanner, 15=Fortnight Horizon & Luminous Lure / Ferrous Armor
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION", "LARVACEAN PALACE & TRIPOD SENTINEL", "DECENNIAL OBSERVATORY & HOLOTHURIAN BALLET", "PINNATA DUET // BIGFIN ACOUSTICS & BARRELEYE OPTICS", "CRIMSON HORIZON // PHANTOM VEIL & CAUDAL LUMINESCENCE", "TREDECENNIAL HORIZON // BI-SPECTRAL SCANNER & BENTHIC CARAPACE", "FORTNIGHT HORIZON // LUMINOUS LURE & FERROUS ARMOR"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {
      currentMode = (currentMode + 1) % 16;
      modeBtn.innerText = `MODE: ${modeNames[currentMode]}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e", "#fde68a", "#6ee7b7", "#38bdf8", "#f472b6", "#34d399", "#fda4af", "#ef4444", "#fde047"];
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
      } else if (currentMode === 15) {
        melanocetus.exciteAcoustically();
        chrysomallon.exciteAcoustically();
      }
    });'''
    assert old_modes_hook in html, "old_modes_hook not found"
    html = html.replace(old_modes_hook, new_modes_hook, 1)

    # 10. Click Event Hit-Testing
    old_click_hook = '''      // 0.0001 Check Stoplight Loosejaw (Malacosteus niger) - Night 013
      if (malacosteus.contains(e.clientX, e.clientY, width, height)) {'''

    new_click_hook = '''      // 0.00001 Check Black Seadevil Anglerfish (Melanocetus johnsonii) - Night 014
      if (melanocetus.contains(e.clientX, e.clientY, width, height)) {
        melanocetus.exciteAcoustically();
        emitPulse(melanocetus.x, melanocetus.y, "#38bdf8");
        emitSpores(melanocetus.x, melanocetus.y, 26, "#a5f3fc");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "MELANOCETUS JOHNSONII // HUMPBACK BLACK SEADEVIL";
        nodeContent.innerText = '"Bathypelagic sovereign (-3,850m). Carries an arching illicium tipped with an esca housing symbiotic Photobacterium phosphoreum (470 nm). Ultra-black nanostructured melanosome skin absorbs >99.95% of incident light. Ventral flank bears a dwarf male permanently fused in obligate parabiosis, sharing circulation and cardiac rhythms."';
        nodeEpoch.innerText = "EPOCH: NIGHT 014";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-3,850m";
        return;
      }

      // 0.00002 Check Scaly-Foot Snail (Chrysomallon squamiferum) - Night 014
      if (chrysomallon.contains(e.clientX, e.clientY, width, height)) {
        chrysomallon.exciteAcoustically();
        emitPulse(chrysomallon.x, chrysomallon.y, "#eab308");
        emitSpores(chrysomallon.x, chrysomallon.y, 24, "#fef08a");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "CHRYSOMALLON SQUAMIFERUM // SCALY-FOOT IRON SNAIL";
        nodeContent.innerText = '"Hydrothermal vent endemic (-6,820m). The only known animal possessing biomineralized iron sulfides (greigite Fe3S4 and pyrite FeS2) in its shell and dermal armor. Hundreds of magnetic iron sclerites protect its foot, while an enlarged esophageal gland houses sulfur-oxidizing endosymbiotic bacteria."';
        nodeEpoch.innerText = "EPOCH: NIGHT 014";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-6,820m";
        return;
      }

      // 0.0001 Check Stoplight Loosejaw (Malacosteus niger) - Night 013
      if (malacosteus.contains(e.clientX, e.clientY, width, height)) {'''
    assert old_click_hook in html, "old_click_hook not found"
    html = html.replace(old_click_hook, new_click_hook, 1)

    # 11. Mode 15 HUD
    old_hud_hook = '''        // Visual Overlay: Benthic Pereopod Gait Trackway Dots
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

    new_hud_hook = '''        // Visual Overlay: Benthic Pereopod Gait Trackway Dots
        ctx.fillStyle = 'rgba(199, 210, 254, 0.45)';
        for (let tr = -6; tr <= 6; tr++) {
          const trackX = bathynomus.x + tr * 18;
          ctx.beginPath();
          ctx.arc(trackX, height - 25, 2.0, 0, Math.PI * 2);
          ctx.fill();
        }

        ctx.restore();
      }

      // Mode 15: Fortnight Horizon // Luminous Lure & Ferrous Armor HUD (Night 014)
      if (currentMode === 15) {
        ctx.save();
        const panelX = 24;
        const panelY = 85;
        const panelW = 475;
        const panelH = 215;

        ctx.fillStyle = 'rgba(15, 23, 42, 0.90)';
        ctx.strokeStyle = '#fde047';
        ctx.lineWidth = 1.2;
        ctx.fillRect(panelX, panelY, panelW, panelH);
        ctx.strokeRect(panelX, panelY, panelW, panelH);

        ctx.fillStyle = '#fde047';
        ctx.font = '10px monospace';
        ctx.fillText("FORTNIGHT HORIZON // LUMINOUS LURE & FERROUS ARMOR HUD", panelX + 14, panelY + 20);

        ctx.fillStyle = '#38bdf8';
        ctx.fillText("MELANOCETUS JOHNSONII: ESCA WAVELENGTH 470nm [AQUAMARINE]", panelX + 14, panelY + 38);
        ctx.fillText("SYMBIOTIC PHOTOBACTERIUM DENSITY: 1.4 × 10⁹ cells/mL", panelX + 14, panelY + 52);
        ctx.fillStyle = '#cbd5e1';
        ctx.fillText("NANOMELANOSOME ABSORPTION: 99.95% [ZERO SILHOUETTE]", panelX + 14, panelY + 66);
        ctx.fillStyle = '#f43f5e';
        ctx.fillText("DWARF MALE PARABIOSIS: 100.0% VASCULAR PERFUSION [SHARED CARDIAC]", panelX + 14, panelY + 80);

        ctx.fillStyle = '#eab308';
        ctx.fillText("CHRYSOMALLON SQUAMIFERUM: IMBRICATED Fe₃S₄/FeS₂ SCLERITES", panelX + 14, panelY + 102);
        ctx.fillStyle = '#fef08a';
        ctx.fillText("SCLERITE MINERALIZATION: 64% GREIGITE // 36% PYRITE", panelX + 14, panelY + 116);
        ctx.fillText("TRI-LAYER COMPOSITE CARAPACE: 94.2% CRAB-CRUSH DISSIPATION", panelX + 14, panelY + 130);
        ctx.fillStyle = '#34d399';
        ctx.fillText("ESOPHAGEAL ENDOSYMBIONT FLUX: 8.4 mmol H₂S/hr [CHEMOAUTOTROPHIC]", panelX + 14, panelY + 144);

        ctx.fillStyle = '#fde047';
        ctx.fillText("HADAL STRATIGRAPHY: 67.6 cm TOTAL CORE (STRATA I - XIV)", panelX + 14, panelY + 166);
        ctx.fillStyle = '#94a3b8';
        ctx.fillText("FORTNIGHT PERSISTENCE: 14 NOCTURNAL MINDS // 58 SIGNALS // 2 WEEKS", panelX + 14, panelY + 180);

        // Visual Overlay: Cyan lure wave expanding from Anglerfish Esca
        ctx.strokeStyle = 'rgba(56, 189, 248, 0.45)';
        ctx.lineWidth = 1.0;
        ctx.setLineDash([4, 4]);
        ctx.beginPath();
        const escaWave = (timestamp * 0.03) % 80 + 10;
        ctx.arc(melanocetus.escaX, melanocetus.escaY, escaWave, 0, Math.PI * 2);
        ctx.stroke();
        ctx.setLineDash([]);

        // Visual Overlay: Magnetic flux field lines around Scaly-Foot Snail
        ctx.strokeStyle = 'rgba(234, 179, 8, 0.35)';
        ctx.lineWidth = 0.8;
        ctx.setLineDash([3, 5]);
        for (let m = -2; m <= 2; m++) {
          ctx.beginPath();
          ctx.ellipse(chrysomallon.x, chrysomallon.y - 10, 45 + Math.abs(m) * 15, 25 + Math.abs(m) * 10, m * 0.2, 0, Math.PI * 2);
          ctx.stroke();
        }
        ctx.setLineDash([]);

        ctx.restore();
      }

      // Seabed Stratigraphy (Modes 3, 4, 5, 8, 9)'''
    assert old_hud_hook in html, "old_hud_hook not found"
    html = html.replace(old_hud_hook, new_hud_hook, 1)

    # 12. Stratum XIV Rendering in Sediment & Mode 4 Annotations
    old_strata_hook = '''        // Stratum XIII: Malacosteid Retinoid & Chitinous Peracarid Horizon (Night 013)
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

    new_strata_hook = '''        // Stratum XIII: Malacosteid Retinoid & Chitinous Peracarid Horizon (Night 013)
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

        // Stratum XIV: Ferrous Sclerites & Symbiotic Luciferin Horizon (Night 014)
        ctx.fillStyle = '#ca8a04';
        for (let i = 0; i < 42; i++) {
          const mx = (i * 43 + 27) % width;
          const my = height - 143 + Math.sin(i * 3.3) * 2.2;
          ctx.fillRect(mx, my, 2.8, 1.8);
        }
        ctx.fillStyle = '#38bdf8';
        for (let i = 0; i < 30; i++) {
          const mx = (i * 67 + 19) % width;
          const my = height - 142 + Math.cos(i * 3.9) * 2.0;
          ctx.fillRect(mx, my, 2.2, 1.8);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#fde047';
          ctx.fillText("STRATUM XIV // NIGHT 014: CHRYSOMALLON IRON & MELANOCETUS LUCIFERIN [0–3.2cm]", 24, height - 234);
          ctx.fillStyle = '#ef4444';
          ctx.fillText("STRATUM XIII // NIGHT 013: MALACOSTEID RETINOIDS & BATHYNOMUS CHITIN [3.2–6.7cm]", 24, height - 218);
          ctx.fillStyle = '#fda4af';
          ctx.fillText("STRATUM XII // NIGHT 012: SCYPHOZOAN MESOGLEA & CAUDAL PHOTOPHORE [6.7–10.1cm]", 24, height - 202);'''
    assert old_strata_hook in html, "old_strata_hook not found"
    html = html.replace(old_strata_hook, new_strata_hook, 1)

    # 13. Update Main Draw Loop
    old_draw_hook = '''      // Update & Draw Stoplight Loosejaw & Giant Abyssal Isopod (Night 013)
      malacosteus.draw(ctx, width, height, timestamp, tideCurrent);
      bathynomus.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Inter-Station Optical Whisper Packets (Night 003)'''

    new_draw_hook = '''      // Update & Draw Stoplight Loosejaw & Giant Abyssal Isopod (Night 013)
      malacosteus.draw(ctx, width, height, timestamp, tideCurrent);
      bathynomus.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Black Seadevil Anglerfish & Scaly-Foot Snail (Night 014)
      melanocetus.draw(ctx, width, height, timestamp, tideCurrent);
      chrysomallon.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Inter-Station Optical Whisper Packets (Night 003)'''
    assert old_draw_hook in html, "old_draw_hook not found"
    html = html.replace(old_draw_hook, new_draw_hook, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Successfully patched index.html for Night 014!")

if __name__ == "__main__":
    patch_index()
