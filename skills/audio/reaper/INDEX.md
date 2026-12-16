# REAPER — Skills Index

Record and comp takes, edit audio and MIDI, route multichannel FX and render mixes or stems.

录制与选编多个版本，剪辑音频与 MIDI，搭建多通道效果路由，渲染混音和分轨。

- **Category**: `audio`
- **Languages**: `en`, `zh-CN`
- **Skills**: 62

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Recording

- **[Universal tracks, media and buses](./en/universal-tracks/SKILL.md)** — Use the same track for file playback, instrument input, video or a return. `Track`, `Input`, `FX`, `Routing`
- **[Tempo markers, meter and audio timebases](./en/tempo-timebase/SKILL.md)** — Choose what stays fixed when beats move against elapsed time. `Timebase`, `Tempo map`, `Time signature`, `BPM`
- **[Record input, monitor and print track output](./en/input-monitoring/SKILL.md)** — Separate the signal committed to disk from what passes through the monitor path. `Record`, `Monitor`, `Input FX`, `Output`
- **[Auto punch by time selection or item](./en/punch-recording/SKILL.md)** — Set independent playback and recording boundaries and recover extra material at the edges. `Auto punch`, `Loop`, `Record mode`
- **[Active takes and split-based comping](./en/takes/SKILL.md)** — Switch performances independently on each split and retain alternatives in the same item. `Takes`, `Crop`, `Split`, `Comp`
- **[Fixed track lanes and layered playback](./en/fixed-lanes/SKILL.md)** — Record separate passes without splitting earlier items and choose which lanes sound together. `Fixed item lanes`, `Layers`, `Recording`
- **[Swipe comping and synchronized areas](./en/swipe-comping/SKILL.md)** — Assemble a comp lane from source ranges, adjust joins and handle edits that lose sync. `Comping`, `Comp areas`, `Fixed lanes`

### Routing

- **[Folder boundaries and parent sends](./en/folder-tracks/SKILL.md)** — Define a submix by track order and trace its path through nested parents. `Folder`, `Parent send`, `Master`
- **[Drag sends and choose the signal tap](./en/sends-receives/SKILL.md)** — Predict whether insert processing, fader rides and pan reach a destination. `Sends`, `Receives`, `Pre-Fader`, `Post-Fader`
- **[Routing Matrix and hardware outputs](./en/routing-matrix/SKILL.md)** — Read track intersections and route an independent cue mix to an interface pair. `Routing Matrix`, `Hardware Outputs`, `Cue mix`
- **[Track Wiring Diagram and send handles](./en/track-wiring/SKILL.md)** — Trace connections through inserts and create sends from three points on a track box. `Track Wiring Diagram`, `FX`, `Routing`
- **[Multichannel tracks and plug-in pins](./en/pin-connector/SKILL.md)** — Keep a dry stereo pair intact while writing processed output to a second pair. `Plugin pin connector`, `Track channels`, `Parallel`
- **[ReaComp sidechain on channels 3/4](./en/sidechain/SKILL.md)** — Feed a detector from another track while compressing only the program pair. `ReaComp`, `Sidechain`, `Auxiliary`, `Detector`
- **[Track groups and VCA Lead/Follow](./en/track-groups/SKILL.md)** — Link controls or apply an automated gain offset while retaining individual fader settings. `VCA Lead`, `VCA Follow`, `Track Grouping Matrix`

### Editing

