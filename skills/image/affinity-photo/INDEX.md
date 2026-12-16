# Affinity Photo 2 — Skills Index

Desktop RAW development, layered compositing, live filters, retouching, image stacking and slice export.

桌面端 RAW 显影、图层合成、实时滤镜、照片修版、图像堆叠与切片导出。

- **Category**: `image`
- **Languages**: `en`, `zh-CN`
- **Skills**: 62

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Personas & Studio

- **[Five Personas and Studio presets](./en/personas-studio/SKILL.md)** — Switch toolsets and recall panel layouts independently in each Photo 2 Persona. `Personas`, `Studio Presets`, `Photo`, `Liquify`, `Develop`
- **[Per-Persona shortcuts and tool cycles](./en/custom-shortcuts/SKILL.md)** — Assign commands by Persona, distinguish shared tool keys from conflicts and move shortcut sets between installations. `Shortcuts`, `Tool cycle`, `Persona`, `UI Element`, `W`
- **[Resize Document, Resize Canvas and resampling](./en/document-canvas-resize/SKILL.md)** — Separate pixel scaling from print DPI and border changes, then choose a resampling kernel. `DPI`, `Lanczos 3`, `Resample`, `Resize Document`, `Resize Canvas`
- **[Crop ratios, Straighten and recoverable borders](./en/crop-straighten/SKILL.md)** — Recompose without resampling, reveal cropped content or explicitly trim pixels to the canvas. `Crop Tool`, `Straighten`, `Unconstrained`, `Reveal`, `Rasterize & Trim`
- **[Isometric grids and planar selection bounds](./en/isometric-grid-planes/SKILL.md)** — Cycle drawing planes, snap to axes and align transform handles to a chosen plane. `Isometric`, `Grid and Axis`, `Snapping`, `Front`, `Side`
- **[Snapshots and alternate futures in History](./en/snapshots-history/SKILL.md)** — Revisit a redo branch, restore a named document state or recover part of it with a brush. `Alternate futures`, `Undo Brush`, `History`, `Cycle future`, `Snapshots`
- **[Embedded files and linked resource updates](./en/resource-manager/SKILL.md)** — Control placement policy, repair missing links and collect external files with Resource Manager. `Linked resources`, `Embed`, `Relink`, `File`, `Resource Manager`

### RAW & HDR

- **[Linked and embedded RAW round-trips](./en/raw-output-round-trip/SKILL.md)** — Choose an output on first development and reopen sensor data beneath existing Photo adjustments. `RAW`, `Develop Persona`, `Serif Labs`, `RAW layer (Linked)`, `RAW layer (Embedded)`
- **[Develop lens corrections, tones and detail](./en/develop-lens-detail/SKILL.md)** — Coordinate lens profiles, clipping warnings, tonal recovery and edge refinement before rendering. `Develop Persona`, `Lens Correction`, `Lens`, `Tones`, `Details`
- **[Develop brush and gradient overlays](./en/develop-overlays/SKILL.md)** — Apply local Basic adjustments with editable painted or graduated coverage. `Develop Persona`, `Overlays`, `Brush`, `Gradient`, `Erase`
- **[32-bit HDR Merge and deghosting](./en/hdr-merge-deghost/SKILL.md)** — Align exposure brackets, compare deghosted and original merges and retain a linear HDR output. `Tone Mapping`, `Deghosting`, `Exposure bracket`, `New HDR Merge`, `Sources`
- **[Tone Mapping compression and local contrast](./en/tone-mapping/SKILL.md)** — Fit extended values into a display range while controlling midtones, local detail and SDR clipping. `Tone Mapping`, `SDR`, `HDR input`, `Tone Compression`, `Local Contrast`
- **[32-bit HDR preview and OpenColorIO transforms](./en/hdr-ocio-preview/SKILL.md)** — Separate display exposure and view transforms from color-space conversions in a floating-point layer stack. `OpenColorIO`, `32-bit Preview`, `HDR`, `Scene linear`, `Display Transform`

### Selections & Masks

