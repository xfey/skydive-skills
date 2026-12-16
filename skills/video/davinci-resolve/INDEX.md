# DaVinci Resolve — Skills Index

Edit and grade video, composite effects in Fusion and mix sound in Fairlight.

集非线性剪辑、专业调色、Fusion 视效合成和 Fairlight 音频后期于一体。

- **Category**: `video`
- **Languages**: `en`, `zh-CN`
- **Skills**: 64

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Media

- **[Clone Tool destinations and checksum verification](./en/clone-tool-checksums/SKILL.md)** — Copy a source folder to multiple volumes and verify each copy with a destination report. `Clone Tool`, `Media Storage`, `checksum`, `SHA 256`
- **[Smart Bin rules and keyword metadata](./en/smart-bin-keywords/SKILL.md)** — Batch-tag clips and build live filters with nested All and Any conditions. `Media Pool`, `Keywords`, `Smart Bins`, `metadata`
- **[Scene Cut Detection threshold and cut list pruning](./en/scene-cut-detection/SKILL.md)** — Split flattened media by confidence peaks and correct false or missed edits before import. `Scene Cut Detection`, `Media Storage`, `Prune`, `Detect Scene Cuts`
- **[Auto Sync Audio and mono channel mapping](./en/dual-system-sync/SKILL.md)** — Sync by waveform or timecode, retain embedded audio and map a linked recorder channel to mono. `dual system`, `waveform sync`, `channel mapping`, `mono`
- **[Proxy Media, Smart Render Cache and original-media delivery](./en/proxy-smart-cache/SKILL.md)** — Decode lighter media while editing, cache heavy grades and return to camera originals for finishing. `Proxy Media`, `Smart Cache`, `DNxHR`, `playback`
- **[Relink Selected Clips, Change Source Folder and Conform Lock](./en/relink-source-folders/SKILL.md)** — Remap an unchanged folder tree, search for moved sources or correct a single mismatched timeline event. `Relink`, `offline media`, `Change Source Folder`, `Conform Lock`
- **[Media Management copy, transcode and trim handles](./en/media-management-trim/SKILL.md)** — Consolidate timeline sources, preserve extra frames and decide whether the timeline relinks to the copies. `Media Management`, `Transcode`, `handles`, `consolidation`
- **[Live Save, Project Backups and timeline recovery](./en/project-timeline-backups/SKILL.md)** — Set snapshot retention and restore an earlier project, an individual timeline or a deleted timeline. `Live Save`, `Project Backups`, `Timeline Backups`, `Project Manager`
- **[Project Archive media options and .dra restoration](./en/project-archive-dra/SKILL.md)** — Choose original or proxy media for a portable archive and restore a project that references the archive folder. `Project Manager`, `.dra`, `.drp`, `Proxy Media`

### Cut & Edit

- **[Cut Source Tape, Smart Insert and Ripple Overwrite](./en/cut-source-tape-edits/SKILL.md)** — Browse a bin continuously and distinguish nearest-cut insertion from duration-changing replacement. `Cut`, `Source Tape`, `Smart Insert`, `Ripple Overwrite`
- **[Cut Sync Bin and timecode-based Source Overwrite](./en/cut-sync-bin/SKILL.md)** — Align camera sources and place synchronized cutaways over a continuous base edit. `Cut`, `Sync Bin`, `Source Overwrite`, `Camera #`
- **[Replace and Fit to Fill edit point alignment](./en/replace-fit-to-fill/SKILL.md)** — Align two playheads at normal speed or retime a marked source range to fit fixed timeline boundaries. `Replace`, `Fit to Fill`, `three-point edit`, `four-point edit`
- **[Trim Edit Mode for roll, slip, slide and split edits](./en/split-slip-slide-trims/SKILL.md)** — Roll an audio seam for J and L cuts, slip source frames or slide a clip by trimming its neighbors. `J-cut`, `L-cut`, `roll`, `slip`, `slide`
- **[Take Selector slip, Ripple Take and Finalize Take](./en/take-selector/SKILL.md)** — Store alternatives at one edit, align their source ranges and choose whether switching takes ripples the timeline. `Take Selector`, `Ripple Take`, `slip`, `alternative takes`
- **[Audio Transcription and text-based timeline editing](./en/audio-transcription-editing/SKILL.md)** — Mark source ranges from words, assemble selections and switch to timeline transcription for synchronized edits. `Studio`, `Audio Transcription`, `Text Based Editing`, `subclip`
- **[Multicam Angle Sync, video-only cuts and angle switching](./en/multicam-audio-lock/SKILL.md)** — Sync angles by sound, hold the best audio and replace camera cuts without splitting the mix. `multicam`, `Angle Sync`, `live cutting`, `sound`
- **[Adjustment Clip coverage and Compound Clip nesting](./en/adjustment-compound-clips/SKILL.md)** — Apply an effect across lower tracks or enclose specific clips in an editable nested timeline. `Adjustment Clip`, `Compound Clip`, `Decompose in Place`
- **[Edit Keyframes panel and Bézier curve timing](./en/edit-keyframe-curves/SKILL.md)** — Filter animated parameters, move grouped diamonds and control acceleration independently of endpoint values. `Keyframes`, `Curve Editor`, `Transform`, `easing`
- **[Paste Attributes and keyframe timing across clip lengths](./en/paste-attributes-timing/SKILL.md)** — Transfer selected Inspector settings and preserve or rescale animation timing on multiple clips. `Paste Attributes`, `Maintain Timing`, `Stretch to Fit`, `Ripple Sequence`
- **[Change Clip Speed, reverse playback and Freeze Frame](./en/clip-speed-freeze/SKILL.md)** — Control constant speed, ripple duration and choose between a whole-clip freeze and a bounded hold. `Change Clip Speed`, `Ripple Sequence`, `Freeze Frame`, `reverse`
- **[Retime Speed and Retime Frame curves with Optical Flow](./en/retime-speed-ramp/SKILL.md)** — Set speed points, read frame-curve slope, ease rate changes with Bézier handles and choose a frame interpolation process. `Retime Speed`, `Bézier`, `Optical Flow`, `speed ramp`
- **[Stabilization motion models and cropping limits](./en/stabilization-modes/SKILL.md)** — Choose a motion model and balance camera smoothing, edge crop and correction strength. `Stabilization`, `Perspective`, `Similarity`, `Translation`, `Camera Lock`

