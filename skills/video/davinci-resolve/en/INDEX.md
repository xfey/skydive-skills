# DaVinci Resolve Skills Index (English)

Edit and grade video, composite effects in Fusion and mix sound in Fairlight.

## Media

- **[Clone Tool destinations and checksum verification](./clone-tool-checksums/SKILL.md)**
  - Copy a source folder to multiple volumes and verify each copy with a destination report.
  - `Clone Tool` · `Media Storage` · `checksum` · `SHA 256`
- **[Smart Bin rules and keyword metadata](./smart-bin-keywords/SKILL.md)**
  - Batch-tag clips and build live filters with nested All and Any conditions.
  - `Media Pool` · `Keywords` · `Smart Bins` · `metadata`
- **[Scene Cut Detection threshold and cut list pruning](./scene-cut-detection/SKILL.md)**
  - Split flattened media by confidence peaks and correct false or missed edits before import.
  - `Scene Cut Detection` · `Media Storage` · `Prune` · `Detect Scene Cuts`
- **[Auto Sync Audio and mono channel mapping](./dual-system-sync/SKILL.md)**
  - Sync by waveform or timecode, retain embedded audio and map a linked recorder channel to mono.
  - `dual system` · `waveform sync` · `channel mapping` · `mono`
- **[Proxy Media, Smart Render Cache and original-media delivery](./proxy-smart-cache/SKILL.md)**
  - Decode lighter media while editing, cache heavy grades and return to camera originals for finishing.
  - `Proxy Media` · `Smart Cache` · `DNxHR` · `playback`
- **[Relink Selected Clips, Change Source Folder and Conform Lock](./relink-source-folders/SKILL.md)**
  - Remap an unchanged folder tree, search for moved sources or correct a single mismatched timeline event.
  - `Relink` · `offline media` · `Change Source Folder` · `Conform Lock`
- **[Media Management copy, transcode and trim handles](./media-management-trim/SKILL.md)**
  - Consolidate timeline sources, preserve extra frames and decide whether the timeline relinks to the copies.
  - `Media Management` · `Transcode` · `handles` · `consolidation`
- **[Live Save, Project Backups and timeline recovery](./project-timeline-backups/SKILL.md)**
  - Set snapshot retention and restore an earlier project, an individual timeline or a deleted timeline.
  - `Live Save` · `Project Backups` · `Timeline Backups` · `Project Manager`
- **[Project Archive media options and .dra restoration](./project-archive-dra/SKILL.md)**
  - Choose original or proxy media for a portable archive and restore a project that references the archive folder.
  - `Project Manager` · `.dra` · `.drp` · `Proxy Media`

## Cut & Edit

- **[Cut Source Tape, Smart Insert and Ripple Overwrite](./cut-source-tape-edits/SKILL.md)**
  - Browse a bin continuously and distinguish nearest-cut insertion from duration-changing replacement.
  - `Cut` · `Source Tape` · `Smart Insert` · `Ripple Overwrite`
- **[Cut Sync Bin and timecode-based Source Overwrite](./cut-sync-bin/SKILL.md)**
  - Align camera sources and place synchronized cutaways over a continuous base edit.
  - `Cut` · `Sync Bin` · `Source Overwrite` · `Camera #`
- **[Replace and Fit to Fill edit point alignment](./replace-fit-to-fill/SKILL.md)**
  - Align two playheads at normal speed or retime a marked source range to fit fixed timeline boundaries.
  - `Replace` · `Fit to Fill` · `three-point edit` · `four-point edit`
- **[Trim Edit Mode for roll, slip, slide and split edits](./split-slip-slide-trims/SKILL.md)**
  - Roll an audio seam for J and L cuts, slip source frames or slide a clip by trimming its neighbors.
  - `J-cut` · `L-cut` · `roll` · `slip` · `slide`
- **[Take Selector slip, Ripple Take and Finalize Take](./take-selector/SKILL.md)**
  - Store alternatives at one edit, align their source ranges and choose whether switching takes ripples the timeline.
  - `Take Selector` · `Ripple Take` · `slip` · `alternative takes`
- **[Audio Transcription and text-based timeline editing](./audio-transcription-editing/SKILL.md)**
  - Mark source ranges from words, assemble selections and switch to timeline transcription for synchronized edits.
  - `Studio` · `Audio Transcription` · `Text Based Editing` · `subclip`
- **[Multicam Angle Sync, video-only cuts and angle switching](./multicam-audio-lock/SKILL.md)**
  - Sync angles by sound, hold the best audio and replace camera cuts without splitting the mix.
  - `multicam` · `Angle Sync` · `live cutting` · `sound`
