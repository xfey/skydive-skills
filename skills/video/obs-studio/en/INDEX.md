# OBS Studio Skills Index (English)

Compose live scenes, mix and route audio, stream video and record multiple tracks.

## Studio Setup

- **[Auto-Configuration Wizard and profile tests](./configuration-wizard/SKILL.md)**
  - Compare a bandwidth-tested streaming profile with a local recording configuration.
  - `Auto-Configuration Wizard` · `Profile` · `Prefer hardware encoding`
- **[Profiles and scene collections](./profiles-scene-collections/SKILL.md)**
  - Switch delivery settings independently of layouts and move both to another installation.
  - `Profile` · `Scene Collection` · `Global Audio Devices`
- **[Dock layouts and custom browser panels](./docks-browser-panels/SKILL.md)**
  - Tab, float and restore panels and embed an operator page outside the video canvas.
  - `Docks` · `Custom Browser Docks` · `Lock Docks`
- **[Hotkey focus and push-to-talk timing](./hotkey-focus-talk/SKILL.md)**
  - Separate editor shortcuts from global actions and tune microphone release delays.
  - `Hotkeys` · `Hotkey Focus Behavior` · `Push-to-talk` · `Push-to-mute`
- **[WebSocket server and client sessions](./websocket-sessions/SKILL.md)**
  - Connect a remote controller and distinguish server availability from an identified session.
  - `WebSocket Server Settings` · `Enable Authentication` · `Connected WebSocket Sessions`
- **[Stats and frame loss diagnosis](./stats-lag-diagnosis/SKILL.md)**
  - Distinguish rendering misses, encoding skips and network drops using separate counters and frame budgets.
  - `Stats` · `Frames missed due to rendering lag` · `Skipped frames due to encoding lag` · `Dropped Frames (Network)`
- **[Safe Mode and session logs](./safe-mode-logs/SKILL.md)**
  - Isolate third-party extensions and compare the failing session with a clean restart.
  - `SAFE MODE` · `Log Files` · `View Current Log`

## Scenes & Sources

- **[Display, application and window capture](./screen-window-capture/SKILL.md)**
  - Choose a capture boundary and switch between ScreenCaptureKit, Windows Graphics Capture and Linux backends.
  - `macOS Screen Capture` · `Display Capture` · `Window Capture` · `PipeWire`
- **[Game Capture targeting on Windows](./game-capture/SKILL.md)**
  - Choose a fullscreen, fixed-window or hotkey target and control overlay and frame capture.
  - `Game Capture` · `Mode` · `Limit capture framerate`
- **[Capture device buffering and input range](./capture-device-timing/SKILL.md)**
  - Negotiate a camera mode, trade latency against jitter and interpret incoming video levels.
  - `Video Capture Device` · `Buffering` · `Color Range`
- **[Browser viewport, lifecycle and audio](./browser-source/SKILL.md)**
  - Size a web page independently of its transform and control reloads, interaction and mixer audio.
  - `Browser` · `Custom CSS` · `Control audio via OBS` · `Interact`
- **[Media playback and VLC playlist visibility](./media-vlc-playback/SKILL.md)**
  - Choose between restart, pause and continuous playback when a source leaves the active scene.
  - `Media Source` · `VLC Video Source` · `Visibility behavior`
- **[Shared sources and independent duplicates](./source-references/SKILL.md)**
  - Separate scene-item transforms from source properties when copying inputs between scenes.
  - `Paste (Reference)` · `Paste (Duplicate)` · `Filters`
- **[Nested scenes and local groups](./nested-scenes-groups/SKILL.md)**
  - Build a reusable camera composition and distinguish its canvas from a group’s content bounds.
  - `Scene` · `Group` · `Group Selected Items`
- **[Source snapping and pixel alignment](./alignment-snapping/SKILL.md)**
  - Align sources to canvas guides, bypass snapping temporarily and position an item numerically.
  - `Source Alignment Snapping` · `Snap Sensitivity` · `Center to screen`
- **[Transform anchors and bounding box scaling](./transform-bounds/SKILL.md)**
  - Calculate inner fit, outer cover and stretch, then align or clip the result within the box.
  - `Transform` · `Bounding Box Type` · `Crop to Bounding Box`
- **[Item cropping and source padding](./crop-pad/SKILL.md)**
  - Trim one placement with handles or change a shared source’s dimensions with a filter.
  - `Crop` · `Crop/Pad` · `Relative`

