# Adobe Audition Skills Index (English)

Repair audio in the spectral display, mix multitrack sessions and deliver loudness-matched files and stems.

## Waveform & Recording

- **[Waveform edits and Multitrack references](./editor-modes/SKILL.md)**
  - Choose where to edit shared media and trace a clip back to its source.
  - `Waveform` · `Multitrack` · `SESX`
- **[Audio hardware, buffer latency and channel mapping](./hardware-mapping/SKILL.md)**
  - Set the driver and clock, estimate buffer delay and assign physical ports to channels.
  - `Audio Hardware` · `CoreAudio` · `ASIO` · `Audio Channel Mapping`
- **[Keyboard presets, modifier keys and command repeat](./keyboard-shortcuts/SKILL.md)**
  - Find active assignments, resolve conflicts and repeat processing with or without its dialog.
  - `Keyboard Shortcuts` · `Modifiers` · `Waveform` · `Multitrack`
- **[Zero crossings and snap targets](./zero-crossings/SKILL.md)**
  - Place sample edits near zero amplitude and switch between marker, ruler and frame grids.
  - `Zero Crossings` · `Snapping` · `Time Selection`
- **[Punch and Roll, pre-roll and replacement takes](./punch-roll/SKILL.md)**
  - Set a repeatable recording entry with a lead-in or confine a replacement take to a selected interval.
  - `Punch and Roll` · `Pre-roll` · `Punch Again`
- **[Clip and session markers, ranges and batch export](./markers-export/SKILL.md)**
  - Set marker scope and export named Waveform ranges as individual files.
  - `Markers` · `Cue` · `Subclip` · `Cart Timer`
- **[Convert Sample Type and dither shaping](./sample-conversion/SKILL.md)**
  - Resample, change channel count and dither the final reduction to integer PCM.
  - `Convert Sample Type` · `Dither` · `Noise Shaping` · `PCM`
- **[Multichannel import and source channel routing](./multichannel/SKILL.md)**
  - Import grouped or split channels and remap individual sources and effect inputs.
  - `Source Channel Routing` · `Channel Map Editor` · `Multichannel`

## Spectral & Repair

- **[Spectral Frequency Display resolution and scale](./spectral-display/SKILL.md)**
  - Trade time detail for frequency separation and adjust the visible dynamic range.
  - `Spectral Frequency Display` · `FFT` · `Decibel Range`
- **[Spectral selections and harmonic masks](./spectral-selection/SKILL.md)**
  - Isolate narrow bands, follow pitch drift and weight a selection with brush opacity.
  - `Marquee` · `Lasso` · `Paintbrush` · `Auto-Selection`
- **[Spot Healing Brush and Auto Heal](./spot-healing/SKILL.md)**
  - Replace isolated spectral defects with surrounding audio while preserving adjacent frequencies.
  - `Spot Healing Brush` · `Auto Heal` · `Spectral Frequency Display`
- **[Capture Noise Print and Noise Reduction (process)](./noise-print/SKILL.md)**
  - Sample a steady noise floor, monitor the removed signal and balance spectral detail against transient smear.
  - `Capture Noise Print` · `Noise Reduction` · `FFT`
- **[Adaptive Noise Reduction, DeNoise and DeReverb](./adaptive-restoration/SKILL.md)**
  - Choose live restoration for a moving floor, broadband noise or excessive room decay.
  - `Adaptive Noise Reduction` · `DeNoise` · `DeReverb`
- **[Sound Remover models and refinement passes](./sound-remover/SKILL.md)**
  - Learn the pattern of an identifiable sound and suppress repeated occurrences in a longer selection.
  - `Sound Remover` · `Learn Sound Model` · `FFT`
- **[Diagnostics for clicks and clipped peaks](./diagnostic-repair/SKILL.md)**
  - Scan individual events and distinguish impulse removal from clipped-waveform reconstruction.
  - `Diagnostics` · `DeClicker` · `DeClipper` · `Automatic Click Remover`
- **[DeHummer harmonics and DeEsser detection](./hum-sibilance/SKILL.md)**
  - Remove a harmonic series with fixed notches or compress a band only when sibilance crosses threshold.
  - `DeHummer` · `DeEsser` · `Harmonics`
- **[Mark Audio, Delete Silence and multitrack splits](./silence-diagnostics/SKILL.md)**
  - Tune level and duration thresholds, then mark content, shorten gaps or split clips in place.
  - `Diagnostics` · `Delete Silence` · `Mark Audio` · `Strip Silence`
