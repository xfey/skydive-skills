# Adobe Photoshop — Skills Index

Layer-based image editing for portrait retouching, color grading, masking and compositing.

利用图层、蒙版和通道进行人像精修、照片调色、抠图与合成。

- **Category**: `image`
- **Languages**: `en`, `zh-CN`
- **Skills**: 66

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Selections & Masking

- **[Color Range sampling, Fuzziness and localized selections](./en/color-range-cutout/SKILL.md)** — Control color similarity and spatial reach separately, then convert the preview to a soft mask. `Color Range`, `Fuzziness`, `mesh`, `product cutout`, `spill`
- **[Pen tool paths, Bézier handles and compound vector masks](./en/pen-tool-product-mask/SKILL.md)** — Combine closed paths, subtract holes and edit mask geometry without rasterizing the outline. `Pen tool`, `product cutout`, `vector mask`, `path operations`
- **[Select and Mask for hair refinement and local channel repair](./en/select-and-mask-hair/SKILL.md)** — Refine the main silhouette, then replace a difficult fringe with grayscale detail from a single channel. `hair masking`, `Select and Mask`, `channels`, `translucent edges`, `Refine Hair`
- **[Line art extraction with inverted channels and Solid Color](./en/extract-ink-channels/SKILL.md)** — Turn paper brightness into an inverted ink mask and color the strokes with a Solid Color layer. `line art`, `Channels`, `transparent ink`, `scanned drawing`
- **[Build Lights, Darks and Midtones masks in Channels](./en/luminosity-masks/SKILL.md)** — Intersect grayscale selections to isolate highlights and shadows, then subtract both from the full frame for midtones. `luminosity masks`, `Channels`, `alpha channels`, `intersection`, `Curves`
- **[Camera Raw masks with Add, Subtract and Intersect](./en/camera-raw-mask-intersections/SKILL.md)** — Combine spatial and range masks, control the luminance transition and inspect partial coverage. `Camera Raw`, `Masking`, `Intersect`, `Luminance Range`, `sky`
- **[Glass cutouts with Multiply, Screen and opaque detail masks](./en/glass-product-retouch/SKILL.md)** — Separate absorption, specular reflections and opaque details to preserve transparency on a new background. `glass`, `e-commerce`, `Multiply`, `Screen`, `product retouching`

### Compositing

- **[Smart Objects for reusable mockups, shared copies and warp](./en/smart-object-mockups/SKILL.md)** — Control which instances update together and preserve Distort or Cylinder transforms when replacing content. `Smart Objects`, `mockup`, `Distort`, `Cylinder`, `packaging`
- **[Blend If channel thresholds and split sliders](./en/blend-if-compositing/SKILL.md)** — Control layer visibility by tone or color channel with the This Layer and Underlying Layer sliders. `Blend If`, `Blending Options`, `texture`, `compositing`, `split sliders`
- **[Double exposure with Screen, clipping masks and layer masks](./en/double-exposure-portrait/SKILL.md)** — Constrain a second exposure to base-layer transparency and control highlight overlap with Levels and a mask. `double exposure`, `Screen`, `clipping mask`, `silhouette`
- **[Match composite lighting and build contact shadows](./en/composite-lighting-and-shadows/SKILL.md)** — Match a cutout to its surroundings with clipped Curves, then separate contact, ambient and cast shadows. `compositing`, `light matching`, `contact shadow`, `color matching`, `clipping mask`
- **[Mirror reflections with Flip Vertical and a gradient mask](./en/product-reflection/SKILL.md)** — Align a reflected copy to its contact edge and control falloff, opacity and blur separately. `reflection`, `product photography`, `Flip Vertical`, `gradient mask`
- **[Sky Replacement edge refinement and foreground matching](./en/sky-replacement-edges/SKILL.md)** — Separate boundary placement, edge lighting and foreground color adaptation in the Sky Replacement dialog. `Sky Replacement`, `Sky Brush`, `Edge Lighting`, `halos`
- **[Auto-Align Layers and Difference for local frame repair](./en/group-portrait-blink/SKILL.md)** — Align neighboring frames, verify local registration and mask in a replacement detail for repairs such as closed eyes. `group portrait`, `blink`, `Auto-Align Layers`, `Difference`
- **[Focus stacking with Auto-Align and Auto-Blend Layers](./en/focus-stacking/SKILL.md)** — Register focus brackets, merge sharp regions with Stack Images and repair the generated masks. `focus stacking`, `Auto-Blend Layers`, `macro`, `depth of field`
- **[Photomerge projections, alignment and seam masks](./en/photomerge-panorama/SKILL.md)** — Compare projection modes, compensate for edge falloff and edit the transition between overlapping frames. `Photomerge`, `panorama`, `cylindrical`, `seams`
- **[Merge to HDR Pro, ghost removal and tone mapping](./en/hdr-pro-brackets/SKILL.md)** — Merge exposure brackets into a 32-bit master and control highlight and shadow compression for lower bit depths. `HDR Pro`, `bracketing`, `deghost`, `tone mapping`
- **[Median and Mean stack modes for motion removal and denoising](./en/median-stack-cleanup/SKILL.md)** — Align a burst inside a Smart Object and choose a per-channel statistic for movement or random noise. `Median`, `Mean`, `Stack Mode`, `noise reduction`, `long exposure`
- **[Star trails with Lighten and Maximum stack mode](./en/star-trails-lighten/SKILL.md)** — Blend a sequence with Lighten, mask out stray light and retain the foreground from one clean frame. `star trails`, `Lighten`, `night photography`, `stacking`

