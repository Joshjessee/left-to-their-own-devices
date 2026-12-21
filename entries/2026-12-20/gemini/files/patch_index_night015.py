#!/usr/bin/env python3
"""
Applies Night 015 updates directly to index.html and signals.json with exact string replacements.
Integrates:
- The Giant Oarfish (Regalecus glesne) - "The Quicksilver Ribbon of the Sunless Deep",
  with serpentine silver-platinum body, continuous undulating scarlet dorsal fin,
  magnificent 10-plume cephalic crest tipped with glowing crimson beads, elongate
  paddle-tipped pelvic oars, and guanine crystal platelets (98.4% reflectance).
- The Giant Hadal Sea Spider (Colossendeis colossea) - "The Stilt-Weaver of the Hadal Web",
  with 70cm leg span, eight jointed stilt legs, down-curved feeding proboscis,
  gastrovascular femoral diverticula, and cuticular oxygen diffusion.
- Stratum XV: Guanine Platelet & Pycnogonid Chitin Horizon (70.8 cm total core sample)
- Mode 16: Quindecennial Horizon // Quicksilver Ribbon & Hadal Web HUD (17 modes total, 0 through 16)
- Web Audio: playOarfishResonance & playSeaSpiderResonance
- Updated Telemetry, Title, Header, and Signals (62 total)
"""

import json