### Color

- **[Resolve Color Management input, timeline and output transforms](./en/resolve-color-management/SKILL.md)** — Assign source color spaces for mixed cameras and control automatic or custom transforms to a delivery space. `RCM`, `DaVinci YRGB Color Managed`, `DWG`, `Input Color Space`
- **[Camera RAW decode overrides and BRAW sidecar metadata](./en/camera-raw-decode/SKILL.md)** — Set project defaults, override white balance and exposure per clip, and distinguish grade data from a portable sidecar. `Camera RAW`, `BRAW`, `Decode Using`, `sidecar`
- **[Dual CST grading from Sony S-Log3 through DWG to Rec.709](./en/log-cst-node-tree/SKILL.md)** — Transform camera Log into DaVinci Wide Gamut, grade there and map the result to Rec.709 Gamma 2.4. `CST`, `S-Log3`, `DaVinci Wide Gamut`, `color management`, `Rec.709`
- **[Custom Curves channel linking and intensity](./en/custom-curve-channels/SKILL.md)** — Shape contrast with anchored points, unlink RGB channels and scale a correction without moving its points. `Custom Curves`, `YRGB`, `contrast`, `Gang`
- **[HDR Color Wheels range boundaries and falloff](./en/hdr-wheel-zones/SKILL.md)** — Position overlapping shadow and highlight ranges in stops and soften their transitions against the input histogram. `HDR`, `Zones`, `Exposure`, `Falloff`
- **[Hue vs Hue, Sat, Lum and Luma vs Sat curves](./en/hsl-curves/SKILL.md)** — Sample a range with three points, rotate hue, reshape saturation or adjust luminance by input color. `Curves`, `Hue vs Hue`, `Hue vs Sat`, `Hue vs Lum`, `Lum vs Sat`
- **[Color Warper hue–saturation web and point locks](./en/color-warper-web/SKILL.md)** — Warp hue by angle and saturation by radius while pinning adjacent color samples. `Color Warper`, `Hue-Saturation`, `Chroma-Luma`, `grid`
- **[ColorSlice center, density and subtractive saturation](./en/color-slice-density/SKILL.md)** — Shift the weighting of seven overlapping hue sectors and separate density changes from hue rotation. `ColorSlice`, `Density`, `Den.Depth`, `Skin`
- **[Film Look Creator color and effects blends](./en/film-look-creator/SKILL.md)** — Separate base film response, color adjustments and spatial effects, then isolate the LUT-compatible portion. `Film Look Creator`, `Studio`, `Grain`, `LUT`
- **[Kodak 2383 D65 print LUT, Cineon transform and Halation](./en/kodak-2383-halation/SKILL.md)** — Feed the D65 print LUT a Cineon signal and tune warm highlight fringes separately in Resolve Studio. `Kodak 2383`, `film looks`, `Cineon`, `halation`, `LUT`

### Nodes & Masks

