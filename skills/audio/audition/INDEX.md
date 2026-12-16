# Adobe Audition — Skills Index

Repair audio in the spectral display, mix multitrack sessions and deliver loudness-matched files and stems.

在频谱显示中修复音频，编辑多轨会话，混音并交付响度匹配的文件和分轨。

- **Category**: `audio`
- **Languages**: `en`, `zh-CN`
- **Skills**: 51

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Waveform & Recording

- **[Waveform edits and Multitrack references](./en/editor-modes/SKILL.md)** — Choose where to edit shared media and trace a clip back to its source. `Waveform`, `Multitrack`, `SESX`
- **[Audio hardware, buffer latency and channel mapping](./en/hardware-mapping/SKILL.md)** — Set the driver and clock, estimate buffer delay and assign physical ports to channels. `Audio Hardware`, `CoreAudio`, `ASIO`, `Audio Channel Mapping`
- **[Keyboard presets, modifier keys and command repeat](./en/keyboard-shortcuts/SKILL.md)** — Find active assignments, resolve conflicts and repeat processing with or without its dialog. `Keyboard Shortcuts`, `Modifiers`, `Waveform`, `Multitrack`
- **[Zero crossings and snap targets](./en/zero-crossings/SKILL.md)** — Place sample edits near zero amplitude and switch between marker, ruler and frame grids. `Zero Crossings`, `Snapping`, `Time Selection`
- **[Punch and Roll, pre-roll and replacement takes](./en/punch-roll/SKILL.md)** — Set a repeatable recording entry with a lead-in or confine a replacement take to a selected interval. `Punch and Roll`, `Pre-roll`, `Punch Again`
- **[Clip and session markers, ranges and batch export](./en/markers-export/SKILL.md)** — Set marker scope and export named Waveform ranges as individual files. `Markers`, `Cue`, `Subclip`, `Cart Timer`
- **[Convert Sample Type and dither shaping](./en/sample-conversion/SKILL.md)** — Resample, change channel count and dither the final reduction to integer PCM. `Convert Sample Type`, `Dither`, `Noise Shaping`, `PCM`
- **[Multichannel import and source channel routing](./en/multichannel/SKILL.md)** — Import grouped or split channels and remap individual sources and effect inputs. `Source Channel Routing`, `Channel Map Editor`, `Multichannel`

### Spectral & Repair

- **[Spectral Frequency Display resolution and scale](./en/spectral-display/SKILL.md)** — Trade time detail for frequency separation and adjust the visible dynamic range. `Spectral Frequency Display`, `FFT`, `Decibel Range`
- **[Spectral selections and harmonic masks](./en/spectral-selection/SKILL.md)** — Isolate narrow bands, follow pitch drift and weight a selection with brush opacity. `Marquee`, `Lasso`, `Paintbrush`, `Auto-Selection`
- **[Spot Healing Brush and Auto Heal](./en/spot-healing/SKILL.md)** — Replace isolated spectral defects with surrounding audio while preserving adjacent frequencies. `Spot Healing Brush`, `Auto Heal`, `Spectral Frequency Display`
- **[Capture Noise Print and Noise Reduction (process)](./en/noise-print/SKILL.md)** — Sample a steady noise floor, monitor the removed signal and balance spectral detail against transient smear. `Capture Noise Print`, `Noise Reduction`, `FFT`
- **[Adaptive Noise Reduction, DeNoise and DeReverb](./en/adaptive-restoration/SKILL.md)** — Choose live restoration for a moving floor, broadband noise or excessive room decay. `Adaptive Noise Reduction`, `DeNoise`, `DeReverb`
- **[Sound Remover models and refinement passes](./en/sound-remover/SKILL.md)** — Learn the pattern of an identifiable sound and suppress repeated occurrences in a longer selection. `Sound Remover`, `Learn Sound Model`, `FFT`
- **[Diagnostics for clicks and clipped peaks](./en/diagnostic-repair/SKILL.md)** — Scan individual events and distinguish impulse removal from clipped-waveform reconstruction. `Diagnostics`, `DeClicker`, `DeClipper`, `Automatic Click Remover`
- **[DeHummer harmonics and DeEsser detection](./en/hum-sibilance/SKILL.md)** — Remove a harmonic series with fixed notches or compress a band only when sibilance crosses threshold. `DeHummer`, `DeEsser`, `Harmonics`
- **[Mark Audio, Delete Silence and multitrack splits](./en/silence-diagnostics/SKILL.md)** — Tune level and duration thresholds, then mark content, shorten gaps or split clips in place. `Diagnostics`, `Delete Silence`, `Mark Audio`, `Strip Silence`
- **[Phase Meter and Automatic Phase Correction](./en/phase-analysis/SKILL.md)** — Distinguish polarity inversion from a channel offset and align stereo recordings. `Phase Meter`, `Automatic Phase Correction`, `Polarity`