- **[Selection Brush and Flood Select boundaries](./en/selection-brush-flood/SKILL.md)** — Control edge snapping, color tolerance and connectivity when building pixel selections. `Flood Select`, `Tolerance`, `Selection Brush`, `Contiguous`, `Contiguous off`
- **[Object Selection and Select Subject in 2.6](./en/object-subject-selection/SKILL.md)** — Choose the local model for a whole subject or a component and control which disconnected parts join the selection. `Machine Learning`, `Segmentation`, `Saliency`, `Select Subject`, `Object Selection`
- **[Refine Edges brushes and output modes](./en/refine-selection/SKILL.md)** — Separate mixed edge pixels, control the transition and choose between a selection, a mask and new-layer outputs. `Refine Edges`, `Feather`, `Mask`, `Foreground`, `Matte`
- **[Quick Mask, pixel opacity and vector paths](./en/quick-vector-masks/SKILL.md)** — Paint a temporary selection, retain partial coverage in a mask or use an editable vector silhouette. `Alpha`, `Selection`, `Quick Mask`, `Pixel mask`, `Vector mask`
- **[Composite channels, spare channels and alpha](./en/channels-spare-alpha/SKILL.md)** — Store grayscale coverage, combine it with a pixel selection and route the result into an editable mask. `Alpha`, `Pixel Selection`, `Channels`, `Spare channel`, `New Mask Layer`
- **[Compound masks and live Boolean operations](./en/compound-masks/SKILL.md)** — Combine editable masks with Add, Subtract, Intersect or Xor while retaining each component. `Compound Mask`, `Boolean`, `Add`, `Subtract`, `Intersect`
- **[Live masks for hue, luminosity and frequency](./en/live-range-masks/SKILL.md)** — Isolate a hue interval, a tonal band or a scale of detail with a mask that responds to image changes. `Live masks`, `Frequency`, `Hue Range Mask`, `Luminosity Range Mask`, `Band-pass Mask`

### Layers & Blending

- **[Image layers, pixel layers and off-canvas trimming](./en/image-rasterize-trim/SKILL.md)** — Choose when to convert placed image data into editable pixels and when to discard overflow. `Pixel layer`, `Image layer`, `Image`, `Rasterize`, `Rasterize & Trim`
- **[Clipping and masking drop zones in Layers](./en/layer-drop-zones/SKILL.md)** — Distinguish a child clipped to its parent, a mask controlling the parent and an ordinary reorder. `Clipping`, `Masking`, `Layers`, `Thumbnail`, `Name`
- **[Linked layers and independent attributes](./en/linked-layer-attributes/SKILL.md)** — Share pixel content, transforms or effect parameters selectively across layers. `Links`, `Duplicate Linked`, `Pixel content`, `Transform`, `Layer effect parameters`
- **[Layer states and rule-based queries](./en/layer-states-queries/SKILL.md)** — Recall visibility and effects or evaluate layer names, tags, types and lock status on demand. `States`, `Query`, `Regular expressions`, `Scope`, `Layer name`
- **[Blend modes, neutral values and Fill Opacity](./en/blend-modes-fill-opacity/SKILL.md)** — Predict Multiply, Screen and Difference from channel values and adjust the special eight modes with Fill Opacity. `Blend Mode`, `Fill Opacity`, `Hard Mix`, `Multiply`, `Screen`
- **[Blend Ranges and edge coverage](./en/blend-ranges/SKILL.md)** — Control layer visibility using source or underlying tones and control antialiasing separately with Coverage Map. `Blend Ranges`, `Blend Options`, `Source Layer Ranges`, `Underlying Composition Ranges`, `Coverage Map`
- **[Quick FX and multiple layer effect instances](./en/layer-effects-instances/SKILL.md)** — Stack, reorder and independently tune outlines, shadows and overlays on a single layer. `Quick FX`, `Duplicate effect`, `Outline`, `Layer Effects`
- **[Apply Image source and destination equations](./en/apply-image-equations/SKILL.md)** — Blend an external image or another layer onto a pixel target with explicit channel arithmetic. `Apply Image`, `Equations`, `Channels`, `Load Image`, `Destination`

### Adjustments

