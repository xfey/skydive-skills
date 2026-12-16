# Ableton Live Skills Index (English)

Launch clips, warp audio, transform MIDI and mix or perform with racks and real-time effects.

## Session View

- **[Session launches and Back to Arrangement](./views/SKILL.md)**
  - Switch views, record launches and restore timeline playback on overridden tracks.
  - `Session View` · `Arrangement View` · `Back to Arrangement`
- **[Clip launch modes, quantization and Legato](./clip-launch/SKILL.md)**
  - Control press and release behavior, retrigger intervals and playback position at clip changes.
  - `Launch Modes` · `Legato` · `Quantization`
- **[Follow Actions for clips and scenes](./follow-actions/SKILL.md)**
  - Set group boundaries, schedule transitions by loop or elapsed time and weight two actions.
  - `Follow Actions` · `Scenes` · `Probability`
- **[Clip modulation and unlinked envelopes](./clip-envelopes/SKILL.md)**
  - Combine relative modulation with absolute automation and give envelopes independent loop lengths.
  - `Clip Envelopes` · `Modulation` · `Unlinked`
- **[Key and MIDI mapping ranges](./remote-mapping/SKILL.md)**
  - Assign keys, notes and continuous controllers and invert individual parameter ranges.
  - `Key Map Mode` · `MIDI Map Mode` · `Mapping Browser`

## Recording & Editing

- **[Audio buffer size, sample rate and CPU load](./audio-buffer/SKILL.md)**
  - Calculate processing time per buffer and distinguish it from round-trip monitoring latency.
  - `Audio Settings` · `Buffer Size` · `Sample Rate` · `CPU`
- **[Track I/O, monitor modes and signal taps](./track-routing/SKILL.md)**
  - Choose where audio leaves a source chain and when input replaces clip playback on the receiving track.
  - `Routing` · `Monitor` · `Pre FX` · `Post Mixer`
- **[Delay compensation and low-latency monitoring](./monitoring-latency/SKILL.md)**
  - Separate playback alignment, monitored input delay and the timing stored in recorded clips.
  - `Delay Compensation` · `Reduced Latency` · `Keep Latency`
- **[Take lanes and comp selection](./take-lanes/SKILL.md)**
  - Audition recorded passes and promote time ranges into an independent main-lane composite.
  - `Comping` · `Take Lanes` · `Draw Mode`
- **[Linked-track edits for multi-mic recordings](./linked-editing/SKILL.md)**
  - Propagate cuts, take selections and fades across aligned tracks without summing their audio.
  - `Link Tracks` · `Comping` · `Phase`
- **[Arrangement fades and crossfades](./clip-fades/SKILL.md)**
  - Set fade endpoints, bend gain curves and overlap adjacent audio clips across an edit.
  - `Fades` · `Crossfades` · `Arrangement`
- **[Consolidate and Crop Clip Sample](./consolidate-crop/SKILL.md)**
  - Render a timeline selection per track or shorten the sample referenced by a single clip.
  - `Consolidate` · `Crop Clip Sample` · `Sample Editor`
- **[Warp Markers, segment tempo and Lead/Follow](./warp-markers/SKILL.md)**
  - Align downbeats, correct BPM estimates and derive Set tempo from an Arrangement clip.
  - `Warp Markers` · `BPM` · `Lead/Follow`
- **[Warp algorithms and Beats transient loops](./warp-modes/SKILL.md)**
  - Choose among six stretching modes and control grain tails, pitch coupling and formant preservation.
  - `Beats` · `Tones` · `Texture` · `Re-Pitch` · `Complex Pro`
- **[Resampling the Main output](./resampling/SKILL.md)**
  - Record the current mix internally or isolate one track at a specific routing point.
  - `Resampling` · `Main` · `Audio From`

## MIDI Editing

- **[Capture MIDI and overdub modes](./capture-midi/SKILL.md)**
  - Recover monitored playing, infer an initial tempo and layer notes over a running clip.
  - `Capture MIDI` · `Overdub` · `Session Record`
- **[Harmony, melody and drum conversion](./audio-to-midi/SKILL.md)**
  - Choose a detection model, refine note onsets and distinguish transcription from slicing.
  - `Audio to MIDI` · `Harmony` · `Melody` · `Drums`