### Multitrack & Sync

- **[Razor cuts, slip edits and ripple scope](./en/clip-edits/SKILL.md)** — Cut across tracks, shift source content inside a fixed clip or close a gap on chosen tracks. `Razor`, `Razor All Clips`, `Slip`, `Ripple Delete`
- **[Clip gain, spot effects and crossfade shapes](./en/clip-fades/SKILL.md)** — Set local level and effects, then shape paired fades across an overlap. `Clip Gain`, `Clip Effects`, `Crossfade`, `Cosine`
- **[Stretch and Pitch processing and clip stretching](./en/stretch-pitch/SKILL.md)** — Set exact duration independently of pitch or link both for a tape-speed change. `Stretch and Pitch`, `iZotope Radius`, `Realtime`, `Varispeed`
- **[Spectral Pitch Display and pitch correction](./en/pitch-correction/SKILL.md)** — Trace a fundamental, draw local pitch offsets or tune monophonic material to a scale. `Manual Pitch Correction`, `Automatic Pitch Correction`, `Spectral Pitch Display`
- **[Remix duration and transition matching](./en/remix/SKILL.md)** — Rearrange musical sections, constrain edit density and use stretching only for the final duration difference. `Remix`, `Target Duration`, `Timbre`, `Harmonic`
- **[Automatic Speech Alignment for ADR](./en/speech-alignment/SKILL.md)** — Fit replacement dialogue to reference timing and distinguish a constant offset from changing syllable spacing. `Automatic Speech Alignment`, `ADR`, `Reference Clip`
- **[Video reference tracks and frame-accurate spotting](./en/video-sync/SKILL.md)** — Align audio to picture using a matching SMPTE ruler, frame snapping and video timecode overlays. `Video`, `Time Display`, `SMPTE`, `Snap To Frames`
- **[Center Channel Extractor separation and bleed](./en/center-channel/SKILL.md)** — Isolate or attenuate shared stereo content by position, frequency range and phase similarity. `Center Channel Extractor`, `Stereo Imagery`, `Phase Discrimination`

### Effects & Dynamics

- **[Effects Rack scope, order and pre-rendering](./en/effects-rack/SKILL.md)** — Place a chain on samples, clips or tracks, compare bypass states and cache expensive processing. `Effects Rack`, `Clip Effects`, `Track Effects`, `Pre-render`
- **[Preview Editor and effect bypass](./en/preview-editor/SKILL.md)** — Compare source and processed waveforms and audition a selection before applying effects. `Preview Editor`, `Effects Rack`, `Apply`
- **[Audio Plug-in Manager scanning and effect layouts](./en/plugin-manager/SKILL.md)** — Scan supported formats, reload an updated effect and request a compatible channel layout. `Audio Plug-in Manager`, `VST3`, `VST`, `Audio Units`
- **[Parametric Equalizer bands and FFT Filter curves](./en/equalizers/SKILL.md)** — Set pass filters, shelves and bell widths or draw an irregular spectral response. `Parametric Equalizer`, `FFT Filter`, `High Pass`, `Q`
- **[Single-band, multiband and tube compression](./en/compressors/SKILL.md)** — Control gain reduction across the full signal or isolate it to one of four frequency bands. `Single-band Compressor`, `Multiband Compressor`, `Tube-modeled Compressor`
- **[Dynamics Processing transfer curves and gates](./en/dynamics-curve/SKILL.md)** — Read input and output levels from the graph and shape expansion, compression and limiting. `Dynamics Processing`, `Dynamics`, `Auto Gate`, `Expander`
- **[Hard Limiter timing and true peak ceilings](./en/limiter/SKILL.md)** — Drive peaks into a ceiling, set recovery time and control intersample overshoots. `Hard Limiter`, `Look-Ahead`, `True Peak`
- **[Convolution Reverb and Studio Reverb returns](./en/reverb/SKILL.md)** — Choose an impulse or a synthesized decay and balance the return independently of the dry signal. `Convolution Reverb`, `Studio Reverb`, `Bus`
- **[Speech Volume Leveler and the noise floor](./en/speech-leveler/SKILL.md)** — Balance quiet and loud phrases while limiting how much background the leveler lifts. `Speech Volume Leveler`, `Target Dynamic Range`, `Noise Gate`

