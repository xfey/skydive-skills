# Adobe After Effects — Skills Index

Animate motion graphics, track footage, and composite visual effects with layers, keyframes, and expressions.

用图层、关键帧和表达式制作动态图形，跟踪实拍镜头并合成影视特效。

- **Category**: `video`
- **Languages**: `en`, `zh-CN`
- **Skills**: 64

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Animation

- **[Precomps and nulls — parenting and reusable sources](./en/precomp-null-rig/SKILL.md)** — Separate nested animation from parent transforms and choose shared or independent precomp sources. `Pre-compose`, `Null Object`, `Parent & Link`, `source replacement`, `nesting`
- **[Continuous rasterization and collapsed transformations](./en/collapse-vector-pipeline/SKILL.md)** — Distinguish the vector and precomp switches, preserve resolution and control nested 3D interactions. `Continuously Rasterize`, `Collapse Transformations`, `Illustrator`, `render order`
- **[Graph Editor easing with Speed and Value Graphs](./en/graph-editor-easing/SKILL.md)** — Set incoming and outgoing velocity, adjust influence handles and diagnose overshoot in the Value Graph. `Graph Editor`, `Easy Ease`, `Keyframe Velocity`, `Speed Graph`, `Value Graph`
- **[Path tracing with nulls and tangent orientation](./en/path-follow-controller/SKILL.md)** — Link layer position and rotation to a live path and drive Trim Paths from the same progress control. `Create Nulls From Paths`, `Trace Path`, `orientation`, `progress`
- **[Puppet mesh, deformation and overlap pins](./en/puppet-arm-overlap/SKILL.md)** — Control mesh density, constrain deformation and set which overlapping regions appear in front. `Puppet Position Pin`, `Puppet Overlap Pin`, `mesh`, `character animation`
- **[Motion blur — shutter angle, phase and sampling](./en/shutter-angle-blur/SKILL.md)** — Set the exposure window for transform animation or estimate motion blur from footage pixels. `Motion Blur`, `Shutter Angle`, `Shutter Phase`, `Pixel Motion Blur`
- **[Time Remapping curves and frame interpolation](./en/time-remap-speed-ramp/SKILL.md)** — Map source time to composition time, shape speed changes and choose a frame blending method. `Time Remapping`, `speed ramp`, `Value Graph`, `Pixel Motion`, `Frame Blending`
- **[Posterize Time and nested frame rates](./en/posterize-motion-cadence/SKILL.md)** — Set a layer’s update cadence independently of the composition and its outer transforms. `Posterize Time`, `on twos`, `frame rate`, `stop motion`
- **[Time Displacement with luminance maps](./en/slit-scan-time-map/SKILL.md)** — Map grayscale values to past and future frames and control temporal sampling resolution. `Time Displacement`, `slit scan`, `gradient`, `time map`
- **[Echo timing, decay and compositing order](./en/echo-motion-trail/SKILL.md)** — Sample earlier or later frames and choose how their intensity and stacking order change. `Echo`, `trails`, `Decay`, `precompose`

### Text & Shapes

- **[Range Selector opacity and per-character transitions](./en/type-range-reveal/SKILL.md)** — Animate selection boundaries and switch between stepped and gradual opacity changes. `Range Selector`, `typewriter`, `text animator`, `opacity`
- **[Wiggly Selector range, frequency and correlation](./en/type-wiggly-accent/SKILL.md)** — Intersect selectors to limit random variation and control how independently characters move. `Wiggly Selector`, `Intersect`, `kinetic type`, `correlation`
- **[Expression Selector phase and character indexing](./en/character-wave-selector/SKILL.md)** — Use textIndex and textTotal to distribute animation phases over editable text. `Expression Selector`, `textIndex`, `sine wave`, `kinetic typography`
- **[Per-character 3D transforms and selector offset](./en/type-3d-flip/SKILL.md)** — Set character pivots, rotation and depth, then move the affected range through the text. `Per-character 3D`, `Range Selector`, `Offset`, `rotation`
- **[Text on a path — alignment, margins and direction](./en/type-path-loop/SKILL.md)** — Bind text to a mask path, set character orientation and animate travel with First Margin. `text on path`, `First Margin`, `circular type`, `loop`
- **[Text bounds and shape padding with sourceRectAtTime()](./en/text-auto-background/SKILL.md)** — Use local text bounds to calculate rectangle size and center as the content or alignment changes. `sourceRectAtTime`, `responsive text`, `expressions`, `padding`
- **[Shape strokes — dashes, offset loops and taper](./en/route-stroke-styling/SKILL.md)** — Calculate a seamless dash cycle and adjust stroke width along a shared path. `Dashes`, `Taper`, `Offset`, `stroke width`
- **[Shape layers — Trim Paths and Repeater animation](./en/radial-trim-paths/SKILL.md)** — Control visible path intervals and distribute copies with incremental translation, rotation and scale. `shape layers`, `Trim Paths`, `Repeater`, `copy transforms`, `stroke`
- **[Merge Paths modes and shape operator order](./en/merge-paths-cutout/SKILL.md)** — Combine live paths with Add, Subtract, Intersect or Exclude Intersections before applying fills and strokes. `Merge Paths`, `Subtract`, `boolean`, `shape group`
- **[Shape path interpolation and Bézier vertex matching](./en/shape-path-morph/SKILL.md)** — Control morphs by matching vertex order, path direction and the first vertex of closed paths. `shape morph`, `Bézier path`, `first vertex`, `interpolation`
- **[Stroke effect — mask order and source reveals](./en/mask-write-on/SKILL.md)** — Sequence mask strokes and choose whether the brush paints pixels or reveals source alpha. `Stroke`, `paint style`, `Reveal Original Image`, `mask path`