- **[Adjustment Clip coverage and Compound Clip nesting](./adjustment-compound-clips/SKILL.md)**
  - Apply an effect across lower tracks or enclose specific clips in an editable nested timeline.
  - `Adjustment Clip` · `Compound Clip` · `Decompose in Place`
- **[Edit Keyframes panel and Bézier curve timing](./edit-keyframe-curves/SKILL.md)**
  - Filter animated parameters, move grouped diamonds and control acceleration independently of endpoint values.
  - `Keyframes` · `Curve Editor` · `Transform` · `easing`
- **[Paste Attributes and keyframe timing across clip lengths](./paste-attributes-timing/SKILL.md)**
  - Transfer selected Inspector settings and preserve or rescale animation timing on multiple clips.
  - `Paste Attributes` · `Maintain Timing` · `Stretch to Fit` · `Ripple Sequence`
- **[Change Clip Speed, reverse playback and Freeze Frame](./clip-speed-freeze/SKILL.md)**
  - Control constant speed, ripple duration and choose between a whole-clip freeze and a bounded hold.
  - `Change Clip Speed` · `Ripple Sequence` · `Freeze Frame` · `reverse`
- **[Retime Speed and Retime Frame curves with Optical Flow](./retime-speed-ramp/SKILL.md)**
  - Set speed points, read frame-curve slope, ease rate changes with Bézier handles and choose a frame interpolation process.
  - `Retime Speed` · `Bézier` · `Optical Flow` · `speed ramp`
- **[Stabilization motion models and cropping limits](./stabilization-modes/SKILL.md)**
  - Choose a motion model and balance camera smoothing, edge crop and correction strength.
  - `Stabilization` · `Perspective` · `Similarity` · `Translation` · `Camera Lock`

## Color

- **[Resolve Color Management input, timeline and output transforms](./resolve-color-management/SKILL.md)**
  - Assign source color spaces for mixed cameras and control automatic or custom transforms to a delivery space.
  - `RCM` · `DaVinci YRGB Color Managed` · `DWG` · `Input Color Space`
- **[Camera RAW decode overrides and BRAW sidecar metadata](./camera-raw-decode/SKILL.md)**
  - Set project defaults, override white balance and exposure per clip, and distinguish grade data from a portable sidecar.
  - `Camera RAW` · `BRAW` · `Decode Using` · `sidecar`
- **[Dual CST grading from Sony S-Log3 through DWG to Rec.709](./log-cst-node-tree/SKILL.md)**
  - Transform camera Log into DaVinci Wide Gamut, grade there and map the result to Rec.709 Gamma 2.4.
  - `CST` · `S-Log3` · `DaVinci Wide Gamut` · `color management` · `Rec.709`
- **[Custom Curves channel linking and intensity](./custom-curve-channels/SKILL.md)**
  - Shape contrast with anchored points, unlink RGB channels and scale a correction without moving its points.
  - `Custom Curves` · `YRGB` · `contrast` · `Gang`
- **[HDR Color Wheels range boundaries and falloff](./hdr-wheel-zones/SKILL.md)**
  - Position overlapping shadow and highlight ranges in stops and soften their transitions against the input histogram.
  - `HDR` · `Zones` · `Exposure` · `Falloff`
- **[Hue vs Hue, Sat, Lum and Luma vs Sat curves](./hsl-curves/SKILL.md)**
  - Sample a range with three points, rotate hue, reshape saturation or adjust luminance by input color.
  - `Curves` · `Hue vs Hue` · `Hue vs Sat` · `Hue vs Lum` · `Lum vs Sat`
- **[Color Warper hue–saturation web and point locks](./color-warper-web/SKILL.md)**
  - Warp hue by angle and saturation by radius while pinning adjacent color samples.
  - `Color Warper` · `Hue-Saturation` · `Chroma-Luma` · `grid`
- **[ColorSlice center, density and subtractive saturation](./color-slice-density/SKILL.md)**
  - Shift the weighting of seven overlapping hue sectors and separate density changes from hue rotation.
  - `ColorSlice` · `Density` · `Den.Depth` · `Skin`
- **[Film Look Creator color and effects blends](./film-look-creator/SKILL.md)**
  - Separate base film response, color adjustments and spatial effects, then isolate the LUT-compatible portion.
  - `Film Look Creator` · `Studio` · `Grain` · `LUT`
- **[Kodak 2383 D65 print LUT, Cineon transform and Halation](./kodak-2383-halation/SKILL.md)**
  - Feed the D65 print LUT a Cineon signal and tune warm highlight fringes separately in Resolve Studio.
  - `Kodak 2383` · `film looks` · `Cineon` · `halation` · `LUT` · `Studio`

## Nodes & Masks