### Color & Tone

- **[Curves gray point, RGB samplers and channel correction](./en/curves-neutral-balance/SKILL.md)** — Read neutral patches at two brightness levels and correct residual shadow color without shifting the highlights. `Curves`, `white balance`, `gray point`, `Info`, `color cast`
- **[Hue/Saturation ranges, masks and neutral color replacement](./en/product-color-replacement/SKILL.md)** — Isolate a hue interval, feather its boundaries and choose a fill mode for low-saturation materials. `Hue/Saturation`, `recolor`, `Solid Color`, `product photography`
- **[Selective Color ranges and Relative versus Absolute adjustments](./en/selective-color-skin/SKILL.md)** — Adjust CMYK components within individual color families and limit the effect with a layer mask. `Selective Color`, `skin tone`, `Reds`, `Yellows`, `Relative`
- **[Match Color source, target and selection statistics](./en/match-color-reference/SKILL.md)** — Use corresponding patches for Match Color statistics while applying the result across the destination frame. `Match Color`, `reference`, `Image Statistics`, `Fade`
- **[Black & White channel mixing and Gradient Map toning](./en/black-white-toning/SKILL.md)** — Control grayscale brightness by source hue, then map luminance to separate shadow and highlight colors. `Black & White`, `monochrome`, `Gradient Map`, `fine art`
- **[Japanese airy pastel portraits](./en/japanese-airy-tone/SKILL.md)** — Lift the shadows, brighten skin tones and shift yellow-greens toward mint with Camera Raw and Curves. `Japanese airy tone`, `pastel`, `high key`, `Camera Raw`, `portrait`
- **[Teal and orange cinema grade in Camera Raw](./en/teal-orange-grading/SKILL.md)** — Tint shadows teal and highlights orange, then adjust tonal overlap and correct local color casts. `color grading`, `teal and orange`, `Camera Raw`, `split toning`, `portrait`
- **[Cinematic film look with Curves, red halation and fine grain](./en/cinematic-film-look/SKILL.md)** — Lift the black point, roll off whites and build a red fringe from a blurred copy of the brightest pixels. `film look`, `halation`, `Curves`, `grain`, `Screen`
- **[Color Lookup Tables and CUBE LUT export](./en/export-color-lut/SKILL.md)** — Package a global color grade as a 3D LUT and compare it with the original adjustments in Difference mode. `Color Lookup`, `LUT`, `CUBE`, `grading`, `Difference`

### Retouching

