# Audacity Skills Index (English)

Record multitrack audio, edit clips and spectra, mix with real-time effects and automate file exports.

## Recording

- **[Track rate, resampling and project rate](./sample-rates/SKILL.md)**
  - Correct a misdeclared sample clock or convert a track’s sample count while preserving pitch and duration.
  - `Rate` · `Resample` · `Project Sample Rate`
- **[Recording meters, headroom and dropout labels](./recording-meter/SKILL.md)**
  - Monitor input before capture and distinguish overloaded samples from missing audio blocks.
  - `Recording Meter` · `Enable Silent Monitoring` · `Detect dropouts`
- **[System audio and loopback routing](./system-audio/SKILL.md)**
  - Route desktop output into Audacity through WASAPI, a Core Audio virtual device or a Linux monitor source.
  - `Core Audio` · `Windows WASAPI` · `PipeWire` · `PulseAudio`
- **[Overdub monitoring and latency compensation](./overdub-latency/SKILL.md)**
  - Measure the offset between a reference click and a recorded return and correct new overdubs.
  - `Latency compensation` · `Audible input monitoring` · `Buffer length`
- **[Sound activation and Timer Record](./record-triggers/SKILL.md)**
  - Limit capture by input level, clock time or both and schedule automatic output.
  - `Sound Activated Recording` · `Timer Record` · `Set sound activation level`
- **[Punch and Roll recording at a splice](./punch-roll/SKILL.md)**
  - Audition the lead-in, replace the tail of a take and smooth the splice with a short crossfade.
  - `Punch and Roll Record` · `Pre-roll` · `Crossfade`

## Clip Editing

- **[Standard and Full shortcut sets](./shortcuts/SKILL.md)**
  - Search command bindings, switch presets and preserve custom assignments in XML.
  - `Shortcuts` · `Standard` · `Full`
- **[Scrubbing and seeking by pointer](./scrub-seek/SKILL.md)**
  - Scan forward or backward continuously or skip between short excerpts to locate a transition.
  - `Scrub Ruler` · `Scrub` · `Seek`
- **[Selection times and snap grids](./selection-snap/SKILL.md)**
  - Enter exact endpoints, center a duration or snap clip edges to a time grid.
  - `Selection Toolbar` · `Snapping Toolbar` · `Snap`
- **[Loop regions and independent selections](./loop-region/SKILL.md)**
  - Set a repeat range from the waveform and move its boundaries without disturbing the edit selection.
  - `Looping` · `Set Loop to Selection` · `Clear Loop`
- **[Smart Clips and recoverable cut lines](./smart-clips/SKILL.md)**
  - Recover hidden edges, shift several clips together or reopen a saved cut.
  - `Audio Clips` · `Trim Audio` · `Enable cut lines`
- **[Splits, gaps and joins across clips](./split-join/SKILL.md)**
  - Separate clip boundaries, lift audio to another track or close a gap with rendered silence.
  - `Split` · `Split New` · `Join` · `Cut and leave gap` · `Delete and leave gap`
- **[Zero crossings at edit boundaries](./zero-crossings/SKILL.md)**
  - Align a cursor or both selection edges with low-amplitude rising crossings to reduce clicks.
  - `At Zero Crossings` · `Waveform` · `Split`
- **[Adjustable fades and clip or track crossfades](./crossfades/SKILL.md)**
  - Set fade endpoints and curvature, join adjacent clips or blend an overlap between tracks.
  - `Adjustable Fade` · `Crossfade Clips` · `Crossfade Tracks`
- **[Beats, measures and editable clip stretching](./beats-stretch/SKILL.md)**
  - Align clip length to the musical grid and change pitch independently of speed.
  - `Beats and Measures` · `Pitch and Speed` · `Time Signature Toolbar` · `Pitch Shift`
- **[Pitch, tempo, speed and progressive stretching](./pitch-tempo/SKILL.md)**
  - Choose independent or coupled pitch and duration changes, a continuous ramp or extreme time expansion.
  - `Change Pitch` · `Change Tempo` · `Change Speed and Pitch` · `Sliding Stretch` · `Paulstretch`
- **[Stereo splits, panning and channel pairing](./stereo-channels/SKILL.md)**
  - Choose hard-panned or centered splits and rebuild a stereo track in the intended channel order.
  - `Split Stereo Track` · `Split Stereo to Mono` · `Make Stereo Track`

