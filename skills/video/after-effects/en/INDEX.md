# Adobe After Effects Skills Index (English)

Animate motion graphics, track footage, and composite visual effects with layers, keyframes, and expressions.

## Animation

- **[Precomps and nulls — parenting and reusable sources](./precomp-null-rig/SKILL.md)**
  - Separate nested animation from parent transforms and choose shared or independent precomp sources.
  - `Pre-compose` · `Null Object` · `Parent & Link` · `source replacement` · `nesting` · `pivot`
- **[Continuous rasterization and collapsed transformations](./collapse-vector-pipeline/SKILL.md)**
  - Distinguish the vector and precomp switches, preserve resolution and control nested 3D interactions.
  - `Continuously Rasterize` · `Collapse Transformations` · `Illustrator` · `render order`
- **[Graph Editor easing with Speed and Value Graphs](./graph-editor-easing/SKILL.md)**
  - Set incoming and outgoing velocity, adjust influence handles and diagnose overshoot in the Value Graph.
  - `Graph Editor` · `Easy Ease` · `Keyframe Velocity` · `Speed Graph` · `Value Graph` · `easing`
- **[Path tracing with nulls and tangent orientation](./path-follow-controller/SKILL.md)**
  - Link layer position and rotation to a live path and drive Trim Paths from the same progress control.
  - `Create Nulls From Paths` · `Trace Path` · `orientation` · `progress`
- **[Puppet mesh, deformation and overlap pins](./puppet-arm-overlap/SKILL.md)**
  - Control mesh density, constrain deformation and set which overlapping regions appear in front.
  - `Puppet Position Pin` · `Puppet Overlap Pin` · `mesh` · `character animation`
- **[Motion blur — shutter angle, phase and sampling](./shutter-angle-blur/SKILL.md)**
  - Set the exposure window for transform animation or estimate motion blur from footage pixels.
  - `Motion Blur` · `Shutter Angle` · `Shutter Phase` · `Pixel Motion Blur`
- **[Time Remapping curves and frame interpolation](./time-remap-speed-ramp/SKILL.md)**
  - Map source time to composition time, shape speed changes and choose a frame blending method.
  - `Time Remapping` · `speed ramp` · `Value Graph` · `Pixel Motion` · `Frame Blending`
- **[Posterize Time and nested frame rates](./posterize-motion-cadence/SKILL.md)**
  - Set a layer’s update cadence independently of the composition and its outer transforms.
  - `Posterize Time` · `on twos` · `frame rate` · `stop motion`
- **[Time Displacement with luminance maps](./slit-scan-time-map/SKILL.md)**
  - Map grayscale values to past and future frames and control temporal sampling resolution.
  - `Time Displacement` · `slit scan` · `gradient` · `time map`
- **[Echo timing, decay and compositing order](./echo-motion-trail/SKILL.md)**
  - Sample earlier or later frames and choose how their intensity and stacking order change.
  - `Echo` · `trails` · `Decay` · `precompose`

## Text & Shapes

- **[Range Selector opacity and per-character transitions](./type-range-reveal/SKILL.md)**
  - Animate selection boundaries and switch between stepped and gradual opacity changes.
  - `Range Selector` · `typewriter` · `text animator` · `opacity`
- **[Wiggly Selector range, frequency and correlation](./type-wiggly-accent/SKILL.md)**
  - Intersect selectors to limit random variation and control how independently characters move.
  - `Wiggly Selector` · `Intersect` · `kinetic type` · `correlation`
- **[Expression Selector phase and character indexing](./character-wave-selector/SKILL.md)**
  - Use textIndex and textTotal to distribute animation phases over editable text.
  - `Expression Selector` · `textIndex` · `sine wave` · `kinetic typography`
- **[Per-character 3D transforms and selector offset](./type-3d-flip/SKILL.md)**
  - Set character pivots, rotation and depth, then move the affected range through the text.
  - `Per-character 3D` · `Range Selector` · `Offset` · `rotation`
- **[Text on a path — alignment, margins and direction](./type-path-loop/SKILL.md)**
  - Bind text to a mask path, set character orientation and animate travel with First Margin.
  - `text on path` · `First Margin` · `circular type` · `loop`
- **[Text bounds and shape padding with sourceRectAtTime()](./text-auto-background/SKILL.md)**
  - Use local text bounds to calculate rectangle size and center as the content or alignment changes.
  - `sourceRectAtTime` · `responsive text` · `expressions` · `padding`