- **[Parallel Mixer and Layer Mixer input priority](./parallel-layer-mixers/SKILL.md)**
  - Branch from a common RGB input and choose equal blending or ordered compositing for overlapping corrections.
  - `Parallel Node` · `Layer Node` · `Key Output` · `Composite Mode`
- **[Group Pre-Clip, Clip, Group Post-Clip and Timeline grades](./group-scene-grade/SKILL.md)**
  - Separate shared input corrections, local trims and output looks across four node graphs.
  - `Group Pre-Clip` · `Group Post-Clip` · `scene grading` · `stills`
- **[RGB Parade matching, Gallery wipes and Shared Nodes](./shot-match-shared-nodes/SKILL.md)**
  - Match local corrections against a still and control which contrast adjustments stay linked across clips.
  - `shot matching` · `Parade` · `stills` · `Shared Nodes`
- **[HSL Qualifier, skin tone indicator and Outside Node inversion](./skin-tone-outside-node/SKILL.md)**
  - Refine a skin matte, judge hue on the vectorscope and cool the surroundings with the inverse key.
  - `skin tone` · `HSL` · `vectorscope` · `Outside Node` · `qualifier`
- **[Power Window softness and Tracker Clip versus Frame modes](./tracked-window-relight/SKILL.md)**
  - Set window falloff, constrain tracked motion and keyframe local drift repairs without shifting the whole track.
  - `Power Window` · `Tracker` · `relighting` · `keyframes`
- **[AI Magic Mask 2 tracking and Alpha Output wiring](./magic-mask-title/SKILL.md)**
  - Track a selection in Studio, refine individual frames and route the key separately from RGB for timeline compositing.
  - `Magic Mask 2` · `Alpha Output` · `Text+` · `occlusion` · `Studio`
- **[Key Mixer matte union, subtraction and intersection](./key-mixer-mattes/SKILL.md)**
  - Combine independent blue key outputs and use the result to restrict a single RGB correction.
  - `Key Mixer` · `Key Input` · `Qualifier` · `Matte` · `Invert`
- **[Color keyframes for dynamic and static exposure trims](./dynamic-exposure-trim/SKILL.md)**
  - Animate only one corrector and use a waveform reference to hold exposure through a light change.
  - `dynamic keyframes` · `exposure` · `waveform` · `Color`
- **[Motion Effects temporal and spatial noise reduction](./temporal-spatial-denoise/SKILL.md)**
  - Separate color speckles from luma grain and inspect removed detail with Highlight Difference in Studio.
  - `temporal NR` · `spatial NR` · `chroma noise` · `Studio`

## Fusion

- **[Fusion MediaIn, Merge apply modes and MediaOut](./fusion-merge-pipeline/SKILL.md)**
  - Wire background, foreground and mask inputs and distinguish alpha compositing from RGB blend math.
  - `Fusion` · `MediaIn` · `Merge` · `MediaOut` · `Apply Mode`
- **[Fusion Polygon masks and Paint Mode operations](./fusion-polygon-masks/SKILL.md)**
  - Chain masks, subtract holes and intersect soft selections before applying an effect.
  - `Polygon` · `Effect Mask` · `Paint Mode` · `Subtract` · `Multiply`
- **[Fusion Spline Editor tangents and independent handles](./fusion-spline-handles/SKILL.md)**
  - Isolate animated channels, reshape Bézier tangents and separate incoming from outgoing motion.
  - `Spline` · `Bézier` · `Smooth` · `Independent Handles`
- **[Text+ Follower character delay and animation order](./text-plus-follower/SKILL.md)**
  - Sequence a single set of text keyframes across characters with fixed spacing or a fixed overall delay.
  - `Text+` · `Follower` · `Modifiers` · `Delay Type`
- **[Text 3D extrusion, lighting and Renderer 3D output](./extruded-title-lighting/SKILL.md)**
  - Build a camera and light rig around Text 3D and render it over live video in Fusion.
  - `Fusion` · `Text 3D` · `lighting` · `Renderer 3D`
- **[Fusion Tracker pattern search and Match Move](./fusion-point-tracker/SKILL.md)**
  - Size pattern and search regions, choose one or two tracking points and apply motion to a foreground or background.
  - `Tracker` · `Match Move` · `Adaptive Mode` · `Stabilize`
- **[Planar Tracker perspective solve, occlusion mask and Corner Pin](./planar-screen-replacement/SKILL.md)**
  - Track rigid texture, exclude occlusions from analysis and pin a second image to four independent corners in Fusion.
  - `Fusion` · `Planar Tracker` · `Corner Pin` · `screen replacement`