- **[Item bounds, slip editing and playback rate](./en/item-properties/SKILL.md)** — Change the audible source range independently of the item’s timeline position. `F2`, `Start in source`, `Slip editing`, `Loop source`
- **[Grid snapping and item snap offsets](./en/snap-offset/SKILL.md)** — Align an internal transient to the grid without trimming away its lead-in. `Snap`, `Grid`, `Snap offset`
- **[Ripple scope and timeline continuity](./en/ripple-editing/SKILL.md)** — Close gaps locally or shift the arrangement together with its markers and tempo changes. `Ripple editing`, `Tempo map`, `Markers`
- **[Razor areas for media and envelopes](./en/razor-edits/SKILL.md)** — Move, copy or stretch bounded material across tracks without splitting first. `Razor edits`, `Area selection`, `Envelopes`, `Stretch`
- **[Track edit groups and matching item boundaries](./en/track-edit-groups/SKILL.md)** — Propagate razor areas across linked tracks and limit which items follow an edge edit. `Media/Razor Edit`, `Track Group Manager`, `Grouping`
- **[Auto-crossfade and the Crossfade Editor](./en/crossfades/SKILL.md)** — Shape both sides of an overlap and audition its center and duration. `Auto-crossfade`, `Crossfade Editor`, `Fades`
- **[Stretch markers and local rate changes](./en/stretch-markers/SKILL.md)** — Move an attack between anchors and decide where the compensating stretch falls. `Stretch markers`, `Playback rate`, `Transient`
- **[Dynamic Split at transients or gate crossings](./en/dynamic-split/SKILL.md)** — Preview slice points, preserve attacks and remove only sustained quiet intervals. `Dynamic split`, `Transients`, `Gate`, `Hysteresis`
- **[Take FX and item-local envelopes](./en/take-fx/SKILL.md)** — Process one take, draw pitch or gain corrections and carry them with the item. `Take FX`, `Take envelopes`, `Pitch`, `Mute`
- **[Spectral peaks and time-limited frequency edits](./en/spectral-edits/SKILL.md)** — Find a narrow band on the spectrogram and attenuate it only during a selected interval. `Spectral peaks`, `Spectrogram`, `Spectral edits`, `FFT`

### MIDI

- **[Piano roll, note length and key snap](./en/midi-editor/SKILL.md)** — Control pitch constraints and rhythmic placement independently in the MIDI editor. `Piano roll`, `Key snap`, `Grid`, `MIDI editor`
- **[Multi-item MIDI visibility and editability](./en/multi-item-midi/SKILL.md)** — Overlay reference notes, unlock several parts for editing and choose where new events land. `MIDI Editor`, `Track list`, `Active item`, `Event filter`
- **[Velocity bars and continuous controller curves](./en/cc-velocity/SKILL.md)** — Edit note attacks separately from expression, sustain and pitch bend messages. `Velocity`, `CC lanes`, `Pitch bend`, `Bézier`
- **[Quantize strength and humanize bias](./en/quantize-humanize/SKILL.md)** — Correct note starts or ends, then vary timing and velocity independently. `Quantize`, `Humanize`, `Strength`, `Swing`
- **[MIDI overdub, replace, touch and latch](./en/midi-recording/SKILL.md)** — Choose which old notes survive recording gaps and the first incoming note. `MIDI overdub`, `Replace`, `Touch`, `Latch`
- **[Step recording with MIDI or function keys](./en/step-input/SKILL.md)** — Enter pitches at the edit cursor and control the increment without real-time recording. `Step input`, `F1-F12`, `Note length`
- **[Item groups and pooled MIDI sources](./en/pooled-midi/SKILL.md)** — Link arrange edits with groups and propagate note changes through pooled copies. `Pooled MIDI`, `Item grouping`, `Unpool`
- **[MIDI bus filtering and JSFX remapping](./en/midi-routing/SKILL.md)** — Filter events by source channel, remap their destination and target a specific instrument. `MIDI buses`, `Channels`, `JSFX`, `MIDI routing`
- **[Multi-output instruments and MIDI feeds](./en/multi-output-instruments/SKILL.md)** — Build separate returns for instrument output pairs and address parts by MIDI channel. `VSTi`, `Multichannel`, `Outputs`, `MIDI`

### Automation

- **[Track envelopes before and after FX](./en/track-envelopes/SKILL.md)** — Set the gain entering a processor separately from the level reaching the mix. `Volume (Pre-FX)`, `Trim Volume`, `Envelope points`
- **[Automation modes and fader release](./en/automation-modes/SKILL.md)** — Determine when an armed envelope starts writing and what survives after release. `Trim/Read`, `Touch`, `Latch`, `Write`
- **[Latch Preview and bounded writes](./en/latch-preview/SKILL.md)** — Audition several parameter changes together and commit only touched controls over a range. `Latch Preview`, `Time selection`, `Automation`
- **[Automation item loops, pools and LFO shapes](./en/automation-items/SKILL.md)** — Repeat envelope patterns and vary their depth without redrawing points. `Automation items`, `Pool`, `LFO`, `Amplitude`
- **[Audio-driven parameter modulation](./en/audio-modulation/SKILL.md)** — Map a sidechain’s level range to a plug-in control and smooth the response. `Parameter modulation`, `Audio control signal`, `Sidechain`
- **[LFO, MIDI and FX parameter links](./en/parameter-links/SKILL.md)** — Scale or invert another control, follow a MIDI CC or synchronize a repeating modulation. `Parameter Modulation/Link`, `LFO`, `MIDI CC`, `Scale`