### Masks & Keying

- **[Mask Path animation and variable feather controls](./en/variable-mask-feather/SKILL.md)** — Transform a closed mask, refine individual vertices and vary edge softness with feather handles. `Mask Feather Tool`, `rotoscoping`, `Mask Path`, `variable feather`
- **[Track Matte sources, Alpha and Luma modes](./en/shared-track-mattes/SKILL.md)** — Route one source to multiple layers, invert individual results and manage soft-edge opacity. `Track Matte`, `Alpha Matte`, `Luma Matte`, `invert`, `transition`
- **[Set Matte, Track Matte and effect order](./en/set-matte-order/SKILL.md)** — Align matte and target layers and choose whether an effect processes the resulting alpha. `Set Matte`, `Track Matte`, `layer space`, `effect order`
- **[Keylight matte refinement and spill suppression](./en/keylight-green-screen/SKILL.md)** — Read Screen Matte, preserve semitransparent edges and separate edge cleanup from color correction. `Keylight`, `green screen`, `Screen Matte`, `Key Cleaner`, `Advanced Spill Suppressor`
- **[Roto Brush 3 segmentation, propagation and edge refinement](./en/roto-brush-foreground/SKILL.md)** — Set the base frame, correct propagation, reduce matte chatter and freeze the segmentation. `Roto Brush 3`, `Refine Edge`, `rotoscoping`, `Reduce Chatter`, `Freeze`
- **[Clone Stamp source time, alignment and stroke duration](./en/clone-clean-frame/SKILL.md)** — Choose a fixed or advancing source frame and limit paint strokes to a time range. `Clone Stamp`, `Lock Source Time`, `Paint`, `clean plate`
- **[Content-Aware Fill methods and reference frames](./en/remove-object-fill/SKILL.md)** — Define a transparent target, limit the fill range and guide object removal with reference frames. `Content-Aware Fill`, `object removal`, `reference frame`, `clean plate`

### Tracking

- **[Point tracking — regions, attach points and motion targets](./en/point-track-attach/SKILL.md)** — Configure one or two trackers and transfer translation, rotation or scale to a target layer. `Track Motion`, `point tracker`, `Attach Point`, `null`
- **[Stabilize Motion with one or two tracking points](./en/stabilize-motion-lock/SKILL.md)** — Apply inverse tracking to the source layer and reframe with the remaining transform controls. `Stabilize Motion`, `anchor point`, `two-point tracking`, `lock-on`
- **[Warp Stabilizer VFX methods and framing](./en/warp-stabilizer-framing/SKILL.md)** — Compare Smooth Motion with No Motion and balance local warping, crop and automatic scaling. `Warp Stabilizer VFX`, `Smooth Motion`, `framing`, `Auto-scale`
- **[Mask tracking for localized effects](./en/tracked-mosaic/SKILL.md)** — Choose a tracking method, correct Mask Path keys and confine Mosaic to the tracked area. `Track Mask`, `Mosaic`, `Mask Path`, `pixelation`
- **[Face Tracking landmarks and layer-space conversion](./en/face-landmark-attach/SKILL.md)** — Select detailed feature tracking and convert animated points to composition coordinates with toComp(). `Face Tracking`, `Face Track Points`, `toComp`, `expressions`
- **[Mocha AE planar tracking and Corner Pin export](./en/mocha-screen-replacement/SKILL.md)** — Define the tracking spline and output surface independently and transfer four corner tracks to a layer. `Mocha AE`, `planar tracking`, `planar surface`, `Corner Pin`, `X-Spline`
- **[3D Camera Tracker — solving, plane selection and parenting](./en/camera-tracked-title/SKILL.md)** — Filter tracking points, fit a target plane and align 3D layers to a tracked null. `3D Camera Tracker`, `Track Camera`, `null object`, `parenting`, `match move`