- **[Scope traces, histogram and fixed samplers](./en/scopes-info/SKILL.md)** — Compare lightness by position, channel balance, hue distribution and numerical readings at fixed points. `Scope`, `Histogram`, `Info`, `Intensity Waveform`, `RGB Parade`
- **[Adjustment presets and built-in masks](./en/adjustment-masks-presets/SKILL.md)** — Separate reusable adjustment settings from the layer position and mask that control their local effect. `Adjustment layers`, `Add Preset`, `Adjustment`, `Mask`, `Opacity`
- **[Curves, Levels and channel endpoints](./en/curves-levels/SKILL.md)** — Set clipping thresholds, remap output limits and place curve nodes directly from sampled pixels. `Picker`, `LAB`, `Levels`, `Curves`, `Alpha`
- **[Haze Removal and Shadows / Highlights ranges](./en/haze-shadow-recovery/SKILL.md)** — Control atmospheric depth separately from tonal recovery and exposure compensation. `Exposure Correction`, `Range`, `Haze Removal`, `Shadows`, `Highlights`
- **[White Balance sampling and Vibrance](./en/white-balance-vibrance/SKILL.md)** — Neutralize a color cast and distinguish selective saturation gain from a uniform increase. `Picker`, `Saturation`, `White Balance`, `Tint`, `Vibrance`
- **[HSL color wheels and HSV response](./en/hsl-color-wheels/SKILL.md)** — Tune several hue families independently and adjust the falloff between adjacent colors. `HSL`, `HSV`, `Color Wheel`, `Master`, `Hue Picker`
- **[Selective Color and tonal Color Balance](./en/selective-color-balance/SKILL.md)** — Target a color family by its component amounts or shift opposing colors within a tonal range. `Tonal Range`, `Preserve luminosity`, `Selective Color`, `Relative`, `Color Balance`
- **[Channel Mixer output weights and swaps](./en/channel-mixer/SKILL.md)** — Remix source components into individual outputs, swap red and blue or drive alpha from color. `Channel Mixer`, `RGB`, `Alpha`, `Red output`, `Green output`
- **[Gradient Map, Split Toning and Recolor](./en/gradient-map-toning/SKILL.md)** — Map brightness to multiple stops, balance two tonal tints or impose one hue across an image. `Color grading`, `Gradient Map`, `Split Toning`, `Recolor`
- **[LUT loading, inference and .cube export](./en/lut-adjustment-export/SKILL.md)** — Apply a color transform, infer it from aligned before and after images or export an adjustment stack as a LUT. `LUT`, `.cube`, `Infer LUT`, `Adjustments`, `Export LUT`

### Retouching

- **[Brush spacing, flow and pressure ramps](./en/brush-dynamics/SKILL.md)** — Tune nozzle spacing and pressure response while separating stroke overrides from saved brush settings. `Brushes`, `Jitter`, `Spacing`, `Flow`, `Pressure`
- **[Inpainting, Healing, Patch and Blemish Removal](./en/inpainting-healing-patch/SKILL.md)** — Choose automatic reconstruction, a sampled brush or a transformed patch according to the source control required. `Blemish Removal`, `Retouching`, `Inpainting`, `Healing`, `Patch`
- **[Clone offsets and cross-document Sources](./en/clone-global-sources/SKILL.md)** — Keep a sample aligned, transform its orientation and reuse a global pixel source across documents. `Sources`, `Aligned`, `Scale`, `Clone Brush`, `Add Global Source`
- **[Frequency Separation methods and retouch layers](./en/frequency-separation/SKILL.md)** — Split texture from tone using Gaussian, Median or Bilateral filtering and edit each band independently. `Frequency Separation`, `Bilateral`, `Gaussian`, `Low Frequency`, `High Frequency`
- **[Dodge, Burn, Sponge and neutral-gray Soft Light](./en/dodge-burn-sponge/SKILL.md)** — Paint tonal or saturation changes directly or isolate light and shade on a 50% gray layer. `Sponge`, `50% gray`, `Burn`, `Soft Light`, `Dodge`
- **[Liquify meshes, freeze masks and reconstruction](./en/liquify-mesh/SKILL.md)** — Choose a live or applied deformation, protect fixed regions and reuse a saved mesh. `Liquify Persona`, `Live Filters`, `Freeze`, `Push Forward`, `Reconstruct Mesh`
- **[Gaussian Blur, Bilateral Blur and Denoise](./en/blur-denoise/SKILL.md)** — Balance sampling radius, tonal tolerance and independent luminance and color noise reduction. `Denoise`, `Live Filters`, `Input`, `Gaussian Blur`, `Bilateral Blur`
- **[Clarity, Unsharp Mask and High Pass sharpening](./en/sharpen-high-pass/SKILL.md)** — Choose local contrast, thresholded edge sharpening or a neutral-gray detail layer. `Sharpen`, `Threshold`, `Clarity`, `Unsharp Mask`, `High Pass`

### Filters & Merging