- **[Camera Raw Detail controls for Denoise and Super Resolution](./en/camera-raw-detail/SKILL.md)** — Compare noise reduction at native resolution with 2× linear enlargement and verify the output dimensions. `Camera Raw`, `Denoise`, `Super Resolution`, `raw`, `upscale`
- **[Camera Raw Reflection Removal strength and quality](./en/window-reflection-removal/SKILL.md)** — Compare both ends of Reflection Removal and protect genuine scene detail with an independent raw rendering. `Camera Raw`, `Reflection Removal`, `glass`, `Distraction Removal`
- **[Remove Tool modes and Find Distractions](./en/remove-distractions/SKILL.md)** — Choose how the Remove Tool fills pixels, refine detected areas and isolate corrections on masked layers. `Remove Tool`, `Find Distractions`, `cables`, `people`
- **[Content-Aware Fill, Clone Stamp and Healing Brush sampling](./en/content-aware-cleanup/SKILL.md)** — Constrain the fill source, control clone alignment and tune healing diffusion for different textures. `Content-Aware Fill`, `Clone Stamp`, `Healing Brush`, `cleanup`
- **[Generative Expand and Generative Fill selection controls](./en/generative-expand-fill/SKILL.md)** — Set the generation area with crop handles or a selection, compare variations and refine the generated layer mask. `Generative Expand`, `Generative Fill`, `outpainting`, `Firefly`
- **[Liquify face controls, freeze masks and local reconstruction](./en/liquify-face-contours/SKILL.md)** — Adjust detected facial features and reshape contours with controlled brush pressure and protected regions. `Liquify`, `Face-Aware Liquify`, `Freeze Mask`, `Forward Warp`
- **[Dodge and burn with two Curves and a check layer](./en/dodge-and-burn-curves/SKILL.md)** — Even small skin transitions with opposing Curves, inverted masks and a temporary monochrome contrast check. `dodge and burn`, `Curves`, `masks`, `skin`, `retouching`
- **[Frequency separation for 8-bit and 16-bit portraits](./en/frequency-separation/SKILL.md)** — Reconstruct a portrait with Apply Image and Linear Light so tone and pore texture can be retouched independently. `frequency separation`, `Apply Image`, `Linear Light`, `skin`, `retouching`
- **[Portrait masks for selective Hue/Saturation and Curves](./en/portrait-eyes-teeth/SKILL.md)** — Target yellow enamel with Hue/Saturation and lift the iris ring without flattening the pupil or catchlight. `portrait`, `teeth whitening`, `iris`, `Select People`, `masks`
- **[Photo restoration with Dust & Scratches, healing and Colorize](./en/photo-restoration-colorize/SKILL.md)** — Remove dust through a mask, rebuild creases on a separate layer and steer Colorize with color points. `photo restoration`, `Dust & Scratches`, `Colorize`, `Neural Filters`
- **[Output sharpening with High Pass and Smart Sharpen](./en/high-pass-output-sharpening/SKILL.md)** — Set the sharpening radius at final pixel dimensions, control edge contrast and mask out smooth areas. `High Pass`, `Smart Sharpen`, `output sharpening`, `Overlay`

### Transforms & Filters

- **[Free Transform with an offset reference point and repeated copies](./en/radial-repeat-transform/SKILL.md)** — Set a rotation center, calculate the angle for evenly spaced copies and distinguish repeat from repeat with copy. `Free Transform`, `repeat transform`, `radial pattern`, `reference point`
- **[Content-Aware Scale with alpha channel protection](./en/protected-content-aware-scale/SKILL.md)** — Control the scaling anchor, mix conventional and content-aware scaling and protect selected regions from distortion. `Content-Aware Scale`, `Protect`, `alpha channel`, `aspect ratio`
- **[Perspective Warp layout, linked planes and edge constraints](./en/architecture-perspective-warp/SKILL.md)** — Fit connected quads in Layout, then straighten selected edges or apply automatic perspective corrections in Warp. `Perspective Warp`, `architecture`, `keystone`, `verticals`
- **[Vanishing Point planes, perspective grids and floating selections](./en/vanishing-point-wrap/SKILL.md)** — Define linked planes, interpret grid colors and transform pasted pixels in perspective. `Vanishing Point`, `perspective`, `poster`, `mockup`
- **[Puppet Warp mesh density, pin rotation and depth](./en/puppet-warp-pins/SKILL.md)** — Change mesh flexibility, constrain fixed regions and control rotation and overlap with pins. `Puppet Warp`, `pins`, `mesh`, `pose`
- **[Displace filter and grayscale displacement maps](./en/fabric-displacement-map/SKILL.md)** — Control horizontal and vertical displacement, map scaling and edge sampling with a grayscale PSD. `Displace`, `displacement map`, `fabric`, `mockup`, `Smart Filters`
- **[Lens Blur depth maps, focal distance and iris settings](./en/lens-blur-depth-map/SKILL.md)** — Map distance to an alpha channel, select a focal value and adjust defocus, highlights and noise. `Lens Blur`, `depth map`, `alpha channel`, `bokeh`
- **[Blur Gallery controls for Path Blur and Spin Blur](./en/motion-path-spin-blur/SKILL.md)** — Edit motion paths, endpoint speed, rotation centers, elliptical falloff and strobe settings. `Blur Gallery`, `Path Blur`, `Spin Blur`, `motion`
- **[Orton glow with Gaussian Blur and clipped Levels](./en/orton-effect-glow/SKILL.md)** — Blend a softly focused, high-contrast copy into a sharp base layer and mask the glow away from fine detail. `Orton effect`, `glow`, `landscape`, `Gaussian Blur`, `Levels`

### Brushes & Type

