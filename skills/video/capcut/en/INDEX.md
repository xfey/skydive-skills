# CapCut Desktop / 剪映专业版 Skills Index (English)

Desktop video editing for beat-synced cuts, layered transitions, color grading, captions and dialogue mixing.

## Timeline Editing

- **[Main track magnet, linkage and snapping](./magnetic-timeline/SKILL.md)**
  - Combine Main track magnet, linkage, snapping and track locks to control which clips follow a deletion.
  - `Main track magnet` · `Auto linkage` · `ripple delete` · `Auto snapping` · `lock track`
- **[Scene detection and range export](./scene-detection-selects/SKILL.md)**
  - Detect baked-in cuts, repair flash-frame splits and export clean ranges without rebuilding the timeline.
  - `Split scenes` · `scene detection` · `selects` · `In and Out` · `export`
- **[Transcript-based editing and pause trimming](./transcript-rough-cut/SKILL.md)**
  - Remove repeated phrases, filler words and excess silence through time-linked transcript selections.
  - `Transcript-based editing` · `filler words` · `pauses` · `rough cut` · `B-roll`
- **[J and L cuts with detached audio](./split-edits/SKILL.md)**
  - Offset picture edits from audio edits using trim handles while keeping the remaining source frames in sync.
  - `J cut` · `L cut` · `Extract audio` · `trim handles` · `dialogue`
- **[Multi-camera synchronization and angle switching](./multicam-interview/SKILL.md)**
  - Create a multi-camera clip from audio or clip markers and switch video angles over a continuous audio track.
  - `multicam` · `Create multi-camera clip` · `sync` · `angles` · `switching`
- **[Automatic beat markers and frame-accurate cuts](./beat-marker-montage/SKILL.md)**
  - Detect beats, add manual markers and align clip boundaries or internal frames without changing speed.
  - `beats` · `beat markers` · `montage` · `rhythm` · `snapping`
- **[Custom speed curves and beat alignment](./beat-speed-ramp/SKILL.md)**
  - Set speed and duration with custom curve points, then align two retimed frames to fixed audio markers.
  - `speed ramp` · `velocity` · `beat sync` · `Custom` · `slow motion`
- **[Smooth slow motion with Optical flow and Frame blending](./optical-flow-slow-motion/SKILL.md)**
  - Calculate the slowest speed that preserves unique frames and compare interpolation modes on moving edges.
  - `Smooth slow-mo` · `Optical flow` · `Frame blending` · `frame rate` · `interpolation`
- **[Seamless video loops with an internal crossfade](./seamless-video-loop/SKILL.md)**
  - Swap the two halves of a moving texture and dissolve the mismatched ends inside the loop.
  - `seamless loop` · `opacity` · `crossfade` · `Reverse` · `background`

## Motion & Transitions

- **[Compound clips and eased transform keyframes](./compound-clip-zoom/SKILL.md)**
  - Nest synchronized video and graphics, then match Scale and Position curves on the compound clip.
  - `compound clip` · `keyframe graphs` · `ease out` · `zoom` · `motion`
- **[Camera shake with decaying position keyframes](./impact-shake/SKILL.md)**
  - Alternate position offsets on an oversized clip and return the camera to rest within eight frames.
  - `camera shake` · `impact` · `Position` · `keyframes` · `overscan`
- **[Motion tracking, anchor selection and reacquisition](./tracked-callout/SKILL.md)**
  - Set the tracking box, direction and scale behavior for a text layer, then restart tracking after occlusion.
  - `motion tracking` · `callout` · `text tracking` · `occlusion` · `drift`
- **[Local mosaic and blur with animated masks](./moving-mosaic/SKILL.md)**
  - Confine Mosaic or Blur to a compound clip and keyframe the mask through changes of speed and size.
  - `Mosaic` · `Blur` · `mask keyframes` · `Circle` · `Invert`
- **[Horizontal mask transitions with position and feather controls](./foreground-mask-wipe/SKILL.md)**
  - Keyframe the mask boundary across overlapping shots and control reveal direction, tilt and edge softness.
  - `mask transition` · `wipe` · `Horizontal` · `feather` · `keyframes`
- **[Whip pan transitions with paired X keyframes](./whip-pan-transition/SKILL.md)**
  - Accelerate the outgoing image and brake the incoming one with matched horizontal motion and a short blur.
  - `whip pan` · `directional blur` · `Position` · `transition` · `keyframes`
- **[Zoom match cuts with Scale and Position](./zoom-match-transition/SKILL.md)**
  - Use a semitransparent reference frame to align two clips and carry zoom direction across the cut.
  - `zoom transition` · `match cut` · `Scale` · `Position` · `opacity`
- **[Stabilization modes and crop control](./stabilize-handheld/SKILL.md)**
  - Compare Minimum cut, Recommended and Most stable by retained framing, residual shake and edge distortion.
  - `Stabilize` · `Minimum cut` · `Recommended` · `Most stable` · `crop`
- **[Auto reframe and manual 9:16 tracking](./auto-reframe-vertical/SKILL.md)**
  - Convert 16:9 footage to 9:16, correct drift with Position keys and use canvas fill when cropping removes essential content.
  - `Auto reframe` · `9:16` · `vertical` · `Position` · `canvas blur`

