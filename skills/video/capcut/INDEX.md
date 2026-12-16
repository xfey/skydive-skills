# CapCut Desktop / 剪映专业版 — Skills Index

Desktop video editing for beat-synced cuts, layered transitions, color grading, captions and dialogue mixing.

桌面视频剪辑，涵盖变速卡点、多轨合成、蒙版转场、调色、字幕与人声混音。

- **Category**: `video`
- **Languages**: `en`, `zh-CN`
- **Skills**: 55

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Timeline Editing

- **[Main track magnet, linkage and snapping](./en/magnetic-timeline/SKILL.md)** — Combine Main track magnet, linkage, snapping and track locks to control which clips follow a deletion. `Main track magnet`, `Auto linkage`, `ripple delete`, `Auto snapping`, `lock track`
- **[Scene detection and range export](./en/scene-detection-selects/SKILL.md)** — Detect baked-in cuts, repair flash-frame splits and export clean ranges without rebuilding the timeline. `Split scenes`, `scene detection`, `selects`, `In and Out`, `export`
- **[Transcript-based editing and pause trimming](./en/transcript-rough-cut/SKILL.md)** — Remove repeated phrases, filler words and excess silence through time-linked transcript selections. `Transcript-based editing`, `filler words`, `pauses`, `rough cut`, `B-roll`
- **[J and L cuts with detached audio](./en/split-edits/SKILL.md)** — Offset picture edits from audio edits using trim handles while keeping the remaining source frames in sync. `J cut`, `L cut`, `Extract audio`, `trim handles`, `dialogue`
- **[Multi-camera synchronization and angle switching](./en/multicam-interview/SKILL.md)** — Create a multi-camera clip from audio or clip markers and switch video angles over a continuous audio track. `multicam`, `Create multi-camera clip`, `sync`, `angles`, `switching`
- **[Automatic beat markers and frame-accurate cuts](./en/beat-marker-montage/SKILL.md)** — Detect beats, add manual markers and align clip boundaries or internal frames without changing speed. `beats`, `beat markers`, `montage`, `rhythm`, `snapping`
- **[Custom speed curves and beat alignment](./en/beat-speed-ramp/SKILL.md)** — Set speed and duration with custom curve points, then align two retimed frames to fixed audio markers. `speed ramp`, `velocity`, `beat sync`, `Custom`, `slow motion`
- **[Smooth slow motion with Optical flow and Frame blending](./en/optical-flow-slow-motion/SKILL.md)** — Calculate the slowest speed that preserves unique frames and compare interpolation modes on moving edges. `Smooth slow-mo`, `Optical flow`, `Frame blending`, `frame rate`, `interpolation`
- **[Seamless video loops with an internal crossfade](./en/seamless-video-loop/SKILL.md)** — Swap the two halves of a moving texture and dissolve the mismatched ends inside the loop. `seamless loop`, `opacity`, `crossfade`, `Reverse`, `background`

### Motion & Transitions

