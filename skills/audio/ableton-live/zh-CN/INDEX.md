# Ableton Live 技能索引（简体中文）

触发 Clip，调整音频节奏，变换 MIDI，使用机架和实时效果器混音或现场演出。

## 会话视图

- **[Session 触发与返回 Arrangement](./views/SKILL.md)**
  - 切换界面、录下触发动作，让被 Session 接管的轨道恢复时间线播放。
  - `Session 界面` · `Arrangement 界面` · `返回 Arrangement`
- **[Clip 触发模式、量化与 Legato](./clip-launch/SKILL.md)**
  - 设置按下和松开的行为、重复触发间隔以及切换 Clip 时的播放位置。
  - `触发模式` · `Legato` · `触发量化`
- **[Clip 和场景的跟随动作](./follow-actions/SKILL.md)**
  - 划定分组，按循环次数或经过的时间触发跳转，分配两种动作的几率。
  - `跟随动作` · `场景` · `几率`
- **[Clip 调制与独立循环包络](./clip-envelopes/SKILL.md)**
  - 叠加相对调制与绝对自动化，为包络设置独立循环长度。
  - `Clip 包络` · `调制` · `取消链接`
- **[键盘和 MIDI 映射范围](./remote-mapping/SKILL.md)**
  - 分配按键、音符与连续控制器，逐项反转参数范围。
  - `键盘映射模式` · `MIDI 映射模式` · `映射浏览器`

## 录音与编辑

- **[音频缓冲区、采样率与 CPU 负载](./audio-buffer/SKILL.md)**
  - 计算单个缓冲区的处理时限，区分缓冲时长与往返监听延迟。
  - `音频设置` · `缓冲区` · `采样率` · `CPU`
- **[轨道输入输出、监听模式与取信号位置](./track-routing/SKILL.md)**
  - 选择源轨道的取信号位置，并控制接收轨何时以输入替代 Clip 播放。
  - `路由` · `监听` · `Pre FX` · `Post Mixer`
- **[延迟补偿与低延迟监听](./monitoring-latency/SKILL.md)**
  - 区分播放同步、输入监听延迟与录制 Clip 中保留的时序。
  - `延迟补偿` · `监听时减少延迟` · `Keep Latency`
- **[Take 轨监听与 Comp 选段](./take-lanes/SKILL.md)**
  - 监听多轮录音，将各段复制到主轨道，拼成可独立编辑的 Comp。
  - `Comping` · `Take 轨` · `绘制模式`
- **[多麦克风录音的链接轨道编辑](./linked-editing/SKILL.md)**
  - 同步剪切、选择 Take 和调整淡化，保留各路音频的独立输出。
  - `链接轨道` · `Comping` · `相位`
- **[Arrangement 淡化与交叉淡化](./clip-fades/SKILL.md)**
  - 设置淡化端点，改变增益曲线，在相邻音频 Clip 接缝处交叉淡化。
  - `淡入淡出` · `交叉淡化` · `Arrangement`
- **[合并 Clip 与裁剪 Clip 采样](./consolidate-crop/SKILL.md)**
  - 按轨道渲染时间选区，或缩短单个 Clip 引用的采样。
  - `合并` · `裁剪 Clip 采样` · `采样编辑器`
- **[Warp 标记、分段速度与主导和跟随](./warp-markers/SKILL.md)**
  - 对齐强拍，校正估算速度，用 Arrangement Clip 控制 Set 速度。
  - `Warp 标记` · `BPM` · `速度主导`
- **[Warp 算法与 Beats 瞬态循环](./warp-modes/SKILL.md)**
  - 选择六种伸缩模式，控制粒子尾音、变速变调联动和共振峰保留量。
  - `Beats` · `Tones` · `Texture` · `Re-Pitch` · `Complex Pro`
- **[重采样总轨道输出](./resampling/SKILL.md)**
  - 在内部录制当前混音，或单独录制某轨指定位置的信号。
  - `重采样` · `总轨道` · `Audio From`

## MIDI编辑

- **[捕捉 MIDI 与叠录模式](./capture-midi/SKILL.md)**
  - 找回监听中的演奏，推算初始速度，向播放中的 Clip 叠加音符。
  - `捕捉 MIDI` · `叠录` · `Session 录音`
- **[和声、旋律与鼓的 MIDI 转换](./audio-to-midi/SKILL.md)**
  - 选择识别方式，修正音符起点，区分转写与采样切片。
  - `音频转 MIDI` · `和声` · `旋律` · `鼓`