### FX

- **[FX Browser folders and reusable chains](./en/fx-browser/SKILL.md)** — Filter the plug-in list, save dynamic searches and recall ordered processors with settings. `FX Browser`, `Smart folder`, `FX chains`, `RfxChain`
- **[Parallel FX rows and summed outputs](./en/parallel-fx/SKILL.md)** — Split a chain at adjacent plug-ins and control the level entering the next serial stage. `Parallel FX`, `Merge MIDI`, `Wet`, `Gain`
- **[FX Containers, nested chains and wet mix](./en/fx-containers/SKILL.md)** — Treat a serial or parallel network as one effect and expose selected internal controls. `Container`, `Parallel FX`, `Wet`, `Parameter mapping`
- **[Chain and FX instance oversampling](./en/oversampling/SKILL.md)** — Raise processing rates for nonlinear FX and predict the effective rate when two settings overlap. `Oversampling`, `FX instance`, `Chain`, `Sample rate`
- **[Freeze, render stems or apply FX to items](./en/freeze-render/SKILL.md)** — Choose between reversible track processing, a separate stem and a printed take. `Freeze`, `Stem render`, `Apply FX`, `Take`
- **[Performance Meter, buffering and anticipative FX](./en/performance-meter/SKILL.md)** — Compare real-time block deadlines with track CPU cost and plug-in delay compensation. `Performance Meter`, `RT CPU`, `PDC`, `Buffering`
- **[Monitoring FX and the master render path](./en/monitoring-fx/SKILL.md)** — Keep headphone correction and monitoring analysis outside the exported master. `Monitoring FX`, `Master`, `Input FX`

### Workspace

- **[Action List sections and shortcut scope](./en/action-list/SKILL.md)** — Find commands by name or binding and decide which window receives a shortcut. `Action List`, `Section`, `Shortcuts`, `Global`
- **[Custom actions and SWS Cycle Actions](./en/custom-actions/SKILL.md)** — Run an ordered sequence per invocation or advance to a different step on each press. `Custom actions`, `Cycle Actions`, `SWS`, `Undo`
- **[Mouse Modifier contexts and gestures](./en/mouse-modifiers/SKILL.md)** — Change one hit zone and gesture while keeping adjacent item and arrange behaviors intact. `Mouse Modifiers`, `Context`, `Drag`, `Mousemap`
- **[Track Views and Windows screensets](./en/screensets/SKILL.md)** — Recall project-specific track visibility separately from reusable window arrangements. `Screensets`, `Track Views`, `Windows`, `Track Manager`
- **[Media Explorer preview, databases and sampler insertion](./en/media-explorer/SKILL.md)** — Search across folders, audition loops at project tempo and send a selection to the sampler. `Media Explorer`, `Tempo match`, `Database`, `ReaSamplOmatic5000`
- **[Track and project template scope](./en/templates/SKILL.md)** — Reuse connected tracks in an open session or initialize a new project with saved settings. `Track templates`, `Project templates`, `Routing`
- **[Subprojects and rendered audio proxies](./en/subprojects/SKILL.md)** — Edit a nested RPP in its own tab and control the rendered range heard in the parent. `Subprojects`, `RPP`, `Proxy`, `Project tabs`

### Delivery