- **[Compound clips and eased transform keyframes](./en/compound-clip-zoom/SKILL.md)** — Nest synchronized video and graphics, then match Scale and Position curves on the compound clip. `compound clip`, `keyframe graphs`, `ease out`, `zoom`, `motion`
- **[Camera shake with decaying position keyframes](./en/impact-shake/SKILL.md)** — Alternate position offsets on an oversized clip and return the camera to rest within eight frames. `camera shake`, `impact`, `Position`, `keyframes`, `overscan`
- **[Motion tracking, anchor selection and reacquisition](./en/tracked-callout/SKILL.md)** — Set the tracking box, direction and scale behavior for a text layer, then restart tracking after occlusion. `motion tracking`, `callout`, `text tracking`, `occlusion`, `drift`
- **[Local mosaic and blur with animated masks](./en/moving-mosaic/SKILL.md)** — Confine Mosaic or Blur to a compound clip and keyframe the mask through changes of speed and size. `Mosaic`, `Blur`, `mask keyframes`, `Circle`, `Invert`
- **[Horizontal mask transitions with position and feather controls](./en/foreground-mask-wipe/SKILL.md)** — Keyframe the mask boundary across overlapping shots and control reveal direction, tilt and edge softness. `mask transition`, `wipe`, `Horizontal`, `feather`, `keyframes`
- **[Whip pan transitions with paired X keyframes](./en/whip-pan-transition/SKILL.md)** — Accelerate the outgoing image and brake the incoming one with matched horizontal motion and a short blur. `whip pan`, `directional blur`, `Position`, `transition`, `keyframes`
- **[Zoom match cuts with Scale and Position](./en/zoom-match-transition/SKILL.md)** — Use a semitransparent reference frame to align two clips and carry zoom direction across the cut. `zoom transition`, `match cut`, `Scale`, `Position`, `opacity`
- **[Stabilization modes and crop control](./en/stabilize-handheld/SKILL.md)** — Compare Minimum cut, Recommended and Most stable by retained framing, residual shake and edge distortion. `Stabilize`, `Minimum cut`, `Recommended`, `Most stable`, `crop`
- **[Auto reframe and manual 9:16 tracking](./en/auto-reframe-vertical/SKILL.md)** — Convert 16:9 footage to 9:16, correct drift with Position keys and use canvas fill when cropping removes essential content. `Auto reframe`, `9:16`, `vertical`, `Position`, `canvas blur`

### Masks & Cutouts

- **[Blend modes and overlay opacity](./en/blend-light-overlays/SKILL.md)** — Compare Screen, Multiply and Overlay by neutral background color, then animate opacity across a cut. `Blend`, `Screen`, `Multiply`, `Overlay`, `light leaks`
- **[Picture-in-picture borders and drop shadows](./en/framed-picture-in-picture/SKILL.md)** — Use rectangular masks and opacity to build an inset with independently adjustable border width and shadow offset. `picture in picture`, `border`, `drop shadow`, `Rectangle`, `compound clip`
- **[Custom Pen masks, inversion and feathering](./en/pen-mask-window/SKILL.md)** — Trace irregular boundaries, switch the visible side and refine an opening for background replacement. `Pen`, `custom mask`, `Invert`, `Feather`, `background replacement`
- **[Split screens with Rectangle and Mirror masks](./en/three-panel-split/SKILL.md)** — Set fixed panel boundaries and adjust framing independently inside each panel. `split screen`, `Mirror`, `Rectangle`, `triptych`, `mask`
- **[Split-screen cloning with a feathered mask](./en/clone-yourself/SKILL.md)** — Align two locked-camera takes, isolate complementary regions and use a masked freeze to extend one layer. `clone yourself`, `Horizontal`, `Feather`, `Freeze`, `split screen`
- **[Clean plate repair with a masked freeze frame](./en/clean-plate-repair/SKILL.md)** — Patch a locked shot with a feathered still, limit its duration and restore foreground crossings. `object removal`, `Freeze`, `clean plate`, `AI remove`, `mask`
- **[Chroma key sampling, intensity and edge refinement](./en/green-screen-key/SKILL.md)** — Combine a rough mask with Chroma key and tune the edge against contrasting backgrounds. `Chroma key`, `green screen`, `Remove BG`, `mask`, `feather`
- **[Custom cutouts and layered parallax](./en/cutout-parallax/SKILL.md)** — Refine a custom cutout, fill the background hole and move the two depth planes at different speeds. `parallax`, `Custom removal`, `photo animation`, `keyframes`, `depth`
- **[Freeze frames and cutout transitions](./en/freeze-cutout-reveal/SKILL.md)** — Animate a first-frame cutout over the previous clip, then match its final transform to the incoming video. `freeze frame`, `cutout transition`, `Auto removal`, `match cut`, `keyframes`
- **[Text behind a subject with Auto removal](./en/text-behind-subject/SKILL.md)** — Composite text between the source and an aligned foreground cutout, then animate the text inside a compound clip. `text behind subject`, `Auto removal`, `compound clip`, `title`, `depth`
- **[Video-filled text with a compound Chroma key](./en/video-inside-text/SKILL.md)** — Key a solid title inside a compound clip and animate the footage independently through its letter shapes. `video inside text`, `Chroma key`, `title`, `compound clip`, `knockout`