- **[Parallel Mixer and Layer Mixer input priority](./en/parallel-layer-mixers/SKILL.md)** — Branch from a common RGB input and choose equal blending or ordered compositing for overlapping corrections. `Parallel Node`, `Layer Node`, `Key Output`, `Composite Mode`
- **[Group Pre-Clip, Clip, Group Post-Clip and Timeline grades](./en/group-scene-grade/SKILL.md)** — Separate shared input corrections, local trims and output looks across four node graphs. `Group Pre-Clip`, `Group Post-Clip`, `scene grading`, `stills`
- **[RGB Parade matching, Gallery wipes and Shared Nodes](./en/shot-match-shared-nodes/SKILL.md)** — Match local corrections against a still and control which contrast adjustments stay linked across clips. `shot matching`, `Parade`, `stills`, `Shared Nodes`
- **[HSL Qualifier, skin tone indicator and Outside Node inversion](./en/skin-tone-outside-node/SKILL.md)** — Refine a skin matte, judge hue on the vectorscope and cool the surroundings with the inverse key. `skin tone`, `HSL`, `vectorscope`, `Outside Node`, `qualifier`
- **[Power Window softness and Tracker Clip versus Frame modes](./en/tracked-window-relight/SKILL.md)** — Set window falloff, constrain tracked motion and keyframe local drift repairs without shifting the whole track. `Power Window`, `Tracker`, `relighting`, `keyframes`
- **[AI Magic Mask 2 tracking and Alpha Output wiring](./en/magic-mask-title/SKILL.md)** — Track a selection in Studio, refine individual frames and route the key separately from RGB for timeline compositing. `Magic Mask 2`, `Alpha Output`, `Text+`, `occlusion`, `Studio`
- **[Key Mixer matte union, subtraction and intersection](./en/key-mixer-mattes/SKILL.md)** — Combine independent blue key outputs and use the result to restrict a single RGB correction. `Key Mixer`, `Key Input`, `Qualifier`, `Matte`, `Invert`
- **[Color keyframes for dynamic and static exposure trims](./en/dynamic-exposure-trim/SKILL.md)** — Animate only one corrector and use a waveform reference to hold exposure through a light change. `dynamic keyframes`, `exposure`, `waveform`, `Color`
- **[Motion Effects temporal and spatial noise reduction](./en/temporal-spatial-denoise/SKILL.md)** — Separate color speckles from luma grain and inspect removed detail with Highlight Difference in Studio. `temporal NR`, `spatial NR`, `chroma noise`, `Studio`

### Fusion

- **[Fusion MediaIn, Merge apply modes and MediaOut](./en/fusion-merge-pipeline/SKILL.md)** — Wire background, foreground and mask inputs and distinguish alpha compositing from RGB blend math. `Fusion`, `MediaIn`, `Merge`, `MediaOut`, `Apply Mode`
- **[Fusion Polygon masks and Paint Mode operations](./en/fusion-polygon-masks/SKILL.md)** — Chain masks, subtract holes and intersect soft selections before applying an effect. `Polygon`, `Effect Mask`, `Paint Mode`, `Subtract`, `Multiply`
- **[Fusion Spline Editor tangents and independent handles](./en/fusion-spline-handles/SKILL.md)** — Isolate animated channels, reshape Bézier tangents and separate incoming from outgoing motion. `Spline`, `Bézier`, `Smooth`, `Independent Handles`
- **[Text+ Follower character delay and animation order](./en/text-plus-follower/SKILL.md)** — Sequence a single set of text keyframes across characters with fixed spacing or a fixed overall delay. `Text+`, `Follower`, `Modifiers`, `Delay Type`
- **[Text 3D extrusion, lighting and Renderer 3D output](./en/extruded-title-lighting/SKILL.md)** — Build a camera and light rig around Text 3D and render it over live video in Fusion. `Fusion`, `Text 3D`, `lighting`, `Renderer 3D`
- **[Fusion Tracker pattern search and Match Move](./en/fusion-point-tracker/SKILL.md)** — Size pattern and search regions, choose one or two tracking points and apply motion to a foreground or background. `Tracker`, `Match Move`, `Adaptive Mode`, `Stabilize`
- **[Planar Tracker perspective solve, occlusion mask and Corner Pin](./en/planar-screen-replacement/SKILL.md)** — Track rigid texture, exclude occlusions from analysis and pin a second image to four independent corners in Fusion. `Fusion`, `Planar Tracker`, `Corner Pin`, `screen replacement`
- **[Planar Tracker Steady, Paint Clone and inverse motion](./en/steady-clone-paint/SKILL.md)** — Steady a textured plane, clone neighboring pixels and invert the tracked transform to restore motion. `Fusion`, `Paint`, `Clone`, `Planar Tracker`, `cleanup`
- **[Delta Keyer thresholds, Garbage Matte and Solid Matte](./en/delta-keyer-hair/SKILL.md)** — Clean uneven green screen edges with separate garbage and solid mattes while keeping soft alpha detail. `Fusion`, `Delta Keyer`, `green screen`, `garbage matte`, `hair`