- **[Live filter scope, order and masking](./en/live-filter-scope/SKILL.md)** — Restrict a filter to a layer, group or selection and control which earlier effects feed it. `Live Filters`, `Mask`, `Layers`, `Top level`, `Nested`
- **[Lighting sources, bump maps and Vignette](./en/lighting-vignette/SKILL.md)** — Position independent lights, tune reflected highlights and shape edge exposure with live filters. `Lighting`, `Bump map`, `Spot`, `Point`, `Vignette`
- **[Displace map sources and offset methods](./en/displace-maps/SKILL.md)** — Load displacement from a file or lower layers and control its scale, direction and tonal limits. `Displace`, `Distort`, `Sobel`, `Map`, `Negative`
- **[Live Perspective and Mesh Warp control points](./en/perspective-mesh-warp/SKILL.md)** — Rectify a plane, project a layer into a quadrilateral or deform only selected mesh patches. `Distort`, `Live Filters`, `Perspective`, `Destination`, `Mesh Warp`
- **[Perspective planes and 360° live projections](./en/live-projections/SKILL.md)** — Edit a converging surface in a flat view or retouch an equirectangular panorama in projected space. `Live Projection`, `360°`, `Perspective Projection`, `Flat view`, `Equirectangular`
- **[Procedural Texture channels and Equations coordinates](./en/procedural-texture-equations/SKILL.md)** — Write a live channel expression or remap pixel coordinates with a parameterized distortion. `Custom Inputs`, `Cartesian`, `Procedural Texture`, `Equations`, `Wrap`
- **[Symmetry axes and repeating pattern layers](./en/symmetry-patterns/SKILL.md)** — Rotate repeated strokes about a center or transform the source tile of a seamless bitmap repeat. `Paint Brush`, `Tile`, `Symmetry`, `Mirror`, `Pattern layer`
- **[Live Stack Group alignment and operators](./en/live-stack-operators/SKILL.md)** — Reject transient objects, average noise or isolate change across an aligned sequence. `New Stack`, `Live Alignment`, `Outlier`, `Median`, `Mean`
- **[Focus Merge and aligned source repair](./en/focus-merge-sources/SKILL.md)** — Combine depth slices and replace focus-transition artifacts from a specific aligned exposure. `Sources`, `Clone Brush`, `Near`, `Far`, `Focus Merge`
- **[Panorama alignment, seam masks and edge fill](./en/panorama-stitch/SKILL.md)** — Correct the source mesh and overlap contributions before cropping or reconstructing transparent borders. `Inpaint Missing Areas`, `Panorama`, `Stitch Panorama`, `Source image mask`, `Crop to Opaque`
- **[Astrophotography frame calibration and background removal](./en/astrophotography-stack/SKILL.md)** — Group light and calibration frames by session, reject outliers and subtract a sampled sky gradient. `Astrophotography`, `Calibration frames`, `Files`, `Sigma clipping`, `Remove Background`

### Macros & Export

- **[Macro recording and interactive parameters](./en/macro-parameters/SKILL.md)** — Resume a recording, expose selected controls at playback and store reusable macro sets. `Macro`, `Library`, `Playback`, `Start recording`, `Settings`
- **[Batch Job sizing, formats and applied macros](./en/batch-job/SKILL.md)** — Combine a macro sequence with format-specific dimensions and parallel image processing. `Batch Job`, `Parallel processing`, `Aspect`, `Sources`, `Applied Macros`
- **[ICC conversion and CMYK soft proofing](./en/icc-soft-proof/SKILL.md)** — Simulate a print profile, identify out-of-gamut colors and keep the proof simulation out of the final file. `ICC`, `CMYK`, `Rendering Intent`, `Soft Proof`, `Gamut check`
- **[PSD Smart Object import and export fidelity](./en/psd-smart-objects/SKILL.md)** — Import supported Smart Objects as embedded documents and choose which PSD properties remain editable. `PSD`, `Compatibility mode`, `Smart Object`, `Preserve accuracy`, `Preserve editability`
- **[Export Persona slices, scales and path components](./en/export-slices/SKILL.md)** — Export layers or visible regions at several scales and keep changed slices synchronized with a folder. `Export Persona`, `Create Slice`, `Continuous`, `Layers`, `Slices`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 角色与工作室

