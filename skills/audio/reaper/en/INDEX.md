# REAPER Skills Index (English)

Record and comp takes, edit audio and MIDI, route multichannel FX and render mixes or stems.

## Recording

- **[Universal tracks, media and buses](./universal-tracks/SKILL.md)**
  - Use the same track for file playback, instrument input, video or a return.
  - `Track` · `Input` · `FX` · `Routing`
- **[Tempo markers, meter and audio timebases](./tempo-timebase/SKILL.md)**
  - Choose what stays fixed when beats move against elapsed time.
  - `Timebase` · `Tempo map` · `Time signature` · `BPM`
- **[Record input, monitor and print track output](./input-monitoring/SKILL.md)**
  - Separate the signal committed to disk from what passes through the monitor path.
  - `Record` · `Monitor` · `Input FX` · `Output`
- **[Auto punch by time selection or item](./punch-recording/SKILL.md)**
  - Set independent playback and recording boundaries and recover extra material at the edges.
  - `Auto punch` · `Loop` · `Record mode`
- **[Active takes and split-based comping](./takes/SKILL.md)**
  - Switch performances independently on each split and retain alternatives in the same item.
  - `Takes` · `Crop` · `Split` · `Comp`
- **[Fixed track lanes and layered playback](./fixed-lanes/SKILL.md)**
  - Record separate passes without splitting earlier items and choose which lanes sound together.
  - `Fixed item lanes` · `Layers` · `Recording`
- **[Swipe comping and synchronized areas](./swipe-comping/SKILL.md)**
  - Assemble a comp lane from source ranges, adjust joins and handle edits that lose sync.
  - `Comping` · `Comp areas` · `Fixed lanes`

## Routing

- **[Folder boundaries and parent sends](./folder-tracks/SKILL.md)**
  - Define a submix by track order and trace its path through nested parents.
  - `Folder` · `Parent send` · `Master`
- **[Drag sends and choose the signal tap](./sends-receives/SKILL.md)**
  - Predict whether insert processing, fader rides and pan reach a destination.
  - `Sends` · `Receives` · `Pre-Fader` · `Post-Fader`
- **[Routing Matrix and hardware outputs](./routing-matrix/SKILL.md)**
  - Read track intersections and route an independent cue mix to an interface pair.
  - `Routing Matrix` · `Hardware Outputs` · `Cue mix`
- **[Track Wiring Diagram and send handles](./track-wiring/SKILL.md)**
  - Trace connections through inserts and create sends from three points on a track box.
  - `Track Wiring Diagram` · `FX` · `Routing`
- **[Multichannel tracks and plug-in pins](./pin-connector/SKILL.md)**
  - Keep a dry stereo pair intact while writing processed output to a second pair.
  - `Plugin pin connector` · `Track channels` · `Parallel`
- **[ReaComp sidechain on channels 3/4](./sidechain/SKILL.md)**
  - Feed a detector from another track while compressing only the program pair.
  - `ReaComp` · `Sidechain` · `Auxiliary` · `Detector`
- **[Track groups and VCA Lead/Follow](./track-groups/SKILL.md)**
  - Link controls or apply an automated gain offset while retaining individual fader settings.
  - `VCA Lead` · `VCA Follow` · `Track Grouping Matrix`

## Editing

- **[Item bounds, slip editing and playback rate](./item-properties/SKILL.md)**
  - Change the audible source range independently of the item’s timeline position.
  - `F2` · `Start in source` · `Slip editing` · `Loop source`
- **[Grid snapping and item snap offsets](./snap-offset/SKILL.md)**
  - Align an internal transient to the grid without trimming away its lead-in.
  - `Snap` · `Grid` · `Snap offset`
- **[Ripple scope and timeline continuity](./ripple-editing/SKILL.md)**
  - Close gaps locally or shift the arrangement together with its markers and tempo changes.
  - `Ripple editing` · `Tempo map` · `Markers`
- **[Razor areas for media and envelopes](./razor-edits/SKILL.md)**
  - Move, copy or stretch bounded material across tracks without splitting first.
  - `Razor edits` · `Area selection` · `Envelopes` · `Stretch`
- **[Track edit groups and matching item boundaries](./track-edit-groups/SKILL.md)**
  - Propagate razor areas across linked tracks and limit which items follow an edge edit.
  - `Media/Razor Edit` · `Track Group Manager` · `Grouping`
- **[Auto-crossfade and the Crossfade Editor](./crossfades/SKILL.md)**
  - Shape both sides of an overlap and audition its center and duration.
  - `Auto-crossfade` · `Crossfade Editor` · `Fades`
- **[Stretch markers and local rate changes](./stretch-markers/SKILL.md)**
  - Move an attack between anchors and decide where the compensating stretch falls.
  - `Stretch markers` · `Playback rate` · `Transient`