### Text & Captions

- **[Text templates and reusable style presets](./en/lower-third-preset/SKILL.md)** — Save editable text styles as presets and reuse clip pairs when timing or animation must also be preserved. `Text templates`, `Save as preset`, `lower third`, `typography`, `animation`
- **[Auto captions, shared styling and keyword animation](./en/caption-highlights/SKILL.md)** — Correct auto captions by phrase, apply a shared style and animate one word on its own text layer. `auto captions`, `Apply to all captions`, `keyword highlight`, `subtitles`, `text animation`
- **[Bilingual caption generation and paired timing](./en/bilingual-captions/SKILL.md)** — Generate bilingual captions, correct translation boundaries and balance the two lines in portrait video. `bilingual captions`, `translation`, `Auto captions`, `line breaks`, `subtitles`
- **[SRT import, timing correction and caption export](./en/srt-round-trip/SKILL.md)** — Diagnose a fixed offset or a changed cut, adjust caption blocks and deliver clean video plus a timed subtitle file. `SRT`, `Import file`, `Caption export`, `subtitles`, `timing`
- **[Auto lyrics and keyframed karaoke highlighting](./en/karaoke-lyrics/SKILL.md)** — Use Auto lyrics for phrase timing and a masked color copy to follow uneven syllables. `Auto lyrics`, `karaoke`, `mask`, `highlight`, `syllables`

### Audio

- **[External audio synchronization and drift correction](./en/sync-external-audio/SKILL.md)** — Align external audio by waveform and correct constant or cumulative timing offsets separately. `Sync video and audio`, `WAV`, `drift`, `waveform`, `dual system`
- **[Audio channel mapping and dual-mono separation](./en/repair-one-sided-audio/SKILL.md)** — Route one recorded channel to both ears or duplicate a stereo recording to mix two microphones independently. `Audio channels`, `one-sided audio`, `dual mono`, `stereo`, `microphone`
- **[Voice-over recording, noise reduction and fades](./en/record-clean-voiceover/SKILL.md)** — Record against picture, compare Reduce noise and Enhance voice, then hide joins in consistent room tone. `voiceover`, `Record`, `Reduce noise`, `Enhance voice`, `room tone`
- **[Text to speech generation and timing](./en/timed-text-to-speech/SKILL.md)** — Generate speech phrase by phrase, fix pronunciation in a separate script and retime only the line that overruns. `Text to speech`, `narration`, `timing`, `pronunciation`, `dubbing`
- **[Vocal isolation, loudness normalization and music ducking](./en/dialogue-music-ducking/SKILL.md)** — Isolate speech when needed, normalize dialogue clips and build a four-point music dip around each phrase. `audio ducking`, `Normalize loudness`, `vocal isolation`, `volume`, `voice-over`
- **[Voice filters and tempo-synced echo](./en/voice-effect-echo/SKILL.md)** — Apply a voice filter to a separate copy and control echo spacing and attenuation with clip offsets and volume. `Voice changer`, `Voice filters`, `echo`, `pitch`, `delay`
- **[Bar-aligned music loops and crossfades](./en/loop-music-bed/SKILL.md)** — Join matching downbeats, preserve a reverb tail and keep the original musical ending. `music loop`, `downbeat`, `crossfade`, `beat markers`, `soundtrack`
- **[Sound effects layering and transient alignment](./en/layer-transition-sfx/SKILL.md)** — Align three sound effects by their waveform peaks, stagger their starts and leave space for speech. `sound design`, `Sound effects`, `whoosh`, `impact`, `waveform`

