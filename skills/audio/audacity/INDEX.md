# Audacity — Skills Index

Record multitrack audio, edit clips and spectra, mix with real-time effects and automate file exports.

录制多轨音频，编辑片段与频谱，用实时效果混音并自动批量导出。

- **Category**: `audio`
- **Languages**: `en`, `zh-CN`
- **Skills**: 51

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Recording

- **[Track rate, resampling and project rate](./en/sample-rates/SKILL.md)** — Correct a misdeclared sample clock or convert a track’s sample count while preserving pitch and duration. `Rate`, `Resample`, `Project Sample Rate`
- **[Recording meters, headroom and dropout labels](./en/recording-meter/SKILL.md)** — Monitor input before capture and distinguish overloaded samples from missing audio blocks. `Recording Meter`, `Enable Silent Monitoring`, `Detect dropouts`
- **[System audio and loopback routing](./en/system-audio/SKILL.md)** — Route desktop output into Audacity through WASAPI, a Core Audio virtual device or a Linux monitor source. `Core Audio`, `Windows WASAPI`, `PipeWire`, `PulseAudio`
- **[Overdub monitoring and latency compensation](./en/overdub-latency/SKILL.md)** — Measure the offset between a reference click and a recorded return and correct new overdubs. `Latency compensation`, `Audible input monitoring`, `Buffer length`
- **[Sound activation and Timer Record](./en/record-triggers/SKILL.md)** — Limit capture by input level, clock time or both and schedule automatic output. `Sound Activated Recording`, `Timer Record`, `Set sound activation level`
- **[Punch and Roll recording at a splice](./en/punch-roll/SKILL.md)** — Audition the lead-in, replace the tail of a take and smooth the splice with a short crossfade. `Punch and Roll Record`, `Pre-roll`, `Crossfade`

### Clip Editing

- **[Standard and Full shortcut sets](./en/shortcuts/SKILL.md)** — Search command bindings, switch presets and preserve custom assignments in XML. `Shortcuts`, `Standard`, `Full`
- **[Scrubbing and seeking by pointer](./en/scrub-seek/SKILL.md)** — Scan forward or backward continuously or skip between short excerpts to locate a transition. `Scrub Ruler`, `Scrub`, `Seek`
- **[Selection times and snap grids](./en/selection-snap/SKILL.md)** — Enter exact endpoints, center a duration or snap clip edges to a time grid. `Selection Toolbar`, `Snapping Toolbar`, `Snap`
- **[Loop regions and independent selections](./en/loop-region/SKILL.md)** — Set a repeat range from the waveform and move its boundaries without disturbing the edit selection. `Looping`, `Set Loop to Selection`, `Clear Loop`
- **[Smart Clips and recoverable cut lines](./en/smart-clips/SKILL.md)** — Recover hidden edges, shift several clips together or reopen a saved cut. `Audio Clips`, `Trim Audio`, `Enable cut lines`
- **[Splits, gaps and joins across clips](./en/split-join/SKILL.md)** — Separate clip boundaries, lift audio to another track or close a gap with rendered silence. `Split`, `Split New`, `Join`, `Cut and leave gap`, `Delete and leave gap`
- **[Zero crossings at edit boundaries](./en/zero-crossings/SKILL.md)** — Align a cursor or both selection edges with low-amplitude rising crossings to reduce clicks. `At Zero Crossings`, `Waveform`, `Split`
- **[Adjustable fades and clip or track crossfades](./en/crossfades/SKILL.md)** — Set fade endpoints and curvature, join adjacent clips or blend an overlap between tracks. `Adjustable Fade`, `Crossfade Clips`, `Crossfade Tracks`
- **[Beats, measures and editable clip stretching](./en/beats-stretch/SKILL.md)** — Align clip length to the musical grid and change pitch independently of speed. `Beats and Measures`, `Pitch and Speed`, `Time Signature Toolbar`, `Pitch Shift`
- **[Pitch, tempo, speed and progressive stretching](./en/pitch-tempo/SKILL.md)** — Choose independent or coupled pitch and duration changes, a continuous ramp or extreme time expansion. `Change Pitch`, `Change Tempo`, `Change Speed and Pitch`, `Sliding Stretch`, `Paulstretch`
- **[Stereo splits, panning and channel pairing](./en/stereo-channels/SKILL.md)** — Choose hard-panned or centered splits and rebuild a stereo track in the intended channel order. `Split Stereo Track`, `Split Stereo to Mono`, `Make Stereo Track`