- **[钢琴卷帘网格与音阶感知编辑](./piano-roll/SKILL.md)**
  - 调整网格精度，限制显示的音高，把选中音符移入 Clip 音阶。
  - `钢琴卷帘` · `折叠到音阶` · `Fit to Scale`
- **[Quantize、Span 与 MIDI 时间拉伸](./midi-timing/SKILL.md)**
  - 将起音移向网格，调整音长，用速度曲线改变选区内部的疏密。
  - `变形工具` · `量化` · `Span` · `Time Warp`
- **[律动池参数与应用律动](./groove-pool/SKILL.md)**
  - 平衡直拍量化、时序偏移与力度，再把律动写入 Clip。
  - `律动池` · `律动` · `应用律动`
- **[力度偏移与音符几率编组](./note-probability/SKILL.md)**
  - 指定单音力度变化范围，让一组音符同时播放或随机选一。
  - `力度偏移` · `几率` · `Play One`
- **[单音弯音、Slide 与 Pressure](./mpe-expression/SKILL.md)**
  - 逐音编辑 MPE 曲线，区分连续表情、起音力度和释放力度。
  - `MPE` · `弯音` · `纵轴` · `压力`
- **[Scala 律制与逐轨绕过调律](./tuning-systems/SKILL.md)**
  - 载入微分音律制，重排已有 MIDI 音符并校准参考频率。
  - `调律` · `律制` · `Scala` · `MPE`
- **[Arpeggiate、Connect 与 Ornament](./midi-articulation/SKILL.md)**
  - 把和弦拆成分步音型，在空隙填音，依网格放置装饰音。
  - `变形工具` · `Arpeggiate` · `Connect` · `Ornament`
- **[Recombine 属性重组与 Strum 扫弦](./recombine-strum/SKILL.md)**
  - 重新排列一项音符属性，或用曲线让和弦内各音依音高错开起音。
  - `变形工具` · `Recombine` · `Strum`
- **[Rhythm 与 Seed 生成工具](./rhythm-seed/SKILL.md)**
  - 生成重复步进节奏，或用音区、密度与复音数限制随机音符。
  - `生成工具` · `Rhythm` · `Seed`
- **[Shape 旋律轮廓与 Stacks 和弦排列](./shape-stacks/SKILL.md)**
  - 绘制音高轮廓，或逐个调整生成和弦的类型、转位和偏移。
  - `生成工具` · `Shape` · `Stacks`

## 乐器与机架

- **[Simpler 经典、单次与切片播放](./simpler-playback/SKILL.md)**
  - 选择持续、松键与切片播放方式，切换自动切点和手动切点。
  - `Simpler` · `经典播放` · `单次播放` · `切片`
- **[Sampler 采样层与 Simpler 转换](./sampler-zones/SKILL.md)**
  - 按键盘、力度和选择器位置分配多重采样，用 Round Robin 轮换采样层。
  - `Sampler` · `区域` · `Round Robin` · `Simpler`
- **[鼓机架打击垫路由、阻断组和返送链](./drum-routing/SKILL.md)**
  - 分配输入音符，设置互斥发声与内部返送，按需连同 MIDI 一起提取信号链。
  - `鼓机架` · `阻断组` · `返送链` · `提取信号链`
- **[乐器机架与 MIDI 效果器机架的区域](./rack-zones/SKILL.md)**
  - 叠加并行链，按音高、力度和链选择器划分区域，分别设置淡化边界。
  - `乐器机架` · `MIDI 效果器机架` · `链选择器`
- **[音频效果器机架的并行链](./parallel-rack/SKILL.md)**
  - 混合干湿两路信号，用链选择器实现交叉淡化。
  - `音频效果器机架` · `并行处理` · `链选择器`
- **[宏控制范围、Variation 与随机化](./rack-macros/SKILL.md)**
  - 把多个参数映射到同一旋钮，反向联动部分参数，调用快照或随机调整。
  - `宏控制` · `Variation` · `随机化`
- **[LFO、Envelope Follower 与 Shaper 映射](./modulators/SKILL.md)**
  - 用周期振荡、输入电平或手绘折点曲线驱动映射参数。
  - `Max for Live` · `LFO` · `Envelope Follower` · `Shaper`

## 音频效果器

- **[EQ Eight 立体声模式与频段监听](./eq-eight/SKILL.md)**
  - 编辑共用或独立曲线，单听频段，整体缩放带增益的滤波器。
  - `EQ Eight` · `中侧` · `监听`