### Color & Retouch

- **[Video noise reduction and motion detail](./en/low-light-denoise/SKILL.md)** — Compare video noise reduction on moving edges and lift dark detail only after choosing a strength. `Reduce image noise`, `low light`, `grain`, `sharpen`, `shadows`
- **[RGB parade and primary color wheels](./en/color-wheel-balance/SKILL.md)** — Diagnose a cast by tonal range and adjust Shadows, Midtones or Highlights while monitoring neutral areas. `Color wheels`, `RGB parade`, `scopes`, `shadows`, `white balance`
- **[HSL color ranges and luma curves](./en/hsl-curve-grade/SKILL.md)** — Adjust hue, saturation and brightness by color range, then shape contrast with a three-point luma curve. `color grading`, `HSL`, `curves`, `luma`, `contrast`
- **[LUT conversion and shared adjustment layers](./en/lut-adjustment-layer/SKILL.md)** — Apply a camera-specific conversion LUT only to Log footage, then span mixed cameras with a custom adjustment. `LUT`, `adjustment layer`, `Log`, `Rec.709`, `color grading`
- **[Color match and selective attribute transfer](./en/match-camera-color/SKILL.md)** — Choose a reference frame for Color match, refine mixed lighting and transfer the correction without copying transforms. `Color match`, `reference frame`, `Paste attributes`, `white balance`, `multicam`
- **[Selective HSL adjustment with a moving mask](./en/selective-recolor/SKILL.md)** — Combine spatial masking and hue-range selection to isolate a color change from similar areas outside the mask. `secondary correction`, `HSL`, `selective color`, `mask`, `hue`
- **[Face retouching and smoothing intensity](./en/portrait-retouch/SKILL.md)** — Set smoothing against fine texture and reduce it around interruptions in face detection. `Retouch`, `Face`, `Smooth`, `portrait`, `skin`

### Media & Export

- **[Missing media and folder-based relinking](./en/relink-moved-media/SKILL.md)** — Reconnect missing media folder by folder and avoid confusing identically named camera files or proxies. `Media lost`, `Link to media`, `relink`, `migration`, `offline`
- **[Proxy editing and 4K preview performance](./en/proxy-4k-playback/SKILL.md)** — Separate source decoding from effects load, reduce preview cost and return to originals for detail work. `proxy`, `Performance`, `4K`, `playback`, `hardware decoding`
- **[Project duplication and in-place clip replacement](./en/reusable-project-template/SKILL.md)** — Build a reusable local template by duplicating a project and replacing clips within fixed timeline boundaries. `Duplicate`, `Replace clip`, `project template`, `placeholders`, `series`
- **[Cover framing and still-frame export](./en/cover-still-frame/SKILL.md)** — Choose a sharp frame, protect the central crop and export a PNG without adding a still to the running video. `Cover`, `Export still frame`, `thumbnail`, `PNG`, `title`
- **[Export bitrate comparison and file size estimation](./en/export-bitrate-test/SKILL.md)** — Mark a short range, compare two H.264 exports at fixed resolution and estimate the size of the full video. `Export`, `bitrate`, `H.264`, `4K`, `In and Out`
- **[Transparent video export and alpha verification](./en/transparent-overlay-export/SKILL.md)** — Isolate an animated graphic, use an alpha-capable export when offered and test its edges over two backgrounds. `alpha channel`, `transparency`, `MOV`, `overlay`, `export`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 时间线剪辑