### 3D & Cameras

- **[Layered PSD import and 2.5D parallax compensation](./en/photo-depth-parallax/SKILL.md)** — Calculate scale and position from layer depth and camera zoom to preserve the projected framing. `parallax`, `layered PSD`, `2.5D`, `camera`
- **[Two-node cameras — orbit pivot and dolly distance](./en/camera-orbit-rig/SKILL.md)** — Align a 3D null with the point of interest to separate orbit angle from camera distance. `Two-Node Camera`, `orbit`, `null object`, `parallax`
- **[Camera depth of field and focus tracking](./en/camera-rack-focus/SKILL.md)** — Set the focus plane, animate focus distance and link it to a moving layer in Classic 3D. `Depth of Field`, `Focus Distance`, `Aperture`, `rack focus`
- **[Classic 3D lights, shadow casting and reception](./en/spotlight-cast-shadow/SKILL.md)** — Control spot coverage, projection offset, shadow darkness and diffusion across 3D layers. `Spot`, `Casts Shadows`, `Accepts Shadows`, `Classic 3D`
- **[Text and shape extrusion in Advanced 3D and Cinema 4D](./en/extruded-type-bevel/SKILL.md)** — Set extrusion depth, bevel profile and hole bevel depth on editable 3D layers. `Advanced 3D`, `Cinema 4D`, `Geometry Options`, `extrusion`
- **[Advanced 3D environment lighting and shadow catchers](./en/model-shadow-catcher/SKILL.md)** — Use HDR illumination for imported models and composite only their shadows over a 2D layer. `GLB`, `HDRI`, `Environment Light`, `shadow catcher`, `Advanced 3D`

### Color & Effects

- **[Adobe color management for sRGB and Rec. 709](./en/managed-rec709/SKILL.md)** — Set input interpretation, working space, monitor preview and delivery profiles independently. `color management`, `Rec. 709`, `sRGB`, `Output Color Space`
- **[OpenColorIO and ACEScg EXR input and output](./en/ocio-aces-exr/SKILL.md)** — Apply an OCIO configuration, interpret linear media and keep the display transform separate from EXR output. `OpenColorIO`, `ACEScg`, `EXR`, `display transform`
- **[Adjustment layers and Lumetri color curves](./en/lumetri-adjustment-grade/SKILL.md)** — Separate per-layer corrections from shared grading and isolate hue ranges with curve controls. `Lumetri Color`, `Adjustment Layer`, `Hue vs Sat`, `grading`
- **[Match Grain sampling and output modes](./en/match-plate-grain/SKILL.md)** — Sample noise from a reference layer, account for existing grain and apply the result across the frame. `Match Grain`, `noise`, `compositing`, `sampling`
- **[Glow and Optical Glow — thresholds and compositing](./en/neon-glow-pass/SKILL.md)** — Isolate a glow pass, balance radius and intensity and control highlight rolloff in the optional plug-in. `Glow`, `Optical Glow`, `highlight rolloff`, `additive compositing`
- **[Liquify masks, mesh tools and distortion strength](./en/liquify-melt/SKILL.md)** — Protect masked pixels, edit the distortion mesh and animate its influence with Distortion Percentage. `Liquify`, `Freeze Area Mask`, `Warp`, `Distortion Percentage`
- **[Displacement Map channels and source sampling](./en/water-displacement-map/SKILL.md)** — Precompose a control layer and map channel values to signed displacement on each axis. `Displacement Map`, `Fractal Noise`, `channel mapping`, `luminance`
- **[Turbulent Displace and seamless evolution cycles](./en/loop-turbulent-displace/SKILL.md)** — Tune the distortion field, match Cycle to Evolution and sample it at a separate frame rate. `Turbulent Displace`, `Cycle Evolution`, `boiling lines`, `posterizeTime`
- **[CC Particle World emission, physics and lifetime](./en/particle-spark-burst/SKILL.md)** — Control birth rate independently of particle lifetime, producer volume and velocity. `CC Particle World`, `Birth Rate`, `Producer`, `particles`
- **[Audio Spectrum paths and frequency sampling](./en/spectrum-ring/SKILL.md)** — Route source audio to a line or mask path and tune frequency range, band density and timing. `Audio Spectrum`, `music visualizer`, `mask`, `frequency bands`