### Labels & Sync

- **[Point labels, regions and text interchange](./en/labels/SKILL.md)** — Place markers while stopped or playing, adjust their bounds and exchange label timings as text. `Label Track`, `Label Editor`, `Export Labels`, `TXT`
- **[Labeled Audio edits across disjoint regions](./en/labeled-audio/SKILL.md)** — Cut, copy or split the audio enclosed by several labels while excluding intervening gaps. `Labeled Audio`, `Label Track`, `Split`
- **[Sync-Lock groups and label boundaries](./en/sync-lock/SKILL.md)** — Keep audio and labels aligned through duration changes while leaving other groups independent. `Sync-Lock Tracks`, `Label Track`, `Tracks`
- **[Beat detection and regular interval labels](./en/beat-labels/SKILL.md)** — Compare transient-based markers with a fixed count or spacing of numbered point and region labels. `Beat Finder`, `Regular Interval Labels`, `Label Interval`
- **[Label Sounds and legacy silence detection](./en/label-sounds/SKILL.md)** — Detect pauses, bracket sounds or mark gaps using threshold and duration limits. `Label Sounds`, `Minimum silence duration`, `Label type`
- **[Truncate Silence and proportional pause compression](./en/truncate-silence/SKILL.md)** — Shorten detected pauses to a fixed limit or preserve a fraction of the excess across synchronized tracks. `Truncate Silence`, `Truncate Detected Silence`, `Compress Excess Silence`

### Spectral Analysis

- **[Multi-view layout and linked selections](./en/multi-view/SKILL.md)** — Stack waveform and spectrogram views of one track, swap their order and retain frequency bounds while moving in time. `Multi-view`, `Spectrogram`, `Waveform`
- **[Spectrogram resolution, scale and contrast](./en/spectrogram/SKILL.md)** — Trade time detail for frequency separation and tune the visibility of quiet components. `Spectrogram Settings`, `Window size`, `Reassignment`, `Pitch (EAC)`
- **[Plot Spectrum and FFT resolution](./en/plot-spectrum/SKILL.md)** — Read tonal peaks, choose the FFT length and compare spectra from different selections. `Plot Spectrum`, `FFT`, `Spectrum`
- **[Spectral selection, notches and shelves](./en/spectral-edit/SKILL.md)** — Bound a time-frequency region and choose a filter by the number and position of frequency limits. `Spectral Selection`, `Spectral Delete`, `Spectral Edit Multi Tool`, `Spectral Edit Parametric EQ`, `Spectral Edit Shelves`
- **[Foreground and background RMS contrast](./en/contrast/SKILL.md)** — Compare representative selections with the 20 dB background-audio criterion in WCAG 1.4.7. `Contrast`, `RMS`, `WCAG 1.4.7`

### Audio Repair

- **[Noise Reduction profile and residue preview](./en/noise-reduction/SKILL.md)** — Sample stationary noise, tune attenuation and preview the audio that would be removed. `Noise Reduction`, `Get Noise Profile`, `Residue`
- **[Noise Gate threshold and timing](./en/noise-gate/SKILL.md)** — Set the closing level, attenuation, hold time and stereo linkage for gaps between sounds. `Noise Gate`, `Analyze Noise Level`, `Stereo Linking`
- **[Click Removal, sample Repair and Clip Fix](./en/click-repair/SKILL.md)** — Distinguish scattered spikes, a short damaged interval and flattened peaks by waveform shape. `Click Removal`, `Repair`, `Clip Fix`
- **[Multi-Tool switching and sample drawing](./en/sample-drawing/SKILL.md)** — Switch by pointer position and redraw spikes at sample resolution with modifier keys. `Draw Tool`, `Multi-Tool`, `Waveform`
- **[Optional vocal reduction and center isolation](./en/vocal-isolation/SKILL.md)** — Use the downloadable Nyquist effect to separate shared stereo content within a frequency band. `Vocal Reduction and Isolation`, `Nyquist Plugin Installer`, `Stereo`

### Mixing & Effects