- **[五种角色与 Studio 预设](./zh-CN/personas-studio/SKILL.md)** — 在 Photo 2 的不同角色中切换工具集、保存并调用独立的面板布局。 `角色`, `Studio 预设`, `Photo 角色`, `液化角色`, `显影角色`
- **[按角色自定义快捷键与工具轮换](./zh-CN/custom-shortcuts/SKILL.md)** — 按角色分配命令，区分工具共用键与快捷键冲突，并迁移快捷键配置。 `快捷键`, `工具轮换`, `角色`, `UI 元素`, `W`
- **[调整文档大小、调整画布大小与重新采样](./zh-CN/document-canvas-resize/SKILL.md)** — 区分像素缩放、打印 DPI 和边界变化，并选择重新采样算法。 `DPI`, `Lanczos 3`, `重新采样`, `调整文档大小`, `调整画布大小`
- **[裁切比率、拉直与可恢复边界](./zh-CN/crop-straighten/SKILL.md)** — 在不重新采样的情况下重新构图，显示被裁内容或按画布明确修剪像素。 `裁切工具`, `拉直`, `无限制`, `显示`, `栅格化和修剪`
- **[等轴测网格与平面选择框](./zh-CN/isometric-grid-planes/SKILL.md)** — 切换绘制平面、吸附到轴线，并使变换手柄与指定平面对齐。 `等轴测`, `网格和轴`, `吸附`, `正面`, `侧面`
- **[快照与历史记录中的不同重做分支](./zh-CN/snapshots-history/SKILL.md)** — 切换重做分支、恢复命名的文档状态，或用画笔局部恢复。 `重做分支`, `撤销画笔`, `历史记录`, `循环前景`, `快照`
- **[嵌入文件与链接资源更新](./zh-CN/resource-manager/SKILL.md)** — 设置放置策略，通过资源管理器修复缺失链接并收集外部文件。 `链接资源`, `嵌入`, `重新链接`, `文件`, `资源管理器`

### 显影与映射

- **[链接与嵌入 RAW 的往返显影](./zh-CN/raw-output-round-trip/SKILL.md)** — 首次显影时确定输出方式，之后在已有 Photo 调整下重新处理原始数据。 `RAW`, `显影角色`, `Serif Labs`, `RAW 图层（链接式）`, `RAW 图层（嵌入式）`
- **[显影中的镜头校正、色调与细节](./zh-CN/develop-lens-detail/SKILL.md)** — 在渲染前协调镜头配置文件、剪切警告、明暗恢复和边缘优化。 `显影角色`, `镜头校正`, `镜头`, `色调`, `细节`
- **[显影中的画笔覆盖与渐变覆盖](./zh-CN/develop-overlays/SKILL.md)** — 通过可编辑的绘制区域或渐变范围局部应用基本调整。 `显影角色`, `覆盖`, `画笔`, `渐变`, `擦除`
- **[32 位 HDR 合并与去除虚影](./zh-CN/hdr-merge-deghost/SKILL.md)** — 对齐包围曝光序列，比较去除虚影前后的合并结果，并保留线性 HDR 输出。 `色调映射`, `自动删除虚影`, `包围曝光`, `新建 HDR 合并`, `源`
- **[色调映射的压缩与局部对比度](./zh-CN/tone-mapping/SKILL.md)** — 将扩展明暗值压入显示范围，并控制中间色调、局部细节与 SDR 剪切。 `色调映射`, `SDR`, `HDR 输入`, `色调压缩`, `局部对比度`
- **[32 位 HDR 预览与 OpenColorIO 变换](./zh-CN/hdr-ocio-preview/SKILL.md)** — 区分显示曝光、视图变换与浮点图层堆叠中的颜色空间转换。 `OpenColorIO`, `32 位预览`, `HDR`, `场景线性`, `显示变换`

### 选区与蒙版