## Video Filters

- **[Source scaling and render delay](./source-scaling-delay/SKILL.md)**
  - Resize a source before later filters and delay an early picture by a measured number of frames.
  - `Scaling/Aspect Ratio` · `Render Delay` · `Scale Filtering`
- **[Scroll speed and viewport limits](./scroll-viewport/SKILL.md)**
  - Calculate a repeat period from source size and speed and restrict the visible scrolling area.
  - `Scroll` · `Horizontal Speed` · `Loop`
- **[Color correction and LUT strength](./color-correction-lut/SKILL.md)**
  - Order SDR tonal adjustments and a lookup table, then blend the transformed colors with the input.
  - `Color Correction` · `Apply LUT` · `Amount`
- **[Chroma, color and luma key selection](./chroma-color-luma-key/SKILL.md)**
  - Remove a colored backdrop, an exact graphic color or a brightness band with separate edge controls.
  - `Chroma Key` · `Color Key` · `Luma Key`
- **[Image masks, alpha and blend modes](./image-mask-blend/SKILL.md)**
  - Select the mask channel, preserve image proportions and distinguish masking from RGB blending.
  - `Image Mask/Blend` · `Alpha Mask (Color Channel)` · `Alpha Mask (Alpha Channel)`

## Transitions

- **[Studio Mode and scene duplication](./studio-mode/SKILL.md)**
  - Stage layout changes in Preview, take them to Program and control which source edits remain shared.
  - `Studio Mode` · `Preview` · `Program` · `Duplicate Scene`
- **[Multiview switching and projector feeds](./multiview-projectors/SKILL.md)**
  - Choose a window or full display for a switching grid, a fixed scene or the live program.
  - `Multiview` · `Projector` · `Multiview Layout`
- **[Scene transitions and destination overrides](./scene-transition-overrides/SKILL.md)**
  - Set a default cut, fade or luma wipe and give one destination a different transition.
  - `Scene Transitions` · `Transition Override` · `Luma Wipe`
- **[Source show and hide transitions](./source-visibility-transitions/SKILL.md)**
  - Assign separate entrance and exit effects to one item while the scene stays on air.
  - `Show Transition` · `Hide Transition` · `Duration`
- **[Stinger transition point and audio fade](./stinger-transition-point/SKILL.md)**
  - Place a scene cut behind an opaque video frame and choose when the outgoing audio fades.
  - `Stinger` · `Transition Point` · `Audio Fade Style`
- **[Track matte layouts and pixel mixing](./stinger-track-matte/SKILL.md)**
  - Pack a Stinger overlay with a synchronized matte and map grayscale to scene visibility.
  - `Stinger` · `Use a Track Matte` · `Matte Layout`

## Audio Mixer

- **[Global devices and application audio capture](./application-audio-routing/SKILL.md)**
  - Separate desktop, microphone and application signals without recording the same playback twice.
  - `Global Audio Devices` · `macOS Audio Capture` · `Application Audio Capture (BETA)`
- **[Mixer gain, mono, balance and sync offset](./mixer-mono-sync/SKILL.md)**
  - Center a one-sided microphone and calculate millisecond offsets from recorded sync events.
  - `Audio Mixer` · `Mono` · `Balance` · `Sync Offset`
- **[Audio monitoring and output paths](./audio-monitoring/SKILL.md)**
  - Send a source to headphones, output tracks or both while avoiding a desktop capture loop.
  - `Audio Monitoring` · `Monitoring Device` · `Monitor and Output`
- **[RNNoise and Speex suppression](./noise-suppression/SKILL.md)**
  - Choose a voice denoiser, adjust Speex attenuation and place suppression before level detection.
  - `Noise Suppression` · `RNNoise` · `Speex`
- **[Noise Gate thresholds and timing](./noise-gate/SKILL.md)**
  - Set separate opening and closing levels and preserve syllables with attack, hold and release.
  - `Noise Gate` · `Open Threshold` · `Close Threshold`
- **[Expander ratio and detection](./expander-detection/SKILL.md)**
  - Reduce quiet signals proportionally and select RMS or peak detection for the opening response.
  - `Expander` · `Detection` · `RMS`
- **[Three-band EQ and VST 2.x effects](./equalizer-vst/SKILL.md)**
  - Shape broad frequency ranges or insert a compatible external processor in the source filter chain.
  - `3-Band Equalizer` · `VST 2.x Plug-in` · `Open Plug-in Interface`