- **[Real-time stacks, master effects and rendering](./en/realtime-effects/SKILL.md)** — Route track processing into the master mix, bypass stages and choose when to write effects to audio. `Realtime Effects`, `Master Effects`, `VST3`, `AU`, `LV2`
- **[Envelope gain and control points](./en/envelope/SKILL.md)** — Shape reversible level ramps, isolate a dip and render volume automation into samples. `Envelope Tool`, `Gain`, `Mix and Render`
- **[Auto Duck track order and fade timing](./en/auto-duck/SKILL.md)** — Use an unselected lower track to attenuate selected tracks above it and bridge short pauses. `Auto Duck`, `Duck amount`, `Maximum pause`
- **[Filter Curve EQ, speech rolloff and Graphic EQ](./en/equalizers/SKILL.md)** — Shape a custom response with movable points, recall speech rolloff or adjust fixed bands. `Filter Curve EQ`, `Graphic EQ`, `Low rolloff for speech`, `High-Pass Filter`
- **[Compressor curve, timing and legacy mode](./en/compressor/SKILL.md)** — Set the modern compressor’s transfer curve and transient response or reproduce the older peak-based behavior. `Compressor`, `Ratio`, `Lookahead (ms)`, `Legacy Compressor`
- **[Limiter threshold and make-up target](./en/limiter/SKILL.md)** — Separate the onset of limiting from the output ceiling and tune peak smoothing. `Limiter`, `Make-up target (dB)`, `Legacy Limiter`
- **[Delay spacing, level and pitch per repeat](./en/delay/SKILL.md)** — Space echoes evenly or progressively and calculate their level, pitch and total tail length. `Delay`, `Delay type`, `Number of echoes`
- **[Reverb tails and a wet-only return](./en/reverb/SKILL.md)** — Control room decay, preserve the dry attack and mix a separate reverb track. `Reverb`, `Wet Only`, `Pre-delay (ms)`
- **[LUFS, RMS, peak normalization and Amplify](./en/level-targets/SKILL.md)** — Choose a loudness, average energy, peak ceiling or common gain change for selected audio. `Loudness Normalization`, `Normalize`, `Amplify`, `RMS`, `LUFS`
- **[Mix and Render with float headroom](./en/mix-render/SKILL.md)** — Print track settings into a mix, retain editable originals and manage peaks before integer export. `Mix and Render`, `Mix and Render to New Track`, `32-bit float`

### Macros & Export

- **[AUP3 backups, undo history and compaction](./en/project-storage/SKILL.md)** — Distinguish saving under a new name from making a backup and reclaim the storage held by undo data. `AUP3`, `Backup Project`, `History`, `Compacting project`
- **[Plugin Manager and Nyquist Prompt](./en/nyquist-plugins/SKILL.md)** — Rescan effect modules, enable a Nyquist extension or run a one-off selection processor. `Plugin Manager`, `Nyquist Prompt`, `Nyquist Plugin Installer`
- **[Macro Manager and batch file processing](./en/batch-macros/SKILL.md)** — Build an ordered effects chain, save its parameters and export successive folders of source files. `Macro Manager`, `Apply macro to files`, `Macro output`
- **[FFmpeg library detection and format support](./en/ffmpeg/SKILL.md)** — Connect a compatible shared library to import additional media streams and export supported codecs. `FFmpeg Library Version`, `Import`, `Export Audio`
- **[Export Audio, sample rate and metadata](./en/export-audio/SKILL.md)** — Choose the export range, channel layout, format and tags independently of the editable project. `Export Audio`, `Sample Rate`, `Channels`, `Metadata Editor`
- **[Custom channel mapping for multichannel export](./en/channel-mapping/SKILL.md)** — Route project tracks to specific output slots, duplicate a feed or combine several tracks into one channel. `Custom mapping`, `Channels`, `Export Audio`
- **[Export Multiple by labels or tracks](./en/export-multiple/SKILL.md)** — Map point or region labels to files, export individual tracks and choose a numbering rule. `Multiple Files`, `Labels`, `Tracks`, `Export Audio`
- **[Program loudness and peak-limited delivery](./en/lufs-delivery/SKILL.md)** — Target a specified integrated LUFS level on a rendered mix and account for peaks introduced by the gain change. `LUFS`, `Loudness Normalization`, `Limiter`, `EBU R128`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 录音