- **[Shape strokes — dashes, offset loops and taper](./route-stroke-styling/SKILL.md)**
  - Calculate a seamless dash cycle and adjust stroke width along a shared path.
  - `Dashes` · `Taper` · `Offset` · `stroke width`
- **[Shape layers — Trim Paths and Repeater animation](./radial-trim-paths/SKILL.md)**
  - Control visible path intervals and distribute copies with incremental translation, rotation and scale.
  - `shape layers` · `Trim Paths` · `Repeater` · `copy transforms` · `stroke`
- **[Merge Paths modes and shape operator order](./merge-paths-cutout/SKILL.md)**
  - Combine live paths with Add, Subtract, Intersect or Exclude Intersections before applying fills and strokes.
  - `Merge Paths` · `Subtract` · `boolean` · `shape group`
- **[Shape path interpolation and Bézier vertex matching](./shape-path-morph/SKILL.md)**
  - Control morphs by matching vertex order, path direction and the first vertex of closed paths.
  - `shape morph` · `Bézier path` · `first vertex` · `interpolation`
- **[Stroke effect — mask order and source reveals](./mask-write-on/SKILL.md)**
  - Sequence mask strokes and choose whether the brush paints pixels or reveals source alpha.
  - `Stroke` · `paint style` · `Reveal Original Image` · `mask path`

## Masks & Keying

- **[Mask Path animation and variable feather controls](./variable-mask-feather/SKILL.md)**
  - Transform a closed mask, refine individual vertices and vary edge softness with feather handles.
  - `Mask Feather Tool` · `rotoscoping` · `Mask Path` · `variable feather`
- **[Track Matte sources, Alpha and Luma modes](./shared-track-mattes/SKILL.md)**
  - Route one source to multiple layers, invert individual results and manage soft-edge opacity.
  - `Track Matte` · `Alpha Matte` · `Luma Matte` · `invert` · `transition`
- **[Set Matte, Track Matte and effect order](./set-matte-order/SKILL.md)**
  - Align matte and target layers and choose whether an effect processes the resulting alpha.
  - `Set Matte` · `Track Matte` · `layer space` · `effect order`
- **[Keylight matte refinement and spill suppression](./keylight-green-screen/SKILL.md)**
  - Read Screen Matte, preserve semitransparent edges and separate edge cleanup from color correction.
  - `Keylight` · `green screen` · `Screen Matte` · `Key Cleaner` · `Advanced Spill Suppressor`
- **[Roto Brush 3 segmentation, propagation and edge refinement](./roto-brush-foreground/SKILL.md)**
  - Set the base frame, correct propagation, reduce matte chatter and freeze the segmentation.
  - `Roto Brush 3` · `Refine Edge` · `rotoscoping` · `Reduce Chatter` · `Freeze`
- **[Clone Stamp source time, alignment and stroke duration](./clone-clean-frame/SKILL.md)**
  - Choose a fixed or advancing source frame and limit paint strokes to a time range.
  - `Clone Stamp` · `Lock Source Time` · `Paint` · `clean plate`
- **[Content-Aware Fill methods and reference frames](./remove-object-fill/SKILL.md)**
  - Define a transparent target, limit the fill range and guide object removal with reference frames.
  - `Content-Aware Fill` · `object removal` · `reference frame` · `clean plate`

## Tracking

- **[Point tracking — regions, attach points and motion targets](./point-track-attach/SKILL.md)**
  - Configure one or two trackers and transfer translation, rotation or scale to a target layer.
  - `Track Motion` · `point tracker` · `Attach Point` · `null`
- **[Stabilize Motion with one or two tracking points](./stabilize-motion-lock/SKILL.md)**
  - Apply inverse tracking to the source layer and reframe with the remaining transform controls.
  - `Stabilize Motion` · `anchor point` · `two-point tracking` · `lock-on`
- **[Warp Stabilizer VFX methods and framing](./warp-stabilizer-framing/SKILL.md)**
  - Compare Smooth Motion with No Motion and balance local warping, crop and automatic scaling.
  - `Warp Stabilizer VFX` · `Smooth Motion` · `framing` · `Auto-scale`
- **[Mask tracking for localized effects](./tracked-mosaic/SKILL.md)**
  - Choose a tracking method, correct Mask Path keys and confine Mosaic to the tracked area.
  - `Track Mask` · `Mosaic` · `Mask Path` · `pixelation`