- **[主轨磁吸、联动与自动吸附](./zh-CN/magnetic-timeline/SKILL.md)** — 配合主轨磁吸、联动、自动吸附和锁轨，控制删片段时哪些素材前移。 `主轨磁吸`, `联动`, `波纹删除`, `自动吸附`, `锁定轨道`
- **[智能分割与片段范围导出](./zh-CN/scene-detection-selects/SKILL.md)** — 自动识别成片切点，修正闪光误切，再用出入点单独导出所需镜头。 `智能分割`, `镜头识别`, `片段提取`, `出入点`, `片段导出`
- **[智能剪口播与停顿修剪](./zh-CN/transcript-rough-cut/SKILL.md)** — 用文字定位音画区间，删重复句、语气词并缩短过长停顿。 `智能剪口播`, `口播剪辑`, `文字剪辑`, `语气词`, `气口`
- **[分离音频与 J 型、L 型剪辑](./zh-CN/split-edits/SKILL.md)** — 分离并锁定音频，用修剪手柄错开画面与声音切点，保留片段内部同步。 `J 型剪辑`, `L 型剪辑`, `分离音频`, `声画分离`, `修剪手柄`
- **[多机位同步与机位切换](./zh-CN/multicam-interview/SKILL.md)** — 用音频或片段标记创建多机位片段，切换画面时保持独立音轨连续。 `多机位剪辑`, `创建多机位片段`, `音频同步`, `机位同步`, `切机位`
- **[自动踩点与剪辑点吸附](./zh-CN/beat-marker-montage/SKILL.md)** — 自动检测节拍，手动补标记，保持原速对齐片段边缘和内部目标帧。 `自动踩点`, `音乐卡点`, `标记`, `混剪`, `节奏`
- **[曲线变速与节拍对齐](./zh-CN/beat-speed-ramp/SKILL.md)** — 用自定义控制点调节速度和区间时长，变速后将两个目标帧分别对齐音频标记。 `曲线变速`, `自定义`, `变速卡点`, `慢动作`, `踩点`
- **[智能补帧的光流法与帧混合](./zh-CN/optical-flow-slow-motion/SKILL.md)** — 按源帧率计算无需补帧的慢放下限，用运动边缘比较两种补帧模式。 `智能补帧`, `光流法`, `帧混合`, `慢动作`, `帧率`
- **[视频无缝循环与内部叠化](./zh-CN/seamless-video-loop/SKILL.md)** — 交换动态纹理的前后两半，在循环内部叠化首尾差异。 `无缝循环`, `不透明度`, `叠化`, `倒放`, `动态背景`

### 动效与转场

- **[复合片段的整体变换与关键帧缓出](./zh-CN/compound-clip-zoom/SKILL.md)** — 将同步的画面与图文嵌套，在复合片段外层统一缩放和位置曲线。 `复合片段`, `关键帧曲线`, `缓出`, `运镜`, `推近`
- **[位置关键帧震屏与振幅衰减](./zh-CN/impact-shake/SKILL.md)** — 预留裁切余量，用交替减小的位置偏移在八帧内收住震动。 `震屏`, `撞击感`, `位置`, `关键帧`, `画面抖动`
- **[运动跟踪的锚点选择与遮挡重锁](./zh-CN/tracked-callout/SKILL.md)** — 为文本图层设置跟踪框、方向和缩放方式，在遮挡后重新框选目标并跟踪。 `运动跟踪`, `文字跟踪`, `标注`, `遮挡`, `跟踪漂移`
- **[局部马赛克、模糊与蒙版跟随](./zh-CN/moving-mosaic/SKILL.md)** — 将马赛克或模糊限制在复合片段内，按目标位移和大小调整蒙版关键帧。 `局部马赛克`, `模糊`, `蒙版关键帧`, `圆形`, `反转`
- **[线性蒙版转场与边缘跟随](./zh-CN/foreground-mask-wipe/SKILL.md)** — 在镜头重叠区给蒙版边界打关键帧，用反转、旋转和羽化控制揭示方向及边缘过渡。 `遮挡转场`, `线性蒙版`, `关键帧`, `羽化`, `运镜`
- **[甩镜转场的水平位移与方向控制](./zh-CN/whip-pan-transition/SKILL.md)** — 用同向横移衔接前镜加速和后镜减速，只在切口附近加模糊。 `甩镜转场`, `方向模糊`, `横移`, `位置关键帧`, `运镜`
- **[缩放匹配转场与位置对齐](./zh-CN/zoom-match-transition/SKILL.md)** — 用半透明参考帧对齐两段素材，通过缩放和位置关键帧延续推拉方向。 `缩放转场`, `匹配剪辑`, `推近`, `位置`, `不透明度`
- **[防抖模式与裁切范围](./zh-CN/stabilize-handheld/SKILL.md)** — 按保留画幅、残余抖动和边缘形变比较最小裁剪、推荐与最稳定三档防抖。 `防抖`, `最小裁剪`, `推荐`, `最稳定`, `运镜`
- **[智能裁剪与横屏转竖屏关键帧跟随](./zh-CN/auto-reframe-vertical/SKILL.md)** — 将 16:9 转成 9:16，用位置关键帧修正跟随漂移，裁切损失过多时改用背景填充。 `智能裁剪`, `横屏转竖屏`, `位置关键帧`, `主体跟随`, `背景填充`