## Masks & Cutouts

- **[Blend modes and overlay opacity](./blend-light-overlays/SKILL.md)**
  - Compare Screen, Multiply and Overlay by neutral background color, then animate opacity across a cut.
  - `Blend` · `Screen` · `Multiply` · `Overlay` · `light leaks` · `particles`
- **[Picture-in-picture borders and drop shadows](./framed-picture-in-picture/SKILL.md)**
  - Use rectangular masks and opacity to build an inset with independently adjustable border width and shadow offset.
  - `picture in picture` · `border` · `drop shadow` · `Rectangle` · `compound clip`
- **[Custom Pen masks, inversion and feathering](./pen-mask-window/SKILL.md)**
  - Trace irregular boundaries, switch the visible side and refine an opening for background replacement.
  - `Pen` · `custom mask` · `Invert` · `Feather` · `background replacement`
- **[Split screens with Rectangle and Mirror masks](./three-panel-split/SKILL.md)**
  - Set fixed panel boundaries and adjust framing independently inside each panel.
  - `split screen` · `Mirror` · `Rectangle` · `triptych` · `mask`
- **[Split-screen cloning with a feathered mask](./clone-yourself/SKILL.md)**
  - Align two locked-camera takes, isolate complementary regions and use a masked freeze to extend one layer.
  - `clone yourself` · `Horizontal` · `Feather` · `Freeze` · `split screen`
- **[Clean plate repair with a masked freeze frame](./clean-plate-repair/SKILL.md)**
  - Patch a locked shot with a feathered still, limit its duration and restore foreground crossings.
  - `object removal` · `Freeze` · `clean plate` · `AI remove` · `mask`
- **[Chroma key sampling, intensity and edge refinement](./green-screen-key/SKILL.md)**
  - Combine a rough mask with Chroma key and tune the edge against contrasting backgrounds.
  - `Chroma key` · `green screen` · `Remove BG` · `mask` · `feather`
- **[Custom cutouts and layered parallax](./cutout-parallax/SKILL.md)**
  - Refine a custom cutout, fill the background hole and move the two depth planes at different speeds.
  - `parallax` · `Custom removal` · `photo animation` · `keyframes` · `depth`
- **[Freeze frames and cutout transitions](./freeze-cutout-reveal/SKILL.md)**
  - Animate a first-frame cutout over the previous clip, then match its final transform to the incoming video.
  - `freeze frame` · `cutout transition` · `Auto removal` · `match cut` · `keyframes`
- **[Text behind a subject with Auto removal](./text-behind-subject/SKILL.md)**
  - Composite text between the source and an aligned foreground cutout, then animate the text inside a compound clip.
  - `text behind subject` · `Auto removal` · `compound clip` · `title` · `depth`
- **[Video-filled text with a compound Chroma key](./video-inside-text/SKILL.md)**
  - Key a solid title inside a compound clip and animate the footage independently through its letter shapes.
  - `video inside text` · `Chroma key` · `title` · `compound clip` · `knockout`

## Text & Captions

- **[Text templates and reusable style presets](./lower-third-preset/SKILL.md)**
  - Save editable text styles as presets and reuse clip pairs when timing or animation must also be preserved.
  - `Text templates` · `Save as preset` · `lower third` · `typography` · `animation`
- **[Auto captions, shared styling and keyword animation](./caption-highlights/SKILL.md)**
  - Correct auto captions by phrase, apply a shared style and animate one word on its own text layer.
  - `auto captions` · `Apply to all captions` · `keyword highlight` · `subtitles` · `text animation`
- **[Bilingual caption generation and paired timing](./bilingual-captions/SKILL.md)**
  - Generate bilingual captions, correct translation boundaries and balance the two lines in portrait video.
  - `bilingual captions` · `translation` · `Auto captions` · `line breaks` · `subtitles`
- **[SRT import, timing correction and caption export](./srt-round-trip/SKILL.md)**
  - Diagnose a fixed offset or a changed cut, adjust caption blocks and deliver clean video plus a timed subtitle file.
  - `SRT` · `Import file` · `Caption export` · `subtitles` · `timing`
- **[Auto lyrics and keyframed karaoke highlighting](./karaoke-lyrics/SKILL.md)**
  - Use Auto lyrics for phrase timing and a masked color copy to follow uneven syllables.
  - `Auto lyrics` · `karaoke` · `mask` · `highlight` · `syllables`

## Audio

- **[External audio synchronization and drift correction](./sync-external-audio/SKILL.md)**
  - Align external audio by waveform and correct constant or cumulative timing offsets separately.
  - `Sync video and audio` · `WAV` · `drift` · `waveform` · `dual system`
- **[Audio channel mapping and dual-mono separation](./repair-one-sided-audio/SKILL.md)**
  - Route one recorded channel to both ears or duplicate a stereo recording to mix two microphones independently.
  - `Audio channels` · `one-sided audio` · `dual mono` · `stereo` · `microphone`