### Expressions & Templates

- **[Motion expressions with wiggle(), loopOut() and velocityAtTime()](./en/expression-motion-rig/SKILL.md)** — Control random amplitude, repeat keyed motion and derive damped overshoot from incoming velocity. `expressions`, `Slider Control`, `wiggle`, `loopOut`, `inertial bounce`
- **[Audio amplitude keyframes and expression mapping](./en/audio-pulse-rig/SKILL.md)** — Sample channel sliders, smooth amplitude peaks and map their range to a layer property. `Convert Audio to Keyframes`, `Both Channels`, `smooth`, `linear`
- **[Dropdown Menu Control and expression indexing](./en/dropdown-theme-control/SKILL.md)** — Convert menu indices into text and RGBA values and expose one selector in Essential Graphics. `Dropdown Menu Control`, `expressions`, `themes`, `Essential Graphics`
- **[JSON footage and sourceData expressions](./en/data-driven-score/SKILL.md)** — Read one numeric field, normalize a slider and drive Source Text and Scale from the same value. `JSON`, `sourceData`, `counter`, `data-driven animation`
- **[Essential Properties and per-instance media replacement](./en/template-media-overrides/SKILL.md)** — Publish media and text controls, override them on nested layers and manage source links with Pull and Push. `Essential Properties`, `Media Replacement`, `precomp`, `MOGRT`
- **[Essential Graphics and responsive timing in MOGRTs](./en/mogrt-protected-time/SKILL.md)** — Expose editable properties and protect animation intervals when a template changes duration in Premiere. `MOGRT`, `Responsive Design - Time`, `Essential Graphics`, `Premiere`

### Render & Handoff

- **[Composition Profiler and disk cache settings](./en/profile-disk-cache/SKILL.md)** — Read per-layer render times, isolate costly effects and configure storage for reusable frames. `Composition Profiler`, `Render Time`, `disk cache`, `performance`
- **[Proxy creation and render-time source selection](./en/proxy-render-switch/SKILL.md)** — Render and attach reduced-resolution proxies, then choose original or proxy media per queue item. `Create Proxy`, `Render Queue`, `Post-Render Action`, `full resolution`
- **[Image sequences — frame numbering and interrupted renders](./en/resume-image-sequence/SKILL.md)** — Skip completed frames, fill gaps in a sequence and conform the imported frame rate. `Skip Existing Files`, `PNG sequence`, `Render Queue`, `frame rate`
- **[Transparent video export with ProRes 4444 and VP9 WebM](./en/transparent-video-export/SKILL.md)** — Render RGB and alpha, correct premultiplication errors and retain transparency through Shutter Encoder. `ProRes 4444`, `RGB + Alpha`, `Straight`, `WebM`, `VP9`
- **[Bodymovin export settings for Lottie JSON](./en/lottie-bodymovin/SKILL.md)** — Prepare vector paths, choose how to export fonts and package linked assets for the target player. `Bodymovin`, `Lottie`, `JSON`, `SVG`, `web animation`
- **[Premiere Dynamic Link and Render and Replace](./en/premiere-dynamic-link/SKILL.md)** — Link Premiere clips to a composition and switch between live updates and rendered playback. `Dynamic Link`, `Premiere`, `Edit Original`, `Render and Replace`
- **[Collect Files and project dependencies](./en/collect-project-handoff/SKILL.md)** — Choose which nested assets, expression sources and proxies to include in a project copy. `Collect Files`, `dependencies`, `proxies`, `handoff`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 关键帧与动效

