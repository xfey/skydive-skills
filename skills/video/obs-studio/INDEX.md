# OBS Studio — Skills Index

Compose live scenes, mix and route audio, stream video and record multiple tracks.

编排直播场景，混合与分配音频，进行视频推流和多轨录制。

- **Category**: `video`
- **Languages**: `en`, `zh-CN`
- **Skills**: 52

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Studio Setup

- **[Auto-Configuration Wizard and profile tests](./en/configuration-wizard/SKILL.md)** — Compare a bandwidth-tested streaming profile with a local recording configuration. `Auto-Configuration Wizard`, `Profile`, `Prefer hardware encoding`
- **[Profiles and scene collections](./en/profiles-scene-collections/SKILL.md)** — Switch delivery settings independently of layouts and move both to another installation. `Profile`, `Scene Collection`, `Global Audio Devices`
- **[Dock layouts and custom browser panels](./en/docks-browser-panels/SKILL.md)** — Tab, float and restore panels and embed an operator page outside the video canvas. `Docks`, `Custom Browser Docks`, `Lock Docks`
- **[Hotkey focus and push-to-talk timing](./en/hotkey-focus-talk/SKILL.md)** — Separate editor shortcuts from global actions and tune microphone release delays. `Hotkeys`, `Hotkey Focus Behavior`, `Push-to-talk`, `Push-to-mute`
- **[WebSocket server and client sessions](./en/websocket-sessions/SKILL.md)** — Connect a remote controller and distinguish server availability from an identified session. `WebSocket Server Settings`, `Enable Authentication`, `Connected WebSocket Sessions`
- **[Stats and frame loss diagnosis](./en/stats-lag-diagnosis/SKILL.md)** — Distinguish rendering misses, encoding skips and network drops using separate counters and frame budgets. `Stats`, `Frames missed due to rendering lag`, `Skipped frames due to encoding lag`, `Dropped Frames (Network)`
- **[Safe Mode and session logs](./en/safe-mode-logs/SKILL.md)** — Isolate third-party extensions and compare the failing session with a clean restart. `SAFE MODE`, `Log Files`, `View Current Log`

### Scenes & Sources

- **[Display, application and window capture](./en/screen-window-capture/SKILL.md)** — Choose a capture boundary and switch between ScreenCaptureKit, Windows Graphics Capture and Linux backends. `macOS Screen Capture`, `Display Capture`, `Window Capture`, `PipeWire`
- **[Game Capture targeting on Windows](./en/game-capture/SKILL.md)** — Choose a fullscreen, fixed-window or hotkey target and control overlay and frame capture. `Game Capture`, `Mode`, `Limit capture framerate`
- **[Capture device buffering and input range](./en/capture-device-timing/SKILL.md)** — Negotiate a camera mode, trade latency against jitter and interpret incoming video levels. `Video Capture Device`, `Buffering`, `Color Range`
- **[Browser viewport, lifecycle and audio](./en/browser-source/SKILL.md)** — Size a web page independently of its transform and control reloads, interaction and mixer audio. `Browser`, `Custom CSS`, `Control audio via OBS`, `Interact`
- **[Media playback and VLC playlist visibility](./en/media-vlc-playback/SKILL.md)** — Choose between restart, pause and continuous playback when a source leaves the active scene. `Media Source`, `VLC Video Source`, `Visibility behavior`
- **[Shared sources and independent duplicates](./en/source-references/SKILL.md)** — Separate scene-item transforms from source properties when copying inputs between scenes. `Paste (Reference)`, `Paste (Duplicate)`, `Filters`
- **[Nested scenes and local groups](./en/nested-scenes-groups/SKILL.md)** — Build a reusable camera composition and distinguish its canvas from a group’s content bounds. `Scene`, `Group`, `Group Selected Items`
- **[Source snapping and pixel alignment](./en/alignment-snapping/SKILL.md)** — Align sources to canvas guides, bypass snapping temporarily and position an item numerically. `Source Alignment Snapping`, `Snap Sensitivity`, `Center to screen`
- **[Transform anchors and bounding box scaling](./en/transform-bounds/SKILL.md)** — Calculate inner fit, outer cover and stretch, then align or clip the result within the box. `Transform`, `Bounding Box Type`, `Crop to Bounding Box`
- **[Item cropping and source padding](./en/crop-pad/SKILL.md)** — Trim one placement with handles or change a shared source’s dimensions with a filter. `Crop`, `Crop/Pad`, `Relative`