- **[Face Tracking landmarks and layer-space conversion](./face-landmark-attach/SKILL.md)**
  - Select detailed feature tracking and convert animated points to composition coordinates with toComp().
  - `Face Tracking` · `Face Track Points` · `toComp` · `expressions`
- **[Mocha AE planar tracking and Corner Pin export](./mocha-screen-replacement/SKILL.md)**
  - Define the tracking spline and output surface independently and transfer four corner tracks to a layer.
  - `Mocha AE` · `planar tracking` · `planar surface` · `Corner Pin` · `X-Spline`
- **[3D Camera Tracker — solving, plane selection and parenting](./camera-tracked-title/SKILL.md)**
  - Filter tracking points, fit a target plane and align 3D layers to a tracked null.
  - `3D Camera Tracker` · `Track Camera` · `null object` · `parenting` · `match move`

## 3D & Cameras

- **[Layered PSD import and 2.5D parallax compensation](./photo-depth-parallax/SKILL.md)**
  - Calculate scale and position from layer depth and camera zoom to preserve the projected framing.
  - `parallax` · `layered PSD` · `2.5D` · `camera`
- **[Two-node cameras — orbit pivot and dolly distance](./camera-orbit-rig/SKILL.md)**
  - Align a 3D null with the point of interest to separate orbit angle from camera distance.
  - `Two-Node Camera` · `orbit` · `null object` · `parallax`
- **[Camera depth of field and focus tracking](./camera-rack-focus/SKILL.md)**
  - Set the focus plane, animate focus distance and link it to a moving layer in Classic 3D.
  - `Depth of Field` · `Focus Distance` · `Aperture` · `rack focus`
- **[Classic 3D lights, shadow casting and reception](./spotlight-cast-shadow/SKILL.md)**
  - Control spot coverage, projection offset, shadow darkness and diffusion across 3D layers.
  - `Spot` · `Casts Shadows` · `Accepts Shadows` · `Classic 3D`
- **[Text and shape extrusion in Advanced 3D and Cinema 4D](./extruded-type-bevel/SKILL.md)**
  - Set extrusion depth, bevel profile and hole bevel depth on editable 3D layers.
  - `Advanced 3D` · `Cinema 4D` · `Geometry Options` · `extrusion`
- **[Advanced 3D environment lighting and shadow catchers](./model-shadow-catcher/SKILL.md)**
  - Use HDR illumination for imported models and composite only their shadows over a 2D layer.
  - `GLB` · `HDRI` · `Environment Light` · `shadow catcher` · `Advanced 3D`

## Color & Effects

- **[Adobe color management for sRGB and Rec. 709](./managed-rec709/SKILL.md)**
  - Set input interpretation, working space, monitor preview and delivery profiles independently.
  - `color management` · `Rec. 709` · `sRGB` · `Output Color Space`
- **[OpenColorIO and ACEScg EXR input and output](./ocio-aces-exr/SKILL.md)**
  - Apply an OCIO configuration, interpret linear media and keep the display transform separate from EXR output.
  - `OpenColorIO` · `ACEScg` · `EXR` · `display transform`
- **[Adjustment layers and Lumetri color curves](./lumetri-adjustment-grade/SKILL.md)**
  - Separate per-layer corrections from shared grading and isolate hue ranges with curve controls.
  - `Lumetri Color` · `Adjustment Layer` · `Hue vs Sat` · `grading`
- **[Match Grain sampling and output modes](./match-plate-grain/SKILL.md)**
  - Sample noise from a reference layer, account for existing grain and apply the result across the frame.
  - `Match Grain` · `noise` · `compositing` · `sampling`
- **[Glow and Optical Glow — thresholds and compositing](./neon-glow-pass/SKILL.md)**
  - Isolate a glow pass, balance radius and intensity and control highlight rolloff in the optional plug-in.
  - `Glow` · `Optical Glow` · `highlight rolloff` · `additive compositing`
- **[Liquify masks, mesh tools and distortion strength](./liquify-melt/SKILL.md)**
  - Protect masked pixels, edit the distortion mesh and animate its influence with Distortion Percentage.
  - `Liquify` · `Freeze Area Mask` · `Warp` · `Distortion Percentage`
- **[Displacement Map channels and source sampling](./water-displacement-map/SKILL.md)**
  - Precompose a control layer and map channel values to signed displacement on each axis.
  - `Displacement Map` · `Fractal Noise` · `channel mapping` · `luminance`