- **[选取画笔与整体选择的边界控制](./zh-CN/selection-brush-flood/SKILL.md)** — 用边缘吸附、颜色容差和邻近关系控制像素选取范围。 `整体选择工具`, `容差`, `选取画笔`, `邻近`, `关闭邻近`
- **[2.6 的对象选择与选择主体](./zh-CN/object-subject-selection/SKILL.md)** — 选择对应的本机模型来选取主体或局部，并控制是否包含被遮挡分隔的部分。 `机器学习`, `分割`, `显著性`, `选择主体`, `对象选择`
- **[优化边缘的画笔与输出模式](./zh-CN/refine-selection/SKILL.md)** — 分离边界混合像素，控制过渡，并决定输出选取项、蒙版还是新图层。 `优化边缘`, `羽化`, `蒙版`, `前景`, `遮罩`
- **[快速蒙版、像素不透明度与矢量路径](./zh-CN/quick-vector-masks/SKILL.md)** — 绘制临时选区，将半透明过渡存入蒙版，或用可编辑矢量轮廓控制显示范围。 `Alpha`, `选取项`, `快速蒙版`, `像素蒙版`, `矢量蒙版`
- **[合成通道、备用通道与 Alpha](./zh-CN/channels-spare-alpha/SKILL.md)** — 存储灰阶覆盖信息，与像素选取项组合后转为可编辑蒙版。 `Alpha`, `像素选取项`, `通道`, `备用通道`, `新建蒙版图层`
- **[复合蒙版与实时布尔运算](./zh-CN/compound-masks/SKILL.md)** — 通过添加、扣减、交叉或异或组合蒙版，并保留各个可编辑的组成部分。 `复合蒙版`, `布尔运算`, `添加`, `扣减`, `交叉`
- **[色调、光度与频率实时蒙版](./zh-CN/live-range-masks/SKILL.md)** — 用随图像变化而更新的蒙版分离色相区间、明暗范围或特定尺度的细节。 `实时蒙版`, `频率`, `色调范围蒙版`, `光度范围蒙版`, `带通蒙版`

### 图层与混合

- **[图像图层、像素图层与画布外修剪](./zh-CN/image-rasterize-trim/SKILL.md)** — 决定何时把放置的图像转换为可编辑像素，以及是否舍弃画布外内容。 `像素图层`, `图像图层`, `图像`, `栅格化`, `栅格化和修剪`
- **[图层面板中的剪切与蒙版拖放区](./zh-CN/layer-drop-zones/SKILL.md)** — 按拖放位置区分受父项剪切的子图层、控制父项的蒙版和普通排序。 `剪切`, `蒙版`, `图层`, `缩略图`, `名称`
- **[链接图层与独立属性](./zh-CN/linked-layer-attributes/SKILL.md)** — 在图层之间有选择地共享像素内容、变换或特效参数。 `链接`, `复制已链接`, `像素内容`, `变换`, `图层特效参数`
- **[图层状态与条件查询](./zh-CN/layer-states-queries/SKILL.md)** — 恢复可见性与特效，或按图层名称、标记、类型和锁定状态动态查询。 `图层状态`, `查询`, `正则表达式`, `范围`, `图层名称`
- **[混合模式、中性值与填充不透明度](./zh-CN/blend-modes-fill-opacity/SKILL.md)** — 从通道值预判正片叠底、屏幕和差异的结果，并用填充不透明度调节八种特殊模式。 `混合模式`, `填充不透明度`, `实色混合`, `正片叠底`, `屏幕`
- **[混合范围与边缘覆盖](./zh-CN/blend-ranges/SKILL.md)** — 根据源图层或下方合成结果的明暗控制可见性，用覆盖贴图单独调整消除锯齿效果。 `混合范围`, `混合选项`, `源图层范围`, `基本成分范围`, `覆盖贴图`
- **[快速特效与多重图层特效实例](./zh-CN/layer-effects-instances/SKILL.md)** — 在同一图层上叠加、排序并独立调节外形、阴影和覆盖效果。 `快速特效`, `复制效果`, `外形`, `图层特效`
- **[应用图像的源与目标方程式](./zh-CN/apply-image-equations/SKILL.md)** — 通过通道运算把外部图像或另一图层与目标像素混合。 `应用图像`, `方程式`, `通道`, `加载图像`, `目标`

### 调整