### Fairlight

- **[Fairlight input patching, record arming and monitoring](./en/fairlight-input-patching/SKILL.md)** — Map physical inputs to track channels and control what is heard while armed, playing or recording. `Patch Input/Output`, `Track Input`, `Record Arm`, `Input Monitor Style`
- **[Fairlight ADR cue lists, guide routing and layered takes](./en/adr-cues-recording/SKILL.md)** — Define cue boundaries, route a recording input and countdown, then record and audition alternate takes. `ADR`, `Record Source`, `Guide Track`, `cue`, `takes`
- **[Elastic Wave pitch-preserving audio retiming](./en/elastic-wave-retiming/SKILL.md)** — Anchor audio at two boundaries and shift a transient between them while maintaining pitch. `Elastic Wave`, `time points`, `Voice`, `General Purpose`
- **[Voice Isolation and Dialogue Leveler controls](./en/voice-isolation-leveler/SKILL.md)** — Separate speech from background sounds and balance loud and quiet phrases at clip or track level. `Voice Isolation`, `Dialogue Leveler`, `Fairlight`, `dialogue`
- **[Fairlight channel EQ and narrow-band De-Esser](./en/dialogue-eq-de-ess/SKILL.md)** — Sweep a narrow EQ band for room resonance and target sharp S sounds with Fairlight FX De-Esser. `Fairlight`, `dialogue EQ`, `De-Esser`, `resonance`
- **[Fairlight sidechain ducking and −14 LUFS integrated loudness](./en/voice-sidechain-ducking/SKILL.md)** — Learn room noise, drive music compression from dialogue and measure the complete mix in Fairlight. `Fairlight`, `sidechain`, `noise reduction`, `LUFS`, `ducking`
- **[FlexBus routing for full mix and M&E stereo outputs](./en/fairlight-mix-minus/SKILL.md)** — Route dialogue around a music-and-effects bus and map both stereo versions into one master. `Fairlight`, `FlexBus`, `M&E`, `mix minus`, `multitrack export`
- **[Fairlight automation Write, Trim, Snap and Latch](./en/fairlight-mix-automation/SKILL.md)** — Choose absolute or relative recording and control the fader response on release and transport stop. `Fairlight`, `automation`, `Snap`, `Latch`, `fader`
- **[Clip normalization and Deliver loudness optimization](./en/audio-normalization/SKILL.md)** — Preserve relative clip balance or set separate gains and choose how deliverables meet loudness and peak thresholds. `Normalize Audio Levels`, `True Peak`, `LUFS`, `Audio Normalization`

### Deliver

- **[Video and Full data levels versus color space tags](./en/data-levels-tags/SKILL.md)** — Distinguish source interpretation, monitoring range, encoded levels and color metadata to diagnose contrast shifts. `Data Levels`, `Video`, `Full`, `Gamma Tag`, `Deliver`
- **[Individual Clips export with frame handles and unique filenames](./en/individual-clip-handles/SKILL.md)** — Render repeated uses of one source as distinct files with extra frames for editorial revisions. `Individual Clips`, `frame handles`, `dailies`, `DNxHR`, `filenames`
- **[Export Alpha in QuickTime with Straight or Premultiplied RGB](./en/alpha-graphics-master/SKILL.md)** — Preserve translucent edges in a single-clip export and diagnose straight versus premultiplied alpha fringes. `alpha`, `DNxHR 444`, `ProRes 4444`, `transparency`, `Deliver`
- **[Subtitle Settings for separate SRT files and burn-in](./en/bilingual-subtitle-delivery/SKILL.md)** — Export separate subtitle tracks with a clean master and burn only the chosen language into a review file. `subtitles`, `SRT`, `bilingual`, `burn-in`, `render queue`
- **[XML and AAF conform and round-trip presets](./en/xml-aaf-roundtrip/SKILL.md)** — Conform an interchange timeline against referenced or preloaded media and generate return files for picture or sound. `XML`, `AAF`, `conform`, `Premiere`, `Avid`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 媒体