### Mixing & Routing

- **[Track groups, bus faders and the Mix output](./en/bus-routing/SKILL.md)** — Group track outputs under a shared gain stage and place effects on either side of the track fader. `Bus Track`, `Mixer`, `Mix Track`, `Pre-Fader`
- **[Parallel sends before and after the fader](./en/sends/SKILL.md)** — Split a source into a main output and a separately panned send with independent or linked gain. `Sends`, `Pre-Fader`, `Post-Fader`, `Bus`
- **[Sidechain sends and compressor detection](./en/sidechain/SKILL.md)** — Use a separate track as a compressor key while preserving both audible output paths. `Sidechain`, `Dynamics Processing`, `Sends`, `Ducking`
- **[Clip envelopes and track automation lanes](./en/automation-lanes/SKILL.md)** — Choose whether keyframes move with a clip or remain anchored to the session timeline. `Clip Envelopes`, `Automation Lanes`, `Keyframes`
- **[Automation write modes and keyframe thinning](./en/automation-modes/SKILL.md)** — Control when fader moves start recording and what happens when a control is released. `Read`, `Write`, `Latch`, `Touch`, `Automation`
- **[Essential Sound types and dialogue controls](./en/essential-sound/SKILL.md)** — Tag groups of clips, match voice loudness and refine generated repair effects. `Essential Sound`, `Dialogue`, `Music`, `SFX`, `Ambience`
- **[Essential Sound auto-ducking envelopes](./en/auto-ducking/SKILL.md)** — Generate music or ambience level changes from tagged trigger clips and update them after edits. `Ducking`, `Essential Sound`, `Reduce By`, `Fades`
- **[5.1 Track Panner and send placement](./en/surround-panner/SKILL.md)** — Position a mono or stereo source in a surround mix and pan a 5.1 send separately. `Track Panner`, `5.1`, `LFE`, `Stereo Spread`
- **[Frequency Analysis and Amplitude Statistics](./en/analysis-panels/SKILL.md)** — Compare averaged spectra, inspect sample peaks and read the distribution of RMS levels. `Frequency Analysis`, `Amplitude Statistics`, `RMS`

### Loudness & Delivery

- **[Loudness Radar history and meter scales](./en/loudness-radar/SKILL.md)** — Read the radar sweep, momentary ring and true peak display at the end of a mix. `Loudness Radar Meter`, `Loudness Meter`, `True Peak`
- **[Match Loudness batch targets and true peak limits](./en/match-loudness/SKILL.md)** — Scan files, choose an integrated loudness target and constrain true peaks during normalization. `Match Loudness`, `ITU-R BS.1770-3`, `EBU R128`, `LUFS`
- **[Favorites recording and Batch Process exports](./en/favorites-batch/SKILL.md)** — Record a reusable Waveform operation and convert files from multiple folders with one export configuration. `Favorites`, `Batch Process`, `Export Settings`
- **[Multitrack Mixdown ranges, stems and output channels](./en/mixdown-stems/SKILL.md)** — Select an export range, render separate tracks or buses and map sources to output channels. `Multitrack Mixdown`, `Stems`, `Mixdown Options`, `Media Encoder`
- **[Session templates and portable SESX archives](./en/session-archives/SKILL.md)** — Reuse mixer layouts and package source media with a session for transfer or later edits. `Session as Template`, `Save All`, `Save Copies of Associated Files`
- **[Premiere clip and sequence round-trips](./en/premiere-roundtrip/SKILL.md)** — Send one rendered clip or an editable sequence to Audition and return a mix or aligned stems. `Premiere`, `Edit in Adobe Audition`, `Dynamic Link`, `Stems`
- **[OMF handles, FCP XML and AAF interchange](./en/interchange/SKILL.md)** — Package timeline edits and source media with a format supported by the receiving application. `OMF`, `FCP XML`, `AAF`, `Handles`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 波形与录音