- **[轨道采样率、重采样与项目采样率](./zh-CN/sample-rates/SKILL.md)** — 校正标错的采样率，或在保持音高与时长的同时转换轨道采样点数。 `采样率`, `重采样`, `项目采样率`
- **[录音电平表、峰值余量与丢失标记](./zh-CN/recording-meter/SKILL.md)** — 录制前监看输入，区分过载采样与录音数据丢失。 `录制指示`, `启用静默监听`, `侦测丢失`
- **[系统音频与回环录音路由](./zh-CN/system-audio/SKILL.md)** — 通过 WASAPI、Core Audio 虚拟设备或 Linux 监听源把桌面输出送回 Audacity。 `Core Audio`, `Windows WASAPI`, `PipeWire`, `PulseAudio`
- **[配音监听与延迟补偿](./zh-CN/overdub-latency/SKILL.md)** — 测量参考节拍与回录信号的偏移量，校正新录音的位置。 `延迟补偿`, `声音输入监控`, `缓冲大小`
- **[声控录音与定时录音](./zh-CN/record-triggers/SKILL.md)** — 按输入电平、时钟或两者共同限定录制，并安排自动输出。 `声控录音`, `定时录音`, `设置声音激活电平`
- **[插卷录制的接入点与预卷](./zh-CN/punch-roll/SKILL.md)** — 回听接入点前的音频，重录后半段，用短交叉渐变平滑衔接。 `插卷录制`, `预卷`, `交叉渐变`

### 片段编辑

- **[标准与完整快捷键集](./zh-CN/shortcuts/SKILL.md)** — 检索命令绑定，切换快捷键集，用 XML 保存自定义分配。 `快捷键`, `标准`, `完整`
- **[用指针跟随播放与定位播放](./zh-CN/scrub-seek/SKILL.md)** — 连续正反向试听，或跳听短片段来定位转折点。 `跟随播放标尺`, `跟随播放`, `定位播放`
- **[选区时间与吸附网格](./zh-CN/selection-snap/SKILL.md)** — 输入精确端点，按中心定位固定时长，或让片段边缘吸附到时间网格。 `选择工具栏`, `吸附工具栏`, `吸附`
- **[循环区间与独立选区](./zh-CN/loop-region/SKILL.md)** — 从波形设定循环范围，移动循环边界并保留编辑选区。 `循环播放`, `设置所选区为循环`, `清除循环区间`
- **[智能片段的修边、移动与剪切线](./zh-CN/smart-clips/SKILL.md)** — 恢复隐藏边缘，整体移动多个片段，或重新展开已保存的剪切。 `音频片段`, `修剪音频`, `打开剪切线`
- **[片段分离、保留空隙与连接](./zh-CN/split-join/SKILL.md)** — 拆分片段边界，把选区移至新轨，或用静音填充间隙并连接。 `分离`, `分离并新建`, `连接`, `剪切并留下间隙`, `删除并留下间隙`
- **[编辑边界的过零点](./zh-CN/zero-crossings/SKILL.md)** — 将光标或选区两端对准低振幅的上行过零点，减轻接缝爆音。 `寻找过零点`, `波形`, `分离`
- **[可调渐变与片段、轨道交叉渐变](./zh-CN/crossfades/SKILL.md)** — 设置渐变端点与曲率，连接相邻片段，或混合两轨重叠部分。 `可调整的渐变`, `交叉渐变片段`, `交叉渐变轨道`
- **[节拍、小节与可调片段拉伸](./zh-CN/beats-stretch/SKILL.md)** — 按音乐网格对齐片段长度，并单独调整音高和速度。 `节拍与小节`, `音高和速度`, `节拍工具栏`, `变调`
- **[音高、速度与滑动拉伸](./zh-CN/pitch-tempo/SKILL.md)** — 选择单独或联动改变音高和时长，设置连续变化或极长拉伸。 `改变音高`, `改变速度`, `变速并变调`, `滑动拉伸`, `Paulstretch`
- **[立体声拆分、声像与声道配对](./zh-CN/stereo-channels/SKILL.md)** — 按需拆成左右分置或居中的单轨，再按指定声道顺序组成双轨。 `分离立体声轨`, `分离立体声到单声道`, `制作立体声轨`

### 标签与同步