- **[预合成与空对象：父级联动与可复用模板结构](./zh-CN/precomp-null-rig/SKILL.md)** — 分开控制内层动画与父级变换，选择共用或独立的预合成来源。 `预合成`, `空对象`, `父级和链接`, `替换源`, `嵌套`
- **[连续栅格化与折叠变换：渲染顺序和嵌套空间](./zh-CN/collapse-vector-pipeline/SKILL.md)** — 区分矢量层与预合成上小太阳开关的作用，控制清晰度与嵌套三维交互。 `连续栅格化`, `折叠变换`, `小太阳`, `渲染顺序`
- **[图表编辑器：速度图表与值图表缓动控制](./zh-CN/graph-editor-easing/SKILL.md)** — 设置传入和传出速度，调整影响手柄，在值图表中识别越界回摆。 `图表编辑器`, `缓动`, `关键帧速度`, `速度图表`, `值图表`
- **[路径跟踪：空对象进度与切线定向](./zh-CN/path-follow-controller/SKILL.md)** — 让图层跟随路径位置与切线方向，用同一进度控制修剪路径。 `从路径创建空值`, `跟踪路径`, `自动定向`, `进度`
- **[人偶工具：网格、变形与重叠控点](./zh-CN/puppet-arm-overlap/SKILL.md)** — 调节网格密度，约束局部变形，用重叠控点指定相交区域的前后关系。 `人偶位置控点`, `重叠控点`, `网格`, `角色动画`
- **[运动模糊：快门角度、相位与采样](./zh-CN/shutter-angle-blur/SKILL.md)** — 为变换动画设置曝光窗口，或根据素材像素估算运动模糊。 `运动模糊`, `快门角度`, `快门相位`, `像素运动模糊`
- **[时间重映射：速度曲线与帧混合插值](./zh-CN/time-remap-speed-ramp/SKILL.md)** — 建立源时间与合成时间的映射，用曲线控制变速，选择帧混合方式。 `时间重映射`, `曲线变速`, `值图表`, `像素运动`, `帧混合`
- **[色调分离时间：抽帧与嵌套帧速率](./zh-CN/posterize-motion-cadence/SKILL.md)** — 独立控制图层内容的更新频率，保留主合成及外层变换的原始帧率。 `色调分离时间`, `抽帧`, `一拍二`, `定格动画`
- **[时间置换：亮度映射与时间采样](./zh-CN/slit-scan-time-map/SKILL.md)** — 将灰度值映射到过去帧和未来帧，控制时间采样分辨率。 `时间置换`, `狭缝扫描`, `渐变`, `时间映射`
- **[残影：时间间隔、衰减与合成顺序](./zh-CN/echo-motion-trail/SKILL.md)** — 采样过去或未来帧，设置各次残影的强度衰减和叠加顺序。 `残影`, `拖尾`, `衰减`, `预合成`

### 文字与形状

- **[范围选择器：逐字显隐与平滑度](./zh-CN/type-range-reveal/SKILL.md)** — 用选区边界控制文字显隐，通过平滑度切换逐字硬切与渐变。 `范围选择器`, `打字机`, `文字动画`, `逐字出现`
- **[摆动选择器：作用范围、频率与关联](./zh-CN/type-wiggly-accent/SKILL.md)** — 用相交模式限定随机变化的字符范围，调节各字符运动的独立程度。 `摆动选择器`, `相交`, `文字抖动`, `关联`
- **[表达式选择器：字符索引与相位差](./zh-CN/character-wave-selector/SKILL.md)** — 用 textIndex 与 textTotal 在可编辑文本上分配各字符的动画相位。 `表达式选择器`, `textIndex`, `波浪文字`, `逐字动画`
- **[逐字符 3D 变换与选择器偏移](./zh-CN/type-3d-flip/SKILL.md)** — 设置字符支点、旋转和纵深，用范围偏移控制三维变换的作用位置。 `逐字 3D 化`, `范围选择器`, `偏移`, `翻转`
- **[路径文字：对齐、边距与方向](./zh-CN/type-path-loop/SKILL.md)** — 用蒙版路径排列文字，调整字符朝向并用首字边距控制行进距离。 `路径文字`, `首字边距`, `环形排版`, `循环`
- **[文本边界：用 sourceRectAtTime() 控制形状尺寸和内边距](./zh-CN/text-auto-background/SKILL.md)** — 用文本局部边界计算矩形大小与中心，让形状随内容和对齐方式更新。 `自适应底板`, `sourceRectAtTime`, `表达式`, `文本边距`
- **[形状描边：虚线周期、偏移循环与椎体化](./zh-CN/route-stroke-styling/SKILL.md)** — 计算虚线无缝循环的偏移量，在同一路径上独立调节描边宽度变化。 `虚线`, `椎体化`, `偏移`, `描边宽度`
- **[形状图层：修剪路径与中继器动画](./zh-CN/radial-trim-paths/SKILL.md)** — 控制路径可见区间，通过逐次平移、旋转和缩放排列副本。 `形状图层`, `修剪路径`, `中继器`, `副本变换`, `描边`
- **[合并路径：布尔模式与运算顺序](./zh-CN/merge-paths-cutout/SKILL.md)** — 用相加、相减、相交或排除交集组合路径，再为运算结果添加填充和描边。 `合并路径`, `相减`, `布尔运算`, `形状组`
- **[形状路径：贝塞尔顶点对应与变形插值](./zh-CN/shape-path-morph/SKILL.md)** — 用顶点顺序、路径方向和闭合路径的第一个顶点控制形状变形。 `形状变形`, `贝塞尔路径`, `第一个顶点`, `插值`
- **[描边效果：蒙版顺序与原图显现](./zh-CN/mask-write-on/SKILL.md)** — 按蒙版顺序控制描边，切换笔刷直接绘制与按原图 Alpha 显现。 `描边`, `蒙版顺序`, `显示原始图像`, `蒙版路径`