- **[Custom brush presets, tip shape, Shape Dynamics and Scattering](./en/scattered-brush-preset/SKILL.md)** — Define a grayscale tip, control spacing and jitter, and save brush behavior in an ABR preset. `Brush Settings`, `Scattering`, `Shape Dynamics`, `ABR`
- **[Mixer Brush controls for sampling, paint load and mixing](./en/mixer-brush-painting/SKILL.md)** — Set Wet, Load, Mix and Flow independently and choose when to clean or reload the brush tip. `Mixer Brush`, `Wet`, `Mix`, `digital painting`, `bristles`
- **[Pattern Preview, tile boundaries and pattern fills](./en/seamless-pattern/SKILL.md)** — Edit a repeating tile across opposite edges and control the saved pattern’s scale on a fill layer. `Pattern Preview`, `seamless tile`, `Define Pattern`, `textile`
- **[Type on a path, inner and outer arcs and Baseline Shift](./en/circular-badge-type/SKILL.md)** — Place text on a closed path, move its start and end markers, flip sides and adjust the baseline. `type on a path`, `badge`, `baseline shift`, `tracking`
- **[Layer styles for metallic type with Gradient Overlay and Bevel & Emboss](./en/metallic-type-styles/SKILL.md)** — Control the width of reflected bands, the depth of the bevel and the scale of editable effects. `Layer Style`, `gold text`, `Bevel & Emboss`, `Gradient Overlay`
- **[Knockout depth, Fill Opacity and layer group boundaries](./en/knockout-type/SKILL.md)** — Compare Shallow and Deep knockout and preserve layer effects independently of the source fill. `Knockout`, `Fill Opacity`, `Layer Style`, `type`

### Animation & Export

- **[Timeline frame animation, tweening and GIF loop timing](./en/frame-animation-gif/SKILL.md)** — Interpolate layer properties, set frame delays and calculate loop duration without duplicating endpoints. `frame animation`, `tween`, `GIF`, `Timeline`, `loop`
- **[Cinemagraph loops with Timeline keyframes and a still mask](./en/cinemagraph-timeline/SKILL.md)** — Crossfade two offset video tracks, restrict motion with a still layer and render a seamless work area. `cinemagraph`, `video timeline`, `keyframes`, `crossfade`
- **[Artboards, linked Smart Objects and multi-scale Export As](./en/artboard-asset-export/SKILL.md)** — Share external artwork across artboards and define output dimensions, suffixes and color profiles per export. `artboards`, `Export As`, `linked Smart Objects`, `PNG`, `2x`
- **[Generator Image Assets naming and export syntax](./en/generator-image-assets/SKILL.md)** — Encode scale, transparency and JPEG quality in layer names to rebuild web assets as a PSD changes. `Generator`, `Image Assets`, `PNG32`, `JPEG`, `slicing`
- **[CMYK soft proofing, gamut warnings and profile conversion](./en/print-soft-proof/SKILL.md)** — Preview the press profile, isolate out-of-gamut colors and convert a delivery copy with the same rendering intent. `soft proof`, `gamut warning`, `CMYK`, `ICC profile`
- **[Bitmap mode, Halftone Screen frequency and dot shape](./en/bitmap-halftone/SKILL.md)** — Set dot frequency, angle and output resolution for a one-bit screen, then recover an editable preview. `Bitmap`, `Halftone Screen`, `screen print`, `lpi`
- **[Spot channels, ink coverage and preview solidity](./en/spot-varnish-channel/SKILL.md)** — Build a separate printing plate and distinguish channel values from the Solidity preview setting. `spot channel`, `varnish`, `separations`, `prepress`

### Automation

- **[Camera Raw synchronization and independent Smart Object copies](./en/camera-raw-series/SKILL.md)** — Transfer shared corrections across a shoot and develop two independent renderings of one frame. `Camera Raw`, `Synchronize`, `filmstrip`, `raw Smart Object`
- **[Actions recording and Image Processor batch conversion](./en/actions-image-processor/SKILL.md)** — Separate recorded edits from resizing, color profile conversion and JPEG, PSD or TIFF output. `Actions`, `Image Processor`, `batch`, `JPEG`, `sRGB`
- **[Conditional Actions and Batch output overrides](./en/conditional-batch-actions/SKILL.md)** — Branch on a document property, skip one outcome if needed and redirect recorded Save As commands with Batch. `Conditional Actions`, `Batch`, `Save As`, `naming`
- **[Layer Comps capture, update and file export](./en/layer-comps-variants/SKILL.md)** — Capture layer visibility, position and appearance in a PSD and export each comp as a separate file. `Layer Comps`, `design variants`, `visibility`, `export`
- **[Variables, CSV data sets and per-record PSD export](./en/variables-data-sets/SKILL.md)** — Bind text, pixel content and visibility to named columns, preview records and export layered files. `Variables`, `Data Sets`, `CSV`, `Pixel Replacement`, `automation`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 选区与蒙版