- **[波形编辑与多轨会话的源文件引用](./zh-CN/editor-modes/SKILL.md)** — 区分源文件编辑和剪辑编辑，追踪多个剪辑共用的媒体。 `波形`, `多轨`, `SESX`
- **[音频硬件、缓冲延迟与声道映射](./zh-CN/hardware-mapping/SKILL.md)** — 选择驱动和时钟，估算缓冲延迟并为各声道分配硬件端口。 `音频硬件`, `CoreAudio`, `ASIO`, `音频声道映射`
- **[键盘预设、修饰键与重复命令](./zh-CN/keyboard-shortcuts/SKILL.md)** — 查找当前绑定、解决按键冲突，选择是否打开对话框重复处理。 `键盘快捷键`, `修饰键`, `波形`, `多轨`
- **[过零点与对齐目标](./zh-CN/zero-crossings/SKILL.md)** — 让采样剪切点靠近零振幅，并在标记、标尺与帧网格间切换。 `零交叉`, `对齐`, `时间选择`
- **[穿插并滚动录制、预卷与替换录音](./zh-CN/punch-roll/SKILL.md)** — 设置带预卷的固定录音切入点，或把替换录音限制在指定区间。 `穿插与滚动`, `预卷`, `再次插入`
- **[剪辑标记、会话标记与范围批量导出](./zh-CN/markers-export/SKILL.md)** — 指定标记归属，把波形中命名的范围分别导出为文件。 `标记`, `提示`, `子剪辑`, `Cart Timer`
- **[转换采样类型与抖动噪声修整](./zh-CN/sample-conversion/SKILL.md)** — 重采样、更改声道数量，并在最终降低至整数 PCM 位深时加入抖动。 `转换采样类型`, `抖动`, `噪声修整`, `PCM`
- **[多声道导入与源声道路由](./zh-CN/multichannel/SKILL.md)** — 合并或拆分导入多个声道，重设单独的源声道及效果输入。 `源声道路由`, `声道映射编辑器`, `多声道`

### 频谱与修复

- **[频谱频率显示的分辨率与刻度](./zh-CN/spectral-display/SKILL.md)** — 权衡时间细节和频率分离度，调节可见动态范围。 `频谱频率显示`, `FFT`, `分贝范围`
- **[频谱选区与谐波选择](./zh-CN/spectral-selection/SKILL.md)** — 隔离窄频带、追踪音高变化，用画笔不透明度控制选区权重。 `选框`, `套索`, `画笔选择`, `自动选择`
- **[污点修复画笔与自动修复](./zh-CN/spot-healing/SKILL.md)** — 根据周围音频修复孤立的频谱瑕疵，保留相邻频率。 `污点修复画笔`, `自动修复`, `频谱频率显示`
- **[捕捉噪声样本与降噪（处理）](./zh-CN/noise-print/SKILL.md)** — 采集稳定底噪，监听被减去的信号，权衡频率细节与瞬态拖尾。 `捕捉噪声样本`, `降噪`, `FFT`
- **[自适应降噪、降噪与减少混响](./zh-CN/adaptive-restoration/SKILL.md)** — 针对变化的底噪、宽频噪声或过长的房间尾音选择实时修复效果。 `自适应降噪`, `DeNoise`, `减少混响`
- **[声音移除的模型与改进遍数](./zh-CN/sound-remover/SKILL.md)** — 学习特定声音的变化规律，抑制较长选区中的同类声音。 `声音移除`, `了解声音模型`, `FFT`
- **[诊断咔嗒声与削波峰值](./zh-CN/diagnostic-repair/SKILL.md)** — 扫描单个问题，区分脉冲移除与削波波形重建。 `诊断`, `咔嗒声移除`, `DeClipper`, `自动咔嗒声移除`
- **[消除嗡嗡声的谐波与消除齿音的检测频段](./zh-CN/hum-sibilance/SKILL.md)** — 用固定陷波去除整组谐波，或在齿音超过阈值时压缩指定频带。 `消除嗡嗡声`, `消除齿音`, `谐波`
- **[标记音频、删除静音与多轨拆分](./zh-CN/silence-diagnostics/SKILL.md)** — 设定电平和时长阈值，再标记内容、缩短间隔或原位拆分剪辑。 `诊断`, `删除静音`, `标记音频`, `截除静音`
- **[相位表与自动相位校正](./zh-CN/phase-analysis/SKILL.md)** — 区分极性反转和声道时间差，校正立体声录音。 `相位表`, `自动相位校正`, `极性`