- **[Piano roll grid and scale-aware editing](./piano-roll/SKILL.md)**
  - Adjust grid resolution, limit visible pitches and fit selected notes to the clip scale.
  - `Piano Roll` · `Fold to Scale` · `Fit to Scale`
- **[Quantize, Span and MIDI Time Warp](./midi-timing/SKILL.md)**
  - Move starts toward a grid, reshape note lengths and apply a speed curve inside a selection.
  - `Transform` · `Quantize` · `Span` · `Time Warp`
- **[Groove Pool timing and Commit Groove](./groove-pool/SKILL.md)**
  - Balance straight quantization, timing offsets and velocity before writing groove changes to a clip.
  - `Groove Pool` · `Timing` · `Commit Groove`
- **[Velocity deviation and Chance groups](./note-probability/SKILL.md)**
  - Set per-note velocity ranges and make notes play together or as mutually exclusive choices.
  - `Velocity Deviation` · `Chance` · `Play One`
- **[Per-note pitch bend, Slide and Pressure](./mpe-expression/SKILL.md)**
  - Edit MPE curves on individual notes and separate continuous expression from attack and release velocity.
  - `MPE` · `Pitch Bend` · `Slide` · `Pressure`
- **[Scala tuning systems and track bypass](./tuning-systems/SKILL.md)**
  - Load microtonal pitch layouts, retune existing MIDI material and calibrate reference frequency.
  - `Tunings` · `Scala` · `MPE`
- **[Arpeggiate, Connect and Ornament](./midi-articulation/SKILL.md)**
  - Turn chords into stepped patterns, fill gaps and place grace notes relative to the grid.
  - `Transform` · `Arpeggiate` · `Connect` · `Ornament`
- **[Recombine properties and Strum timing](./recombine-strum/SKILL.md)**
  - Permute one note property or stagger chord attacks by pitch with a controllable curve.
  - `Transform` · `Recombine` · `Strum`
- **[Rhythm and Seed MIDI generators](./rhythm-seed/SKILL.md)**
  - Build repeating step patterns or random notes constrained by register, density and polyphony.
  - `Generate` · `Rhythm` · `Seed`
- **[Shape contours and Stacks chord voicings](./shape-stacks/SKILL.md)**
  - Draw a pitch contour or edit chord types, inversions and offsets within a generated progression.
  - `Generate` · `Shape` · `Stacks`

## Instruments & Racks

- **[Simpler Classic, 1-Shot and Slice playback](./simpler-playback/SKILL.md)**
  - Choose sustain, release and slice behavior and switch between automatic and manual markers.
  - `Simpler` · `Classic` · `One-Shot` · `Slice`
- **[Sampler layers and Simpler conversion](./sampler-zones/SKILL.md)**
  - Map multiple samples by key, velocity and selection position and cycle layers with Round Robin.
  - `Sampler` · `Zones` · `Round Robin` · `Simpler`
- **[Drum Rack pad routing, choke and returns](./drum-routing/SKILL.md)**
  - Map incoming notes to chains, enforce mutual exclusion and extract chains with or without MIDI.
  - `Drum Rack` · `Choke` · `Return Chains` · `Extract Chains`
- **[Instrument and MIDI Effect Rack zones](./rack-zones/SKILL.md)**
  - Layer parallel chains or split note, velocity and selector ranges with independent fade edges.
  - `Instrument Rack` · `MIDI Effect Rack` · `Chain Selector`
- **[Parallel Audio Effect Rack chains](./parallel-rack/SKILL.md)**
  - Blend dry and processed branches and crossfade their outputs with the Chain Selector.
  - `Audio Effect Rack` · `Parallel Processing` · `Chain Selector`
- **[Macro ranges, variations and randomization](./rack-macros/SKILL.md)**
  - Map several controls to one knob, reverse selected responses and recall or randomize snapshots.
  - `Macro Controls` · `Macro Variations` · `Randomization`
- **[LFO, Envelope Follower and Shaper mappings](./modulators/SKILL.md)**
  - Drive mapped parameters with a periodic oscillator, tracked audio level or a drawn breakpoint curve.
  - `Max for Live` · `LFO` · `Envelope Follower` · `Shaper`

## Audio Effects

- **[EQ Eight stereo modes and band audition](./eq-eight/SKILL.md)**
  - Edit paired or independent curves, isolate a band and scale all gain-based filters.
  - `EQ Eight` · `Mid/Side` · `Audition`