- **[Turbulent Displace and seamless evolution cycles](./loop-turbulent-displace/SKILL.md)**
  - Tune the distortion field, match Cycle to Evolution and sample it at a separate frame rate.
  - `Turbulent Displace` · `Cycle Evolution` · `boiling lines` · `posterizeTime`
- **[CC Particle World emission, physics and lifetime](./particle-spark-burst/SKILL.md)**
  - Control birth rate independently of particle lifetime, producer volume and velocity.
  - `CC Particle World` · `Birth Rate` · `Producer` · `particles`
- **[Audio Spectrum paths and frequency sampling](./spectrum-ring/SKILL.md)**
  - Route source audio to a line or mask path and tune frequency range, band density and timing.
  - `Audio Spectrum` · `music visualizer` · `mask` · `frequency bands`

## Expressions & Templates

- **[Motion expressions with wiggle(), loopOut() and velocityAtTime()](./expression-motion-rig/SKILL.md)**
  - Control random amplitude, repeat keyed motion and derive damped overshoot from incoming velocity.
  - `expressions` · `Slider Control` · `wiggle` · `loopOut` · `inertial bounce` · `velocityAtTime`
- **[Audio amplitude keyframes and expression mapping](./audio-pulse-rig/SKILL.md)**
  - Sample channel sliders, smooth amplitude peaks and map their range to a layer property.
  - `Convert Audio to Keyframes` · `Both Channels` · `smooth` · `linear`
- **[Dropdown Menu Control and expression indexing](./dropdown-theme-control/SKILL.md)**
  - Convert menu indices into text and RGBA values and expose one selector in Essential Graphics.
  - `Dropdown Menu Control` · `expressions` · `themes` · `Essential Graphics`
- **[JSON footage and sourceData expressions](./data-driven-score/SKILL.md)**
  - Read one numeric field, normalize a slider and drive Source Text and Scale from the same value.
  - `JSON` · `sourceData` · `counter` · `data-driven animation`
- **[Essential Properties and per-instance media replacement](./template-media-overrides/SKILL.md)**
  - Publish media and text controls, override them on nested layers and manage source links with Pull and Push.
  - `Essential Properties` · `Media Replacement` · `precomp` · `MOGRT`
- **[Essential Graphics and responsive timing in MOGRTs](./mogrt-protected-time/SKILL.md)**
  - Expose editable properties and protect animation intervals when a template changes duration in Premiere.
  - `MOGRT` · `Responsive Design - Time` · `Essential Graphics` · `Premiere`

## Render & Handoff

- **[Composition Profiler and disk cache settings](./profile-disk-cache/SKILL.md)**
  - Read per-layer render times, isolate costly effects and configure storage for reusable frames.
  - `Composition Profiler` · `Render Time` · `disk cache` · `performance`
- **[Proxy creation and render-time source selection](./proxy-render-switch/SKILL.md)**
  - Render and attach reduced-resolution proxies, then choose original or proxy media per queue item.
  - `Create Proxy` · `Render Queue` · `Post-Render Action` · `full resolution`
- **[Image sequences — frame numbering and interrupted renders](./resume-image-sequence/SKILL.md)**
  - Skip completed frames, fill gaps in a sequence and conform the imported frame rate.
  - `Skip Existing Files` · `PNG sequence` · `Render Queue` · `frame rate`
- **[Transparent video export with ProRes 4444 and VP9 WebM](./transparent-video-export/SKILL.md)**
  - Render RGB and alpha, correct premultiplication errors and retain transparency through Shutter Encoder.
  - `ProRes 4444` · `RGB + Alpha` · `Straight` · `WebM` · `VP9`
- **[Bodymovin export settings for Lottie JSON](./lottie-bodymovin/SKILL.md)**
  - Prepare vector paths, choose how to export fonts and package linked assets for the target player.
  - `Bodymovin` · `Lottie` · `JSON` · `SVG` · `web animation`
- **[Premiere Dynamic Link and Render and Replace](./premiere-dynamic-link/SKILL.md)**
  - Link Premiere clips to a composition and switch between live updates and rendered playback.
  - `Dynamic Link` · `Premiere` · `Edit Original` · `Render and Replace`
- **[Collect Files and project dependencies](./collect-project-handoff/SKILL.md)**
  - Choose which nested assets, expression sources and proxies to include in a project copy.
  - `Collect Files` · `dependencies` · `proxies` · `handoff`