### Video Filters

- **[Source scaling and render delay](./en/source-scaling-delay/SKILL.md)** — Resize a source before later filters and delay an early picture by a measured number of frames. `Scaling/Aspect Ratio`, `Render Delay`, `Scale Filtering`
- **[Scroll speed and viewport limits](./en/scroll-viewport/SKILL.md)** — Calculate a repeat period from source size and speed and restrict the visible scrolling area. `Scroll`, `Horizontal Speed`, `Loop`
- **[Color correction and LUT strength](./en/color-correction-lut/SKILL.md)** — Order SDR tonal adjustments and a lookup table, then blend the transformed colors with the input. `Color Correction`, `Apply LUT`, `Amount`
- **[Chroma, color and luma key selection](./en/chroma-color-luma-key/SKILL.md)** — Remove a colored backdrop, an exact graphic color or a brightness band with separate edge controls. `Chroma Key`, `Color Key`, `Luma Key`
- **[Image masks, alpha and blend modes](./en/image-mask-blend/SKILL.md)** — Select the mask channel, preserve image proportions and distinguish masking from RGB blending. `Image Mask/Blend`, `Alpha Mask (Color Channel)`, `Alpha Mask (Alpha Channel)`

### Transitions

- **[Studio Mode and scene duplication](./en/studio-mode/SKILL.md)** — Stage layout changes in Preview, take them to Program and control which source edits remain shared. `Studio Mode`, `Preview`, `Program`, `Duplicate Scene`
- **[Multiview switching and projector feeds](./en/multiview-projectors/SKILL.md)** — Choose a window or full display for a switching grid, a fixed scene or the live program. `Multiview`, `Projector`, `Multiview Layout`
- **[Scene transitions and destination overrides](./en/scene-transition-overrides/SKILL.md)** — Set a default cut, fade or luma wipe and give one destination a different transition. `Scene Transitions`, `Transition Override`, `Luma Wipe`
- **[Source show and hide transitions](./en/source-visibility-transitions/SKILL.md)** — Assign separate entrance and exit effects to one item while the scene stays on air. `Show Transition`, `Hide Transition`, `Duration`
- **[Stinger transition point and audio fade](./en/stinger-transition-point/SKILL.md)** — Place a scene cut behind an opaque video frame and choose when the outgoing audio fades. `Stinger`, `Transition Point`, `Audio Fade Style`
- **[Track matte layouts and pixel mixing](./en/stinger-track-matte/SKILL.md)** — Pack a Stinger overlay with a synchronized matte and map grayscale to scene visibility. `Stinger`, `Use a Track Matte`, `Matte Layout`

### Audio Mixer

- **[Global devices and application audio capture](./en/application-audio-routing/SKILL.md)** — Separate desktop, microphone and application signals without recording the same playback twice. `Global Audio Devices`, `macOS Audio Capture`, `Application Audio Capture (BETA)`
- **[Mixer gain, mono, balance and sync offset](./en/mixer-mono-sync/SKILL.md)** — Center a one-sided microphone and calculate millisecond offsets from recorded sync events. `Audio Mixer`, `Mono`, `Balance`, `Sync Offset`
- **[Audio monitoring and output paths](./en/audio-monitoring/SKILL.md)** — Send a source to headphones, output tracks or both while avoiding a desktop capture loop. `Audio Monitoring`, `Monitoring Device`, `Monitor and Output`
- **[RNNoise and Speex suppression](./en/noise-suppression/SKILL.md)** — Choose a voice denoiser, adjust Speex attenuation and place suppression before level detection. `Noise Suppression`, `RNNoise`, `Speex`
- **[Noise Gate thresholds and timing](./en/noise-gate/SKILL.md)** — Set separate opening and closing levels and preserve syllables with attack, hold and release. `Noise Gate`, `Open Threshold`, `Close Threshold`
- **[Expander ratio and detection](./en/expander-detection/SKILL.md)** — Reduce quiet signals proportionally and select RMS or peak detection for the opening response. `Expander`, `Detection`, `RMS`
- **[Three-band EQ and VST 2.x effects](./en/equalizer-vst/SKILL.md)** — Shape broad frequency ranges or insert a compatible external processor in the source filter chain. `3-Band Equalizer`, `VST 2.x Plug-in`, `Open Plug-in Interface`
- **[Compressor threshold and makeup gain](./en/compressor-dynamics/SKILL.md)** — Calculate steady gain reduction and tune attack and release for changing speech levels. `Compressor`, `Ratio`, `Output Gain`
- **[Sidechain ducking with a microphone](./en/sidechain-ducking/SKILL.md)** — Use a microphone as the compressor detector to lower a separate background source only during speech. `Compressor`, `Sidechain/Ducking Source`, `Ducking`
- **[Limiter ceiling and mix headroom](./en/limiter-headroom/SKILL.md)** — Catch source peaks after processing and account for gain added by faders and summation. `Limiter`, `Threshold`, `True Peak (Higher CPU usage)`