### 蒙版与抠像

- **[混合模式与不透明度](./zh-CN/blend-light-overlays/SKILL.md)** — 按底色选择滤色、正片叠底或叠加，给不透明度打关键帧控制混合强度。 `混合模式`, `滤色`, `正片叠底`, `叠加`, `漏光`
- **[画中画边框与投影](./zh-CN/framed-picture-in-picture/SKILL.md)** — 用矩形蒙版和不透明度分别控制画中画边框宽度、投影偏移和虚实。 `画中画`, `白边`, `投影`, `矩形蒙版`, `复合片段`
- **[钢笔蒙版的闭合路径、反转与羽化](./zh-CN/pen-mask-window/SKILL.md)** — 沿不规则轮廓绘制闭合路径，反转保留区域，用羽化修整换背景的边缘。 `钢笔蒙版`, `自定义蒙版`, `反转`, `羽化`, `换背景`
- **[矩形蒙版与镜面蒙版分屏](./zh-CN/three-panel-split/SKILL.md)** — 固定分屏边界，在各分区内独立调节画面构图。 `三分屏`, `镜面蒙版`, `矩形蒙版`, `多屏拼接`, `画中画`
- **[线性蒙版分身与接缝羽化](./zh-CN/clone-yourself/SKILL.md)** — 对齐固定机位素材，用线性蒙版保留互补区域，必要时用同一蒙版的定格延长一层。 `分身术`, `线性蒙版`, `羽化`, `定格`, `同框`
- **[定格补画与局部蒙版修复](./zh-CN/clean-plate-repair/SKILL.md)** — 从固定镜头取干净帧，用羽化蒙版局部修补，前景遮挡处分段处理。 `去杂物`, `定格`, `空镜补画`, `智能消除`, `蒙版`
- **[色度抠图的取色、强度与边缘控制](./zh-CN/green-screen-key/SKILL.md)** — 用矩形蒙版限定取色区域，调节抠像强度、阴影与羽化，用深浅底色检查边缘。 `色度抠图`, `绿幕`, `抠像`, `蒙版`, `羽化`
- **[自定义抠像与分层视差](./zh-CN/cutout-parallax/SKILL.md)** — 用自定义抠像细修前景，补齐背景空洞，再让远近两层以不同速度移动。 `照片视差`, `自定义抠像`, `照片运镜`, `关键帧`, `立体感`
- **[定格抠像与切点对位](./zh-CN/freeze-cutout-reveal/SKILL.md)** — 用首帧定格抠像提前入场，让动画末帧的变换参数与下一段视频对齐。 `定格转场`, `抠像入场`, `智能抠像`, `首帧`, `关键帧`
- **[智能抠像与文字前后遮挡](./zh-CN/text-behind-subject/SKILL.md)** — 将文字置于原片和同步前景抠像之间，在复合片段内独立控制文字动画。 `主体遮挡文字`, `智能抠像`, `复合片段`, `文字穿插`, `关键帧`
- **[复合片段色度抠图与镂空文字](./zh-CN/video-inside-text/SKILL.md)** — 在复合片段内用纯色文字做色度抠图，让下层画面在字形里独立移动。 `镂空文字`, `文字蒙版`, `色度抠图`, `复合片段`, `开场大字`