- **[Dynamic Split at transients or gate crossings](./dynamic-split/SKILL.md)**
  - Preview slice points, preserve attacks and remove only sustained quiet intervals.
  - `Dynamic split` · `Transients` · `Gate` · `Hysteresis`
- **[Take FX and item-local envelopes](./take-fx/SKILL.md)**
  - Process one take, draw pitch or gain corrections and carry them with the item.
  - `Take FX` · `Take envelopes` · `Pitch` · `Mute`
- **[Spectral peaks and time-limited frequency edits](./spectral-edits/SKILL.md)**
  - Find a narrow band on the spectrogram and attenuate it only during a selected interval.
  - `Spectral peaks` · `Spectrogram` · `Spectral edits` · `FFT`

## MIDI

- **[Piano roll, note length and key snap](./midi-editor/SKILL.md)**
  - Control pitch constraints and rhythmic placement independently in the MIDI editor.
  - `Piano roll` · `Key snap` · `Grid` · `MIDI editor`
- **[Multi-item MIDI visibility and editability](./multi-item-midi/SKILL.md)**
  - Overlay reference notes, unlock several parts for editing and choose where new events land.
  - `MIDI Editor` · `Track list` · `Active item` · `Event filter`
- **[Velocity bars and continuous controller curves](./cc-velocity/SKILL.md)**
  - Edit note attacks separately from expression, sustain and pitch bend messages.
  - `Velocity` · `CC lanes` · `Pitch bend` · `Bézier`
- **[Quantize strength and humanize bias](./quantize-humanize/SKILL.md)**
  - Correct note starts or ends, then vary timing and velocity independently.
  - `Quantize` · `Humanize` · `Strength` · `Swing`
- **[MIDI overdub, replace, touch and latch](./midi-recording/SKILL.md)**
  - Choose which old notes survive recording gaps and the first incoming note.
  - `MIDI overdub` · `Replace` · `Touch` · `Latch`
- **[Step recording with MIDI or function keys](./step-input/SKILL.md)**
  - Enter pitches at the edit cursor and control the increment without real-time recording.
  - `Step input` · `F1-F12` · `Note length`
- **[Item groups and pooled MIDI sources](./pooled-midi/SKILL.md)**
  - Link arrange edits with groups and propagate note changes through pooled copies.
  - `Pooled MIDI` · `Item grouping` · `Unpool`
- **[MIDI bus filtering and JSFX remapping](./midi-routing/SKILL.md)**
  - Filter events by source channel, remap their destination and target a specific instrument.
  - `MIDI buses` · `Channels` · `JSFX` · `MIDI routing`
- **[Multi-output instruments and MIDI feeds](./multi-output-instruments/SKILL.md)**
  - Build separate returns for instrument output pairs and address parts by MIDI channel.
  - `VSTi` · `Multichannel` · `Outputs` · `MIDI`

## Automation

- **[Track envelopes before and after FX](./track-envelopes/SKILL.md)**
  - Set the gain entering a processor separately from the level reaching the mix.
  - `Volume (Pre-FX)` · `Trim Volume` · `Envelope points`
- **[Automation modes and fader release](./automation-modes/SKILL.md)**
  - Determine when an armed envelope starts writing and what survives after release.
  - `Trim/Read` · `Touch` · `Latch` · `Write`
- **[Latch Preview and bounded writes](./latch-preview/SKILL.md)**
  - Audition several parameter changes together and commit only touched controls over a range.
  - `Latch Preview` · `Time selection` · `Automation`
- **[Automation item loops, pools and LFO shapes](./automation-items/SKILL.md)**
  - Repeat envelope patterns and vary their depth without redrawing points.
  - `Automation items` · `Pool` · `LFO` · `Amplitude`
- **[Audio-driven parameter modulation](./audio-modulation/SKILL.md)**
  - Map a sidechain’s level range to a plug-in control and smooth the response.
  - `Parameter modulation` · `Audio control signal` · `Sidechain`
- **[LFO, MIDI and FX parameter links](./parameter-links/SKILL.md)**
  - Scale or invert another control, follow a MIDI CC or synchronize a repeating modulation.
  - `Parameter Modulation/Link` · `LFO` · `MIDI CC` · `Scale`

## FX

- **[FX Browser folders and reusable chains](./fx-browser/SKILL.md)**
  - Filter the plug-in list, save dynamic searches and recall ordered processors with settings.
  - `FX Browser` · `Smart folder` · `FX chains` · `RfxChain`
- **[Parallel FX rows and summed outputs](./parallel-fx/SKILL.md)**
  - Split a chain at adjacent plug-ins and control the level entering the next serial stage.
  - `Parallel FX` · `Merge MIDI` · `Wet` · `Gain`