- **[克隆工具的多目标复制与校验和验证](./zh-CN/clone-tool-checksums/SKILL.md)** — 将源文件夹同时复制到多个磁盘，按各目标的报告验证副本。 `克隆工具`, `媒体存储器`, `校验和`, `SHA 256`
- **[智能媒体夹规则与关键词元数据](./zh-CN/smart-bin-keywords/SKILL.md)** — 批量添加关键词，嵌套全部与任一条件，建立动态筛选。 `媒体池`, `关键词`, `智能媒体夹`, `元数据`
- **[场景剪切探测的阈值与剪切点筛选](./zh-CN/scene-cut-detection/SKILL.md)** — 按置信度峰值拆分扁平视频，导入前剔除误判并补上漏切点。 `场景剪切探测`, `媒体存储器`, `剪去`, `剪切点列表`
- **[自动同步音频与单声道映射](./zh-CN/dual-system-sync/SKILL.md)** — 按波形或时间码同步，保留内嵌音频，再将外录声道映射为单声道。 `双系统录音`, `波形同步`, `声道映射`, `单声道`
- **[代理媒体、智能渲染缓存与原片交付](./zh-CN/proxy-smart-cache/SKILL.md)** — 剪辑时用轻量代理，调色时缓存高负载效果，精修交付前切回摄影机原片。 `代理媒体`, `智能缓存`, `DNxHR`, `播放优化`
- **[重新链接所选片段、更改源文件夹与套底锁定](./zh-CN/relink-source-folders/SKILL.md)** — 重映射目录结构未变的路径，搜索移位素材，或单独修正时间线错配片段。 `重新链接`, `媒体离线`, `源文件夹`, `套底锁定`
- **[媒体管理的复制、转码与修剪余量](./zh-CN/media-management-trim/SKILL.md)** — 集中时间线所用素材，保留额外帧并选择是否让时间线重新链接到副本。 `媒体管理`, `转码`, `余量`, `合并`
- **[实时保存、项目备份与时间线恢复](./zh-CN/project-timeline-backups/SKILL.md)** — 设置历史版本保留周期，恢复旧项目、单条时间线或已删除的时间线。 `实时保存`, `项目备份`, `时间线备份`, `项目管理器`
- **[项目存档的媒体选项与 .dra 恢复](./zh-CN/project-archive-dra/SKILL.md)** — 为可移植存档选择原片或代理媒体，恢复项目后保留存档目录中的媒体链接。 `项目管理器`, `项目存档`, `.dra`, `.drp`, `代理媒体`

### 快编与剪辑

- **[快编页源磁带、智能插入与波纹覆盖](./zh-CN/cut-source-tape-edits/SKILL.md)** — 连续浏览整个媒体夹，区分最近切点插入与改变时长的覆盖。 `快编`, `源磁带`, `智能插入`, `波纹覆盖`
- **[快编页同步媒体夹与按时间码源媒体覆盖](./zh-CN/cut-sync-bin/SKILL.md)** — 同步各机位素材，在连续底层剪辑上按同步位置叠加其他机位。 `快编`, `同步媒体夹`, `源媒体覆盖`, `摄影机编号`
- **[替换与适配填充的剪辑点对齐](./zh-CN/replace-fit-to-fill/SKILL.md)** — 保持原速对齐两个播放头，或让标记的源区间变速适配固定的时间线范围。 `替换`, `适配填充`, `三点剪辑`, `四点剪辑`
- **[修剪编辑模式的卷动、滑移、滑动与声画分离剪辑](./zh-CN/split-slip-slide-trims/SKILL.md)** — 卷动音频切点形成 J 切或 L 切，用滑移改变源帧，用滑动联动修剪相邻片段。 `J 切`, `L 切`, `卷动`, `滑移`, `滑动`
- **[镜次选择器的滑移、波纹与完成镜次](./zh-CN/take-selector/SKILL.md)** — 在同一切点存放备选镜次，滑移对齐源区间，决定切换时是否波纹移动后续剪辑。 `镜次选择器`, `波纹`, `滑移`, `备选镜次`
- **[音频转录与基于文本的时间线剪辑](./zh-CN/audio-transcription-editing/SKILL.md)** — 按转录文字标记源区间，组合选段，再切到时间线转录模式联动剪辑。 `Studio`, `音频转录`, `文本剪辑`, `子片段`
- **[多机位角度同步、纯视频剪切与角度替换](./zh-CN/multicam-audio-lock/SKILL.md)** — 按声音同步各机位，保留最佳录音，在不切断混音的情况下更换角度。 `多机位`, `角度同步`, `实时切换`, `音频同步`
- **[调整片段的覆盖范围与复合片段的嵌套](./zh-CN/adjustment-compound-clips/SKILL.md)** — 在下方多条轨道上统一应用效果，或把指定片段封装为可以进入编辑的嵌套时间线。 `调整片段`, `复合片段`, `原位分解`
- **[剪辑页关键帧面板与贝塞尔曲线时序](./zh-CN/edit-keyframe-curves/SKILL.md)** — 筛选动画参数，移动成组关键帧，在保持端点值时调整加速度。 `关键帧`, `曲线编辑器`, `变换`, `缓动`
- **[粘贴属性与不同片长的关键帧时序](./zh-CN/paste-attributes-timing/SKILL.md)** — 向多个片段传递指定检查器参数，保留原动画时序或按目标时长缩放。 `粘贴属性`, `保持时序`, `拉伸以适配`, `波纹`
- **[更改片段速度、倒放与冻结帧](./zh-CN/clip-speed-freeze/SKILL.md)** — 设置恒定速度与波纹时长，区分整段冻结和局部定格。 `更改片段速度`, `波纹`, `冻结帧`, `倒放`
- **[变速控制的速度曲线、源帧位置与光流插帧](./zh-CN/retime-speed-ramp/SKILL.md)** — 用速度点分段，区分速度曲线高度与帧位置曲线斜率，用贝塞尔手柄控制过渡并选择插帧方式。 `重定时曲线`, `变速曲线`, `贝塞尔`, `光流`, `速度点`
- **[画面稳定的运动模型与裁切限制](./zh-CN/stabilization-modes/SKILL.md)** — 选择运动模型，平衡运镜平滑度、边缘裁切与校正强度。 `稳定`, `透视`, `相似`, `平移`, `摄像机锁定`