- **[Markers, regions and moving contents](./en/markers-regions/SKILL.md)** — Name points and spans, then move a region with or without its arrangement. `Markers`, `Regions`, `Region/Marker Manager`
- **[Render sources, master processing and bounds](./en/render-sources/SKILL.md)** — Choose the signal path and decide whether tracks, items or edit areas define the files. `Render to File`, `Stems`, `Bounds`, `Razor edit areas`
- **[Region Render Matrix and filename wildcards](./en/region-render-matrix/SKILL.md)** — Select track and region intersections and generate distinct output names for each. `Region Render Matrix`, `Wildcards`, `Stems`
- **[Dry run render and loudness statistics](./en/dry-run/SKILL.md)** — Inspect integrated loudness, short peaks and dynamic range without writing audio. `Dry run`, `LUFS-I`, `True peak`, `LRA`
- **[LUFS-I normalization and true-peak limiting](./en/loudness-normalization/SKILL.md)** — Calculate gain from a loudness target and control peaks across separate or related files. `Normalize`, `LUFS-I`, `True peak`, `Brickwall limit`
- **[Queued renders and project snapshots](./en/render-queue/SKILL.md)** — Queue several output configurations and replace stale jobs after project edits. `Render queue`, `Presets`, `Snapshot`
- **[Batch File/Item Converter and channel formats](./en/batch-converter/SKILL.md)** — Convert mixed source files or selected items with a shared naming, FX and resampling setup. `Batch File/Item Converter`, `Sample rate`, `Channels`, `FX`
- **[Project Bay references and directory cleanup](./en/project-bay/SKILL.md)** — Distinguish timeline instances, retained sources and files outside the current project’s references. `Project Bay`, `Source Media`, `Retain`, `Clean directory`
- **[Consolidate tracks for time-aligned interchange](./en/consolidate-tracks/SKILL.md)** — Create aligned audio files from fragmented edits while leaving track mix processing out. `Consolidate/Export tracks`, `WAV`, `Time selection`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 录音

- **[通用轨道、媒体与总线](./zh-CN/universal-tracks/SKILL.md)** — 用同一种轨道播放文件、接入乐器、承载视频或接收发送信号。 `通用轨道`, `输入`, `效果链`, `路由`
- **[速度标记、拍号与音频时间基准](./zh-CN/tempo-timebase/SKILL.md)** — 速度变化时，决定音频跟随拍点还是固定在绝对时间。 `时间基准`, `速度图`, `拍号`, `BPM`
- **[输入录音、监听与录制轨道输出](./zh-CN/input-monitoring/SKILL.md)** — 区分实际写入文件的信号和耳机中听到的信号。 `录音`, `监听`, `输入效果`, `输出`
- **[按时间选区或对象穿插录音](./zh-CN/punch-recording/SKILL.md)** — 分别指定播放和补录范围，通过对象边缘找回多录的片段。 `自动穿插录音`, `循环`, `录音模式`
- **[切换录音版本与分段选编](./zh-CN/takes/SKILL.md)** — 在同一对象中保留多次录音，切开后逐段选择要播放的版本。 `录音版本`, `裁剪`, `分割`, `合成`
- **[固定分道与多层回放](./zh-CN/fixed-lanes/SKILL.md)** — 将每遍录音保存在独立分道，保留原对象的边界并指定同时发声的分道。 `固定分道`, `叠录`, `录音`
- **[滑选合成与区域同步](./zh-CN/swipe-comping/SKILL.md)** — 滑选源分道片段合成新分道，微调衔接并处理失去同步的区域。 `选编`, `合成区域`, `固定分道`

### 路由

- **[文件夹边界与父级发送](./zh-CN/folder-tracks/SKILL.md)** — 按轨道顺序划定子混音，逐级追踪嵌套轨道的输出。 `文件夹轨`, `父级发送`, `主控`
- **[拖建发送与选择取样位置](./zh-CN/sends-receives/SKILL.md)** — 根据取样位置判断插入效果、推子和声像是否影响接收端。 `发送`, `接收`, `推子前`, `推子后`
- **[路由矩阵与硬件输出](./zh-CN/routing-matrix/SKILL.md)** — 读懂轨道交叉点，把独立监听混音送到指定声卡输出对。 `路由矩阵`, `硬件输出`, `监听混音`
- **[轨道接线图与发送手柄](./zh-CN/track-wiring/SKILL.md)** — 沿效果链追踪连线，从轨道框的三个位置建立发送。 `轨道接线图`, `效果链`, `路由`
- **[多通道轨道与插件引脚](./zh-CN/pin-connector/SKILL.md)** — 保留原始立体声，把处理结果写到另一对通道。 `插件引脚`, `轨道通道`, `并行处理`
- **[用 3/4 通道驱动 ReaComp 侧链](./zh-CN/sidechain/SKILL.md)** — 用另一轨控制检测电平，只压缩主信号通道对。 `ReaComp`, `侧链`, `辅助输入`, `检测器`
- **[轨道编组与 VCA 主控跟随](./zh-CN/track-groups/SKILL.md)** — 联动多个控件，或保留各轨推子位置并叠加自动化增益偏移。 `VCA 主控`, `VCA 跟随`, `轨道编组矩阵`