- **[FX Containers, nested chains and wet mix](./fx-containers/SKILL.md)**
  - Treat a serial or parallel network as one effect and expose selected internal controls.
  - `Container` · `Parallel FX` · `Wet` · `Parameter mapping`
- **[Chain and FX instance oversampling](./oversampling/SKILL.md)**
  - Raise processing rates for nonlinear FX and predict the effective rate when two settings overlap.
  - `Oversampling` · `FX instance` · `Chain` · `Sample rate`
- **[Freeze, render stems or apply FX to items](./freeze-render/SKILL.md)**
  - Choose between reversible track processing, a separate stem and a printed take.
  - `Freeze` · `Stem render` · `Apply FX` · `Take`
- **[Performance Meter, buffering and anticipative FX](./performance-meter/SKILL.md)**
  - Compare real-time block deadlines with track CPU cost and plug-in delay compensation.
  - `Performance Meter` · `RT CPU` · `PDC` · `Buffering`
- **[Monitoring FX and the master render path](./monitoring-fx/SKILL.md)**
  - Keep headphone correction and monitoring analysis outside the exported master.
  - `Monitoring FX` · `Master` · `Input FX`

## Workspace

- **[Action List sections and shortcut scope](./action-list/SKILL.md)**
  - Find commands by name or binding and decide which window receives a shortcut.
  - `Action List` · `Section` · `Shortcuts` · `Global`
- **[Custom actions and SWS Cycle Actions](./custom-actions/SKILL.md)**
  - Run an ordered sequence per invocation or advance to a different step on each press.
  - `Custom actions` · `Cycle Actions` · `SWS` · `Undo`
- **[Mouse Modifier contexts and gestures](./mouse-modifiers/SKILL.md)**
  - Change one hit zone and gesture while keeping adjacent item and arrange behaviors intact.
  - `Mouse Modifiers` · `Context` · `Drag` · `Mousemap`
- **[Track Views and Windows screensets](./screensets/SKILL.md)**
  - Recall project-specific track visibility separately from reusable window arrangements.
  - `Screensets` · `Track Views` · `Windows` · `Track Manager`
- **[Media Explorer preview, databases and sampler insertion](./media-explorer/SKILL.md)**
  - Search across folders, audition loops at project tempo and send a selection to the sampler.
  - `Media Explorer` · `Tempo match` · `Database` · `ReaSamplOmatic5000`
- **[Track and project template scope](./templates/SKILL.md)**
  - Reuse connected tracks in an open session or initialize a new project with saved settings.
  - `Track templates` · `Project templates` · `Routing`
- **[Subprojects and rendered audio proxies](./subprojects/SKILL.md)**
  - Edit a nested RPP in its own tab and control the rendered range heard in the parent.
  - `Subprojects` · `RPP` · `Proxy` · `Project tabs`

## Delivery

- **[Markers, regions and moving contents](./markers-regions/SKILL.md)**
  - Name points and spans, then move a region with or without its arrangement.
  - `Markers` · `Regions` · `Region/Marker Manager`
- **[Render sources, master processing and bounds](./render-sources/SKILL.md)**
  - Choose the signal path and decide whether tracks, items or edit areas define the files.
  - `Render to File` · `Stems` · `Bounds` · `Razor edit areas`
- **[Region Render Matrix and filename wildcards](./region-render-matrix/SKILL.md)**
  - Select track and region intersections and generate distinct output names for each.
  - `Region Render Matrix` · `Wildcards` · `Stems`
- **[Dry run render and loudness statistics](./dry-run/SKILL.md)**
  - Inspect integrated loudness, short peaks and dynamic range without writing audio.
  - `Dry run` · `LUFS-I` · `True peak` · `LRA`
- **[LUFS-I normalization and true-peak limiting](./loudness-normalization/SKILL.md)**
  - Calculate gain from a loudness target and control peaks across separate or related files.
  - `Normalize` · `LUFS-I` · `True peak` · `Brickwall limit`
- **[Queued renders and project snapshots](./render-queue/SKILL.md)**
  - Queue several output configurations and replace stale jobs after project edits.
  - `Render queue` · `Presets` · `Snapshot`
- **[Batch File/Item Converter and channel formats](./batch-converter/SKILL.md)**
  - Convert mixed source files or selected items with a shared naming, FX and resampling setup.
  - `Batch File/Item Converter` · `Sample rate` · `Channels` · `FX`
- **[Project Bay references and directory cleanup](./project-bay/SKILL.md)**
  - Distinguish timeline instances, retained sources and files outside the current project’s references.
  - `Project Bay` · `Source Media` · `Retain` · `Clean directory`
- **[Consolidate tracks for time-aligned interchange](./consolidate-tracks/SKILL.md)**
  - Create aligned audio files from fragmented edits while leaving track mix processing out.
  - `Consolidate/Export tracks` · `WAV` · `Time selection`