- **[Auto Filter cutoff modulation](./auto-filter/SKILL.md)**
  - Combine resonant filtering, stereo LFO movement and level-driven envelope sweeps.
  - `Auto Filter` · `LFO` · `Envelope`
- **[Compressor and Glue Compressor sidechain ducking](./sidechain/SKILL.md)**
  - Filter an external detector signal and set the depth and recovery of gain reduction on another track.
  - `Compressor` · `Glue Compressor` · `Sidechain EQ`
- **[Multiband Dynamics and OTT-style compression](./multiband-dynamics/SKILL.md)**
  - Shape quiet and loud regions independently in each band using Below and Above thresholds.
  - `Multiband Dynamics` · `OTT` · `Upward Compression`
- **[Roar shaper routing and modulation](./roar/SKILL.md)**
  - Split drive stages by path, frequency or stereo component and modulate their transfer curves.
  - `Roar` · `Shaper` · `Routing`
- **[Delay time changes and stereo feedback](./delay/SKILL.md)**
  - Set synced repeats, alternate channels and choose how delay-time movements affect pitch.
  - `Delay` · `Feedback` · `Ping Pong`
- **[Hybrid Reverb engine routing](./hybrid-reverb/SKILL.md)**
  - Route convolution and algorithmic reverb in series or parallel and distinguish Blend from Dry/Wet.
  - `Hybrid Reverb` · `Convolution` · `Algorithm`

## Mixing & Automation

- **[Arrangement mixer and track controls](./arrangement-mixer/SKILL.md)**
  - Set up a bottom mixer independently of the controls beside Arrangement tracks.
  - `Mixer` · `Arrangement Track Controls` · `Navigation`
- **[Nested groups and submix routing](./group-tracks/SKILL.md)**
  - Build group buses, preserve custom outputs and distinguish folded membership from the audio path.
  - `Group Tracks` · `Submix` · `Audio To`
- **[Return tracks, Pre/Post and Sends Only](./return-sends/SKILL.md)**
  - Share effects across tracks or build a fader-independent monitor mix using per-return tap settings.
  - `Return Tracks` · `Pre/Post` · `Sends Only`
- **[Utility gain staging, width and Bass Mono](./utility/SKILL.md)**
  - Control level at a device boundary, isolate sides and collapse only the bass to mono.
  - `Utility` · `Bass Mono` · `Width` · `DC`
- **[Arrangement automation and envelope locks](./automation/SKILL.md)**
  - Record parameter moves, bend breakpoint segments, insert shapes and restore overridden automation.
  - `Automation Mode` · `Breakpoints` · `Lock Envelopes`
- **[Limiter ceiling, Maximize and channel linking](./limiter/SKILL.md)**
  - Set peak handling, link gain reduction across channels and balance lookahead against latency.
  - `Limiter` · `True Peak` · `Maximize`

## Sets & Export

- **[Browser filters, tags and Similarity Search](./browser-search/SKILL.md)**
  - Combine text and tag filters, save result sets and rank sounds against a reference.
  - `Browser` · `Tags` · `Similarity Search`
- **[Set templates and default tracks](./set-templates/SKILL.md)**
  - Separate the startup Set, reusable configurations and defaults for newly inserted tracks.
  - `Templates` · `Default Set` · `Track Defaults`
- **[Collect All and Save with missing file repair](./collect-files/SKILL.md)**
  - Inspect Set references, relink missing media and copy external assets into a portable project.
  - `Collect All and Save` · `Manage Files` · `Missing Files`
- **[Freeze, Flatten and Bounce Track in Place](./freeze-bounce/SKILL.md)**
  - Reduce CPU load reversibly or commit device processing to audio using the appropriate Live 12 command.
  - `Freeze Track` · `Flatten` · `Bounce Track in Place`
- **[Export Audio/Video and aligned stems](./export-stems/SKILL.md)**
  - Choose Main, individual or selected post-fader outputs and control shared processing in stem renders.
  - `Export Audio/Video` · `Stems` · `Rendered Track`
- **[PCM export, normalization and dither](./export-format/SKILL.md)**
  - Select delivery precision, avoid repeated dithering and control analysis sidecars and MP3 output.
  - `PCM` · `Dither` · `Normalize` · `Bit Depth`