- **[点标签、区域标签与文本交换](./zh-CN/labels/SKILL.md)** — 停止或播放时放置标记，调整边界并通过文本交换标签时间。 `标签轨`, `标签编辑器`, `导出标签`, `TXT`
- **[跨不连续区域编辑已标签音频](./zh-CN/labeled-audio/SKILL.md)** — 按多个标签批量剪切、复制或分离音频，跳过标签之间的间隙。 `已标签音频`, `标签轨`, `分离`
- **[同步锁定组与标签轨边界](./zh-CN/sync-lock/SKILL.md)** — 改变时长时让音频与标签同步，同时保持其他组独立。 `同步锁定轨道`, `标签轨`, `轨道`
- **[节拍检测与等间隔标签](./zh-CN/beat-labels/SKILL.md)** — 比较瞬态检测标记与按固定数量或间隔生成的编号点标签和区域标签。 `节拍寻找`, `常规间隔标签`, `标签间隔`
- **[标示声音与旧版静音检测](./zh-CN/label-sounds/SKILL.md)** — 用电平阈值与时长限制检测停顿，框出声音或标记空隙。 `标示声音`, `最小无声时长`, `标签类型`
- **[截去静音与按比例压缩停顿](./zh-CN/truncate-silence/SKILL.md)** — 将停顿截到固定长度，或在同步轨道中按比例保留超出部分。 `截去静音`, `截去检测到的静音`, `压缩多余的静音`

### 频谱分析

- **[多视图布局与联动选区](./zh-CN/multi-view/SKILL.md)** — 在同一轨上下显示波形和频谱图，交换顺序，改变时间范围时保留频率边界。 `多视图`, `频谱图`, `波形`
- **[频谱图的分辨率、比例与对比度](./zh-CN/spectrogram/SKILL.md)** — 在时间细节与频率分辨率间取舍，突出较弱的频率成分。 `频谱图设置`, `窗口大小`, `重新分配`, `音高 (EAC)`
- **[绘制频谱与 FFT 分辨率](./zh-CN/plot-spectrum/SKILL.md)** — 读取单音峰值，选择 FFT 长度，比较不同选区的频谱。 `绘制频谱`, `FFT`, `频谱`
- **[频谱选区、陷波与搁架滤波](./zh-CN/spectral-edit/SKILL.md)** — 框选时频区域，根据频率边界的数量与位置选择滤波方式。 `频谱选区`, `频谱删除`, `频谱编辑多功能工具`, `频谱编辑参量 EQ`, `频谱编辑搁架`
- **[前景与背景的 RMS 电平差](./zh-CN/contrast/SKILL.md)** — 比较代表性选区，按 WCAG 1.4.7 的背景声音条件核对 20 dB 电平差。 `对照`, `方均根`, `WCAG 1.4.7`

### 音频修复

- **[降噪特征采集与残留试听](./zh-CN/noise-reduction/SKILL.md)** — 采集稳定底噪，调整衰减量，试听将被移除的声音。 `降噪`, `取得噪声特征`, `保留噪音`
- **[噪声门阈值与开合时间](./zh-CN/noise-gate/SKILL.md)** — 设定声音间隙的关门阈值、衰减量、保持时间与声道联动。 `噪声门`, `分析噪声电平`, `立体声链接`
- **[消除咔嚓声、采样修复与削波重建](./zh-CN/click-repair/SKILL.md)** — 根据波形区分散布的尖峰、局部采样损伤与削平的峰顶。 `消除咔嚓声`, `修复`, `削波失真修复`
- **[多功能工具切换与逐点绘制](./zh-CN/sample-drawing/SKILL.md)** — 根据指针位置切换工具，用修饰键逐采样点修正尖峰。 `绘制工具`, `多功能工具`, `波形`
- **[可选人声消除与中央声像隔离](./zh-CN/vocal-isolation/SKILL.md)** — 使用另行下载的 Nyquist 效果，在指定频带内分离立体声共有成分。 `人声消除和隔离`, `Nyquist 插件安装程序`, `立体声`

### 混音与效果