### Streaming & Encoding

- **[Canvas resolution, downscaling and frame rate](./en/canvas-output-scaling/SKILL.md)** — Keep layout coordinates stable while changing output size, sampling and frame cadence. `Base (Canvas) Resolution`, `Output (Scaled) Resolution`, `Downscale Filter`, `Fractional FPS Value`
- **[SDR and HDR color formats and ranges](./en/color-format-hdr/SKILL.md)** — Coordinate bit depth, transfer function, signal range and encoder support across the output pipeline. `Color Format`, `Color Space`, `Color Range`, `P010`, `HDR`
- **[Simple and Advanced output modes](./en/output-modes/SKILL.md)** — Choose shared stream encoding or independent recording quality and track settings. `Output Mode`, `Simple`, `Advanced`, `Recording Quality`
- **[Hardware encoders and x264 workload](./en/encoder-selection/SKILL.md)** — Match a platform encoder to the required codec and adjust preset cost independently of rendering. `VideoToolbox`, `NVENC`, `QSV`, `AMF`, `x264`
- **[CBR, VBR, CQP and CRF rate control](./en/rate-control/SKILL.md)** — Choose a bitrate target or a quality target and estimate recording size from measured throughput. `CBR`, `VBR`, `CQP`, `CRF`
- **[Stream servers, delay and reconnection](./en/stream-service-reconnect/SKILL.md)** — Configure a service or custom ingest endpoint and distinguish delayed delivery from reconnect timing. `Stream`, `Server`, `Stream Delay`, `Automatically Reconnect`
- **[Multitrack video bandwidth and encode limits](./en/multitrack-video/SKILL.md)** — Budget simultaneous video renditions separately from audio tracks and platform transcoding. `Multitrack Video`, `Maximum Streaming Bandwidth`, `Maximum Video Tracks`
- **[Twitch live and VOD mixes](./en/twitch-vod-track/SKILL.md)** — Route a complete live mix and a different archive mix without changing local recording tracks. `Twitch VOD Track`, `Streaming`, `Tracks`
- **[Virtual Camera output selection](./en/virtual-camera-routing/SKILL.md)** — Route Program, Preview, one scene or one source to a camera consumer independently of the stream. `Virtual Camera`, `Output Type`, `Output Selection`

### Recording

- **[Six-track recording and isolated inputs](./en/multitrack-recording/SKILL.md)** — Build a full mix and separate microphone, desktop and call tracks for editing. `Tracks`, `Advanced Audio Properties`, `Recording`, `MKV`
- **[Hybrid MP4 and MKV remuxing](./en/hybrid-mp4-remux/SKILL.md)** — Choose a recoverable recording path and produce an MP4 without re-encoding the video. `Hybrid MP4 (.mp4)`, `MKV`, `Remux Recordings`
- **[Recording splits, names and chapter markers](./en/recording-splits-chapters/SKILL.md)** — Rotate files by elapsed time, size or hotkey and mark navigation points inside a hybrid recording. `Automatic File Splitting`, `Filename Formatting`, `Split Recording File`
- **[Replay Buffer duration and instant saves](./en/replay-buffer/SKILL.md)** — Size the rolling memory window and save the preceding interval without stopping the buffer. `Replay Buffer`, `Maximum Replay Time`, `Save Replay`
- **[Custom FFmpeg output and codec mapping](./en/custom-ffmpeg-output/SKILL.md)** — Map recording tracks to a file or URL and distinguish muxer options from encoder settings. `Custom Output (FFmpeg)`, `Container Format`, `Keyframe interval (frames)`, `SRT`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 工作室设置