## Labels & Sync

- **[Point labels, regions and text interchange](./labels/SKILL.md)**
  - Place markers while stopped or playing, adjust their bounds and exchange label timings as text.
  - `Label Track` · `Label Editor` · `Export Labels` · `TXT`
- **[Labeled Audio edits across disjoint regions](./labeled-audio/SKILL.md)**
  - Cut, copy or split the audio enclosed by several labels while excluding intervening gaps.
  - `Labeled Audio` · `Label Track` · `Split`
- **[Sync-Lock groups and label boundaries](./sync-lock/SKILL.md)**
  - Keep audio and labels aligned through duration changes while leaving other groups independent.
  - `Sync-Lock Tracks` · `Label Track` · `Tracks`
- **[Beat detection and regular interval labels](./beat-labels/SKILL.md)**
  - Compare transient-based markers with a fixed count or spacing of numbered point and region labels.
  - `Beat Finder` · `Regular Interval Labels` · `Label Interval`
- **[Label Sounds and legacy silence detection](./label-sounds/SKILL.md)**
  - Detect pauses, bracket sounds or mark gaps using threshold and duration limits.
  - `Label Sounds` · `Minimum silence duration` · `Label type`
- **[Truncate Silence and proportional pause compression](./truncate-silence/SKILL.md)**
  - Shorten detected pauses to a fixed limit or preserve a fraction of the excess across synchronized tracks.
  - `Truncate Silence` · `Truncate Detected Silence` · `Compress Excess Silence`

## Spectral Analysis

- **[Multi-view layout and linked selections](./multi-view/SKILL.md)**
  - Stack waveform and spectrogram views of one track, swap their order and retain frequency bounds while moving in time.
  - `Multi-view` · `Spectrogram` · `Waveform`
- **[Spectrogram resolution, scale and contrast](./spectrogram/SKILL.md)**
  - Trade time detail for frequency separation and tune the visibility of quiet components.
  - `Spectrogram Settings` · `Window size` · `Reassignment` · `Pitch (EAC)`
- **[Plot Spectrum and FFT resolution](./plot-spectrum/SKILL.md)**
  - Read tonal peaks, choose the FFT length and compare spectra from different selections.
  - `Plot Spectrum` · `FFT` · `Spectrum`
- **[Spectral selection, notches and shelves](./spectral-edit/SKILL.md)**
  - Bound a time-frequency region and choose a filter by the number and position of frequency limits.
  - `Spectral Selection` · `Spectral Delete` · `Spectral Edit Multi Tool` · `Spectral Edit Parametric EQ` · `Spectral Edit Shelves`
- **[Foreground and background RMS contrast](./contrast/SKILL.md)**
  - Compare representative selections with the 20 dB background-audio criterion in WCAG 1.4.7.
  - `Contrast` · `RMS` · `WCAG 1.4.7`

## Audio Repair

- **[Noise Reduction profile and residue preview](./noise-reduction/SKILL.md)**
  - Sample stationary noise, tune attenuation and preview the audio that would be removed.
  - `Noise Reduction` · `Get Noise Profile` · `Residue`
- **[Noise Gate threshold and timing](./noise-gate/SKILL.md)**
  - Set the closing level, attenuation, hold time and stereo linkage for gaps between sounds.
  - `Noise Gate` · `Analyze Noise Level` · `Stereo Linking`
- **[Click Removal, sample Repair and Clip Fix](./click-repair/SKILL.md)**
  - Distinguish scattered spikes, a short damaged interval and flattened peaks by waveform shape.
  - `Click Removal` · `Repair` · `Clip Fix`
- **[Multi-Tool switching and sample drawing](./sample-drawing/SKILL.md)**
  - Switch by pointer position and redraw spikes at sample resolution with modifier keys.
  - `Draw Tool` · `Multi-Tool` · `Waveform`
- **[Optional vocal reduction and center isolation](./vocal-isolation/SKILL.md)**
  - Use the downloadable Nyquist effect to separate shared stereo content within a frequency band.
  - `Vocal Reduction and Isolation` · `Nyquist Plugin Installer` · `Stereo`

## Mixing & Effects

- **[Real-time stacks, master effects and rendering](./realtime-effects/SKILL.md)**
  - Route track processing into the master mix, bypass stages and choose when to write effects to audio.
  - `Realtime Effects` · `Master Effects` · `VST3` · `AU` · `LV2`