- **[Auto Filter 截止频率调制](./auto-filter/SKILL.md)**
  - 结合谐振滤波、立体声 LFO 运动和输入电平驱动的包络扫频。
  - `Auto Filter` · `LFO` · `包络跟随器`
- **[Compressor 与 Glue Compressor 侧链闪避](./sidechain/SKILL.md)**
  - 过滤外部触发信号，控制另一轨道的衰减深度和恢复时间。
  - `Compressor` · `Glue Compressor` · `侧链均衡器`
- **[Multiband Dynamics 与 OTT 式压缩](./multiband-dynamics/SKILL.md)**
  - 用 Below 和 Above 阈值分别调整各频段的弱信号和强信号。
  - `Multiband Dynamics` · `OTT` · `向上压缩`
- **[Roar 塑波器路由与调制](./roar/SKILL.md)**
  - 按信号路径、频段或立体声分量分配失真级，并调制塑波曲线。
  - `Roar` · `塑波器` · `路由`
- **[Delay 时间切换与立体声回授](./delay/SKILL.md)**
  - 设置同步回声和左右交替，控制改变延迟时间时的音高行为。
  - `Delay` · `回授` · `Ping Pong`
- **[Hybrid Reverb 双引擎路由](./hybrid-reverb/SKILL.md)**
  - 串联或并联卷积与算法混响，区分引擎比例和干湿比例。
  - `Hybrid Reverb` · `卷积混响` · `算法混响`

## 混音与自动化

- **[Arrangement 混音器与轨道控制](./arrangement-mixer/SKILL.md)**
  - 分别配置底部混音器与 Arrangement 轨道右侧的控制区域。
  - `混音器` · `Arrangement 轨道控制` · `导航`
- **[嵌套编组与子混音路由](./group-tracks/SKILL.md)**
  - 建立编组总线，保留自定义输出，区分轨道所属层级与实际音频路径。
  - `编组轨道` · `子混音` · `Audio To`
- **[返送轨道、Pre/Post 与 Sends Only](./return-sends/SKILL.md)**
  - 跨轨共享效果器，或按返送轨道选择取信号点，建立独立于推子的监听混音。
  - `返送轨道` · `Pre/Post` · `Sends Only`
- **[Utility 增益分配、立体声宽度与低频单声道](./utility/SKILL.md)**
  - 在装置链指定位置控制电平，单听两侧信号，仅将低频转为单声道。
  - `Utility` · `Bass Mono` · `立体声宽度` · `DC`
- **[Arrangement 自动化与包络锁定](./automation/SKILL.md)**
  - 录制参数变化，弯曲折点线段，插入图形，恢复被覆盖的自动化。
  - `自动化模式` · `折点` · `锁定包络`
- **[Limiter 上限、Maximize 与声道联动](./limiter/SKILL.md)**
  - 设置峰值处理方式，联动两声道的衰减，权衡前瞻时间与延迟。
  - `Limiter` · `True Peak` · `Maximize`

## 工程与导出

- **[浏览器过滤器、标签与声音相似度搜索](./browser-search/SKILL.md)**
  - 组合文字和标签筛选条件，保存搜索分类，按参考声音的相似度排序。
  - `浏览器` · `标签` · `声音相似度搜索`
- **[Set 模版与默认轨道](./set-templates/SKILL.md)**
  - 分别设定启动时的 Set、可选模版和新插入轨道的默认配置。
  - `模版` · `默认 Set` · `轨道默认预设`
- **[全部收集并保存与丢失文件定位](./collect-files/SKILL.md)**
  - 检查 Set 引用，重新定位丢失素材，把外部文件复制进可迁移的工程。
  - `全部收集并保存` · `管理文件` · `丢失的文件`
- **[轨道冻结、应用冻结与就地渲染](./freeze-bounce/SKILL.md)**
  - 可逆地降低 CPU 负载，或按 Live 12 版本选择命令，把装置处理固化为音频。
  - `冻结轨道` · `应用冻结` · `就地渲染轨道`
- **[导出音频/视频与对齐分轨](./export-stems/SKILL.md)**
  - 选择总轨或各轨推子后输出，控制分轨是否包含返送与总轨效果。
  - `导出音频/视频` · `分轨` · `渲染轨道`
- **[PCM 导出、标准化与抖动](./export-format/SKILL.md)**
  - 选择交付精度，避免多次抖动，控制分析文件与 MP3 输出。
  - `PCM` · `抖动` · `标准化` · `位深`