### 蒙版与抠像

- **[蒙版路径：关键帧变换与可变宽度羽化](./zh-CN/variable-mask-feather/SKILL.md)** — 变换闭合蒙版并微调顶点，用羽化手柄分别控制各段边缘的过渡宽度。 `蒙版羽化工具`, `动态遮罩`, `蒙版路径`, `可变羽化`
- **[轨道遮罩：来源复用、Alpha 与亮度模式](./zh-CN/shared-track-mattes/SKILL.md)** — 将同一来源分配给多个图层，逐层设置反转并控制软边叠加的不透明度。 `轨道遮罩`, `Alpha 遮罩`, `亮度遮罩`, `反转`, `转场`
- **[设置遮罩与轨道遮罩：坐标空间与效果顺序](./zh-CN/set-matte-order/SKILL.md)** — 对齐遮罩层与目标层，决定后续效果是否处理新生成的 Alpha。 `设置遮罩`, `轨道遮罩`, `图层空间`, `效果顺序`
- **[Keylight 抠像：遮罩细化与溢色抑制](./zh-CN/keylight-green-screen/SKILL.md)** — 通过屏幕遮罩保留半透明边缘，分步清理细节和抑制溢色。 `Keylight`, `绿幕抠像`, `屏幕遮罩`, `抠像清除器`, `高级溢出抑制器`
- **[Roto 笔刷 3：前景分割、传播与边缘优化](./zh-CN/roto-brush-foreground/SKILL.md)** — 设置基帧，修正传播，减少遮罩震颤并冻结分割结果。 `Roto 笔刷 3`, `优化边缘`, `动态抠像`, `减少震颤`, `冻结`
- **[仿制图章：取样时间、对齐与描边持续时间](./zh-CN/clone-clean-frame/SKILL.md)** — 固定取样帧或让源时间随素材推进，限制绘画描边的生效区间。 `仿制图章`, `锁定源时间`, `绘画`, `修补`
- **[内容识别填充：填充方法与参考帧](./zh-CN/remove-object-fill/SKILL.md)** — 建立透明填充区域，限定处理范围，利用参考帧引导视频去物。 `内容识别填充`, `视频去物`, `参考帧`, `空镜`

### 运动跟踪

- **[点跟踪：特征区域、附加点与运动目标](./zh-CN/point-track-attach/SKILL.md)** — 设置单点或双点跟踪，将位移、旋转或缩放数据应用到目标图层。 `跟踪运动`, `点跟踪`, `附加点`, `空对象`
- **[稳定运动：单点位移与双点旋转补偿](./zh-CN/stabilize-motion-lock/SKILL.md)** — 在素材层反向补偿跟踪运动，用其余变换属性重新构图。 `稳定运动`, `锚点`, `双点跟踪`, `锁定主体`
- **[变形稳定器 VFX：稳定方法与取景裁切](./zh-CN/warp-stabilizer-framing/SKILL.md)** — 比较平滑运动与无运动，控制局部变形、边缘裁切和自动缩放。 `变形稳定器 VFX`, `平滑运动`, `取景`, `防抖`
- **[蒙版跟踪：运动模型与局部效果](./zh-CN/tracked-mosaic/SKILL.md)** — 选择跟踪方法，修正蒙版路径关键帧，将马赛克限制在跟踪区域内。 `跟踪蒙版`, `马赛克`, `蒙版路径`, `局部像素化`
- **[脸部跟踪：特征点与图层空间转换](./zh-CN/face-landmark-attach/SKILL.md)** — 选择详细特征跟踪，用 toComp() 将动态控点转换为合成坐标。 `脸部跟踪`, `人脸跟踪点`, `toComp`, `图层空间`
- **[Mocha AE：平面跟踪与边角定位导出](./zh-CN/mocha-screen-replacement/SKILL.md)** — 分开设置跟踪样条与输出平面，将四角跟踪数据应用到目标层。 `Mocha AE`, `平面跟踪`, `平面四角`, `边角定位`, `透视`
- **[3D 摄像机跟踪器：解算、平面选取与父级吸附](./zh-CN/camera-tracked-title/SKILL.md)** — 筛选跟踪点，确定目标平面，将三维图层对齐跟踪空对象。 `3D 摄像机跟踪器`, `摄像机反求`, `空对象`, `父级和链接`, `三维合成`