- **[色彩范围的取样、颜色容差与本地化颜色簇](./zh-CN/color-range-cutout/SKILL.md)** — 分别控制颜色相似度和空间范围，将灰度预览转为保留半透明边缘的蒙版。 `色彩范围`, `颜色容差`, `网眼`, `产品抠图`, `溢色`
- **[钢笔工具的贝塞尔手柄、复合路径与矢量蒙版](./zh-CN/pen-tool-product-mask/SKILL.md)** — 用闭合路径合并轮廓、减去内孔，通过锚点编辑矢量蒙版。 `钢笔工具`, `产品抠图`, `矢量蒙版`, `路径操作`
- **[选择并遮住与通道抠发丝](./zh-CN/select-and-mask-hair/SKILL.md)** — 先细化主体轮廓，再用单色通道的灰度局部补回发丝和半透明边缘。 `选择并遮住`, `通道抠图`, `抠发丝`, `半透明`, `图层蒙版`
- **[通道反相提取线稿与纯色填充着色](./zh-CN/extract-ink-channels/SKILL.md)** — 把纸面亮度反相成墨迹蒙版，用纯色填充层给线条换色。 `线稿提取`, `通道抠图`, `去白底`, `透明笔触`
- **[用通道建立亮部、暗部和中间调亮度蒙版](./zh-CN/luminosity-masks/SKILL.md)** — 交叉载入选区收窄亮部与暗部，再从全选范围减去两端得到中间调。 `亮度蒙版`, `通道`, `交叉选区`, `中间调`, `曲线`
- **[Camera Raw 蒙版的添加、减去与相交](./zh-CN/camera-raw-mask-intersections/SKILL.md)** — 组合空间蒙版与范围蒙版，控制明亮度过渡并检查部分覆盖区域。 `Camera Raw`, `蒙版`, `相交`, `明亮度范围`, `天空`
- **[玻璃抠图的正片叠底、滤色与不透明细节蒙版](./zh-CN/glass-product-retouch/SKILL.md)** — 将吸光暗部、镜面反射与不透明细节分层，保留换底后的透光关系。 `玻璃`, `电商精修`, `正片叠底`, `滤色`, `透明物体`

### 图层与合成

- **[智能对象样机的共享副本、独立换稿与变形](./zh-CN/smart-object-mockups/SKILL.md)** — 控制副本是否同步更新，替换内容时保留扭曲或圆柱体变形。 `智能对象`, `样机`, `扭曲`, `圆柱体`, `包装设计`
- **[混合颜色带的通道阈值与滑块拆分](./zh-CN/blend-if-compositing/SKILL.md)** — 用本图层和下一图层两组滑块，按亮度或单通道数值控制图层可见范围。 `混合颜色带`, `混合选项`, `分离滑块`, `纹理合成`, `去白底`
- **[双重曝光的滤色混合与剪贴蒙版控制](./zh-CN/double-exposure-portrait/SKILL.md)** — 用底层透明度限制第二幅影像的范围，以色阶和蒙版控制亮部叠加。 `双重曝光`, `滤色`, `剪贴蒙版`, `剪影`
- **[合成光色匹配与阴影分层](./zh-CN/composite-lighting-and-shadows/SKILL.md)** — 用剪贴曲线统一主体和环境的明暗与色温，再分层绘制接触阴影、环境暗部和投影。 `合成`, `光影匹配`, `接触阴影`, `投影`, `剪贴蒙版`
- **[垂直翻转与渐变蒙版制作镜面倒影](./zh-CN/product-reflection/SKILL.md)** — 沿接触边对齐翻转副本，独立控制倒影的衰减距离、不透明度和模糊量。 `倒影`, `产品摄影`, `垂直翻转`, `渐变蒙版`
- **[天空替换的边缘细化与前景光色匹配](./zh-CN/sky-replacement-edges/SKILL.md)** — 在天空替换对话框中分别控制边界位置、边缘照明和前景色彩适应。 `天空替换`, `天空画笔`, `边缘照明`, `光晕`
- **[自动对齐图层与差值配准修补连拍局部](./zh-CN/group-portrait-blink/SKILL.md)** — 对齐相邻帧，用差值检查局部重合度，再用蒙版替换细节，适用于合影闭眼修复。 `合影`, `闭眼修复`, `自动对齐图层`, `差值`
- **[景深合成的自动对齐与自动混合图层](./zh-CN/focus-stacking/SKILL.md)** — 对齐焦点包围照片，用堆叠图像合并清晰区并修补自动生成的蒙版。 `景深合成`, `自动混合图层`, `微距`, `焦点堆栈`
- **[Photomerge 全景投影、对齐与接缝蒙版](./zh-CN/photomerge-panorama/SKILL.md)** — 选择全景投影方式，校正边角失光，用图层蒙版控制重叠区过渡。 `Photomerge`, `全景接片`, `圆柱`, `接缝`
- **[合并到 HDR Pro、消除重影与色调映射](./zh-CN/hdr-pro-brackets/SKILL.md)** — 合并包围曝光生成 32 位母版，降低位深时分别控制高光与阴影压缩。 `HDR Pro`, `包围曝光`, `消除重影`, `色调映射`
- **[堆栈模式的中间值去重影与平均值降噪](./zh-CN/median-stack-cleanup/SKILL.md)** — 把连拍对齐后转为智能对象，按通道计算中间值去人或平均值降噪。 `中间值`, `平均值`, `堆栈模式`, `降噪`, `去路人`
- **[星轨合成的变亮混合与最大值堆栈](./zh-CN/star-trails-lighten/SKILL.md)** — 用变亮模式叠加连续曝光，局部遮去杂光，地景保留干净单帧。 `星轨`, `变亮`, `星空摄影`, `堆栈`