- **[Planar Tracker Steady, Paint Clone and inverse motion](./steady-clone-paint/SKILL.md)**
  - Steady a textured plane, clone neighboring pixels and invert the tracked transform to restore motion.
  - `Fusion` · `Paint` · `Clone` · `Planar Tracker` · `cleanup`
- **[Delta Keyer thresholds, Garbage Matte and Solid Matte](./delta-keyer-hair/SKILL.md)**
  - Clean uneven green screen edges with separate garbage and solid mattes while keeping soft alpha detail.
  - `Fusion` · `Delta Keyer` · `green screen` · `garbage matte` · `hair`

## Fairlight

- **[Fairlight input patching, record arming and monitoring](./fairlight-input-patching/SKILL.md)**
  - Map physical inputs to track channels and control what is heard while armed, playing or recording.
  - `Patch Input/Output` · `Track Input` · `Record Arm` · `Input Monitor Style`
- **[Fairlight ADR cue lists, guide routing and layered takes](./adr-cues-recording/SKILL.md)**
  - Define cue boundaries, route a recording input and countdown, then record and audition alternate takes.
  - `ADR` · `Record Source` · `Guide Track` · `cue` · `takes`
- **[Elastic Wave pitch-preserving audio retiming](./elastic-wave-retiming/SKILL.md)**
  - Anchor audio at two boundaries and shift a transient between them while maintaining pitch.
  - `Elastic Wave` · `time points` · `Voice` · `General Purpose`
- **[Voice Isolation and Dialogue Leveler controls](./voice-isolation-leveler/SKILL.md)**
  - Separate speech from background sounds and balance loud and quiet phrases at clip or track level.
  - `Voice Isolation` · `Dialogue Leveler` · `Fairlight` · `dialogue`
- **[Fairlight channel EQ and narrow-band De-Esser](./dialogue-eq-de-ess/SKILL.md)**
  - Sweep a narrow EQ band for room resonance and target sharp S sounds with Fairlight FX De-Esser.
  - `Fairlight` · `dialogue EQ` · `De-Esser` · `resonance`
- **[Fairlight sidechain ducking and −14 LUFS integrated loudness](./voice-sidechain-ducking/SKILL.md)**
  - Learn room noise, drive music compression from dialogue and measure the complete mix in Fairlight.
  - `Fairlight` · `sidechain` · `noise reduction` · `LUFS` · `ducking`
- **[FlexBus routing for full mix and M&E stereo outputs](./fairlight-mix-minus/SKILL.md)**
  - Route dialogue around a music-and-effects bus and map both stereo versions into one master.
  - `Fairlight` · `FlexBus` · `M&E` · `mix minus` · `multitrack export`
- **[Fairlight automation Write, Trim, Snap and Latch](./fairlight-mix-automation/SKILL.md)**
  - Choose absolute or relative recording and control the fader response on release and transport stop.
  - `Fairlight` · `automation` · `Snap` · `Latch` · `fader`
- **[Clip normalization and Deliver loudness optimization](./audio-normalization/SKILL.md)**
  - Preserve relative clip balance or set separate gains and choose how deliverables meet loudness and peak thresholds.
  - `Normalize Audio Levels` · `True Peak` · `LUFS` · `Audio Normalization`

## Deliver

- **[Video and Full data levels versus color space tags](./data-levels-tags/SKILL.md)**
  - Distinguish source interpretation, monitoring range, encoded levels and color metadata to diagnose contrast shifts.
  - `Data Levels` · `Video` · `Full` · `Gamma Tag` · `Deliver`
- **[Individual Clips export with frame handles and unique filenames](./individual-clip-handles/SKILL.md)**
  - Render repeated uses of one source as distinct files with extra frames for editorial revisions.
  - `Individual Clips` · `frame handles` · `dailies` · `DNxHR` · `filenames`
- **[Export Alpha in QuickTime with Straight or Premultiplied RGB](./alpha-graphics-master/SKILL.md)**
  - Preserve translucent edges in a single-clip export and diagnose straight versus premultiplied alpha fringes.
  - `alpha` · `DNxHR 444` · `ProRes 4444` · `transparency` · `Deliver`
- **[Subtitle Settings for separate SRT files and burn-in](./bilingual-subtitle-delivery/SKILL.md)**
  - Export separate subtitle tracks with a clean master and burn only the chosen language into a review file.
  - `subtitles` · `SRT` · `bilingual` · `burn-in` · `render queue`
- **[XML and AAF conform and round-trip presets](./xml-aaf-roundtrip/SKILL.md)**
  - Conform an interchange timeline against referenced or preloaded media and generate return files for picture or sound.
  - `XML` · `AAF` · `conform` · `Premiere` · `Avid` · `Pro Tools`