### 三维与摄像机

- **[分层 PSD 导入与 2.5D 视差补偿](./zh-CN/photo-depth-parallax/SKILL.md)** — 根据图层纵深与摄像机变焦计算缩放和位置，保持投影构图。 `视差`, `分层 PSD`, `2.5D`, `运镜`
- **[双节点摄像机：环绕支点与推拉距离](./zh-CN/camera-orbit-rig/SKILL.md)** — 让三维空对象与目标点重合，分别控制环绕角度和摄像机距离。 `双节点摄像机`, `环绕`, `空对象`, `视差`
- **[摄像机景深：焦点距离、光圈与自动跟焦](./zh-CN/camera-rack-focus/SKILL.md)** — 在经典 3D 中设置焦平面，手动改变焦点距离或链接到运动图层。 `景深`, `焦点距离`, `光圈`, `转焦`
- **[经典 3D：光照、投影与阴影接收](./zh-CN/spotlight-cast-shadow/SKILL.md)** — 调节聚光照射范围、投影偏移、阴影深度与扩散，设置三维图层的投影和接收开关。 `聚光`, `投影`, `接受阴影`, `经典 3D`
- **[高级 3D 与 Cinema 4D：文本和形状的凸出与斜面](./zh-CN/extruded-type-bevel/SKILL.md)** — 在可编辑三维图层上设置凸出深度、斜面样式与孔斜面深度。 `高级 3D`, `Cinema 4D`, `几何选项`, `凸出深度`
- **[高级 3D：环境光与阴影捕手](./zh-CN/model-shadow-catcher/SKILL.md)** — 为导入模型设置 HDR 环境光，让接影平面只在二维背景上显示阴影。 `GLB`, `环境光`, `HDRI`, `阴影捕手`, `高级 3D`

### 颜色与效果

- **[Adobe 色彩管理：sRGB 输入与 Rec. 709 输出](./zh-CN/managed-rec709/SKILL.md)** — 分别指定素材解释、工作空间、监视器预览与交付配置。 `色彩管理`, `Rec. 709`, `sRGB`, `输出色彩空间`
- **[OpenColorIO：ACEScg EXR 输入、监看与输出](./zh-CN/ocio-aces-exr/SKILL.md)** — 应用 OCIO 配置，解释线性素材，分别设置显示变换和 EXR 输出。 `OpenColorIO`, `ACEScg`, `EXR`, `显示变换`
- **[调整图层：Lumetri 颜色曲线与作用范围](./zh-CN/lumetri-adjustment-grade/SKILL.md)** — 区分单层校色与整体调色，用曲线控制点限定色相范围。 `Lumetri 颜色`, `调整图层`, `色相与饱和度`, `调色`
- **[匹配颗粒：噪点取样与输出模式](./zh-CN/match-plate-grain/SKILL.md)** — 从参考层采样噪点，补偿目标层已有颗粒，将匹配结果应用到整帧。 `匹配颗粒`, `噪点`, `影视合成`, `取样`
- **[发光与 Optical Glow：高光筛选和光晕合成](./zh-CN/neon-glow-pass/SKILL.md)** — 分离光晕层，协调半径和强度，并用可选插件调节高光衰减。 `发光`, `Optical Glow`, `高光衰减`, `叠加合成`
- **[液化：冻结区域、网格工具与扭曲强度](./zh-CN/liquify-melt/SKILL.md)** — 用蒙版保护局部像素，修改扭曲网格，用扭曲百分比控制变形动画。 `液化`, `冻结区域蒙版`, `变形`, `扭曲百分比`
- **[置换图：通道取样与水平垂直位移](./zh-CN/water-displacement-map/SKILL.md)** — 预合成控制图层，把通道数值映射为各轴上的正负位移。 `置换图`, `分形杂色`, `通道映射`, `明亮度`
- **[湍流置换：形变尺度与循环演化](./zh-CN/loop-turbulent-displace/SKILL.md)** — 控制扭曲场的幅度与细节，让循环圈数与演化匹配，并独立设置采样帧率。 `湍流置换`, `循环演化`, `沸腾线条`, `手绘抖动`
- **[CC Particle World：粒子发射、运动与寿命](./zh-CN/particle-spark-burst/SKILL.md)** — 分别控制粒子出生率、寿命、发射体范围与初速度。 `CC Particle World`, `粒子世界`, `出生率`, `发射器`
- **[音频频谱：路径、频段与时间采样](./zh-CN/spectrum-ring/SKILL.md)** — 将音频频谱沿直线或蒙版路径显示，调节频率范围、频段密度和时间偏移。 `音频频谱`, `音乐可视化`, `蒙版`, `频段`