- **[Envelope gain and control points](./envelope/SKILL.md)**
  - Shape reversible level ramps, isolate a dip and render volume automation into samples.
  - `Envelope Tool` · `Gain` · `Mix and Render`
- **[Auto Duck track order and fade timing](./auto-duck/SKILL.md)**
  - Use an unselected lower track to attenuate selected tracks above it and bridge short pauses.
  - `Auto Duck` · `Duck amount` · `Maximum pause`
- **[Filter Curve EQ, speech rolloff and Graphic EQ](./equalizers/SKILL.md)**
  - Shape a custom response with movable points, recall speech rolloff or adjust fixed bands.
  - `Filter Curve EQ` · `Graphic EQ` · `Low rolloff for speech` · `High-Pass Filter`
- **[Compressor curve, timing and legacy mode](./compressor/SKILL.md)**
  - Set the modern compressor’s transfer curve and transient response or reproduce the older peak-based behavior.
  - `Compressor` · `Ratio` · `Lookahead (ms)` · `Legacy Compressor`
- **[Limiter threshold and make-up target](./limiter/SKILL.md)**
  - Separate the onset of limiting from the output ceiling and tune peak smoothing.
  - `Limiter` · `Make-up target (dB)` · `Legacy Limiter`
- **[Delay spacing, level and pitch per repeat](./delay/SKILL.md)**
  - Space echoes evenly or progressively and calculate their level, pitch and total tail length.
  - `Delay` · `Delay type` · `Number of echoes`
- **[Reverb tails and a wet-only return](./reverb/SKILL.md)**
  - Control room decay, preserve the dry attack and mix a separate reverb track.
  - `Reverb` · `Wet Only` · `Pre-delay (ms)`
- **[LUFS, RMS, peak normalization and Amplify](./level-targets/SKILL.md)**
  - Choose a loudness, average energy, peak ceiling or common gain change for selected audio.
  - `Loudness Normalization` · `Normalize` · `Amplify` · `RMS` · `LUFS`
- **[Mix and Render with float headroom](./mix-render/SKILL.md)**
  - Print track settings into a mix, retain editable originals and manage peaks before integer export.
  - `Mix and Render` · `Mix and Render to New Track` · `32-bit float`

## Macros & Export

- **[AUP3 backups, undo history and compaction](./project-storage/SKILL.md)**
  - Distinguish saving under a new name from making a backup and reclaim the storage held by undo data.
  - `AUP3` · `Backup Project` · `History` · `Compacting project`
- **[Plugin Manager and Nyquist Prompt](./nyquist-plugins/SKILL.md)**
  - Rescan effect modules, enable a Nyquist extension or run a one-off selection processor.
  - `Plugin Manager` · `Nyquist Prompt` · `Nyquist Plugin Installer`
- **[Macro Manager and batch file processing](./batch-macros/SKILL.md)**
  - Build an ordered effects chain, save its parameters and export successive folders of source files.
  - `Macro Manager` · `Apply macro to files` · `Macro output`
- **[FFmpeg library detection and format support](./ffmpeg/SKILL.md)**
  - Connect a compatible shared library to import additional media streams and export supported codecs.
  - `FFmpeg Library Version` · `Import` · `Export Audio`
- **[Export Audio, sample rate and metadata](./export-audio/SKILL.md)**
  - Choose the export range, channel layout, format and tags independently of the editable project.
  - `Export Audio` · `Sample Rate` · `Channels` · `Metadata Editor`
- **[Custom channel mapping for multichannel export](./channel-mapping/SKILL.md)**
  - Route project tracks to specific output slots, duplicate a feed or combine several tracks into one channel.
  - `Custom mapping` · `Channels` · `Export Audio`
- **[Export Multiple by labels or tracks](./export-multiple/SKILL.md)**
  - Map point or region labels to files, export individual tracks and choose a numbering rule.
  - `Multiple Files` · `Labels` · `Tracks` · `Export Audio`
- **[Program loudness and peak-limited delivery](./lufs-delivery/SKILL.md)**
  - Target a specified integrated LUFS level on a rendered mix and account for peaks introduced by the gain change.
  - `LUFS` · `Loudness Normalization` · `Limiter` · `EBU R128`