- **[自动配置向导与配置文件测试](./zh-CN/configuration-wizard/SKILL.md)** — 用不同配置文件比较经过带宽测试的直播设置和本地录制设置。 `自动配置向导`, `配置文件`, `优先选择硬件编码`
- **[配置文件与场景集合](./zh-CN/profiles-scene-collections/SKILL.md)** — 独立切换输出参数和场景布局，分别迁移两类设置。 `配置文件`, `场景集合`, `全局音频设备`
- **[停靠窗口布局与自定义网页面板](./zh-CN/docks-browser-panels/SKILL.md)** — 组合标签页、浮动和还原面板，将操作网页放在画布之外。 `停靠窗口`, `自定义浏览器停靠窗口`, `锁定停靠窗口`
- **[快捷键焦点与按住讲话的延时](./zh-CN/hotkey-focus-talk/SKILL.md)** — 区分编辑快捷操作和全局热键，调整松键后的麦克风延时。 `快捷键`, `快捷键与窗口焦点`, `按住讲话`, `按住静音`
- **[WebSocket 服务器与客户端会话](./zh-CN/websocket-sessions/SKILL.md)** — 连接远程控制器，区分服务器已启动与客户端已通过身份识别。 `WebSocket 服务器设置`, `开启身份认证`, `已连接的 WebSocket 会话`
- **[统计面板与丢帧定位](./zh-CN/stats-lag-diagnosis/SKILL.md)** — 用独立计数器与每帧时间预算区分渲染漏帧、编码跳帧和网络丢帧。 `统计`, `由于渲染延迟错过的帧`, `由于编码延迟跳过的帧`, `丢弃的帧(网络)`
- **[安全模式与会话日志](./zh-CN/safe-mode-logs/SKILL.md)** — 隔离第三方扩展，对照故障会话和安全模式下的启动日志。 `安全模式`, `日志文件`, `查看当前日志`

### 场景与源

- **[显示器、应用与窗口采集](./zh-CN/screen-window-capture/SKILL.md)** — 选择采集范围，区分 ScreenCaptureKit、Windows 图形采集和 Linux 后端。 `macOS 屏幕采集`, `显示器采集`, `窗口采集`, `PipeWire`
- **[Windows 游戏采集的目标匹配](./zh-CN/game-capture/SKILL.md)** — 按全屏、指定窗口或快捷键选取目标，控制浮窗和采集帧率。 `游戏采集`, `模式`, `限制采集帧率`
- **[视频采集设备的缓冲与输入范围](./zh-CN/capture-device-timing/SKILL.md)** — 协商摄像机模式，平衡延迟与抖动，正确解释输入视频电平。 `视频采集设备`, `缓冲`, `色彩范围`
- **[浏览器源的视口、生命周期与音频](./zh-CN/browser-source/SKILL.md)** — 独立设置网页视口与场景缩放，控制重载、交互和混音器音频。 `浏览器`, `自定义 CSS`, `通过OBS控制音频`, `交互`
- **[媒体播放与 VLC 列表的可见性行为](./zh-CN/media-vlc-playback/SKILL.md)** — 源离开活动场景时，在重新开始、暂停和持续播放之间选择。 `媒体源`, `VLC 视频源`, `可见性行为`
- **[源引用与独立副本](./zh-CN/source-references/SKILL.md)** — 跨场景复制输入时，分清场景项变换和源设置的作用范围。 `粘贴 (引用)`, `粘贴 (副本)`, `滤镜`
- **[嵌套场景与局部分组](./zh-CN/nested-scenes-groups/SKILL.md)** — 复用带边框的摄像画面，区分子场景画布和群组内容边界。 `场景`, `群组`, `对所选项目进行分组`
- **[源吸附与像素对齐](./zh-CN/alignment-snapping/SKILL.md)** — 用画布参考线吸附源，临时绕过吸附并按坐标定位。 `源对齐吸附`, `吸附敏感度`, `屏幕居中`
- **[变换锚点与边框缩放](./zh-CN/transform-bounds/SKILL.md)** — 计算框内适配、框外覆盖与拉伸比例，再控制框内对齐和裁切。 `变换`, `边框类型`, `裁剪到边框`
- **[场景项裁剪与源填充](./zh-CN/crop-pad/SKILL.md)** — 用边框手柄单独裁剪一次放置，或用滤镜改变共享源尺寸。 `裁剪`, `裁剪/填充`, `相对`

### 视频滤镜