### 表达式与模板

- **[运动表达式：随机抖动、关键帧循环与惯性衰减](./zh-CN/expression-motion-rig/SKILL.md)** — 控制随机振幅，重复关键帧动画，根据传入速度计算衰减回弹。 `表达式`, `滑块控制`, `wiggle`, `loopOut`, `惯性回弹`
- **[音频振幅：关键帧转换与表达式映射](./zh-CN/audio-pulse-rig/SKILL.md)** — 读取声道滑块，平滑振幅峰值，把信号区间映射到图层属性。 `将音频转换为关键帧`, `双声道`, `音频振幅`, `卡点`
- **[下拉菜单控件：索引取值与表达式联动](./zh-CN/dropdown-theme-control/SKILL.md)** — 将菜单索引映射为文本与 RGBA 颜色，在基本图形中发布同一选择控件。 `下拉菜单控件`, `表达式`, `主题切换`, `基本图形`
- **[JSON 素材：sourceData 读取与属性联动](./zh-CN/data-driven-score/SKILL.md)** — 读取数值字段，将滑块归一化，让源文本和缩放共用同一数据。 `JSON`, `数据驱动`, `数字增长`, `进度条`
- **[基本属性：实例覆盖与媒体替换](./zh-CN/template-media-overrides/SKILL.md)** — 发布媒体和文本控件，在嵌套图层改写实例值，用拉取和推送管理源链接。 `基本属性`, `媒体替换`, `预合成`, `实例覆盖`
- **[基本图形：动态图形模板导出与响应式时间](./zh-CN/mogrt-protected-time/SKILL.md)** — 开放可编辑属性，用受保护区域固定模板在 Premiere 中变速时的动画时长。 `动态图形模板`, `响应式设计`, `基本图形`, `Premiere`

### 渲染与交付

- **[合成分析器与磁盘缓存设置](./zh-CN/profile-disk-cache/SKILL.md)** — 读取各层渲染时间，定位高耗时效果，为可复用的帧配置缓存空间。 `合成分析器`, `渲染时间`, `磁盘缓存`, `性能优化`
- **[创建代理与渲染时的源文件选择](./zh-CN/proxy-render-switch/SKILL.md)** — 渲染并关联低分辨率代理，按渲染队列项选择原始素材或代理。 `创建代理`, `渲染队列`, `渲染后动作`, `全分辨率`
- **[图像序列：帧编号、断点续渲与帧速率解释](./zh-CN/resume-image-sequence/SKILL.md)** — 跳过已完成的文件，补齐缺帧，导入后匹配序列帧速率。 `跳过现有文件`, `PNG 序列`, `渲染队列`, `帧速率`
- **[透明视频导出：ProRes 4444 与 VP9 WebM](./zh-CN/transparent-video-export/SKILL.md)** — 同时渲染 RGB 与 Alpha，修正预乘解释错误，在 Shutter Encoder 转码时保留透明度。 `ProRes 4444`, `透明通道`, `直接 Alpha`, `WebM`, `VP9`
- **[Bodymovin：Lottie JSON 导出与资源设置](./zh-CN/lottie-bodymovin/SKILL.md)** — 整理矢量路径，选择字形导出方式，为目标播放器打包关联资源。 `Bodymovin`, `Lottie`, `JSON`, `矢量动效`, `网页动画`
- **[Premiere 动态链接：合成替换、返修与渲染替换](./zh-CN/premiere-dynamic-link/SKILL.md)** — 把 Premiere 剪辑链接到合成，在实时更新与渲染文件回放之间切换。 `动态链接`, `Premiere`, `编辑原片`, `渲染并替换`
- **[收集文件：合成依赖、代理与工程精简](./zh-CN/collect-project-handoff/SKILL.md)** — 指定工程副本要包含的嵌套素材、表达式数据源和代理文件。 `收集文件`, `依赖项`, `代理`, `工程打包`