### 剪辑

- **[对象边界、内容滑移与播放速率](./zh-CN/item-properties/SKILL.md)** — 保持对象时间线位置不变，独立改变实际播放的源片段。 `对象属性`, `源偏移`, `滑移`, `循环源`
- **[网格吸附与对象吸附偏移](./zh-CN/snap-offset/SKILL.md)** — 把对象内部的瞬态对齐网格，保留起音前的素材。 `吸附`, `网格`, `吸附偏移`
- **[波纹编辑范围与时间线联动](./zh-CN/ripple-editing/SKILL.md)** — 单轨消除空隙，或让编排、标记与速度变化一起移动。 `波纹编辑`, `速度图`, `标记`
- **[媒体与包络的剃刀区域编辑](./zh-CN/razor-edits/SKILL.md)** — 跨轨框选后直接移动、复制或伸缩内容，无需预先切开。 `剃刀编辑`, `区域选择`, `包络`, `伸缩`
- **[轨道剪辑编组与对象边界匹配](./zh-CN/track-edit-groups/SKILL.md)** — 跨轨同步剃刀选区，限定哪些对象跟随边缘编辑。 `多轨联动`, `剃刀编辑`, `轨道组管理器`
- **[自动交叉淡化与交叉淡化编辑器](./zh-CN/crossfades/SKILL.md)** — 调整重叠段两侧的曲线，试听交接位置与持续时间。 `自动交叉淡化`, `交叉淡化编辑器`, `淡变`
- **[伸缩标记与局部变速](./zh-CN/stretch-markers/SKILL.md)** — 在锚点之间移动起音，控制相邻区间的伸缩分配。 `伸缩标记`, `播放速率`, `瞬态`
- **[按瞬态或门限动态分割](./zh-CN/dynamic-split/SKILL.md)** — 预览切点、保留起音，只移除持续低于门限的区间。 `动态分割`, `瞬态`, `噪声门`, `迟滞`
- **[单个录音版本的效果与包络](./zh-CN/take-fx/SKILL.md)** — 对单个版本加效果，绘制随对象移动的音高或增益修正。 `版本效果`, `对象包络`, `音高`, `静音`
- **[频谱峰值与局部频段编辑](./zh-CN/spectral-edits/SKILL.md)** — 在声谱图中定位窄频段，只在所选时段内衰减。 `频谱峰值`, `声谱图`, `频谱编辑`, `FFT`

### 音序