### 文本与字幕

- **[文字模板与自定义样式预设](./zh-CN/lower-third-preset/SKILL.md)** — 将可编辑的文字样式存为预设，需要保留时长和入出场动画时复制对应文本片段。 `文字模板`, `存为预设`, `人名条`, `文本样式`, `出入场动画`
- **[智能字幕批量样式与关键词动画](./zh-CN/caption-highlights/SKILL.md)** — 校正智能字幕的断句和时间，再用独立文本轨给重读词做回弹动画。 `智能字幕`, `识别字幕`, `应用到全部`, `关键词`, `弹字动画`
- **[双语字幕识别、翻译与同步断句](./zh-CN/bilingual-captions/SKILL.md)** — 生成双语字幕，校正译文断句，在竖屏中设置原文和译文的位置与行距。 `双语字幕`, `字幕翻译`, `识别字幕`, `断句`, `中英字幕`
- **[SRT 本地字幕导入、校时与导出](./zh-CN/srt-round-trip/SKILL.md)** — 区分整体偏移和剪辑改动，移动字幕片段，分别导出无字视频和带时间码的字幕文件。 `本地字幕`, `SRT`, `字幕导出`, `时间码`, `外挂字幕`
- **[歌词识别与逐字扫色关键帧](./zh-CN/karaoke-lyrics/SKILL.md)** — 歌词识别确定整句时间，叠加彩色副本，用蒙版关键帧跟随每个字的长短。 `歌词识别`, `卡拉OK`, `逐字变色`, `蒙版`, `歌词字幕`

### 音频

- **[视音频对齐与外录漂移校正](./zh-CN/sync-external-audio/SKILL.md)** — 按波形同步外录，区分并修正固定偏移与累积漂移。 `视音频对齐`, `外录`, `音画不同步`, `波形`, `漂移`
- **[音频声道映射与双单声道分轨](./zh-CN/repair-one-sided-audio/SKILL.md)** — 把有效声道送到双耳，或复制双麦录音，分别控制左右两支麦克风。 `音频声道`, `单边人声`, `双麦`, `左右声道`, `单声道`
- **[旁白录音、降噪与接缝淡化](./zh-CN/record-clean-voiceover/SKILL.md)** — 对画面分句录音，分别试听降噪和人声美化，用环境底声衔接录音。 `录音`, `旁白`, `降噪`, `人声美化`, `底噪`
- **[文本朗读与分句时长控制](./zh-CN/timed-text-to-speech/SKILL.md)** — 分句生成配音，分开处理发音稿和显示稿，只修正超时的一句。 `文本朗读`, `配音`, `多音字`, `断句`, `声画同步`
- **[人声分离、响度统一与配乐压低](./zh-CN/dialogue-music-ducking/SKILL.md)** — 先分离人声、统一多段口播响度，再用四个音量关键帧给每句话让出空间。 `人声分离`, `响度统一`, `音量关键帧`, `背景音乐`, `口播混音`
- **[变声音色与节拍延迟回声](./zh-CN/voice-effect-echo/SKILL.md)** — 在副本上应用变声，用片段偏移控制回声间隔，用音量控制逐次衰减。 `变声`, `音色`, `回声`, `音调`, `延迟`
- **[整小节配乐循环与交叉淡化](./zh-CN/loop-music-bed/SKILL.md)** — 对齐相似乐句的强拍，保留混响尾音和原曲收尾。 `配乐循环`, `强拍`, `交叉淡化`, `卡点`, `配乐延长`
- **[多轨音效叠加与瞬态对齐](./zh-CN/layer-transition-sfx/SKILL.md)** — 按波形峰值对齐三层音效，错开起点，让转场有力度又不压台词。 `音效设计`, `转场音效`, `呼啸`, `撞击`, `波形`