- **[Compressor threshold and makeup gain](./compressor-dynamics/SKILL.md)**
  - Calculate steady gain reduction and tune attack and release for changing speech levels.
  - `Compressor` · `Ratio` · `Output Gain`
- **[Sidechain ducking with a microphone](./sidechain-ducking/SKILL.md)**
  - Use a microphone as the compressor detector to lower a separate background source only during speech.
  - `Compressor` · `Sidechain/Ducking Source` · `Ducking`
- **[Limiter ceiling and mix headroom](./limiter-headroom/SKILL.md)**
  - Catch source peaks after processing and account for gain added by faders and summation.
  - `Limiter` · `Threshold` · `True Peak (Higher CPU usage)`

## Streaming & Encoding

- **[Canvas resolution, downscaling and frame rate](./canvas-output-scaling/SKILL.md)**
  - Keep layout coordinates stable while changing output size, sampling and frame cadence.
  - `Base (Canvas) Resolution` · `Output (Scaled) Resolution` · `Downscale Filter` · `Fractional FPS Value`
- **[SDR and HDR color formats and ranges](./color-format-hdr/SKILL.md)**
  - Coordinate bit depth, transfer function, signal range and encoder support across the output pipeline.
  - `Color Format` · `Color Space` · `Color Range` · `P010` · `HDR`
- **[Simple and Advanced output modes](./output-modes/SKILL.md)**
  - Choose shared stream encoding or independent recording quality and track settings.
  - `Output Mode` · `Simple` · `Advanced` · `Recording Quality`
- **[Hardware encoders and x264 workload](./encoder-selection/SKILL.md)**
  - Match a platform encoder to the required codec and adjust preset cost independently of rendering.
  - `VideoToolbox` · `NVENC` · `QSV` · `AMF` · `x264`
- **[CBR, VBR, CQP and CRF rate control](./rate-control/SKILL.md)**
  - Choose a bitrate target or a quality target and estimate recording size from measured throughput.
  - `CBR` · `VBR` · `CQP` · `CRF`
- **[Stream servers, delay and reconnection](./stream-service-reconnect/SKILL.md)**
  - Configure a service or custom ingest endpoint and distinguish delayed delivery from reconnect timing.
  - `Stream` · `Server` · `Stream Delay` · `Automatically Reconnect`
- **[Multitrack video bandwidth and encode limits](./multitrack-video/SKILL.md)**
  - Budget simultaneous video renditions separately from audio tracks and platform transcoding.
  - `Multitrack Video` · `Maximum Streaming Bandwidth` · `Maximum Video Tracks`
- **[Twitch live and VOD mixes](./twitch-vod-track/SKILL.md)**
  - Route a complete live mix and a different archive mix without changing local recording tracks.
  - `Twitch VOD Track` · `Streaming` · `Tracks`
- **[Virtual Camera output selection](./virtual-camera-routing/SKILL.md)**
  - Route Program, Preview, one scene or one source to a camera consumer independently of the stream.
  - `Virtual Camera` · `Output Type` · `Output Selection`

## Recording

- **[Six-track recording and isolated inputs](./multitrack-recording/SKILL.md)**
  - Build a full mix and separate microphone, desktop and call tracks for editing.
  - `Tracks` · `Advanced Audio Properties` · `Recording` · `MKV`
- **[Hybrid MP4 and MKV remuxing](./hybrid-mp4-remux/SKILL.md)**
  - Choose a recoverable recording path and produce an MP4 without re-encoding the video.
  - `Hybrid MP4 (.mp4)` · `MKV` · `Remux Recordings`
- **[Recording splits, names and chapter markers](./recording-splits-chapters/SKILL.md)**
  - Rotate files by elapsed time, size or hotkey and mark navigation points inside a hybrid recording.
  - `Automatic File Splitting` · `Filename Formatting` · `Split Recording File`
- **[Replay Buffer duration and instant saves](./replay-buffer/SKILL.md)**
  - Size the rolling memory window and save the preceding interval without stopping the buffer.
  - `Replay Buffer` · `Maximum Replay Time` · `Save Replay`
- **[Custom FFmpeg output and codec mapping](./custom-ffmpeg-output/SKILL.md)**
  - Map recording tracks to a file or URL and distinguish muxer options from encoder settings.
  - `Custom Output (FFmpeg)` · `Container Format` · `Keyframe interval (frames)` · `SRT`