- **[实时效果器链、主效果器与渲染](./zh-CN/realtime-effects/SKILL.md)** — 将轨道处理送入总混音，按级旁通，并选择写入音频的时机。 `实时效果器`, `主效果器`, `VST3`, `AU`, `LV2`
- **[包络增益与控制点](./zh-CN/envelope/SKILL.md)** — 绘制可调电平斜坡，限定衰减区间，并将音量变化渲染为采样。 `包络工具`, `音量增强`, `混音并渲染`
- **[自动回避的轨道顺序与渐变时序](./zh-CN/auto-duck/SKILL.md)** — 用下方未选中的控制轨衰减上方选中轨，并跨过短暂停顿。 `自动回避`, `回避量`, `最大停顿`
- **[曲线均衡、语音低频衰减与图形均衡](./zh-CN/equalizers/SKILL.md)** — 拖动控制点绘制频响，调用语音低频衰减预设，或调节固定频段。 `过滤曲线 EQ`, `图形均衡器`, `语音低滚降`, `高通滤波器`
- **[压缩器曲线、时间参数与传统模式](./zh-CN/compressor/SKILL.md)** — 设定新版压缩器的输入输出曲线和瞬态响应，或复现传统峰值压缩方式。 `压缩器`, `比率`, `超前(毫秒)`, `传统压缩器`
- **[限幅器阈值与补偿目标](./zh-CN/limiter/SKILL.md)** — 分别控制限幅介入点与输出上限，调整峰值平滑方式。 `限幅器`, `补偿目标(dB)`, `传统限制器`
- **[延迟间距、逐次电平与音高变化](./zh-CN/delay/SKILL.md)** — 设置等距或渐变回声，计算逐次电平、音高与尾音长度。 `延迟`, `延迟类型`, `回响次数`
- **[混响尾音与纯湿声返回轨](./zh-CN/reverb/SKILL.md)** — 调节空间衰减，保留干声起音，用独立轨道混入混响。 `混响`, `仅湿`, `预延迟 (ms)`
- **[LUFS、RMS、峰值标准化与放大](./zh-CN/level-targets/SKILL.md)** — 按响度、平均能量、峰值目标或统一增益调整所选音频。 `响度标准化`, `标准化`, `增幅（放大）`, `方均根`, `LUFS`
- **[混音渲染与浮点余量](./zh-CN/mix-render/SKILL.md)** — 将轨道设置写入混音，保留可编辑原轨，控制整数格式导出前的峰值。 `混音并渲染`, `混音并渲染到新轨道`, `32 位浮点`

### 宏与导出

- **[AUP3 备份、撤销历史与空间回收](./zh-CN/project-storage/SKILL.md)** — 区分另存与备份，通过压缩项目释放撤销数据占用的空间。 `AUP3`, `备份项目`, `历史`, `正在压缩项目`
- **[插件管理器与 Nyquist 提示符](./zh-CN/nyquist-plugins/SKILL.md)** — 重新扫描效果模块，启用 Nyquist 扩展，或对选区运行一次性处理。 `插件管理器`, `Nyquist 提示符`, `Nyquist 插件安装程序`
- **[宏管理器与文件批处理](./zh-CN/batch-macros/SKILL.md)** — 建立有顺序的效果链，保存参数，逐目录处理并导出源文件。 `宏管理器`, `应用宏到文件`, `宏输出`
- **[FFmpeg 库检测与格式支持](./zh-CN/ffmpeg/SKILL.md)** — 连接兼容的共享库，导入更多媒体流并导出支持的编码格式。 `FFmpeg 库版本`, `导入`, `导出音频`
- **[导出音频、采样率与元数据](./zh-CN/export-audio/SKILL.md)** — 独立于可编辑项目，设置导出区间、声道布局、格式与标签。 `导出音频`, `采样率`, `声道`, `元数据编辑器`
- **[多声道导出的自定义映射](./zh-CN/channel-mapping/SKILL.md)** — 将项目轨道接入指定输出声道，复制一路信号或把多轨合入同一声道。 `自定义映射`, `声道`, `导出音频`
- **[按标签或轨道导出多个文件](./zh-CN/export-multiple/SKILL.md)** — 将点标签或区域标签映射为文件，分轨导出并设置编号规则。 `多个文件`, `标签`, `轨道`, `导出音频`
- **[节目响度与限峰交付](./zh-CN/lufs-delivery/SKILL.md)** — 按交付要求调整混音的整体 LUFS 响度，并处理增益带来的峰值变化。 `LUFS`, `响度标准化`, `限幅器`, `EBU R128`