- **[范围图表、直方图与固定采样器](./zh-CN/scopes-info/SKILL.md)** — 比较各位置的明暗、通道平衡、色相分布与固定点的数值。 `范围`, `直方图`, `信息`, `强度波形`, `RGB 示波器`
- **[调整预设与内置蒙版](./zh-CN/adjustment-masks-presets/SKILL.md)** — 分开管理可复用的调整参数、控制范围的图层位置与局部蒙版。 `调整图层`, `添加预设`, `调整`, `蒙版`, `不透明度`
- **[曲线、色阶与通道端点](./zh-CN/curves-levels/SKILL.md)** — 设置剪切阈值与输出范围，并从图像采样定位曲线节点。 `拾取器`, `LAB`, `色阶`, `曲线`, `Alpha`
- **[去雾与阴影/高亮范围](./zh-CN/haze-shadow-recovery/SKILL.md)** — 分别控制去雾深度、明暗细节恢复和曝光补偿。 `曝光校正`, `范围`, `去雾`, `阴影`, `高亮`
- **[白平衡取样与自然饱和度](./zh-CN/white-balance-vibrance/SKILL.md)** — 消除偏色，区分对低饱和颜色的增强与统一增加饱和度。 `拾取器`, `饱和度`, `白平衡`, `染色`, `自然饱和度`
- **[HSL 色轮与 HSV 响应](./zh-CN/hsl-color-wheels/SKILL.md)** — 独立调节多个色相范围并控制相邻颜色间的衰减。 `HSL`, `HSV`, `色轮`, `主要`, `色相拾取器`
- **[选色与分区色彩平衡](./zh-CN/selective-color-balance/SKILL.md)** — 按色系改变颜色分量，或在指定明暗范围内调整互补色平衡。 `色调范围`, `保留光度`, `选色`, `相对`, `色彩平衡`
- **[通道混合器的输出权重与通道交换](./zh-CN/channel-mixer/SKILL.md)** — 重新分配各输出通道的源分量权重，交换红蓝通道或用颜色控制 Alpha。 `通道混合器`, `RGB`, `Alpha`, `红色输出`, `绿色输出`
- **[渐变贴图、分离色调与再上色](./zh-CN/gradient-map-toning/SKILL.md)** — 把亮度映射到多个色标，平衡明暗两端的色调，或用一种色相统一图像。 `调色`, `渐变贴图`, `分离色调`, `再上色`
- **[加载、推断 LUT 与导出 .cube](./zh-CN/lut-adjustment-export/SKILL.md)** — 应用颜色变换，从对应的前后图像推断变换，或将调整堆叠导出为 LUT。 `LUT`, `.cube`, `推断 LUT`, `调整`, `导出 LUT`

### 修饰

- **[画笔间距、流量与压力坡度](./zh-CN/brush-dynamics/SKILL.md)** — 调整喷嘴间距和压力响应，区分临时笔划设置与已存画笔参数。 `画笔`, `抖动`, `间距`, `流量`, `压力`
- **[图像修复、修复画笔、图像块与瑕疵去除](./zh-CN/inpainting-healing-patch/SKILL.md)** — 根据取样控制需求选择自动重建、手动采样画笔或可变换的图像块。 `瑕疵去除工具`, `修版`, `图像修复`, `修复画笔`, `图像块`
- **[克隆偏移与跨文档源](./zh-CN/clone-global-sources/SKILL.md)** — 保持取样偏移，变换取样方向并跨文档复用全局像素源。 `源`, `已对齐`, `比例`, `克隆画笔`, `添加全局源`
- **[频率分离的方法与修版图层](./zh-CN/frequency-separation/SKILL.md)** — 用高斯、中值或双向方法分离纹理与色调，独立编辑两个频段。 `频率分离`, `双向`, `高斯`, `低频率`, `高频率`
- **[淡化、加深、海绵与中性灰柔光层](./zh-CN/dodge-burn-sponge/SKILL.md)** — 直接涂刷明暗或饱和度变化，或在 50% 灰色图层上独立处理光影。 `海绵画笔工具`, `50% 灰`, `加深`, `柔光`, `淡化`
- **[液化网格、冻结蒙版与重建](./zh-CN/liquify-mesh/SKILL.md)** — 选择实时或直接变形，保护固定区域并复用已保存的网格。 `液化角色`, `实时滤镜`, `冻结`, `液化前推`, `重建网格`
- **[高斯模糊、双向模糊与去噪](./zh-CN/blur-denoise/SKILL.md)** — 权衡采样半径、色调容差以及独立的照度和颜色降噪。 `去噪`, `实时滤镜`, `输入`, `高斯模糊`, `双向模糊`
- **[清晰度、钝化蒙版与高通锐化](./zh-CN/sharpen-high-pass/SKILL.md)** — 选择局部对比、带阈值的边缘锐化或中性灰细节图层。 `锐化`, `阈值`, `清晰度`, `钝化蒙版`, `高通`

### 滤镜与合并