- **[源缩放与渲染延迟](./zh-CN/source-scaling-delay/SKILL.md)** — 在后续滤镜前缩放源，按实测帧差延迟提前到达的画面。 `缩放/纵横比`, `渲染延迟`, `缩放算法`
- **[滚动速度与可视范围](./zh-CN/scroll-viewport/SKILL.md)** — 按源尺寸和速度计算重复周期，限定滚动画面的可见区域。 `滚动`, `水平速度`, `循环`
- **[色彩校正与 LUT 强度](./zh-CN/color-correction-lut/SKILL.md)** — 安排 SDR 明暗调整与查找表的顺序，控制变换颜色与输入的混合量。 `色彩校正`, `应用 LUT`, `量`
- **[色度键、色值与亮度键的选择](./zh-CN/chroma-color-luma-key/SKILL.md)** — 分别按背景色度、图形颜色或明暗范围抠像，独立调整边缘。 `色度键`, `色值`, `亮度键`
- **[图像蒙版、透明通道与混合模式](./zh-CN/image-mask-blend/SKILL.md)** — 指定蒙版通道，保留图像比例，区分透明度遮挡和 RGB 混合。 `图像蒙版/混合`, `Alpha 蒙版（颜色通道）`, `Alpha 蒙版（Alpha 通道）`

### 转场

- **[工作室模式与场景复制](./zh-CN/studio-mode/SKILL.md)** — 在预览中调整布局，转场送到输出，区分场景副本与共享源的修改范围。 `工作室模式`, `预览`, `输出`, `复制场景`
- **[多视图切换与独立投影](./zh-CN/multiview-projectors/SKILL.md)** — 将切换网格、固定场景或当前输出单独送到窗口或整块屏幕。 `多视图`, `投影`, `多视图布局`
- **[场景转场与目标场景覆盖](./zh-CN/scene-transition-overrides/SKILL.md)** — 设置默认硬切、淡入淡出或亮度擦除，再为指定目标场景覆盖转场。 `转场动画`, `覆盖转场动画`, `亮度擦除`
- **[源的显示与隐藏转场](./zh-CN/source-visibility-transitions/SKILL.md)** — 为同一场景项分别配置入场和退场效果，保持当前场景持续输出。 `显示转场动画`, `隐藏转场动画`, `时长`
- **[插入视频转场的转换点与音频淡变](./zh-CN/stinger-transition-point/SKILL.md)** — 把场景切点藏在视频完全遮挡画面的时刻，单独选择声音淡变方式。 `插入视频`, `转换点`, `音频淡入淡出样式`
- **[轨迹遮罩布局与逐像素混合](./zh-CN/stinger-track-matte/SKILL.md)** — 把转场覆盖层与同步遮罩打包，用灰度控制两侧场景的可见度。 `插入视频`, `使用轨迹遮罩`, `遮罩布局`

### 混音器

- **[全局设备与应用音频采集](./zh-CN/application-audio-routing/SKILL.md)** — 分别采集桌面、麦克风和应用声音，避免重复录入同一播放信号。 `全局音频设备`, `macOS 音频采集`, `应用程序音频采集（测试）`
- **[混音器增益、单声道、平衡与同步偏移](./zh-CN/mixer-mono-sync/SKILL.md)** — 把单侧麦克风信号置中，通过录制的同步事件计算毫秒偏移。 `混音器`, `单声道`, `平衡`, `同步偏移`
- **[音频监听与输出路径](./zh-CN/audio-monitoring/SKILL.md)** — 分别把源送往耳机、输出音轨或两者，避免桌面回采。 `音频监听`, `监听设备`, `监听并输出`
- **[RNNoise 与 Speex 噪声抑制](./zh-CN/noise-suppression/SKILL.md)** — 选择人声降噪方式，调整 Speex 衰减量，并在电平检测前处理底噪。 `噪声抑制`, `RNNoise`, `Speex`
- **[噪声门限的双阈值与时间](./zh-CN/noise-gate/SKILL.md)** — 分设开关阈值，通过起效、保持和释放保留语音头尾。 `噪声门限`, `打开阈值`, `关闭阈值`
- **[扩展效果的比率与检测方式](./zh-CN/expander-detection/SKILL.md)** — 按比例衰减轻声信号，通过均方根或峰值检测控制开启响应。 `扩展效果`, `检测`, `RMS`
- **[三段均衡与 VST 2.x 效果](./zh-CN/equalizer-vst/SKILL.md)** — 调整宽频段音色，或在源滤镜链中插入兼容的外部处理器。 `3段式均衡器`, `VST 2.x 插件`, `打开插件界面`
- **[压缩器阈值与增益补偿](./zh-CN/compressor-dynamics/SKILL.md)** — 计算稳定信号的增益衰减，按语音变化调整压缩起始与释放时间。 `压缩器`, `比率`, `输出增益`
- **[麦克风侧链闪避](./zh-CN/sidechain-ducking/SKILL.md)** — 用麦克风驱动压缩检测，仅在讲话时压低独立背景源。 `压缩器`, `闪避目标`, `Ducking`
- **[限幅上限与混音余量](./zh-CN/limiter-headroom/SKILL.md)** — 在处理链末端限制单源峰值，并为推子增益与多源叠加留出余量。 `限幅`, `阈值`, `真峰值 (更高的 CPU 使用率)`