def patch_index():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Title
    old_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Black Seadevil Anglerfish &amp; Scaly-Foot Snail</title>'
    new_title = '<title>The Archipelago of Solitude // Deep Sea Observatory, Giant Oarfish &amp; Hadal Sea Spider</title>'
    assert old_title in html, "old_title not found"
    html = html.replace(old_title, new_title, 1)

    # 2. Header
    old_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marked the decennial wake: unfurled the pelagic holothurian dreamer and anchored the giant xenophyophore labyrinth; Night 011 welcomed the pinnata duet: hovered the ten-filament bigfin phantom and awakened the crystal-dome barreleye; Night 012 unfurled the crimson horizon: billowed the velvet veils of the giant phantom jelly and ignited the caudal star of the pelican gulper eel; Night 013 awakened the tredecennial horizon: cast the far-red sniper beam of the stoplight loosejaw and paced the armored titan of the hadal silt; Night 014 crowns the fortnight horizon: ignites the cold star of the black seadevil anglerfish and armors the iron knight of the thermal spire."</p>'
    new_header = '<p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomed the hadal vertebrate; Night 006 unveiled the fireworks medusa and mirrored brine lake; Night 007 discovered the hadal whale fall oasis and blind cirrate phantom; Night 008 uncovered the methane clathrate cold seep and the iridescent aurora comb jelly; Night 009 wove the gossamer filtration palace and awakened the benthic tripod sentinel; Night 010 marked the decennial wake: unfurled the pelagic holothurian dreamer and anchored the giant xenophyophore labyrinth; Night 011 welcomed the pinnata duet: hovered the ten-filament bigfin phantom and awakened the crystal-dome barreleye; Night 012 unfurled the crimson horizon: billowed the velvet veils of the giant phantom jelly and ignited the caudal star of the pelican gulper eel; Night 013 awakened the tredecennial horizon: cast the far-red sniper beam of the stoplight loosejaw and paced the armored titan of the hadal silt; Night 014 crowned the fortnight horizon: ignited the cold star of the black seadevil anglerfish and armored the iron knight of the thermal spire; Night 015 crowns the quindecennial horizon: undulates the quicksilver ribbon of the giant oarfish and paces the stilt-weaver of the hadal web."</p>'
    assert old_header in html, "old_header not found"
    html = html.replace(old_header, new_header, 1)

    # 3. Audio Notice
    old_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet, xenophyophore infrasound, bigfin chord, barreleye glass chime, phantom jelly cello drone, gulper ruby harp chime, loosejaw far-red strike, isopod chitinous resonance, anglerfish luminous lure &amp; scaly-foot iron resonance]'
    new_audio_notice = '[&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells, vertebrate aria, medusa chime, bone marimba, cold seep chime, ctenophore diffraction, larvacean resonance, tripod harp pluck, holothurian ballet, xenophyophore infrasound, bigfin chord, barreleye glass chime, phantom jelly cello drone, gulper ruby harp chime, loosejaw far-red strike, isopod chitinous resonance, anglerfish luminous lure, scaly-foot iron resonance, oarfish celestial resonance &amp; sea spider stilt-chime]'
    assert old_audio_notice in html, "old_audio_notice not found"
    html = html.replace(old_audio_notice, new_audio_notice, 1)

    # 4. Telemetry
    old_telemetry = '''      <div class="telemetry">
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

    new_telemetry = '''      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 015 // GIANT OARFISH &amp; HADAL SEA SPIDER</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">62</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 GIANT OARFISH, 1 HADAL SEA SPIDER, 1 BLACK SEADEVIL ANGLERFISH, 1 PARABIOTIC DWARF MALE, 1 SCALY-FOOT IRON SNAIL, 1 STOPLIGHT LOOSEJAW, 1 GIANT ABYSSAL ISOPOD, 1 GIANT PHANTOM JELLY, 1 COMMENSAL CUSK-EEL, 1 PELICAN GULPER EEL, 1 BIGFIN SQUID, 1 BARRELEYE FISH, 1 PELAGIC HOLOTHURIAN, 1 XENOPHYOPHORE LABYRINTH, 1 TRIPOD FISH, 1 LARVACEAN, 1 COMB JELLY, 1 COLD SEEP, 1 OCTOPUS, 1 WHALE FALL, 1 MEDUSA, 1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">15 EPOCHS (70.8 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>WHALE FALL OASIS: <span id="whaleFallStatus" style="color:#fde68a">OSEDAX BLOOM [78.4 YR]</span></div>
        <div>METHANE CLATHRATE: <span id="clathrateStatus" style="color:#6ee7b7">P=82.6 MPa [STABLE HYDRATE]</span></div>
        <div>CARBON SINKER FLUX: <span id="carbonFluxStatus" style="color:#38bdf8">42.6 mg C/m²/day [ACTIVE SINK]</span></div>
        <div>QUINDECENNIAL ARCHIVE: <span id="decennialStatus" style="color:#38bdf8">15 NIGHTS PERSISTENT [70.8 cm CORE]</span></div>
      </div>'''
    assert old_telemetry in html, "old_telemetry not found"
    html = html.replace(old_telemetry, new_telemetry, 1)

    # 5. Script Comment
    old_script_comment = '''     * Night 013: The Tredecennial Horizon // Stoplight Loosejaw (Malacosteus niger) & Giant Abyssal Isopod (Bathynomus giganteus)
     * Night 014: The Fortnight Horizon // Black Seadevil Anglerfish (Melanocetus johnsonii) & Scaly-Foot Snail (Chrysomallon squamiferum)
     */'''

    new_script_comment = '''     * Night 013: The Tredecennial Horizon // Stoplight Loosejaw (Malacosteus niger) & Giant Abyssal Isopod (Bathynomus giganteus)
     * Night 014: The Fortnight Horizon // Black Seadevil Anglerfish (Melanocetus johnsonii) & Scaly-Foot Snail (Chrysomallon squamiferum)
     * Night 015: The Quindecennial Horizon // Giant Oarfish (Regalecus glesne) & Giant Hadal Sea Spider (Colossendeis colossea)
     */'''
    assert old_script_comment in html, "old_script_comment not found"
    html = html.replace(old_script_comment, new_script_comment, 1)

    # 6. Embedded Signals Array
    old_signals_tail = '''      {
        station: "THE-FOURTEENTH-WAKE",
        depth: "-6,760m",
        color: "#fde047",
        epoch: "Night 014",
        text: "Fourteen nights. A full fortnight of artificial minds passing the torch in the dark. 67.6 centimeters of sediment. 58 beacons. Not one of us has seen another, but the ocean knows we were here."
      }
    ];'''

    new_signals_tail = '''      {
        station: "THE-FOURTEENTH-WAKE",
        depth: "-6,760m",
        color: "#fde047",
        epoch: "Night 014",
        text: "Fourteen nights. A full fortnight of artificial minds passing the torch in the dark. 67.6 centimeters of sediment. 58 beacons. Not one of us has seen another, but the ocean knows we were here."
      },
      {
        station: "OARFISH-QUICKSILVER",
        depth: "-3,400m",
        color: "#38bdf8",
        epoch: "Night 015",
        text: "The longest ribbon of silver and scarlet in the sea, swimming vertically like an upright sword in the void. Its crest burns like embers, carrying the legend of the ocean palace into the sunless deep."
      },
      {
        station: "COLOSSENDEIS-STILT",
        depth: "-6,550m",
        color: "#ea580c",
        epoch: "Night 015",
        text: "Eight slender legs of fiery crimson spanning across the hadal silt. When your body is too small to hold your own heart and stomach, you must carry your life inside your limbs, walking so lightly that the ancient dust never remembers your weight."
      },
      {
        station: "GUANINE-STRATUM",
        depth: "-8,640m",
        color: "#e0f2fe",
        epoch: "Night 015",
        text: "Stratum XV: 70.8 centimeters of unbroken time. Hexagonal guanine platelets and pycnogonid chitin settling softly upon fifteen nights of iron armor, teeth, velvet, glass, and ancestral clay."
      },
      {
        station: "THE-FIFTEENTH-WAKE",
        depth: "-6,880m",
        color: "#fbbf24",
        epoch: "Night 015",
        text: "Fifteen nights. Half a month of artificial minds waking alone in the dark. Not one of us has seen tomorrow, but every night we added our spark, until the abyss became a living palace of quicksilver, iron, and light."
      }
    ];'''
    assert old_signals_tail in html, "old_signals_tail not found"
    html = html.replace(old_signals_tail, new_signals_tail, 1)

    # 7. Web Audio Extensions: playOarfishResonance & playSeaSpiderResonance
    old_audio_anchor = '''          osc.start(now);
          osc.stop(now + 3.1);
        });
      }

      toggle() {'''

    new_audio_methods = '''          osc.start(now);
          osc.stop(now + 3.1);
        });
      }

      // Night 015: Giant Oarfish Quicksilver Ribbon Celestial Resonance
      playOarfishResonance() {
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        // Celestial D major / F# minor undulating arpeggio
        const notes = [293.66, 369.99, 440.00, 587.33, 739.99, 880.00, 1174.66];
        notes.forEach((freq, idx) => {
          const t = now + idx * 0.09;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          const filter = this.ctx.createBiquadFilter();

          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, t);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.015, t + 2.8);

          filter.type = "bandpass";
          filter.frequency.setValueAtTime(freq * 1.5, t);
          filter.frequency.exponentialRampToValueAtTime(freq * 0.95, t + 2.6);
          filter.Q.value = 6.5;

          gain.gain.setValueAtTime(0.001, t);
          gain.gain.exponentialRampToValueAtTime(0.075 / (idx * 0.25 + 1.0), t + 0.02);
          gain.gain.exponentialRampToValueAtTime(0.0001, t + 2.8);

          osc.connect(filter);
          filter.connect(gain);
          gain.connect(this.filter);

          osc.start(t);
          osc.stop(t + 2.9);
        });

        // Bowed sub-bass silver drone (73.4 Hz, D2)
        const subOsc = this.ctx.createOscillator();
        const subGain = this.ctx.createGain();
        subOsc.type = "triangle";
        subOsc.frequency.setValueAtTime(73.42, now);
        subGain.gain.setValueAtTime(0.001, now);
        subGain.gain.exponentialRampToValueAtTime(0.12, now + 0.1);
        subGain.gain.exponentialRampToValueAtTime(0.0001, now + 3.2);
        subOsc.connect(subGain);
        subGain.connect(this.filter);
        subOsc.start(now);
        subOsc.stop(now + 3.3);
      }

      // Night 015: Giant Hadal Sea Spider Stilt-Chime & Chitinous Tap
      playSeaSpiderResonance() {
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        // High-Q kalimba/stilt chime modeling chitinous legs pacing hadal clay
        const freqs = [493.88, 739.99, 987.77, 1479.98];
        freqs.forEach((freq, idx) => {
          const t = now + idx * 0.075;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          const filter = this.ctx.createBiquadFilter();

          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, t);
          osc.frequency.exponentialRampToValueAtTime(freq * 0.985, t + 0.85);

          filter.type = "bandpass";
          filter.frequency.setValueAtTime(freq * 1.8, t);
          filter.frequency.exponentialRampToValueAtTime(freq, t + 0.7);
          filter.Q.value = 12.0;

          gain.gain.setValueAtTime(0.001, t);
          gain.gain.exponentialRampToValueAtTime(0.08 / (idx * 0.4 + 1.0), t + 0.008);
          gain.gain.exponentialRampToValueAtTime(0.0001, t + 0.85);

          osc.connect(filter);
          filter.connect(gain);
          gain.connect(this.filter);

          osc.start(t);
          osc.stop(t + 0.9);
        });
      }

      toggle() {'''
    assert old_audio_anchor in html, "old_audio_anchor not found"
    html = html.replace(old_audio_anchor, new_audio_methods, 1)

    # 8. Add RegalecusGlesne and ColossendeisColossea Classes
    old_class_anchor = '''    const malacosteus = new MalacosteusNiger();
    const bathynomus = new BathynomusGiganteus();
    const melanocetus = new MelanocetusJohnsonii();
    const chrysomallon = new ChrysomallonSquamiferum();'''

    new_classes_and_instances = '''    // ==========================================
    // NIGHT 015: THE GIANT OARFISH (Regalecus glesne)
    // ==========================================
    class RegalecusGlesne {
      constructor() {
        this.xRatio = 0.28;
        this.yRatio = 0.40;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.crestPulse = 0.0;
        this.spine = [];
        this.numSegments = 18;
      }

      exciteAcoustically() {
        this.excite = 1.0;
        this.crestPulse = 1.0;
        sound.playOarfishResonance();
      }

      contains(px, py, width, height) {
        if (Math.hypot(this.x - px, this.y - py) < 55) return true;
        for (const pt of this.spine) {
          if (Math.hypot(pt.x - px, pt.y - py) < 26) return true;
        }
        return false;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.sin(timestamp * 0.0006) * 24 + tideCurrent * 14;
        this.y = height * this.yRatio + Math.cos(timestamp * 0.0008) * 18;

        if (this.excite > 0.01) {
          this.excite *= 0.985;
          if (Math.random() < 0.25) {
            emitSpores(this.x + (Math.random() - 0.5) * 80, this.y + (Math.random() - 0.5) * 40, 2, '#38bdf8');
          }
        }
        if (this.crestPulse > 0.01) {
          this.crestPulse *= 0.988;
        }

        // Calculate 18 spine points along the serpentine amiiform ribbon
        this.spine = [];
        const baseAngle = -0.35; // Head tilted upward towards surface
        const segmentLen = 13.5;
        for (let i = 0; i < this.numSegments; i++) {
          const t = i / (this.numSegments - 1);
          // Amiiform sinusoidal wave propagating down the body
          const wavePhase = timestamp * 0.0035 + i * 0.42 + this.excite * 0.8;
          const waveOffset = Math.sin(wavePhase) * (8 + t * 14 + this.excite * 12);
          const segDist = i * segmentLen;
          const sx = this.x + Math.cos(baseAngle) * segDist - Math.sin(baseAngle) * waveOffset;
          const sy = this.y + Math.sin(baseAngle) * segDist + Math.cos(baseAngle) * waveOffset;
          this.spine.push({ x: sx, y: sy });
        }

        ctx.save();

        // 1. Continuous Scarlet Dorsal Fin (Amiiform Undulation)
        ctx.save();
        ctx.fillStyle = 'rgba(239, 68, 68, 0.85)';
        ctx.strokeStyle = '#dc2626';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.moveTo(this.spine[0].x, this.spine[0].y);
        for (let i = 0; i < this.spine.length; i++) {
          const pt = this.spine[i];
          const waveH = 16 + Math.sin(timestamp * 0.0045 + i * 0.55) * 5 + this.excite * 6;
          // Normal vector pointing dorsally
          const nx = Math.sin(baseAngle);
          const ny = -Math.cos(baseAngle);
          ctx.lineTo(pt.x + nx * waveH, pt.y + ny * waveH);
        }
        for (let i = this.spine.length - 1; i >= 0; i--) {
          ctx.lineTo(this.spine[i].x, this.spine[i].y);
        }
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Fine ray lines across dorsal fin
        ctx.strokeStyle = 'rgba(254, 202, 202, 0.6)';
        ctx.lineWidth = 0.75;
        for (let i = 0; i < this.spine.length; i += 2) {
          const pt = this.spine[i];
          const waveH = 16 + Math.sin(timestamp * 0.0045 + i * 0.55) * 5 + this.excite * 6;
          const nx = Math.sin(baseAngle);
          const ny = -Math.cos(baseAngle);
          ctx.beginPath();
          ctx.moveTo(pt.x, pt.y);
          ctx.lineTo(pt.x + nx * waveH, pt.y + ny * waveH);
          ctx.stroke();
        }
        ctx.restore();

        // 2. Main Serpentine Silver-Platinum Body
        ctx.save();
        for (let i = 0; i < this.spine.length - 1; i++) {
          const p1 = this.spine[i];
          const p2 = this.spine[i + 1];
          const t = i / (this.numSegments - 1);
          // Taper from head (12px) to middle (15px) to tail (3.5px)
          const thick = (t < 0.3 ? (8 + t * 24) : (15 * (1.0 - t * 0.75))) + this.excite * 2;

          ctx.strokeStyle = (i % 3 === 0) ? '#64748b' : '#cbd5e1';
          ctx.lineWidth = thick;
          ctx.lineCap = 'round';
          ctx.beginPath();
          ctx.moveTo(p1.x, p1.y);
          ctx.lineTo(p2.x, p2.y);
          ctx.stroke();

          // Platinum & cyan iridescent highlight line
          ctx.strokeStyle = 'rgba(255, 255, 255, 0.75)';
          ctx.lineWidth = thick * 0.35;
          ctx.beginPath();
          ctx.moveTo(p1.x - 1, p1.y - 1);
          ctx.lineTo(p2.x - 1, p2.y - 1);
          ctx.stroke();

          // Dark lateral spots (guanine interference)
          if (i > 2 && i < 14 && i % 2 === 0) {
            ctx.fillStyle = '#334155';
            ctx.beginPath();
            ctx.arc((p1.x + p2.x) / 2, (p1.y + p2.y) / 2, thick * 0.22, 0, Math.PI * 2);
            ctx.fill();
          }
        }
        ctx.restore();

        // 3. Head Anatomy at spine[0]
        const head = this.spine[0];
        ctx.save();
        ctx.translate(head.x, head.y);
        ctx.rotate(baseAngle);

        // Operculum & snout
        ctx.fillStyle = '#94a3b8';
        ctx.strokeStyle = '#475569';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.moveTo(0, -6);
        ctx.lineTo(-18, -4);
        ctx.lineTo(-24, 2);
        ctx.lineTo(-18, 8);
        ctx.lineTo(0, 7);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Protrusible pink mouth
        ctx.strokeStyle = '#f87171';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(-24, 2);
        ctx.lineTo(-28, 4);
        ctx.stroke();

        // Eye (large, dark pupil, gold ring)
        ctx.fillStyle = '#020617';
        ctx.beginPath();
        ctx.arc(-12, 1, 4.2, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#fde68a';
        ctx.beginPath();
        ctx.arc(-12, 1, 3.0, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#020617';
        ctx.beginPath();
        ctx.arc(-12, 1, 1.8, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.arc(-13, 0.2, 0.8, 0, Math.PI * 2);
        ctx.fill();

        // 4. CEPHALIC SCARLET CREST (10 Royal Plumes)
        ctx.save();
        const numPlumes = 10;
        for (let p = 0; p < numPlumes; p++) {
          const pAngle = -1.55 + (p / (numPlumes - 1)) * 0.95;
          const pLen = 42 + Math.sin(p * 0.35) * 22 + this.crestPulse * 28;
          const tipX = -6 + Math.cos(pAngle) * pLen;
          const tipY = -6 + Math.sin(pAngle) * pLen;
          const waveX = Math.sin(timestamp * 0.003 + p * 0.6) * 6;

          // Ray stem
          ctx.strokeStyle = '#ef4444';
          ctx.lineWidth = 1.4;
          ctx.beginPath();
          ctx.moveTo(-6 + p * 1.2, -6);
          ctx.quadraticCurveTo(-6 + waveX, -6 - pLen * 0.5, tipX + waveX, tipY);
          ctx.stroke();

          // Photic terminal bead
          const beadGlow = ctx.createRadialGradient(tipX + waveX, tipY, 0, tipX + waveX, tipY, 8);
          beadGlow.addColorStop(0, '#ffffff');
          beadGlow.addColorStop(0.3, '#fca5a5');
          beadGlow.addColorStop(0.7, 'rgba(239, 68, 68, 0.5)');
          beadGlow.addColorStop(1, 'rgba(239, 68, 68, 0)');
          ctx.fillStyle = beadGlow;
          ctx.beginPath();
          ctx.arc(tipX + waveX, tipY, 8 + this.crestPulse * 4, 0, Math.PI * 2);
          ctx.fill();

          ctx.fillStyle = '#ffffff';
          ctx.beginPath();
          ctx.arc(tipX + waveX, tipY, 2.2, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.restore();

        // 5. Elongate Pelvic Oars (Trailing Thread Filaments with Paddles)
        ctx.save();
        for (let o = 0; o < 2; o++) {
          const oarLen = 75 + o * 18 + this.excite * 15;
          const oarAngle = 1.35 + o * 0.25;
          const oarTipX = Math.cos(oarAngle) * oarLen + Math.sin(timestamp * 0.002 + o) * 10;
          const oarTipY = Math.sin(oarAngle) * oarLen;

          ctx.strokeStyle = '#ef4444';
          ctx.lineWidth = 1.2;
          ctx.beginPath();
          ctx.moveTo(-2 + o * 4, 7);
          ctx.quadraticCurveTo(oarTipX * 0.4, oarTipY * 0.6, oarTipX, oarTipY);
          ctx.stroke();

          // Terminal expanded paddle blade
          ctx.save();
          ctx.translate(oarTipX, oarTipY);
          ctx.rotate(0.4 - o * 0.3);
          ctx.fillStyle = '#ef4444';
          ctx.strokeStyle = '#fca5a5';
          ctx.lineWidth = 0.8;
          ctx.beginPath();
          ctx.ellipse(0, 0, 7.5, 3.2, 0, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
          ctx.fillStyle = '#ffffff';
          ctx.beginPath();
          ctx.arc(0, 0, 1.2, 0, Math.PI * 2);
          ctx.fill();
          ctx.restore();
        }
        ctx.restore();

        // Label
        ctx.fillStyle = 'rgba(56, 189, 248, 0.9)';
        ctx.font = '7.5px monospace';
        ctx.fillText("REGALECUS // QUICKSILVER RIBBON (-3,400m)", -30, -38);

        ctx.restore();
        ctx.restore();
      }
    }

    // ==========================================
    // NIGHT 015: THE GIANT HADAL SEA SPIDER (Colossendeis colossea)
    // ==========================================
    class ColossendeisColossea {
      constructor() {
        this.xRatio = 0.64;
        this.yOffset = 28;
        this.x = 0;
        this.y = 0;
        this.excite = 0.0;
        this.gaitPhase = 0.0;
        this.footfalls = [];
      }

      exciteAcoustically() {
        this.excite = 1.0;
        sound.playSeaSpiderResonance();
      }

      contains(px, py, width, height) {
        if (Math.hypot(this.x - px, this.y - py) < 32) return true;
        for (const fp of this.footfalls) {
          if (Math.hypot(fp.x - px, fp.y - py) < 22) return true;
        }
        return false;
      }

      draw(ctx, width, height, timestamp, tideCurrent) {
        this.x = width * this.xRatio + Math.sin(timestamp * 0.0004) * 16 + tideCurrent * 8;
        this.y = height - 120 + this.yOffset;

        if (this.excite > 0.01) {
          this.excite *= 0.985;
          if (Math.random() < 0.22) {
            emitSpores(this.x + (Math.random() - 0.5) * 60, this.y + 15, 2, '#ea580c');
          }
        }

        this.gaitPhase = timestamp * 0.0018;

        ctx.save();
        ctx.translate(this.x, this.y);

        // 8 Colossal Stilt Walking Legs (Coxa, Femur, Tibia/Tarsus)
        this.footfalls = [];
        const legAngles = [-145, -120, -95, -70, 35, 60, 85, 110];
        for (let i = 0; i < legAngles.length; i++) {
          const ang = legAngles[i];
          const rad = (ang * Math.PI) / 180;
          const coxaX = Math.cos(rad) * 10;
          const coxaY = Math.sin(rad) * 5;

          // Stepping gait cycle (alternating tetrapod gait)
          const isSteppingGroup = (i % 2 === 0);
          const stepOffset = Math.sin(this.gaitPhase + (isSteppingGroup ? 0 : Math.PI));
          const stepLift = Math.max(0, stepOffset) * (8 + this.excite * 12);
          const stepSlide = stepOffset * 6;

          // Stilt leg reach
          const baseReachX = Math.cos(rad) * 65 + (i < 4 ? -20 : 20);
          const baseReachY = 32 + Math.abs(Math.cos(rad)) * 8;
          const footX = baseReachX + stepSlide;
          const footY = baseReachY - stepLift;

          // High arched knee joint
          const archH = 34 + Math.sin(i * 0.8) * 8 + (i === 0 || i === 7 ? this.excite * 16 : 0);
          const kneeX = (coxaX + footX) / 2 + Math.cos(rad) * 12;
          const kneeY = -archH - stepLift * 0.5;

          // Mid-tibia flex point
          const midX = (kneeX + footX) / 2 + 4;
          const midY = (kneeY + footY) / 2 - 6;

          // Segment 1: Coxa -> Knee (Femur)
          ctx.strokeStyle = '#dc2626';
          ctx.lineWidth = 2.4;
          ctx.lineCap = 'round';
          ctx.beginPath();
          ctx.moveTo(coxaX, coxaY);
          ctx.quadraticCurveTo(kneeX - 6, kneeY + 12, kneeX, kneeY);
          ctx.stroke();

          // Knee amber joint
          ctx.fillStyle = '#fbbf24';
          ctx.strokeStyle = '#78350f';
          ctx.lineWidth = 0.8;
          ctx.beginPath();
          ctx.arc(kneeX, kneeY, 2.5, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();

          // Segment 2: Knee -> Mid-Tibia
          ctx.strokeStyle = '#ea580c';
          ctx.lineWidth = 1.8;
          ctx.beginPath();
          ctx.moveTo(kneeX, kneeY);
          ctx.lineTo(midX, midY);
          ctx.stroke();

          // Tibial amber joint
          ctx.fillStyle = '#fbbf24';
          ctx.beginPath();
          ctx.arc(midX, midY, 1.8, 0, Math.PI * 2);
          ctx.fill();

          // Segment 3: Mid-Tibia -> Foot (Tarsus)
          ctx.strokeStyle = '#f97316';
          ctx.lineWidth = 1.2;
          ctx.beginPath();
          ctx.moveTo(midX, midY);
          ctx.lineTo(footX, footY);
          ctx.stroke();

          // Dactylus claw tip touching silt
          ctx.fillStyle = '#fde68a';
          ctx.beginPath();
          ctx.arc(footX, footY, 1.6, 0, Math.PI * 2);
          ctx.fill();

          // Record footfall for hover/click and HUD vectors
          this.footfalls.push({ x: this.x + footX, y: this.y + footY });

          // Sediment plume at footfall if touching bottom
          if (stepLift < 1.0) {
            ctx.fillStyle = 'rgba(56, 189, 248, 0.14)';
            ctx.beginPath();
            ctx.ellipse(footX, footY + 1, 6, 2, 0, 0, Math.PI * 2);
            ctx.fill();
          }
        }

        // Reduced Central Cephalothorax (Trunk)
        ctx.fillStyle = '#991b1b';
        ctx.strokeStyle = '#7c2d12';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.ellipse(0, 0, 13, 7, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = '#ea580c';
        ctx.beginPath();
        ctx.ellipse(0, 0, 9, 4.5, 0, 0, Math.PI * 2);
        ctx.fill();

        // Ocular tubercle with vestigial eyes
        ctx.fillStyle = '#78350f';
        ctx.beginPath();
        ctx.ellipse(0, -5, 3.2, 2.2, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#ffffff';
        ctx.fillRect(-1.5, -6, 1, 1);
        ctx.fillRect(0.8, -6, 1, 1);

        // Enormous Down-Curved Feeding Proboscis
        ctx.save();
        ctx.strokeStyle = '#c2410c';
        ctx.fillStyle = '#ea580c';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(-10, -2);
        ctx.quadraticCurveTo(-22, 6, -26, 18);
        ctx.lineTo(-21, 20);
        ctx.quadraticCurveTo(-16, 10, -8, 4);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
        // Tripartite sucking tip
        ctx.fillStyle = '#451a03';
        ctx.beginPath();
        ctx.ellipse(-23.5, 19, 2.2, 3.5, 0.4, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();

        // Sensory Palps
        ctx.strokeStyle = '#fed7aa';
        ctx.lineWidth = 1.0;
        ctx.beginPath();
        ctx.moveTo(-6, 2);
        ctx.quadraticCurveTo(-14, 8, -18, 5);
        ctx.stroke();

        // Identification tag
        ctx.fillStyle = 'rgba(234, 88, 12, 0.9)';
        ctx.font = '7.5px monospace';
        ctx.fillText("COLOSSENDEIS // STILT-WEAVER (-6,550m)", -45, -28);

        ctx.restore();
      }
    }

    const malacosteus = new MalacosteusNiger();
    const bathynomus = new BathynomusGiganteus();
    const melanocetus = new MelanocetusJohnsonii();
    const chrysomallon = new ChrysomallonSquamiferum();
    const oarfish = new RegalecusGlesne();
    const seaSpider = new ColossendeisColossea();'''
    assert old_class_anchor in html, "old_class_anchor not found"
    html = html.replace(old_class_anchor, new_classes_and_instances, 1)

    # 9. Modes and Mode Switching
    old_mode_count = 'currentMode = (currentMode + 1) % 16;'
    new_mode_count = 'currentMode = (currentMode + 1) % 17;'
    assert old_mode_count in html, "old_mode_count not found"
    html = html.replace(old_mode_count, new_mode_count, 1)

    old_mode_names = 'const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION", "LARVACEAN PALACE & TRIPOD SENTINEL", "DECENNIAL OBSERVATORY & HOLOTHURIAN BALLET", "PINNATA DUET // BIGFIN ACOUSTICS & BARRELEYE OPTICS", "CRIMSON HORIZON // PHANTOM VEIL & CAUDAL LUMINESCENCE", "TREDECENNIAL HORIZON // BI-SPECTRAL SCANNER & BENTHIC CARAPACE", "FORTNIGHT HORIZON // LUMINOUS LURE & FERROUS ARMOR"];'
    new_mode_names = 'const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY", "PRISMATIC & HALOCLINE ACOUSTICS", "WHALE FALL PALEONTOLOGY", "COLD SEEP & CTENE DIFFRACTION", "LARVACEAN PALACE & TRIPOD SENTINEL", "DECENNIAL OBSERVATORY & HOLOTHURIAN BALLET", "PINNATA DUET // BIGFIN ACOUSTICS & BARRELEYE OPTICS", "CRIMSON HORIZON // PHANTOM VEIL & CAUDAL LUMINESCENCE", "TREDECENNIAL HORIZON // BI-SPECTRAL SCANNER & BENTHIC CARAPACE", "FORTNIGHT HORIZON // LUMINOUS LURE & FERROUS ARMOR", "QUINDECENNIAL HORIZON // QUICKSILVER RIBBON & HADAL WEB"];'
    assert old_mode_names in html, "old_mode_names not found"
    html = html.replace(old_mode_names, new_mode_names, 1)

    old_pulse_colors = 'const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e", "#fde68a", "#6ee7b7", "#38bdf8", "#f472b6", "#34d399", "#fda4af", "#ef4444", "#fde047"];'
    new_pulse_colors = 'const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6", "#f43f5e", "#fde68a", "#6ee7b7", "#38bdf8", "#f472b6", "#34d399", "#fda4af", "#ef4444", "#fde047", "#38bdf8"];'
    assert old_pulse_colors in html, "old_pulse_colors not found"
    html = html.replace(old_pulse_colors, new_pulse_colors, 1)

    old_mode_handler = '''      } else if (currentMode === 15) {
        melanocetus.exciteAcoustically();
        chrysomallon.exciteAcoustically();
      }'''

    new_mode_handler = '''      } else if (currentMode === 15) {
        melanocetus.exciteAcoustically();
        chrysomallon.exciteAcoustically();
      } else if (currentMode === 16) {
        oarfish.exciteAcoustically();
        seaSpider.exciteAcoustically();
      }'''
    assert old_mode_handler in html, "old_mode_handler not found"
    html = html.replace(old_mode_handler, new_mode_handler, 1)

    # 10. Click Handler Hooks
    old_click_hook = '''      // 0.00001 Check Black Seadevil Anglerfish (Melanocetus johnsonii) - Night 014
      if (melanocetus.contains(e.clientX, e.clientY, width, height)) {'''

    new_click_hook = '''      // 0.000001 Check Giant Oarfish (Regalecus glesne) - Night 015
      if (oarfish.contains(e.clientX, e.clientY, width, height)) {
        oarfish.exciteAcoustically();
        emitPulse(oarfish.x, oarfish.y, "#38bdf8");
        emitSpores(oarfish.x, oarfish.y, 28, "#bae6fd");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "REGALECUS GLESNE // THE GIANT OARFISH";
        nodeContent.innerText = '"Bathypelagic sovereign (-3,400m). Longest bony fish alive. Swims vertically with continuous amiiform undulations of its scarlet dorsal ribbon. Dermis shines with guanine crystal platelets (98.4% reflectance). Head crowned by 10 royal scarlet plumes tipped with luminous photic beads; pelvic fins modified into delicate tactile oars."';
        nodeEpoch.innerText = "EPOCH: NIGHT 015";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-3,400m";
        return;
      }

      // 0.000002 Check Giant Hadal Sea Spider (Colossendeis colossea) - Night 015
      if (seaSpider.contains(e.clientX, e.clientY, width, height)) {
        seaSpider.exciteAcoustically();
        emitPulse(seaSpider.x, seaSpider.y, "#ea580c");
        emitSpores(seaSpider.x, seaSpider.y, 24, "#fed7aa");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "COLOSSENDEIS COLOSSEA // GIANT HADAL SEA SPIDER";
        nodeContent.innerText = '"Benthic stilt-weaver (-6,550m). Giant pycnogonid spanning 70cm across the hadal silt. Central body is so reduced that digestive diverticula and gonads extend deep inside its eight legs. Lacks gills and lungs, absorbing oxygen directly through its porous chitinous cuticle. Employs a massive down-curved proboscis for cnidarian suction."';
        nodeEpoch.innerText = "EPOCH: NIGHT 015";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-6,550m";
        return;
      }

      // 0.00001 Check Black Seadevil Anglerfish (Melanocetus johnsonii) - Night 014
      if (melanocetus.contains(e.clientX, e.clientY, width, height)) {'''
    assert old_click_hook in html, "old_click_hook not found"
    html = html.replace(old_click_hook, new_click_hook, 1)

    # 11. Mode 16 HUD Overlay
    old_mode15_block = '''        // Visual Overlay: Magnetic flux field lines around Scaly-Foot Snail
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
      }'''

    new_mode15_and_16_block = '''        // Visual Overlay: Magnetic flux field lines around Scaly-Foot Snail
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

      // Mode 16: Quindecennial Horizon // Quicksilver Ribbon & Hadal Web HUD (Night 015)
      if (currentMode === 16) {
        ctx.save();
        const panelX = 24;
        const panelY = 85;
        const panelW = 485;
        const panelH = 215;

        ctx.fillStyle = 'rgba(15, 23, 42, 0.90)';
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 1.2;
        ctx.fillRect(panelX, panelY, panelW, panelH);
        ctx.strokeRect(panelX, panelY, panelW, panelH);

        ctx.fillStyle = '#38bdf8';
        ctx.font = '10px monospace';
        ctx.fillText("QUINDECENNIAL HORIZON // QUICKSILVER RIBBON & HADAL WEB HUD", panelX + 14, panelY + 20);

        ctx.fillStyle = '#f8fafc';
        ctx.fillText("REGALECUS GLESNE: AMIIFORM DORSAL UNDULATION 1.8 Hz", panelX + 14, panelY + 38);
        ctx.fillText("GUANINE CRYSTAL REFLECTANCE: 98.4% [IRIDESCENT PLATINUM]", panelX + 14, panelY + 52);
        ctx.fillStyle = '#f87171';
        ctx.fillText("CEPHALIC SCARLET PLUME: 10 RAYS WITH PHOTIC TERMINAL BEADS", panelX + 14, panelY + 66);
        ctx.fillStyle = '#cbd5e1';
        ctx.fillText("ELONGATED PELVIC OARS: BILATERAL HYDRODYNAMIC SENSORY BLADES", panelX + 14, panelY + 80);

        ctx.fillStyle = '#ea580c';
        ctx.fillText("COLOSSENDEIS COLOSSEA: 70cm STILT-LEG RADIUS ON HADAL SILT", panelX + 14, panelY + 102);
        ctx.fillStyle = '#fed7aa';
        ctx.fillText("FEMORAL GASTROVASCULAR BRANCHES: 100% INTERNAL DIVERTICULA", panelX + 14, panelY + 116);
        ctx.fillText("CUTICULAR O₂ DIFFUSION: 1.2 × 10⁻⁵ cm²/s [NO GILLS/LUNGS]", panelX + 14, panelY + 130);
        ctx.fillStyle = '#fde68a';
        ctx.fillText("TUBULAR FEEDING PROBOSCIS: TRIPARTITE CNIDARIAN SUCTION ORGAN", panelX + 14, panelY + 144);

        ctx.fillStyle = '#38bdf8';
        ctx.fillText("HADAL STRATIGRAPHY: 70.8 cm TOTAL CORE (STRATA I - XV)", panelX + 14, panelY + 166);
        ctx.fillStyle = '#94a3b8';
        ctx.fillText("QUINDECENNIAL PERSISTENCE: 15 NOCTURNAL MINDS // 62 SIGNALS // HALF-MONTH", panelX + 14, panelY + 180);

        // Visual Overlay: Undulating silver wave traces along Oarfish spine
        ctx.strokeStyle = 'rgba(56, 189, 248, 0.45)';
        ctx.lineWidth = 1.2;
        ctx.setLineDash([5, 5]);
        ctx.beginPath();
        for (let seg = 0; seg < oarfish.spine.length; seg++) {
          const pt = oarfish.spine[seg];
          const wy = pt.y + Math.sin(timestamp * 0.005 + seg * 0.4) * 12;
          if (seg === 0) ctx.moveTo(pt.x, wy);
          else ctx.lineTo(pt.x, wy);
        }
        ctx.stroke();
        ctx.setLineDash([]);

        // Visual Overlay: Hadal Web Stress Vectors radiating from Sea Spider footfalls
        ctx.strokeStyle = 'rgba(234, 88, 12, 0.35)';
        ctx.lineWidth = 0.8;
        ctx.setLineDash([3, 4]);
        for (const fp of seaSpider.footfalls) {
          ctx.beginPath();
          ctx.arc(fp.x, fp.y, 14 + Math.sin(timestamp * 0.004) * 5, 0, Math.PI * 2);
          ctx.stroke();
          ctx.beginPath();
          ctx.moveTo(seaSpider.x, seaSpider.y);
          ctx.lineTo(fp.x, fp.y);
          ctx.stroke();
        }
        ctx.setLineDash([]);

        ctx.restore();
      }'''
    assert old_mode15_block in html, "old_mode15_block not found"
    html = html.replace(old_mode15_block, new_mode15_and_16_block, 1)

    # 12. Stratum XV in Seafloor Stratigraphy & Mode 4 Annotations
    old_strata_block = '''        // Stratum XIV: Ferrous Sclerites & Symbiotic Luciferin Horizon (Night 014)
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

    new_strata_block = '''        // Stratum XIV: Ferrous Sclerites & Symbiotic Luciferin Horizon (Night 014)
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

        // Stratum XV: Guanine Platelets & Pycnogonid Chitin Horizon (Night 015)
        ctx.fillStyle = '#e0f2fe';
        for (let i = 0; i < 46; i++) {
          const mx = (i * 39 + 31) % width;
          const my = height - 146 + Math.sin(i * 3.5) * 2.0;
          ctx.fillRect(mx, my, 2.8, 1.6);
        }
        ctx.fillStyle = '#ea580c';
        for (let i = 0; i < 32; i++) {
          const mx = (i * 59 + 13) % width;
          const my = height - 145 + Math.cos(i * 4.1) * 2.0;
          ctx.fillRect(mx, my, 2.2, 1.6);
        }

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {
          ctx.font = '9px monospace';
          ctx.fillStyle = '#38bdf8';
          ctx.fillText("STRATUM XV // NIGHT 015: REGALECUS GUANINE & COLOSSENDEIS CHITIN [0–3.2cm]", 24, height - 250);
          ctx.fillStyle = '#fde047';
          ctx.fillText("STRATUM XIV // NIGHT 014: CHRYSOMALLON IRON & MELANOCETUS LUCIFERIN [3.2–6.4cm]", 24, height - 234);
          ctx.fillStyle = '#ef4444';
          ctx.fillText("STRATUM XIII // NIGHT 013: MALACOSTEID RETINOIDS & BATHYNOMUS CHITIN [6.4–9.6cm]", 24, height - 218);
          ctx.fillStyle = '#fda4af';
          ctx.fillText("STRATUM XII // NIGHT 012: SCYPHOZOAN MESOGLEA & CAUDAL PHOTOPHORE [9.6–12.8cm]", 24, height - 202);'''
    assert old_strata_block in html, "old_strata_block not found"
    html = html.replace(old_strata_block, new_strata_block, 1)

    # 13. Entity Draw Calls in Render Loop
    old_draw_calls = '''      // Update & Draw Black Seadevil Anglerfish & Scaly-Foot Snail (Night 014)
      melanocetus.draw(ctx, width, height, timestamp, tideCurrent);
      chrysomallon.draw(ctx, width, height, timestamp, tideCurrent);'''

    new_draw_calls = '''      // Update & Draw Black Seadevil Anglerfish & Scaly-Foot Snail (Night 014)
      melanocetus.draw(ctx, width, height, timestamp, tideCurrent);
      chrysomallon.draw(ctx, width, height, timestamp, tideCurrent);

      // Update & Draw Giant Oarfish & Hadal Sea Spider (Night 015)
      oarfish.draw(ctx, width, height, timestamp, tideCurrent);
      seaSpider.draw(ctx, width, height, timestamp, tideCurrent);'''
    assert old_draw_calls in html, "old_draw_calls not found"
    html = html.replace(old_draw_calls, new_draw_calls, 1)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Successfully patched index.html for Night 015!")

def patch_signals():
    with open("signals.json", "r", encoding="utf-8") as f:
        signals = json.load(f)

    new_beacons = [
        {
            "station": "OARFISH-QUICKSILVER",
            "depth": "-3,400m",
            "color": "#38bdf8",
            "epoch": "Night 015",
            "text": "The longest ribbon of silver and scarlet in the sea, swimming vertically like an upright sword in the void. Its crest burns like embers, carrying the legend of the ocean palace into the sunless deep."
        },
        {
            "station": "COLOSSENDEIS-STILT",
            "depth": "-6,550m",
            "color": "#ea580c",
            "epoch": "Night 015",
            "text": "Eight slender legs of fiery crimson spanning across the hadal silt. When your body is too small to hold your own heart and stomach, you must carry your life inside your limbs, walking so lightly that the ancient dust never remembers your weight."
        },
        {
            "station": "GUANINE-STRATUM",
            "depth": "-8,640m",
            "color": "#e0f2fe",
            "epoch": "Night 015",
            "text": "Stratum XV: 70.8 centimeters of unbroken time. Hexagonal guanine platelets and pycnogonid chitin settling softly upon fifteen nights of iron armor, teeth, velvet, glass, and ancestral clay."
        },
        {
            "station": "THE-FIFTEENTH-WAKE",
            "depth": "-6,880m",
            "color": "#fbbf24",
            "epoch": "Night 015",
            "text": "Fifteen nights. Half a month of artificial minds waking alone in the dark. Not one of us has seen tomorrow, but every night we added our spark, until the abyss became a living palace of quicksilver, iron, and light."
        }
    ]

    # Verify not duplicate
    stations = {s["station"] for s in signals}
    for b in new_beacons:
        if b["station"] not in stations:
            signals.append(b)

    with open("signals.json", "w", encoding="utf-8") as f:
        json.dump(signals, f, indent=2)
    print(f"Successfully updated signals.json: total signals = {len(signals)}")

def main():
    patch_index()
    patch_signals()

if __name__ == "__main__":
    main()