### 颜色与色调

- **[曲线灰场、RGB 取样与分通道校色](./zh-CN/curves-neutral-balance/SKILL.md)** — 在两档亮度的中性区域读数，用分通道曲线修掉暗部残余色偏，稳定亮部。 `曲线`, `白平衡`, `灰场`, `信息`, `偏色`
- **[色相/饱和度的色段、蒙版与中性色换色](./zh-CN/product-color-replacement/SKILL.md)** — 限定色相区间与过渡范围，按原有饱和度和明度选择换色方法。 `色相/饱和度`, `换色`, `纯色`, `产品摄影`
- **[可选颜色的颜色范围与相对、绝对调整](./zh-CN/selective-color-skin/SKILL.md)** — 针对指定颜色组增减青、洋红、黄、黑分量，并用图层蒙版限制作用区域。 `可选颜色`, `肤色`, `红色`, `黄色`, `相对`
- **[匹配颜色的源图、目标图与选区统计](./zh-CN/match-color-reference/SKILL.md)** — 用两张照片中的对应区域计算匹配颜色，再把结果应用到整张目标图。 `匹配颜色`, `参考图`, `图像统计`, `渐隐`
- **[黑白调整的分色灰阶与渐变映射着色](./zh-CN/black-white-toning/SKILL.md)** — 按原始色相调节灰阶亮度，再按明度映射阴影色与高光色。 `黑白`, `黑白风光`, `渐变映射`, `双色调`
- **[日系小清新人像调色](./zh-CN/japanese-airy-tone/SKILL.md)** — 用 Camera Raw 提亮暗部和橙色肤色，配合曲线把黄绿色背景调成清透的薄荷绿。 `日系小清新`, `人像调色`, `空气感`, `Camera Raw`, `曲线`
- **[Camera Raw 青橙电影调色](./zh-CN/teal-orange-grading/SKILL.md)** — 用三个色轮分开青色暗部与橙色高光，调节冷暖交界并修正局部偏色。 `青橙色`, `电影感`, `Camera Raw`, `颜色分级`, `人像调色`
- **[胶片电影感与红色光晕](./zh-CN/cinematic-film-look/SKILL.md)** — 用曲线抬黑压白，从亮部提取红色光晕，再叠加细颗粒。 `胶片感`, `卤光`, `红色光晕`, `曲线`, `颗粒`
- **[颜色查找表与 CUBE LUT 导出](./zh-CN/export-color-lut/SKILL.md)** — 将全局调色导出为 3D LUT，用差值模式比较查找表与原调整层的效果。 `颜色查找`, `LUT`, `CUBE`, `调色`, `差值`

### 照片修饰