- **[实时滤镜的作用范围、顺序与蒙版](./zh-CN/live-filter-scope/SKILL.md)** — 把滤镜限制到图层、分组或选区，并用堆叠顺序控制输入。 `实时滤镜`, `蒙版`, `图层`, `顶层`, `嵌套`
- **[光照光源、凹凸贴图与晕影](./zh-CN/lighting-vignette/SKILL.md)** — 独立定位多个光源，调整反射高光，并用实时滤镜塑造边缘曝光。 `光照`, `凹凸贴图`, `斑点`, `点`, `晕影`
- **[置换贴图来源与偏移方法](./zh-CN/displace-maps/SKILL.md)** — 从文件或下方图层载入置换贴图，控制尺寸、方向与作用色调。 `置换`, `畸变`, `Sobel`, `贴图`, `负值`
- **[实时透视与网格环绕控制点](./zh-CN/perspective-mesh-warp/SKILL.md)** — 校正平面，把图层投到四边形中，或只变形指定网格区域。 `畸变`, `实时滤镜`, `透视`, `目的地`, `网格环绕`
- **[透视平面与 360° 实时投影](./zh-CN/live-projections/SKILL.md)** — 将会聚平面展开编辑，或在投影视图中修版球面全景。 `实时投影`, `360°`, `透视投影`, `平面视图`, `球面投影`
- **[过程化纹理的通道与方程式坐标](./zh-CN/procedural-texture-equations/SKILL.md)** — 编写实时通道表达式，或用参数化畸变重新映射像素坐标。 `自定义输入`, `笛卡儿`, `过程化纹理`, `方程式`, `环绕`
- **[对称轴与重复图案图层](./zh-CN/symmetry-patterns/SKILL.md)** — 绕中心旋转重复笔划，或变换连续重复位图的源图块。 `绘图画笔工具`, `图块`, `对称`, `镜像`, `图案图层`
- **[实时堆叠组的对齐与运算模式](./zh-CN/live-stack-operators/SKILL.md)** — 在对齐的序列中剔除短暂出现的对象、平均噪声或提取变化。 `新建堆叠`, `实时对齐`, `异常值`, `中值`, `平均值`
- **[焦点合并与对齐源修补](./zh-CN/focus-merge-sources/SKILL.md)** — 合并不同焦平面，并用指定的对齐原片替换焦点过渡处的伪影。 `源`, `克隆画笔工具`, `近端`, `远端`, `焦点合并`
- **[全景对齐、接缝蒙版与边缘填充](./zh-CN/panorama-stitch/SKILL.md)** — 调整源图像网格和重叠区贡献，再裁切或重建透明边缘。 `修复缺失区域`, `全景`, `拼接全景`, `源图像蒙版`, `裁切不透明`
- **[天文摄影帧校准与移除背景](./zh-CN/astrophotography-stack/SKILL.md)** — 按拍摄时段组织亮场和校准帧，剔除异常值并减去取样的天空渐变。 `天文摄影`, `校准帧`, `文件`, `Sigma 剪切`, `移除背景`

### 宏与导出

- **[宏录制与交互式参数](./zh-CN/macro-parameters/SKILL.md)** — 继续录制、公开回放时可调的参数，并保存可复用的宏集合。 `宏`, `库`, `播放`, `开始录制`, `设置`
- **[批处理作业的尺寸、格式与应用的宏](./zh-CN/batch-job/SKILL.md)** — 组合宏序列、按格式设置输出尺寸并并行处理多幅图像。 `批处理作业`, `并行处理`, `纵横比`, `源`, `应用的宏`
- **[ICC 转换与 CMYK 软打样](./zh-CN/icc-soft-proof/SKILL.md)** — 模拟印刷配置文件、定位超色域颜色，并避免把打样模拟效果写入成品。 `ICC`, `CMYK`, `渲染意图`, `软打样`, `色域检查`
- **[PSD 智能对象导入与导出精度](./zh-CN/psd-smart-objects/SKILL.md)** — 将支持的智能对象作为嵌入式文档导入，并选择导出 PSD 时保留可编辑性的属性。 `PSD`, `兼容性模式`, `智能对象`, `保留精度`, `保留可编辑性`
- **[导出角色的切片、比例与路径组成](./zh-CN/export-slices/SKILL.md)** — 按多种比例导出图层或可见区域，并将变更的切片同步到文件夹。 `导出角色`, `创建切片`, `连续`, `图层`, `切片`