### 调色

- **[达芬奇色彩管理的输入、时间线与输出转换](./zh-CN/resolve-color-management/SKILL.md)** — 为不同摄影机指定源色彩空间，选择自动或自定义转换并设置交付色彩空间。 `色彩管理`, `RCM`, `输入色彩空间`, `达芬奇宽色域`
- **[Camera RAW 解码覆盖与 BRAW 边车元数据](./zh-CN/camera-raw-decode/SKILL.md)** — 设置项目解码默认值，按片段覆盖白平衡和曝光，并区分项目调色数据与外部边车文件。 `Camera RAW`, `BRAW`, `解码`, `边车文件`
- **[双 CST 调色流程从索尼 S-Log3 经达芬奇宽色域到 Rec.709](./zh-CN/log-cst-node-tree/SKILL.md)** — 把相机 Log 转入 DaVinci 宽色域，在两个色彩空间转换节点之间调色，再映射到 Rec.709 Gamma 2.4。 `色彩空间转换`, `S-Log3`, `DaVinci 宽色域`, `色彩管理`, `Rec.709`
- **[自定义曲线的通道联动与强度](./zh-CN/custom-curve-channels/SKILL.md)** — 用锚点塑造对比度，解除 RGB 通道联动，并在保留曲线形状的前提下缩放校正强度。 `自定义曲线`, `YRGB`, `对比度`, `联动`
- **[HDR 色轮的区域边界与衰减](./zh-CN/hdr-wheel-zones/SKILL.md)** — 依据输入直方图按光圈档位划分暗部与亮部范围，并调整重叠区的过渡。 `HDR`, `区域`, `曝光`, `衰减`
- **[色相对色相、饱和度、亮度与亮度对饱和度曲线](./zh-CN/hsl-curves/SKILL.md)** — 用三个取样点限定范围，按输入颜色偏移色相、改变饱和度或调整亮度。 `曲线`, `色相对色相`, `色相对饱和度`, `色相对亮度`, `亮度对饱和度`
- **[色彩扭曲器的色相饱和度网格与锁点](./zh-CN/color-warper-web/SKILL.md)** — 按角度改变色相，沿半径调整饱和度，并锁住邻近色样。 `色彩扭曲器`, `色相`, `饱和度`, `网格`
- **[色彩切片的中心、密度与减色饱和度](./zh-CN/color-slice-density/SKILL.md)** — 调整七个重叠色相区间的取样权重，分别控制密度与色相偏转。 `色彩切片`, `密度`, `饱和度`, `肤色`
- **[胶片外观创建器的色彩混合与特效混合](./zh-CN/film-look-creator/SKILL.md)** — 分开调节基础胶片响应、色彩调整与空间特效，提取可写入 LUT 的部分。 `胶片外观创建器`, `Studio`, `颗粒`, `LUT`
- **[柯达 2383 D65 印片 LUT、Cineon 转换与光晕](./zh-CN/kodak-2383-halation/SKILL.md)** — 用 Cineon 信号驱动 D65 印片 LUT，再用 Studio 的光晕特效单独调整高光暖边。 `柯达 2383`, `胶片模拟`, `Cineon`, `光晕`, `LUT`

### 节点与遮罩