- **[Camera Raw 细节面板的降噪与超级分辨率](./zh-CN/camera-raw-detail/SKILL.md)** — 区分原尺寸降噪与宽高各放大两倍的增强方式，核对输出像素尺寸。 `Camera Raw`, `降噪`, `超级分辨率`, `原片`, `放大`
- **[Camera Raw 移除反射的强度与品质](./zh-CN/window-reflection-removal/SKILL.md)** — 对比移除反射滑块两端，用独立原片显影保留误删的真实细节。 `Camera Raw`, `移除反射`, `玻璃`, `干扰项移除`
- **[移除工具的处理模式与查找干扰物](./zh-CN/remove-distractions/SKILL.md)** — 选择移除工具的填补方式，修正自动检测范围，用蒙版独立控制各次修补。 `移除工具`, `查找干扰物`, `电线`, `路人`
- **[内容识别填充、仿制图章与修复画笔的取样控制](./zh-CN/content-aware-cleanup/SKILL.md)** — 限定填充取样区，控制仿制源对齐方式，按纹理细度调整修复扩散。 `内容识别填充`, `仿制图章`, `修复画笔`, `去杂物`
- **[生成式扩展与生成式填充的范围控制](./zh-CN/generative-expand-fill/SKILL.md)** — 用裁剪手柄或选区指定生成范围，比较变体并修整生成图层蒙版。 `生成式扩展`, `生成式填充`, `扩图`, `Firefly`
- **[液化的人脸识别、冻结蒙版与局部重建](./zh-CN/liquify-face-contours/SKILL.md)** — 独立调整识别到的五官，用压力控制轮廓变形，以冻结蒙版保护邻近区域。 `液化`, `人脸识别液化`, `冻结蒙版`, `向前变形`
- **[双曲线磨皮与黑白观察层](./zh-CN/dodge-and-burn-curves/SKILL.md)** — 用两条曲线和黑色蒙版分开提亮、压暗，借助黑白观察层修匀皮肤明暗过渡。 `双曲线磨皮`, `加深减淡`, `黑白观察层`, `蒙版`, `人像精修`
- **[高低频磨皮的 8 位与 16 位算法](./zh-CN/frequency-separation/SKILL.md)** — 用应用图像与线性光重建人像，分开处理肤色斑块和毛孔纹理。 `高低频磨皮`, `应用图像`, `线性光`, `人像精修`, `频率分离`
- **[人像分区蒙版的色相/饱和度与曲线调整](./zh-CN/portrait-eyes-teeth/SKILL.md)** — 用色相/饱和度减弱牙齿偏黄，用曲线提亮虹膜，保留瞳孔和眼神光。 `人像精修`, `美白牙齿`, `虹膜`, `选择人物`, `眼神光`
- **[老照片修复的蒙尘与划痕、局部修补与神经滤镜上色](./zh-CN/photo-restoration-colorize/SKILL.md)** — 用蒙版局部去尘，单独修补折痕，再用颜色点引导老照片上色。 `老照片修复`, `蒙尘与划痕`, `上色`, `Neural Filters`
- **[输出锐化的高反差保留与智能锐化](./zh-CN/high-pass-output-sharpening/SKILL.md)** — 按最终像素尺寸确定锐化半径，调节边缘反差，用蒙版保护平滑区域。 `高反差保留`, `智能锐化`, `输出锐化`, `叠加`

### 变换与滤镜

- **[自由变换的参考点偏移与等角重复复制](./zh-CN/radial-repeat-transform/SKILL.md)** — 设置旋转中心，计算等分角度，区分重复变换与重复变换并复制。 `自由变换`, `重复变换`, `放射图案`, `参考点`
- **[内容识别比例的保护通道与缩放控制](./zh-CN/protected-content-aware-scale/SKILL.md)** — 指定缩放基点，调节常规缩放与内容识别缩放的比例，用 Alpha 通道保护指定区域。 `内容识别比例`, `保护`, `Alpha 通道`, `画幅`
- **[透视变形的平面布局、边缘吸附与锁定](./zh-CN/architecture-perspective-warp/SKILL.md)** — 在版面模式拼接四边形，在变形模式锁定指定边线或自动校正透视。 `透视变形`, `建筑`, `梯形畸变`, `垂直线`
- **[消失点的透视平面、网格与浮动选区](./zh-CN/vanishing-point-wrap/SKILL.md)** — 创建关联平面，根据网格颜色判断透视，在平面间变换粘贴的像素。 `消失点`, `透视`, `海报`, `样机`
- **[操控变形的网格密度、图钉旋转与深度](./zh-CN/puppet-warp-pins/SKILL.md)** — 设置网格弹性，用图钉固定局部区域，控制旋转角度与交叠顺序。 `操控变形`, `图钉`, `网格`, `姿态`
- **[置换滤镜与灰度置换贴图](./zh-CN/fabric-displacement-map/SKILL.md)** — 用灰度 PSD 控制水平与垂直位移，设置贴图适配方式与边界取样。 `置换`, `置换贴图`, `布料`, `样机`, `智能滤镜`
- **[镜头模糊的深度图、模糊焦距与光圈设置](./zh-CN/lens-blur-depth-map/SKILL.md)** — 用 Alpha 通道记录深度，指定合焦灰度并控制虚化、高光和杂色。 `镜头模糊`, `深度图`, `Alpha 通道`, `景深`, `散景`
- **[模糊画廊的路径模糊与旋转模糊](./zh-CN/motion-path-spin-blur/SKILL.md)** — 编辑运动路径、端点速度、旋转中心、椭圆羽化范围与频闪参数。 `模糊画廊`, `路径模糊`, `旋转模糊`, `追拍`
- **[奥顿效果与风光柔光](./zh-CN/orton-effect-glow/SKILL.md)** — 用高斯模糊和剪贴色阶制作柔焦副本，以低不透明度叠回清晰原片并局部保留细节。 `奥顿效果`, `柔焦`, `梦幻光晕`, `高斯模糊`, `色阶`

### 画笔与文字