- **[钢琴卷帘、音符长度与音阶吸附](./zh-CN/midi-editor/SKILL.md)** — 在 MIDI 编辑器中分别控制音高范围和节奏位置。 `钢琴卷帘`, `音阶吸附`, `网格`, `MIDI 编辑器`
- **[多对象 MIDI 显示与编辑权限](./zh-CN/multi-item-midi/SKILL.md)** — 叠加参考音符，解锁多个声部一起编辑，并指定新事件写入的位置。 `MIDI 编辑器`, `轨道列表`, `当前对象`, `事件筛选`
- **[力度条与连续控制器曲线](./zh-CN/cc-velocity/SKILL.md)** — 分别编辑起音力度、表情、延音和弯音消息。 `力度`, `控制器分道`, `弯音`, `贝塞尔`
- **[量化强度与人性化偏移](./zh-CN/quantize-humanize/SKILL.md)** — 校正音符起点或终点，分别控制时序和力度的随机变化。 `量化`, `人性化`, `强度`, `摇摆`
- **[MIDI 叠录、替换、触摸与锁定](./zh-CN/midi-recording/SKILL.md)** — 判断新音符到来前后及演奏停顿期间，哪些原音符会保留。 `MIDI 叠录`, `替换`, `触摸`, `锁定`
- **[用 MIDI 键盘或功能键步进输入](./zh-CN/step-input/SKILL.md)** — 无需实时录音，在编辑光标处逐步输入音高并控制步长。 `步进输入`, `功能键`, `音符长度`
- **[对象编组与 MIDI 源共享](./zh-CN/pooled-midi/SKILL.md)** — 用编组联动编排操作，通过共享源同步音符修改。 `共享 MIDI`, `对象编组`, `解除共享`
- **[MIDI 总线筛选与 JSFX 通道映射](./zh-CN/midi-routing/SKILL.md)** — 按来源通道筛选事件，重映射目标通道并送入指定乐器。 `MIDI 总线`, `通道`, `JSFX`, `路由`
- **[多输出乐器与 MIDI 输入分配](./zh-CN/multi-output-instruments/SKILL.md)** — 为乐器各输出对建立独立返回轨，用 MIDI 通道指定声部。 `虚拟乐器`, `多通道`, `独立输出`, `MIDI`

### 自动化

- **[效果前后的轨道包络](./zh-CN/track-envelopes/SKILL.md)** — 分开控制进入处理器的增益和送入混音的音量。 `效果前音量`, `音量微调`, `包络点`
- **[自动化模式与松手行为](./zh-CN/automation-modes/SKILL.md)** — 判断已预备包络何时开始写入，以及松开推子后保留哪些变化。 `微调读取`, `触摸`, `锁定`, `写入`
- **[锁定预览与选区写入](./zh-CN/latch-preview/SKILL.md)** — 联合试听多项参数变化，只把碰过的控件写入选区。 `锁定预览`, `时间选区`, `自动化`
- **[自动化对象的循环、共享与 LFO 曲线](./zh-CN/automation-items/SKILL.md)** — 重复包络图案，调整变化深度而无需重画节点。 `自动化对象`, `共享池`, `低频振荡器`, `振幅`
- **[用音频电平调制插件参数](./zh-CN/audio-modulation/SKILL.md)** — 把侧链电平区间映射到插件参数，并平滑参数响应。 `参数调制`, `音频控制信号`, `侧链`
- **[LFO、MIDI 与插件参数链接](./zh-CN/parameter-links/SKILL.md)** — 缩放或反转另一控件的变化，跟随 MIDI CC 或同步周期调制。 `参数链接`, `LFO`, `MIDI 控制器`, `缩放`

### 效果

- **[效果浏览器文件夹与效果链复用](./zh-CN/fx-browser/SKILL.md)** — 筛选插件列表，保存动态搜索，调用带顺序和设置的效果链。 `效果浏览器`, `智能文件夹`, `效果链`, `RfxChain`
- **[并行效果与输出叠加](./zh-CN/parallel-fx/SKILL.md)** — 将相邻插件改成并行，控制送往下一级串联效果的合成电平。 `并行效果`, `MIDI 合并`, `湿声`, `增益`
- **[效果容器、嵌套链与干湿比](./zh-CN/fx-containers/SKILL.md)** — 把串并联组合当作一个效果处理，并映射需要控制的内部参数。 `效果容器`, `并行效果`, `干湿比`, `参数映射`
- **[效果链与单插件过采样](./zh-CN/oversampling/SKILL.md)** — 提高非线性插件的处理采样率，判断效果链和实例同时设置时的实际速率。 `过采样`, `插件实例`, `效果链`, `采样率`
- **[冻结、渲染分轨与应用对象效果](./zh-CN/freeze-render/SKILL.md)** — 按需选择可还原轨道、独立分轨文件或对象内的处理版本。 `冻结`, `分轨渲染`, `应用效果`, `录音版本`
- **[性能表、缓冲与预处理](./zh-CN/performance-meter/SKILL.md)** — 对照实时音频块时限、各轨处理负载和插件延迟补偿。 `性能表`, `实时负载`, `延迟补偿`, `缓冲`
- **[监听效果与主控渲染路径](./zh-CN/monitoring-fx/SKILL.md)** — 让耳机校正和监听分析独立于导出的主混音。 `监听效果`, `主控`, `输入效果`