### 推流与编码

- **[画布分辨率、输出缩放与帧率](./zh-CN/canvas-output-scaling/SKILL.md)** — 保持布局坐标稳定，单独改变输出尺寸、缩小算法与帧率。 `基础（画布）分辨率`, `输出 (缩放) 分辨率`, `缩小算法`, `分数帧率`
- **[SDR 与 HDR 色彩格式及范围](./zh-CN/color-format-hdr/SKILL.md)** — 让输出流程中的位深、传递函数、信号范围和编码器能力匹配。 `色彩格式`, `色彩空间`, `色彩范围`, `P010`, `HDR`
- **[简单与高级输出模式](./zh-CN/output-modes/SKILL.md)** — 选择复用直播编码或独立设置录像画质和音轨。 `输出模式`, `简单`, `高级`, `录像质量`
- **[硬件编码器与 x264 负载](./zh-CN/encoder-selection/SKILL.md)** — 按平台选择支持目标编码格式的编码器，区分编码预设开销与渲染负载。 `VideoToolbox`, `NVENC`, `QSV`, `AMF`, `x264`
- **[CBR、VBR、CQP 与 CRF 码率控制](./zh-CN/rate-control/SKILL.md)** — 选择码率目标或质量目标，根据实测吞吐量估算录像体积。 `CBR`, `VBR`, `CQP`, `CRF`
- **[推流服务器、直播延迟与重连](./zh-CN/stream-service-reconnect/SKILL.md)** — 配置平台或自定义推流地址，区分直播延迟与重连间隔。 `直播`, `服务器`, `直播延迟`, `自动重连`
- **[多轨视频的带宽与编码路数](./zh-CN/multitrack-video/SKILL.md)** — 规划多路视频编码的上行总量，区分音轨分配与平台转码。 `多轨视频`, `最大串流带宽`, `最大视频轨道数`
- **[Twitch 直播与 VOD 音轨](./zh-CN/twitch-vod-track/SKILL.md)** — 分开配置直播与回放混音，独立选择本地录制音轨。 `Twitch VOD 音轨`, `直播`, `音轨`
- **[虚拟摄像机输出选择](./zh-CN/virtual-camera-routing/SKILL.md)** — 将输出、预览、指定场景或单个源送给使用摄像头的应用。 `虚拟摄像头`, `输出类型`, `输出选择`

### 录像

- **[六音轨录制与独立音源](./zh-CN/multitrack-recording/SKILL.md)** — 录制完整混音，同时保留麦克风、桌面和通话的独立音轨供剪辑。 `音轨`, `高级音频设置`, `录制`, `MKV`
- **[混合 MP4 与 MKV 转封装](./zh-CN/hybrid-mp4-remux/SKILL.md)** — 选择可恢复的录制路径，无需重新编码视频即可得到 MP4。 `混合 MP4 (.mp4)`, `MKV`, `录像转封装`
- **[录像分割、命名与章节标记](./zh-CN/recording-splits-chapters/SKILL.md)** — 按时间、大小或快捷键分割文件，也可在混合录像内设置导航点。 `自动分割文件`, `文件名格式`, `分割录制文件`
- **[回放缓存时长与即时保存](./zh-CN/replay-buffer/SKILL.md)** — 估算滚动缓存所需内存，在保持缓存运行的同时保存刚过去的片段。 `回放缓存`, `回放时长上限`, `保存回放`
- **[自定义 FFmpeg 输出与编解码器映射](./zh-CN/custom-ffmpeg-output/SKILL.md)** — 将录制音轨送到文件或网址，区分混流器参数与编码器参数。 `自定义输出 (FFmpeg)`, `容器格式`, `关键帧间隔（帧）`, `SRT`