- **[并行混合器与图层混合器的输入优先级](./zh-CN/parallel-layer-mixers/SKILL.md)** — 从同一 RGB 输入分支，按同等权重混合或按图层顺序合成重叠校正。 `并行节点`, `图层节点`, `键输出`, `合成模式`
- **[片段前群组、片段、片段后群组与时间线调色顺序](./zh-CN/group-scene-grade/SKILL.md)** — 用四级节点图区分组内输入校正、单片段微调、群组风格和整条时间线处理。 `片段前群组`, `片段后群组`, `场景调色`, `静帧`
- **[RGB 分量图匹配、画廊划像与共享节点](./zh-CN/shot-match-shared-nodes/SKILL.md)** — 对照静帧逐片段校正，并用共享节点联动对比度调整。 `镜头匹配`, `分量图`, `静帧`, `共享节点`
- **[HSL 限定器、肤色指示线与外部节点反选](./zh-CN/skin-tone-outside-node/SKILL.md)** — 细化肤色蒙版，用矢量示波器判断偏色，再用反向键信号单独压冷背景。 `肤色`, `HSL`, `矢量示波器`, `外部节点`, `限定器`
- **[窗口柔化与跟踪器的片段、帧模式](./zh-CN/tracked-window-relight/SKILL.md)** — 设置窗口柔化，约束跟踪运动类型，并用关键帧局部修正漂移，保持其他帧的位置。 `窗口`, `跟踪器`, `局部补光`, `关键帧`
- **[AI 神奇遮罩 2 跟踪与 Alpha 输出接线](./zh-CN/magic-mask-title/SKILL.md)** — 在 Studio 中跟踪选区、逐帧修补，并将键信号与 RGB 分开输出到时间线合成。 `神奇遮罩`, `Alpha 输出`, `Text+`, `文字遮挡`, `Studio`
- **[键混合器的遮罩并集、相减与交集](./zh-CN/key-mixer-mattes/SKILL.md)** — 组合多路独立的蓝色键输出，用结果限制单个 RGB 校正节点。 `键混合器`, `键输入`, `限定器`, `蒙版`, `反转`
- **[调色页动态与静态关键帧的曝光补偿](./zh-CN/dynamic-exposure-trim/SKILL.md)** — 只给一个校正器打关键帧，参照波形图稳定光线变化过程中的曝光。 `动态关键帧`, `曝光补偿`, `波形图`, `调色`
- **[运动特效的时域降噪与空域降噪](./zh-CN/temporal-spatial-denoise/SKILL.md)** — 在 Studio 中分开处理彩噪与亮度噪点，用突出显示差异检查误删的纹理。 `时域降噪`, `空域降噪`, `彩噪`, `Studio`

### 特效合成

- **[Fusion 媒体输入、合并模式与媒体输出](./zh-CN/fusion-merge-pipeline/SKILL.md)** — 连接背景、前景和遮罩输入，区分 Alpha 合成与 RGB 混合算法。 `Fusion`, `媒体输入`, `合并`, `媒体输出`, `应用模式`
- **[Fusion 多边形遮罩与绘制模式运算](./zh-CN/fusion-polygon-masks/SKILL.md)** — 串联遮罩，用相减挖空，用相乘取柔边交集，再限制效果区域。 `多边形`, `效果遮罩`, `绘制模式`, `相减`, `相乘`
- **[Fusion 样条线编辑器的切线与独立手柄](./zh-CN/fusion-spline-handles/SKILL.md)** — 单独显示动画通道，调整贝塞尔切线，分开控制进入和离开关键帧的速度。 `样条线`, `贝塞尔`, `平滑`, `独立手柄`
- **[Text+ 跟随器的字符延迟与动画顺序](./zh-CN/text-plus-follower/SKILL.md)** — 用一组文字关键帧驱动逐字动画，设置固定字符间隔或固定首尾延迟。 `Text+`, `跟随器`, `修改器`, `延迟类型`
- **[三维文字挤出、场景照明与渲染器 3D 输出](./zh-CN/extruded-title-lighting/SKILL.md)** — 用 Text 3D、摄像机与平行光创建立体文字，渲染为二维图像后叠加到实拍画面。 `Fusion`, `三维文字`, `灯光`, `渲染器3D`
- **[Fusion 点跟踪器的图案搜索与运动匹配](./zh-CN/fusion-point-tracker/SKILL.md)** — 设置图案框与搜索框，选择单点或双点跟踪，把运动应用于前景或用于稳定背景。 `跟踪器`, `运动匹配`, `自适应模式`, `稳定`
- **[平面跟踪器的透视解算、遮挡蒙版与四角定位](./zh-CN/planar-screen-replacement/SKILL.md)** — 依据刚性纹理跟踪运动，排除遮挡对分析的干扰，并用四个角点定位替换图像。 `Fusion`, `平面跟踪器`, `四角定位`, `屏幕替换`
- **[平面跟踪器稳定、绘制克隆与反向变换](./zh-CN/steady-clone-paint/SKILL.md)** — 先稳定纹理平面，克隆相邻像素，再反转稳定变换恢复运动。 `Fusion`, `绘制`, `克隆`, `平面跟踪`, `擦除`
- **[Delta 键控器的阈值、垃圾蒙版与实色蒙版](./zh-CN/delta-keyer-hair/SKILL.md)** — 分别用垃圾蒙版和实色蒙版清理绿幕杂物与主体破洞，保留半透明发丝。 `Fusion`, `Delta 键控器`, `绿幕`, `垃圾蒙版`, `发丝`