### 工作区

- **[动作列表分区与快捷键作用域](./zh-CN/action-list/SKILL.md)** — 按名称或按键查找动作，指定快捷键在哪个窗口生效。 `动作列表`, `作用域`, `快捷键`, `全局`
- **[自定义动作与 SWS 循环动作](./zh-CN/custom-actions/SKILL.md)** — 每次执行完整命令序列，或让同一按键逐次切换步骤。 `自定义动作`, `循环动作`, `SWS`, `撤销`
- **[鼠标修饰键、上下文与手势](./zh-CN/mouse-modifiers/SKILL.md)** — 仅更改指定命中区域和手势，保留相邻区域的拖动行为。 `鼠标修饰键`, `上下文`, `拖动`, `鼠标映射`
- **[轨道视图与窗口屏幕集](./zh-CN/screensets/SKILL.md)** — 分别调用工程内轨道可见性与跨工程窗口布局。 `屏幕集`, `轨道视图`, `窗口集`, `轨道管理器`
- **[媒体浏览器试听、数据库与采样器载入](./zh-CN/media-explorer/SKILL.md)** — 跨文件夹检索，按工程速度试听循环，把选区送入采样器。 `媒体浏览器`, `速度匹配`, `数据库`, `采样器`
- **[轨道模板与工程模板的保存范围](./zh-CN/templates/SKILL.md)** — 在现有工程插入成组轨道，或用保存的设置初始化新工程。 `轨道模板`, `工程模板`, `路由`
- **[子工程与渲染代理音频](./zh-CN/subprojects/SKILL.md)** — 在独立标签页编辑嵌套 RPP，控制父工程听到的渲染范围。 `子工程`, `RPP`, `代理音频`, `工程标签页`

### 交付

- **[标记、区域与内容联动](./zh-CN/markers-regions/SKILL.md)** — 为时间点和区间命名，移动区域时选择是否带上编排内容。 `标记`, `区域`, `区域管理器`
- **[渲染来源、主控处理与时间范围](./zh-CN/render-sources/SKILL.md)** — 选择信号路径，决定按轨道、媒体对象还是剃刀区域分文件。 `渲染到文件`, `分轨`, `范围`, `剃刀区域`
- **[区域渲染矩阵与文件名通配符](./zh-CN/region-render-matrix/SKILL.md)** — 勾选轨道与区域交叉点，为每个输出生成可区分的名称。 `区域渲染矩阵`, `通配符`, `分轨`
- **[渲染试算与响度统计](./zh-CN/dry-run/SKILL.md)** — 不写出音频文件，直接查看综合响度、短时峰值与响度范围。 `渲染试算`, `综合响度`, `真峰值`, `响度范围`
- **[综合响度归一化与真峰值限制](./zh-CN/loudness-normalization/SKILL.md)** — 根据目标响度计算增益，为独立文件或相关分轨设置峰值上限。 `归一化`, `综合响度`, `真峰值`, `砖墙限制`
- **[渲染队列与工程快照](./zh-CN/render-queue/SKILL.md)** — 把多套输出配置加入队列，工程修改后替换旧任务。 `渲染队列`, `预设`, `工程快照`
- **[批量文件与对象转换及通道格式](./zh-CN/batch-converter/SKILL.md)** — 用同一套命名、处理和重采样设置批量转换文件或选中对象。 `批量转换`, `采样率`, `通道`, `效果`
- **[工程资源池引用与目录清理](./zh-CN/project-bay/SKILL.md)** — 区分编排区实例、保留的媒体源与当前工程未引用的磁盘文件。 `工程资源池`, `源媒体`, `保留`, `清理目录`
- **[整合轨道并按统一时间起点导出](./zh-CN/consolidate-tracks/SKILL.md)** — 把分散剪辑整合到统一起点的音频文件，保留轨道混音处理的调整空间。 `整合导出`, `分轨文件`, `时间选区`