### 多轨与对齐

- **[剃刀拆分、滑动编辑与波纹删除范围](./zh-CN/clip-edits/SKILL.md)** — 跨轨拆分，在固定剪辑内移动源内容，或只收拢指定轨道的间隔。 `剃刀`, `拆分所有剪辑`, `滑动`, `波纹删除`
- **[剪辑增益、局部效果与交叉淡化曲线](./zh-CN/clip-fades/SKILL.md)** — 设置局部电平与效果，调整重叠区内成对淡化的形状。 `剪辑增益`, `剪辑效果`, `交叉淡化`, `余弦`
- **[伸缩与变调处理及多轨剪辑拉伸](./zh-CN/stretch-pitch/SKILL.md)** — 独立设定时长和音高，或联动两者模拟磁带变速。 `伸缩与变调`, `iZotope Radius`, `实时`, `变频`
- **[频谱音高显示与手动音高更正](./zh-CN/pitch-correction/SKILL.md)** — 跟踪基频，绘制局部音高偏移，或将单音素材校正到指定音阶。 `手动音调校正`, `自动音调校正`, `频谱音调显示`
- **[重新混音的目标时长与过渡匹配](./zh-CN/remix/SKILL.md)** — 重排音乐段落，约束剪辑密度，用拉伸补齐剩余时长差。 `重新混合`, `目标持续时间`, `音色`, `和声`
- **[自动语音对齐与 ADR 同步](./zh-CN/speech-alignment/SKILL.md)** — 将补录对白对齐参考录音，区分整体偏移与音节间距变化。 `自动语音对齐`, `ADR`, `参考剪辑`
- **[视频参考轨道与逐帧定位](./zh-CN/video-sync/SKILL.md)** — 通过匹配的 SMPTE 标尺、帧对齐和视频时间码叠加将音频对准画面。 `视频`, `时间显示`, `SMPTE`, `对齐到帧`
- **[中置声道提取器的分离与渗透](./zh-CN/center-channel/SKILL.md)** — 依据位置、频率范围和相位相似度分离或衰减立体声共有成分。 `中置声道提取`, `立体声声像`, `相位区分`

### 效果与动态

- **[效果组的作用范围、顺序与预渲染](./zh-CN/effects-rack/SKILL.md)** — 给采样、剪辑或轨道添加效果链，比较旁路状态并缓存高负载处理。 `效果组`, `剪辑效果`, `轨道效果`, `预渲染`
- **[预览编辑器与效果旁路](./zh-CN/preview-editor/SKILL.md)** — 应用效果前对照原始和处理后的波形，试听选区的变化。 `预览编辑器`, `效果组`, `应用`
- **[音频插件管理器扫描与效果布局](./zh-CN/plugin-manager/SKILL.md)** — 扫描支持的格式，重新载入更新后的效果并请求兼容的声道布局。 `音频插件管理器`, `VST3`, `VST`, `Audio Units`
- **[参数均衡器频段与 FFT 滤波器曲线](./zh-CN/equalizers/SKILL.md)** — 设置高低通、搁架及钟形带宽，或绘制不规则频率响应。 `参数均衡器`, `FFT 滤波器`, `高通`, `Q`
- **[单频段、多频段与电子管建模压缩](./zh-CN/compressors/SKILL.md)** — 让全频信号联动衰减，或只压缩四个频段中的指定频段。 `单频段压缩器`, `多频段压缩器`, `电子管建模压缩器`
- **[动态处理的传输曲线与噪声门](./zh-CN/dynamics-curve/SKILL.md)** — 读懂输入与输出电平曲线，设置扩展、压缩与限幅。 `动态处理`, `动态`, `自动门限`, `扩展器`
- **[强制限幅的时间参数与真峰值上限](./zh-CN/limiter/SKILL.md)** — 调节输入、峰值上限和恢复时间，控制采样间峰值。 `强制限幅`, `预测时间`, `真峰值`
- **[卷积混响与室内混响的总线返回](./zh-CN/reverb/SKILL.md)** — 选择脉冲响应或合成衰减，独立控制混响返回与干声的比例。 `卷积混响`, `室内混响`, `总线`
- **[语音音量均衡与底噪控制](./zh-CN/speech-leveler/SKILL.md)** — 平衡轻重语句，同时限制均衡器对背景噪声的提升。 `语音音量均衡`, `目标动态范围`, `噪声门`