- **[Phase Meter and Automatic Phase Correction](./phase-analysis/SKILL.md)**
  - Distinguish polarity inversion from a channel offset and align stereo recordings.
  - `Phase Meter` · `Automatic Phase Correction` · `Polarity`

## Multitrack & Sync

- **[Razor cuts, slip edits and ripple scope](./clip-edits/SKILL.md)**
  - Cut across tracks, shift source content inside a fixed clip or close a gap on chosen tracks.
  - `Razor` · `Razor All Clips` · `Slip` · `Ripple Delete`
- **[Clip gain, spot effects and crossfade shapes](./clip-fades/SKILL.md)**
  - Set local level and effects, then shape paired fades across an overlap.
  - `Clip Gain` · `Clip Effects` · `Crossfade` · `Cosine`
- **[Stretch and Pitch processing and clip stretching](./stretch-pitch/SKILL.md)**
  - Set exact duration independently of pitch or link both for a tape-speed change.
  - `Stretch and Pitch` · `iZotope Radius` · `Realtime` · `Varispeed`
- **[Spectral Pitch Display and pitch correction](./pitch-correction/SKILL.md)**
  - Trace a fundamental, draw local pitch offsets or tune monophonic material to a scale.
  - `Manual Pitch Correction` · `Automatic Pitch Correction` · `Spectral Pitch Display`
- **[Remix duration and transition matching](./remix/SKILL.md)**
  - Rearrange musical sections, constrain edit density and use stretching only for the final duration difference.
  - `Remix` · `Target Duration` · `Timbre` · `Harmonic`
- **[Automatic Speech Alignment for ADR](./speech-alignment/SKILL.md)**
  - Fit replacement dialogue to reference timing and distinguish a constant offset from changing syllable spacing.
  - `Automatic Speech Alignment` · `ADR` · `Reference Clip`
- **[Video reference tracks and frame-accurate spotting](./video-sync/SKILL.md)**
  - Align audio to picture using a matching SMPTE ruler, frame snapping and video timecode overlays.
  - `Video` · `Time Display` · `SMPTE` · `Snap To Frames`
- **[Center Channel Extractor separation and bleed](./center-channel/SKILL.md)**
  - Isolate or attenuate shared stereo content by position, frequency range and phase similarity.
  - `Center Channel Extractor` · `Stereo Imagery` · `Phase Discrimination`

## Effects & Dynamics

- **[Effects Rack scope, order and pre-rendering](./effects-rack/SKILL.md)**
  - Place a chain on samples, clips or tracks, compare bypass states and cache expensive processing.
  - `Effects Rack` · `Clip Effects` · `Track Effects` · `Pre-render`
- **[Preview Editor and effect bypass](./preview-editor/SKILL.md)**
  - Compare source and processed waveforms and audition a selection before applying effects.
  - `Preview Editor` · `Effects Rack` · `Apply`
- **[Audio Plug-in Manager scanning and effect layouts](./plugin-manager/SKILL.md)**
  - Scan supported formats, reload an updated effect and request a compatible channel layout.
  - `Audio Plug-in Manager` · `VST3` · `VST` · `Audio Units`
- **[Parametric Equalizer bands and FFT Filter curves](./equalizers/SKILL.md)**
  - Set pass filters, shelves and bell widths or draw an irregular spectral response.
  - `Parametric Equalizer` · `FFT Filter` · `High Pass` · `Q`
- **[Single-band, multiband and tube compression](./compressors/SKILL.md)**
  - Control gain reduction across the full signal or isolate it to one of four frequency bands.
  - `Single-band Compressor` · `Multiband Compressor` · `Tube-modeled Compressor`
- **[Dynamics Processing transfer curves and gates](./dynamics-curve/SKILL.md)**
  - Read input and output levels from the graph and shape expansion, compression and limiting.
  - `Dynamics Processing` · `Dynamics` · `Auto Gate` · `Expander`
- **[Hard Limiter timing and true peak ceilings](./limiter/SKILL.md)**
  - Drive peaks into a ceiling, set recovery time and control intersample overshoots.
  - `Hard Limiter` · `Look-Ahead` · `True Peak`