### 调色与美颜

- **[视频降噪强度与运动细节](./zh-CN/low-light-denoise/SKILL.md)** — 用移动边缘比较视频降噪强度，再提亮暗部，避免夜景出现拖影。 `视频降噪`, `夜景`, `噪点`, `锐化`, `阴影`
- **[RGB 分量示波器与一级色轮](./zh-CN/color-wheel-balance/SKILL.md)** — 按明暗区域判断偏色，监看中性色的通道高度，分别调节暗部、中灰和亮部。 `色轮`, `示波器`, `RGB 分量`, `暗部`, `偏色`
- **[HSL 分色调节与亮度曲线](./zh-CN/hsl-curve-grade/SKILL.md)** — 按颜色范围分别调节色相、饱和度、亮度，再用三点亮度曲线控制反差。 `调色`, `HSL`, `曲线`, `亮度`, `对比度`
- **[LUT 色彩还原与跨片段调节层](./zh-CN/lut-adjustment-layer/SKILL.md)** — 只给灰片加对应机型的还原 LUT，再用自定义调节覆盖不同机位。 `还原 LUT`, `自定义调节`, `调节层`, `灰片`, `Rec.709`
- **[色彩匹配与调节属性粘贴](./zh-CN/match-camera-color/SKILL.md)** — 用参考帧做色彩匹配，微调混合光源下的偏色，再复制调节而保留各镜头构图。 `色彩匹配`, `参考帧`, `粘贴属性`, `白平衡`, `多机位`
- **[蒙版跟随与 HSL 局部换色](./zh-CN/selective-recolor/SKILL.md)** — 用蒙版限定空间范围，再用 HSL 选取色相范围，保留区域外的同色部分。 `二级调色`, `HSL`, `局部换色`, `蒙版`, `色相`
- **[人像美颜与分段磨皮](./zh-CN/portrait-retouch/SKILL.md)** — 根据细节保留程度控制磨皮强度，在人脸识别不稳定处分段调整。 `美颜美体`, `美颜`, `磨皮`, `人像`, `肤质`

### 媒体与导出

- **[媒体丢失与分目录重新链接](./zh-CN/relink-moved-media/SKILL.md)** — 按文件夹重新链接媒体，区分同名机位文件、代理和原片。 `媒体丢失`, `重新链接`, `草稿迁移`, `素材丢失`, `同名文件`
- **[4K 代理剪辑与预览性能](./zh-CN/proxy-4k-playback/SKILL.md)** — 区分解码卡顿和特效负担，降低预览开销，检查细节时切回原片。 `代理模式`, `性能`, `4K`, `预览卡顿`, `硬件解码`
- **[草稿复制与占位片段替换](./zh-CN/reusable-project-template/SKILL.md)** — 通过复制母版草稿、原位替换素材复用本地模板，保持时间线各段边界不变。 `复制草稿`, `替换片段`, `项目模板`, `占位素材`, `系列视频`
- **[封面构图与静帧画面导出](./zh-CN/cover-still-frame/SKILL.md)** — 选清晰帧，避开封面裁切区，单独导出 PNG，保持正片时长不变。 `封面`, `导出静帧画面`, `缩略图`, `PNG`, `标题`
- **[导出码率对比与文件大小估算](./zh-CN/export-bitrate-test/SKILL.md)** — 固定分辨率和帧率，按出入点试导两档 H.264 码率，估算整片体积。 `导出`, `码率`, `H.264`, `4K`, `出入点`
- **[透明视频导出与通道检查](./zh-CN/transparent-overlay-export/SKILL.md)** — 单独保留动态图形，选择支持透明通道的导出选项，在深浅两种底色上回导检查。 `透明通道`, `透明背景`, `MOV`, `叠加素材`, `导出`