### 混音与路由

- **[轨道分组、总线推子与混音输出](./zh-CN/bus-routing/SKILL.md)** — 将多条轨道输出汇入共同的增益级，并选择轨道效果相对推子的位置。 `总线轨道`, `混合器`, `混音轨道`, `推子前`
- **[推子前与推子后的并行发送](./zh-CN/sends/SKILL.md)** — 将源信号分为主输出和独立声像的发送，决定发送量是否跟随推子。 `发送`, `推子前`, `推子后`, `总线`
- **[侧链发送与压缩器检测](./zh-CN/sidechain/SKILL.md)** — 用另一轨信号触发压缩器，同时保留两条可听输出路径。 `侧链`, `动态处理`, `发送`, `闪避`
- **[剪辑包络与轨道自动化通道](./zh-CN/automation-lanes/SKILL.md)** — 决定关键帧随剪辑移动还是固定在会话时间线上。 `剪辑包络`, `自动化通道`, `关键帧`
- **[自动化写入模式与关键帧精简](./zh-CN/automation-modes/SKILL.md)** — 控制推子何时开始记录，以及松开后继续写入还是返回原包络。 `读取`, `写入`, `闭锁`, `触动`, `自动化`
- **[基本声音分类与对话控件](./zh-CN/essential-sound/SKILL.md)** — 批量标记剪辑类型，匹配人声响度并细调生成的修复效果。 `基本声音`, `对话`, `音乐`, `SFX`, `环境`
- **[基本声音自动闪避包络](./zh-CN/auto-ducking/SKILL.md)** — 依据已分类的触发剪辑生成音乐或环境音量变化，剪辑改动后更新包络。 `闪避`, `基本声音`, `降低幅度`, `淡化`
- **[5.1 轨道声像器与发送定位](./zh-CN/surround-panner/SKILL.md)** — 在环绕混音中定位单声道或立体声源，单独调整 5.1 发送的声像。 `轨道声像器`, `5.1`, `LFE`, `立体声传播`
- **[频率分析与振幅统计数据](./zh-CN/analysis-panels/SKILL.md)** — 对照平均频谱，检查采样峰值并读取 RMS 电平分布。 `频率分析`, `振幅统计数据`, `RMS`

### 响度与交付

- **[响度雷达历史与仪表刻度](./zh-CN/loudness-radar/SKILL.md)** — 在混音末端读取雷达扫描、瞬时响度环和真峰值。 `响度雷达计`, `响度计`, `真峰值`
- **[批量匹配响度与真峰值限制](./zh-CN/match-loudness/SKILL.md)** — 扫描多个文件，指定综合响度目标，在标准化时限制真峰值。 `匹配响度`, `ITU-R BS.1770-3`, `EBU R128`, `LUFS`
- **[收藏夹宏录制与批处理导出](./zh-CN/favorites-batch/SKILL.md)** — 录制可复用的波形操作，使用同一导出设置转换多个文件夹中的素材。 `收藏夹`, `批处理`, `导出设置`
- **[多轨混音范围、分轨与输出声道](./zh-CN/mixdown-stems/SKILL.md)** — 选择导出范围，分别渲染轨道或总线，将信号分配到输出声道。 `多轨混音`, `分轨`, `混缩选项`, `Media Encoder`
- **[会话模板与可移植的 SESX 存档](./zh-CN/session-archives/SKILL.md)** — 复用混合器布局，将会话与源媒体打包以迁移或继续编辑。 `将会话导出为模板`, `全部保存`, `保存关联文件的副本`
- **[Premiere 片段与序列往返编辑](./zh-CN/premiere-roundtrip/SKILL.md)** — 发送单个渲染片段或可编辑序列到 Audition，再返回混音或对齐的分轨。 `Premiere`, `在 Adobe Audition 中编辑`, `动态链接`, `分轨`
- **[OMF 手柄、FCP XML 与 AAF 交换](./zh-CN/interchange/SKILL.md)** — 根据接收应用支持的格式打包时间线编辑与源媒体。 `OMF`, `FCP XML`, `AAF`, `手柄`