### 音频后期

- **[Fairlight 输入分配、录音待命与监听](./zh-CN/fairlight-input-patching/SKILL.md)** — 将硬件输入分配给轨道声道，选择待命、播放与录音时的监听源。 `分配输入输出`, `轨道输入`, `录音待命`, `输入监听`
- **[Fairlight ADR 提示列表、引导音路由与分层录音](./zh-CN/adr-cues-recording/SKILL.md)** — 定义提示范围，分配录音输入和倒数提示音，再分层录制和试听多个镜次。 `ADR`, `录制源`, `引导轨`, `提示`, `镜次`
- **[弹性声波保音高变速](./zh-CN/elastic-wave-retiming/SKILL.md)** — 固定两侧时间点，移动中间瞬态，在保持音高的前提下局部伸缩音频。 `弹性声波`, `时间点`, `人声`, `通用`
- **[人声分离与对白平衡器控制](./zh-CN/voice-isolation-leveler/SKILL.md)** — 在片段或轨道级分离人声与背景声，分别处理过响与过轻的对白。 `人声分离`, `对白平衡器`, `Fairlight`, `对白`
- **[Fairlight 轨道均衡器与窄带去齿音](./zh-CN/dialogue-eq-de-ess/SKILL.md)** — 用窄带扫频找到房间共振，再用 Fairlight FX 去齿音插件处理刺耳的嘶声。 `Fairlight`, `对白均衡`, `去齿音`, `共振`
- **[Fairlight 侧链闪避与 −14 LUFS 整体响度](./zh-CN/voice-sidechain-ducking/SKILL.md)** — 采集底噪，用对白触发音乐压缩，再用 Fairlight 响度计测量整段节目。 `Fairlight`, `侧链压缩`, `降噪`, `响度`, `音乐闪避`
- **[FlexBus 全混与国际声双立体声总线路由](./zh-CN/fairlight-mix-minus/SKILL.md)** — 让对白绕过音乐音效总线，将全混和无对白版本映射到同一母版的两条立体声音轨。 `Fairlight`, `灵活总线`, `M&E`, `国际声`, `多音轨交付`
- **[Fairlight 自动化的写入、修剪、吸附与锁存](./zh-CN/fairlight-mix-automation/SKILL.md)** — 选择绝对或相对录制，设置松开推子和停止播放时的自动化行为。 `Fairlight`, `自动化`, `吸附`, `锁存`, `推子`
- **[片段音量标准化与交付响度优化](./zh-CN/audio-normalization/SKILL.md)** — 保留片段相对音量或分别设定增益，选择交付时如何满足响度与峰值限制。 `音频电平标准化`, `真峰值`, `LUFS`, `响度优化`

### 交付

- **[视频与完整数据电平及色彩空间标签](./zh-CN/data-levels-tags/SKILL.md)** — 区分源文件解读、监看范围、编码电平与色彩元数据，定位对比度偏差。 `数据电平`, `视频`, `完整`, `伽马标签`, `交付`
- **[多个单独片段导出的头尾余量与独特文件名](./zh-CN/individual-clip-handles/SKILL.md)** — 把同一素材多次使用的区间分别输出，保留额外帧供后续修改切点。 `多个单独片段`, `头尾余量`, `样片`, `批量导出`, `文件名`
- **[QuickTime 导出 Alpha 与直接、预乘模式](./zh-CN/alpha-graphics-master/SKILL.md)** — 单个片段导出时保留半透明边缘，排查直接与预乘 Alpha 解读不一致造成的黑白边。 `透明通道`, `DNxHR 444`, `ProRes 4444`, `预乘`, `交付`
- **[字幕设置中的多轨 SRT 外挂与单轨烧录](./zh-CN/bilingual-subtitle-delivery/SKILL.md)** — 无字母版配套导出两条独立字幕文件，审片版只烧录指定语言。 `字幕`, `SRT`, `双语交付`, `烧录`, `渲染队列`
- **[XML 与 AAF 套底及往返交付预设](./zh-CN/xml-aaf-roundtrip/SKILL.md)** — 用交换文件引用的媒体或预载原片套底，并为画面或声音后期生成回传文件。 `XML`, `AAF`, `套底`, `Premiere`, `Avid`