- **[Voice-over recording, noise reduction and fades](./record-clean-voiceover/SKILL.md)**
  - Record against picture, compare Reduce noise and Enhance voice, then hide joins in consistent room tone.
  - `voiceover` · `Record` · `Reduce noise` · `Enhance voice` · `room tone`
- **[Text to speech generation and timing](./timed-text-to-speech/SKILL.md)**
  - Generate speech phrase by phrase, fix pronunciation in a separate script and retime only the line that overruns.
  - `Text to speech` · `narration` · `timing` · `pronunciation` · `dubbing`
- **[Vocal isolation, loudness normalization and music ducking](./dialogue-music-ducking/SKILL.md)**
  - Isolate speech when needed, normalize dialogue clips and build a four-point music dip around each phrase.
  - `audio ducking` · `Normalize loudness` · `vocal isolation` · `volume` · `voice-over`
- **[Voice filters and tempo-synced echo](./voice-effect-echo/SKILL.md)**
  - Apply a voice filter to a separate copy and control echo spacing and attenuation with clip offsets and volume.
  - `Voice changer` · `Voice filters` · `echo` · `pitch` · `delay`
- **[Bar-aligned music loops and crossfades](./loop-music-bed/SKILL.md)**
  - Join matching downbeats, preserve a reverb tail and keep the original musical ending.
  - `music loop` · `downbeat` · `crossfade` · `beat markers` · `soundtrack`
- **[Sound effects layering and transient alignment](./layer-transition-sfx/SKILL.md)**
  - Align three sound effects by their waveform peaks, stagger their starts and leave space for speech.
  - `sound design` · `Sound effects` · `whoosh` · `impact` · `waveform`

## Color & Retouch

- **[Video noise reduction and motion detail](./low-light-denoise/SKILL.md)**
  - Compare video noise reduction on moving edges and lift dark detail only after choosing a strength.
  - `Reduce image noise` · `low light` · `grain` · `sharpen` · `shadows`
- **[RGB parade and primary color wheels](./color-wheel-balance/SKILL.md)**
  - Diagnose a cast by tonal range and adjust Shadows, Midtones or Highlights while monitoring neutral areas.
  - `Color wheels` · `RGB parade` · `scopes` · `shadows` · `white balance`
- **[HSL color ranges and luma curves](./hsl-curve-grade/SKILL.md)**
  - Adjust hue, saturation and brightness by color range, then shape contrast with a three-point luma curve.
  - `color grading` · `HSL` · `curves` · `luma` · `contrast`
- **[LUT conversion and shared adjustment layers](./lut-adjustment-layer/SKILL.md)**
  - Apply a camera-specific conversion LUT only to Log footage, then span mixed cameras with a custom adjustment.
  - `LUT` · `adjustment layer` · `Log` · `Rec.709` · `color grading`
- **[Color match and selective attribute transfer](./match-camera-color/SKILL.md)**
  - Choose a reference frame for Color match, refine mixed lighting and transfer the correction without copying transforms.
  - `Color match` · `reference frame` · `Paste attributes` · `white balance` · `multicam`
- **[Selective HSL adjustment with a moving mask](./selective-recolor/SKILL.md)**
  - Combine spatial masking and hue-range selection to isolate a color change from similar areas outside the mask.
  - `secondary correction` · `HSL` · `selective color` · `mask` · `hue`
- **[Face retouching and smoothing intensity](./portrait-retouch/SKILL.md)**
  - Set smoothing against fine texture and reduce it around interruptions in face detection.
  - `Retouch` · `Face` · `Smooth` · `portrait` · `skin`

## Media & Export

- **[Missing media and folder-based relinking](./relink-moved-media/SKILL.md)**
  - Reconnect missing media folder by folder and avoid confusing identically named camera files or proxies.
  - `Media lost` · `Link to media` · `relink` · `migration` · `offline`
- **[Proxy editing and 4K preview performance](./proxy-4k-playback/SKILL.md)**
  - Separate source decoding from effects load, reduce preview cost and return to originals for detail work.
  - `proxy` · `Performance` · `4K` · `playback` · `hardware decoding`
- **[Project duplication and in-place clip replacement](./reusable-project-template/SKILL.md)**
  - Build a reusable local template by duplicating a project and replacing clips within fixed timeline boundaries.
  - `Duplicate` · `Replace clip` · `project template` · `placeholders` · `series`
- **[Cover framing and still-frame export](./cover-still-frame/SKILL.md)**
  - Choose a sharp frame, protect the central crop and export a PNG without adding a still to the running video.
  - `Cover` · `Export still frame` · `thumbnail` · `PNG` · `title`
- **[Export bitrate comparison and file size estimation](./export-bitrate-test/SKILL.md)**
  - Mark a short range, compare two H.264 exports at fixed resolution and estimate the size of the full video.
  - `Export` · `bitrate` · `H.264` · `4K` · `In and Out`
- **[Transparent video export and alpha verification](./transparent-overlay-export/SKILL.md)**
  - Isolate an animated graphic, use an alpha-capable export when offered and test its edges over two backgrounds.
  - `alpha channel` · `transparency` · `MOV` · `overlay` · `export`