- **[Convolution Reverb and Studio Reverb returns](./reverb/SKILL.md)**
  - Choose an impulse or a synthesized decay and balance the return independently of the dry signal.
  - `Convolution Reverb` · `Studio Reverb` · `Bus`
- **[Speech Volume Leveler and the noise floor](./speech-leveler/SKILL.md)**
  - Balance quiet and loud phrases while limiting how much background the leveler lifts.
  - `Speech Volume Leveler` · `Target Dynamic Range` · `Noise Gate`

## Mixing & Routing

- **[Track groups, bus faders and the Mix output](./bus-routing/SKILL.md)**
  - Group track outputs under a shared gain stage and place effects on either side of the track fader.
  - `Bus Track` · `Mixer` · `Mix Track` · `Pre-Fader`
- **[Parallel sends before and after the fader](./sends/SKILL.md)**
  - Split a source into a main output and a separately panned send with independent or linked gain.
  - `Sends` · `Pre-Fader` · `Post-Fader` · `Bus`
- **[Sidechain sends and compressor detection](./sidechain/SKILL.md)**
  - Use a separate track as a compressor key while preserving both audible output paths.
  - `Sidechain` · `Dynamics Processing` · `Sends` · `Ducking`
- **[Clip envelopes and track automation lanes](./automation-lanes/SKILL.md)**
  - Choose whether keyframes move with a clip or remain anchored to the session timeline.
  - `Clip Envelopes` · `Automation Lanes` · `Keyframes`
- **[Automation write modes and keyframe thinning](./automation-modes/SKILL.md)**
  - Control when fader moves start recording and what happens when a control is released.
  - `Read` · `Write` · `Latch` · `Touch` · `Automation`
- **[Essential Sound types and dialogue controls](./essential-sound/SKILL.md)**
  - Tag groups of clips, match voice loudness and refine generated repair effects.
  - `Essential Sound` · `Dialogue` · `Music` · `SFX` · `Ambience`
- **[Essential Sound auto-ducking envelopes](./auto-ducking/SKILL.md)**
  - Generate music or ambience level changes from tagged trigger clips and update them after edits.
  - `Ducking` · `Essential Sound` · `Reduce By` · `Fades`
- **[5.1 Track Panner and send placement](./surround-panner/SKILL.md)**
  - Position a mono or stereo source in a surround mix and pan a 5.1 send separately.
  - `Track Panner` · `5.1` · `LFE` · `Stereo Spread`
- **[Frequency Analysis and Amplitude Statistics](./analysis-panels/SKILL.md)**
  - Compare averaged spectra, inspect sample peaks and read the distribution of RMS levels.
  - `Frequency Analysis` · `Amplitude Statistics` · `RMS`

## Loudness & Delivery

- **[Loudness Radar history and meter scales](./loudness-radar/SKILL.md)**
  - Read the radar sweep, momentary ring and true peak display at the end of a mix.
  - `Loudness Radar Meter` · `Loudness Meter` · `True Peak`
- **[Match Loudness batch targets and true peak limits](./match-loudness/SKILL.md)**
  - Scan files, choose an integrated loudness target and constrain true peaks during normalization.
  - `Match Loudness` · `ITU-R BS.1770-3` · `EBU R128` · `LUFS`
- **[Favorites recording and Batch Process exports](./favorites-batch/SKILL.md)**
  - Record a reusable Waveform operation and convert files from multiple folders with one export configuration.
  - `Favorites` · `Batch Process` · `Export Settings`
- **[Multitrack Mixdown ranges, stems and output channels](./mixdown-stems/SKILL.md)**
  - Select an export range, render separate tracks or buses and map sources to output channels.
  - `Multitrack Mixdown` · `Stems` · `Mixdown Options` · `Media Encoder`
- **[Session templates and portable SESX archives](./session-archives/SKILL.md)**
  - Reuse mixer layouts and package source media with a session for transfer or later edits.
  - `Session as Template` · `Save All` · `Save Copies of Associated Files`
- **[Premiere clip and sequence round-trips](./premiere-roundtrip/SKILL.md)**
  - Send one rendered clip or an editable sequence to Audition and return a mix or aligned stems.
  - `Premiere` · `Edit in Adobe Audition` · `Dynamic Link` · `Stems`
- **[OMF handles, FCP XML and AAF interchange](./interchange/SKILL.md)**
  - Package timeline edits and source media with a format supported by the receiving application.
  - `OMF` · `FCP XML` · `AAF` · `Handles`