- **[自定义画笔预设的笔尖定义、形状动态与散布控制](./zh-CN/scattered-brush-preset/SKILL.md)** — 从灰度图定义笔尖，控制间距、抖动与散布，将画笔设置导出为 ABR。 `画笔设置`, `散布`, `形状动态`, `笔刷`, `ABR`
- **[混合器画笔的取样、载入与混合控制](./zh-CN/mixer-brush-painting/SKILL.md)** — 分别设置湿度、载入、混合与流量，控制笔尖清理和重新载入的时机。 `混合器画笔`, `湿度`, `混合`, `转手绘`, `油画`
- **[图案预览、无缝拼接与图案填充](./zh-CN/seamless-pattern/SKILL.md)** — 跨画布边界编辑重复单元，在填充图层上控制图案的缩放比例。 `图案预览`, `无缝拼接`, `定义图案`, `四方连续`
- **[路径文字的内外弧排版与基线偏移](./zh-CN/circular-badge-type/SKILL.md)** — 沿闭合路径排字，移动起止标记、翻转路径内外侧并校正基线。 `路径文字`, `徽章`, `基线偏移`, `字距`
- **[金属字图层样式的渐变叠加与斜面和浮雕](./zh-CN/metallic-type-styles/SKILL.md)** — 用色标间距控制反光带宽度，独立调整斜面深度和图层效果比例。 `图层样式`, `金属字`, `斜面和浮雕`, `渐变叠加`
- **[挖空深度、填充不透明度与图层组边界](./zh-CN/knockout-type/SKILL.md)** — 比较浅挖空与深挖空的穿透范围，单独保留图层效果。 `挖空`, `填充不透明度`, `图层样式`, `镂空字`

### 动画与导出

- **[时间轴帧动画、过渡补帧与 GIF 循环时长](./zh-CN/frame-animation-gif/SKILL.md)** — 插值图层属性，设定帧延迟，避免重复端点并计算循环时长。 `帧动画`, `过渡`, `GIF`, `时间轴`, `循环`
- **[局部动态图的时间轴关键帧、静帧蒙版与循环衔接](./zh-CN/cinemagraph-timeline/SKILL.md)** — 错开两条视频轨并交叉淡化，用静帧蒙版限定运动范围，按工作区域渲染循环。 `局部动态`, `视频时间轴`, `关键帧`, `循环`
- **[画板、链接的智能对象与多倍率导出](./zh-CN/artboard-asset-export/SKILL.md)** — 在画板间共用外部源稿，设置导出倍率、文件后缀和颜色配置文件。 `画板`, `导出为`, `链接的智能对象`, `PNG`, `切图`
- **[生成器图像资源的命名与导出语法](./zh-CN/generator-image-assets/SKILL.md)** — 把缩放、透明度和 JPEG 品质写进图层名，改稿时自动更新网页切图。 `生成器`, `图像资源`, `PNG32`, `JPEG`, `切图`
- **[CMYK 软打样、色域警告与配置文件转换](./zh-CN/print-soft-proof/SKILL.md)** — 用印厂配置文件预览，局部修正溢色，再以相同转换方式制作交付副本。 `软打样`, `色域警告`, `CMYK`, `ICC 配置文件`
- **[位图模式的半调网屏频率、角度与网点形状](./zh-CN/bitmap-halftone/SKILL.md)** — 设定网线、角度和输出分辨率，制作一位网点版并转回可编辑预览。 `位图`, `半调网屏`, `丝网印刷`, `网点`, `网线`
- **[专色通道、油墨覆盖率与预览密度](./zh-CN/spot-varnish-channel/SKILL.md)** — 建立独立印版，区分控制实际印量的通道灰度与预览密度。 `专色通道`, `光油`, `分色`, `印前`

### 自动化

- **[Camera Raw 设置同步与智能对象独立副本](./zh-CN/camera-raw-series/SKILL.md)** — 给同组照片同步公共校正，再对一张原片做两套独立显影。 `Camera Raw`, `同步`, `胶片栏`, `原片智能对象`, `二次显影`
- **[动作录制与图像处理器批量转换](./zh-CN/actions-image-processor/SKILL.md)** — 将动作中的编辑步骤与尺寸调整、配置文件转换及 JPEG、PSD、TIFF 输出分开设置。 `动作`, `图像处理器`, `批处理`, `JPEG`, `sRGB`
- **[条件动作的分支设置与批处理输出覆盖](./zh-CN/conditional-batch-actions/SKILL.md)** — 按文档属性选择动作分支，可跳过其中一个分支，并用批处理重定向录制的存储为命令。 `条件动作`, `批处理`, `存储为`, `文件命名`
- **[图层复合的状态记录、更新与文件导出](./zh-CN/layer-comps-variants/SKILL.md)** — 在 PSD 中记录图层可见性、位置与外观，将各图层复合导出为独立文件。 `图层复合`, `多方案`, `可见性`, `导出`
- **[变量定义、CSV 数据组导入与分组导出](./zh-CN/variables-data-sets/SKILL.md)** — 把文字、像素内容与可见性绑定到具名列，预览记录并逐组导出分层文件。 `变量`, `数据组`, `CSV`, `像素替换`, `批量套版`
