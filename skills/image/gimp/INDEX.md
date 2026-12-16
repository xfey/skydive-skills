# GIMP — Skills Index

Edit and composite images with layer masks, Bézier paths, color-managed workflows and non-destructive GEGL effects.

用图层蒙版、贝塞尔路径、色彩管理和非破坏性 GEGL 效果修饰与合成图像。

- **Category**: `image`
- **Languages**: `en`, `zh-CN`
- **Skills**: 99

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Workspace

- **[Action search and shortcut assignment](./en/action-search/SKILL.md)** — Find hidden GEGL operations and bind frequently used commands. `Search and Run a Command`, `Search Actions`, `GEGL`, `Keyboard Shortcuts`, `Workspace`
- **[Dock tabs and recover tool options](./en/dock-layout/SKILL.md)** — Rebuild a missing panel or divide a dock into persistent groups. `Tool Options`, `Docks`, `Single-Window Mode`, `Recently Closed Docks`, `Workspace`
- **[Independent views and navigation](./en/navigation-views/SKILL.md)** — Keep a full composition visible while working on individual pixels. `New View`, `Zoom`, `Navigation`, `Dot for Dot`, `Workspace`
- **[Undo history and alternate versions](./en/undo-history/SKILL.md)** — Return to an intermediate state without discarding a later variation. `Undo History`, `Redo`, `Duplicate`, `XCF`, `Workspace`
- **[Grid spacing, guides and snapping](./en/grid-guides/SKILL.md)** — Combine regular intervals with one-off alignment lines and independent snap targets. `Configure Grid`, `Snap to Grid`, `Guides`, `Spacing`, `Workspace`
- **[Color picker and live sample points](./en/sample-points/SKILL.md)** — Compare one-layer and composite readings at fixed image coordinates. `Sample Points`, `Color Picker`, `Sample merged`, `RGB`, `Workspace`
- **[Histogram channels and range statistics](./en/histogram-range/SKILL.md)** — Measure clipping and compare distributions inside a selection. `Histogram`, `Distribution`, `Range count`, `Log scale`, `Workspace`
- **[Tool preset storage and recall](./en/tool-presets/SKILL.md)** — Choose which colors, brushes and dynamics return with a saved tool configuration. `Tool Presets`, `Tool values`, `Resources`, `Recall`, `Workspace`
- **[View-only clipping and color vision filters](./en/display-filters/SKILL.md)** — Spot out-of-range float values and compare colors under simulated vision conditions. `Display Filters`, `Original view`, `Clip warning`, `Color simulation`, `Workspace`
- **[Dashboard cache, swap and performance logs](./en/performance-dashboard/SKILL.md)** — Relate rendering delays to tile cache pressure and disk-backed swap activity. `Dashboard`, `Tile cache`, `Swap`, `Performance log`, `Workspace`

### Selections

- **[Selection arithmetic and fixed geometry](./en/selection-modes/SKILL.md)** — Combine rectangles and ellipses while controlling size, origin and proportions. `Rectangle Select`, `Ellipse Select`, `Fixed ratio`, `Intersection`, `Selections`
- **[Free Select and magnetic scissors](./en/free-scissors/SKILL.md)** — Mix freehand and polygonal outlines or snap segments to high-contrast edges. `Free Select`, `Scissors Select`, `Edge detection`, `Polygon`, `Selections`
- **[Contiguous and global color selection](./en/fuzzy-by-color/SKILL.md)** — Control color tolerance, connectivity and the source of sampled pixels. `Fuzzy Select`, `By Color Select`, `Threshold`, `Sample merged`, `Selections`
- **[Foreground extraction and matting refinement](./en/foreground-matting/SKILL.md)** — Classify uncertain edge pixels with foreground and background strokes. `Foreground Select`, `Matting Levin`, `Matting Global`, `Preview mask`, `Selections`
- **[Quick Mask painting and overlay polarity](./en/quick-mask/SKILL.md)** — Edit partial selection coverage with paint, gradients and grayscale values. `Toggle Quick Mask`, `Shift+Q`, `Overlay`, `Feathering`, `Selections`
- **[Grow, shrink, border and feather](./en/selection-edges/SKILL.md)** — Move a selection edge independently of transition softness. `Grow`, `Shrink`, `Border`, `Feather`, `Remove Holes`
- **[Saved selections and channel arithmetic](./en/selection-channels/SKILL.md)** — Store soft selections and combine them without repainting their edges. `Save to Channel`, `Channels`, `Selection mask`, `Intersection`, `Selections`
- **[Bézier anchors, handles and subpaths](./en/bezier-paths/SKILL.md)** — Control curvature and join components without rasterizing an outline. `Paths`, `Bézier`, `Anchors`, `Handles`, `Subpaths`
- **[Path strokes, fills and SVG exchange](./en/path-strokes/SKILL.md)** — Render an editable path with line styles or a paint tool and exchange its geometry. `Stroke Paths`, `Fill Paths`, `SVG`, `Line styles`, `Selections`
- **[Selection tracing and conversion back to a mask](./en/selection-path-conversion/SKILL.md)** — Trace a pixel boundary, simplify its nodes and return it to selection coverage. `To Path`, `Selection from Paths`, `Tracing`, `Nodes`, `Selections`

### Layers

- **[Multi-layer selection, movement and locks](./en/layer-selection/SKILL.md)** — Move scattered layers together and protect position, pixels or transparency independently. `Layers`, `Multi-selection`, `Layer sets`, `Locks`, `Move`
- **[Layer groups, pass through and shared masks](./en/layer-groups/SKILL.md)** — Control whether child blend modes interact with layers outside a folder. `New Layer Group`, `Pass through`, `Group mask`, `Opacity`, `Layers`
- **[Paste in place and floating data](./en/paste-floating/SKILL.md)** — Keep copied coordinates, collapse clipboard layers or anchor pixels into a mask. `Paste`, `Paste In Place`, `Floating selection`, `Anchor`, `Layers`
- **[Alpha channel, lock and selection](./en/layer-alpha/SKILL.md)** — Erase to transparency, preserve coverage when recoloring and load an existing silhouette. `Add Alpha Channel`, `Lock alpha channel`, `Alpha to Selection`, `Transparency`, `Layers`
- **[Layer mask initialization, editing and application](./en/layer-masks/SKILL.md)** — Choose a mask source, identify the active thumbnail and separate applying from deleting. `Add Layer Masks`, `Edit Layer Mask`, `Apply Layer Masks`, `Alpha`, `Layers`
- **[Color to Alpha and fringe thresholds](./en/color-to-alpha/SKILL.md)** — Remove a background contribution while retaining intermediate edge transparency. `Color to Alpha`, `Key color`, `Transition`, `Transparent`, `Layers`
- **[Default and Legacy blend modes](./en/blend-spaces/SKILL.md)** — Choose a blending formula, its calculation space and how overlapping alpha is combined. `Layers`, `Default`, `Legacy`, `Blend Space`, `Composite Mode`
- **[Non-destructive GEGL layer effects and order](./en/gegl-layer-effects/SKILL.md)** — Reopen filters from the fx list, change their order and distinguish merging from hiding. `Gaussian Blur`, `GEGL`, `Layer Effects`, `fx`, `Merge filter`
- **[Visible snapshots, merging and flattening](./en/visible-composite/SKILL.md)** — Choose between a rendered copy, a partial merge and an opaque background. `New from Visible`, `Merge Visible Layers`, `Flatten Image`, `Transparency`, `Layers`
- **[Import files into an existing layer stack](./en/import-layer-stack/SKILL.md)** — Bring multiple files into one image and reconcile unequal layer extents. `Open as Layers`, `Source files`, `Layer order`, `Canvas bounds`, `Layers`
- **[Layer boundaries and automatic paint expansion](./en/layer-bounds/SKILL.md)** — Add room around existing pixels or let a paint tool enlarge the layer on contact. `Layer Boundary Size`, `Expand Layers`, `Layers to Image Size`, `Offsets`, `Layers`

### Transform

- **[Crop boundaries and recoverable canvas](./en/canvas-crop/SKILL.md)** — Trim the visible frame while retaining source pixels outside it. `Crop`, `Delete cropped pixels`, `Show All`, `Canvas Size`, `Transform`
- **[Image scaling and interpolation](./en/scale-interpolation/SKILL.md)** — Choose a resampling method and limit resizing to one layer or the whole document. `Scale Image`, `NoHalo`, `LoHalo`, `Interpolation`, `Scale Layer`
- **[Alignment anchors and equal gaps](./en/align-distribute/SKILL.md)** — Align selected layers or paths to a reference and distribute unequal bounds. `Align and Distribute`, `Targets`, `Center line`, `Equal gaps`, `Transform`
- **[Measure angles and straighten with clipping](./en/measure-straighten/SKILL.md)** — Level a reference line while controlling the resulting layer boundary. `Measure`, `Sloped edge`, `Correction`, `Crop result`, `Transform`
- **[Unified Transform handles and pivot](./en/unified-transform/SKILL.md)** — Combine scale, rotation, shear and perspective in one resampling pass. `Unified Transform`, `Pivot`, `Shear`, `Perspective`, `Scale`
- **[Forward and corrective perspective grids](./en/perspective-correction/SKILL.md)** — Map a rectangle into a quadrilateral or rectify converging lines. `Perspective`, `Source plane`, `Guide grid`, `Rectified`, `Transform`
- **[Handle Transform and fixed landmarks](./en/handle-transform/SKILL.md)** — Use one to four handles to register a layer against stationary points. `Handle Transform`, `One translates`, `Two rotate`, `Four project`, `Transform`
- **[3D Transform camera, depth and axes](./en/transform-3d/SKILL.md)** — Rotate a flat layer in perspective using a vanishing point and local axes. `3D Transform`, `Vanishing point`, `Rotation center`, `Projected plane`, `Transform`
- **[Cage Transform boundary and deformation](./en/cage-transform/SKILL.md)** — Redistribute pixels inside a closed polygon with movable control points. `Cage Transform`, `Outline`, `Vertices`, `Deformed cage`, `Transform`
- **[Warp Transform and liquid deformation](./en/warp-liquify/SKILL.md)** — Push, inflate and smooth local pixels with reversible strokes before applying. `Warp Transform`, `Liquify`, `Liquid Rescale`, `Move pixels`, `Smooth warping`

### Color

- **[Bit depth, floating point and channel encoding](./en/precision-encoding/SKILL.md)** — Choose storage precision separately from linear or perceptual tone spacing. `Encoding`, `Bit depth`, `Floating point`, `Linear light`, `Perceptual`
- **[ICC assignment and profile conversion](./en/icc-profiles/SKILL.md)** — Correct an incorrectly tagged image or convert to a destination RGB space. `Assign Color Profile`, `ICC`, `Convert to Color Profile`, `sRGB`, `Color Management`
- **[CMYK soft proofing and gamut warnings](./en/cmyk-proof/SKILL.md)** — Simulate an ink and paper profile while keeping the editing document in RGB. `Soft-Proof Profile`, `CMYK`, `Proof Colors`, `ICC`, `Rendering intent`
- **[Exposure stops and black level](./en/exposure/SKILL.md)** — Adjust scene brightness in stops while retaining high-precision highlight data. `Exposure`, `−1 stop`, `Reference`, `+1 stop`, `Color`
- **[Levels input, gamma and output limits](./en/levels/SKILL.md)** — Remap black and white points without confusing input clipping with output compression. `Levels`, `Input levels`, `Output levels`, `Gamma`, `Histogram`
- **[Curves anchors, slope and channel sampling](./en/curves/SKILL.md)** — Place points from image tones and isolate corrections with fixed anchors. `Curves`, `S curve`, `RGB`, `Control points`, `Contrast`
- **[Shadows-Highlights radius and tonal reach](./en/shadows-highlights/SKILL.md)** — Open dark regions and restrain bright areas without flattening midtone contrast. `Shadows-Highlights`, `Radius`, `Compress`, `Local contrast`, `Color`
- **[Color Balance and temperature correction](./en/color-balance/SKILL.md)** — Separate a global illuminant shift from color casts tied to brightness. `Color Balance`, `Color Temperature`, `Preserve luminosity`, `Cast`, `Color`
- **[Hue-Chroma and selective saturation](./en/hue-chroma/SKILL.md)** — Choose between global LCh adjustments and editing a single hue family. `Hue-Chroma`, `Hue-Saturation`, `LCh`, `Overlap`, `Color`
- **[Color Exchange and RGB tolerances](./en/color-exchange/SKILL.md)** — Replace a sampled color while controlling variation independently in each channel. `Color Exchange`, `Source`, `RGB tolerance`, `Destination`, `Color`
- **[Rotate Colors source and destination arcs](./en/rotate-colors/SKILL.md)** — Map one hue interval into another and control near-neutral colors. `Rotate Colors`, `Source arc`, `Hue wheel`, `Output arc`, `Color`
- **[Channel Mixer coefficient matrix](./en/channel-mixer/SKILL.md)** — Build each output color from three input contributions and preserve neutral values. `Channel Mixer`, `RGB inputs`, `Matrix`, `Output color`, `Color`
- **[Mono Mixer grayscale weights](./en/mono-mixer/SKILL.md)** — Separate equally bright colors in monochrome using custom RGB contributions. `Mono Mixer`, `Grayscale`, `Desaturate`, `RGB`, `Color`
- **[Decompose, edit and recompose components](./en/component-edit/SKILL.md)** — Isolate a color-model component for filtering and return it to the original image. `Decompose`, `Compose`, `Recompose`, `LAB`, `HSV`
- **[Threshold intervals and Posterize levels](./en/threshold-posterize/SKILL.md)** — Choose a binary mask or a reduced set of tonal steps per channel. `Threshold`, `Posterize`, `Binary mask`, `Quantization`, `Color`

### Paint & Type

- **[Clone source alignment and merged sampling](./en/clone-alignment/SKILL.md)** — Choose whether successive strokes share a source offset or restart at the same point. `Clone`, `Sample merged`, `Aligned`, `Registered`, `Fixed`
- **[Heal texture transfer and boundary control](./en/heal-sampling/SKILL.md)** — Transfer local texture while adapting it to the destination surroundings. `Heal`, `Sample`, `Texture`, `Blended edge`, `Paint & Type`
- **[Perspective Clone plane registration](./en/perspective-clone/SKILL.md)** — Adjust sampling scale along a receding plane before cloning. `Perspective Clone`, `Plane lines`, `Sample point`, `Projected scale`, `Paint & Type`
- **[Dodge and Burn by tonal range](./en/dodge-burn/SKILL.md)** — Build local brightness changes gradually and target a specific tonal band. `Dodge / Burn`, `Burn`, `Soft brush`, `Dodge`, `Paint & Type`
- **[Smudge flow and local blur](./en/smudge-flow/SKILL.md)** — Mix nearby colors, introduce foreground pigment or soften detail locally. `Smudge`, `Starting color`, `Dragged color`, `Local blur`, `Paint & Type`
- **[Brush tips, spacing and reusable stamps](./en/brush-spacing/SKILL.md)** — Set the interval between brush impressions and save a custom tip. `Brushes`, `Brush tip`, `25% spacing`, `Joined stroke`, `Paint & Type`
- **[Dynamics mapping and pressure response](./en/brush-dynamics/SKILL.md)** — Connect stylus pressure, speed or fade distance to brush outputs. `Paint Dynamics`, `Pressure`, `Velocity`, `Fade`, `Input Devices`
- **[Mirror, Mandala and Tiling symmetry](./en/symmetry-painting/SKILL.md)** — Reflect, rotate or repeat live brush strokes around image-specific axes. `Symmetry Painting`, `Mirror`, `Mandala`, `Tiling`, `Paint & Type`
- **[MyPaint brush radius and pigment response](./en/mypaint-brush/SKILL.md)** — Tune a MyPaint preset without confusing its controls with standard brush dynamics. `MyPaint Brush`, `Footprint`, `Pressure`, `Erase`, `Paint & Type`
- **[Bucket Fill line detection and gap closure](./en/bucket-line-art/SKILL.md)** — Fill bounded regions on a layer separate from the line source. `Bucket Fill`, `Boundary`, `Close gap`, `Underfill`, `Paint & Type`
- **[Gradient stops, midpoints and blend space](./en/gradient-stops/SKILL.md)** — Edit color transitions directly on the canvas before committing the fill. `Gradient`, `Stops`, `Midpoints`, `RGB`, `CIE Lab`
- **[Gradient Map tonal colorization](./en/gradient-map/SKILL.md)** — Assign a gradient to brightness values independently of image coordinates. `Gradient Map`, `Intensity`, `Color ramp`, `Mapped tones`, `Paint & Type`
- **[Editable text boxes, spacing and overrides](./en/text-layout/SKILL.md)** — Control wrapping, paragraph spacing and local formatting without losing the text layer. `Text`, `Fonts`, `Kerning`, `Line spacing`, `Text box`
- **[Text outlines and independent strokes](./en/text-outlines/SKILL.md)** — Convert glyph contours into a reusable path and paint an outline on its own layer. `Text to Path`, `Stroke Paths`, `Text layer`, `Outline`, `Paint & Type`
- **[Text along a path and rendered lettering](./en/text-along-path/SKILL.md)** — Bend glyph outlines along a selected Bézier guide and fill the generated path. `Text along Path`, `Bézier`, `Fill Paths`, `Typography`, `Paint & Type`

### Filters

- **[Gaussian Blur axes and edge sampling](./en/gaussian-blur/SKILL.md)** — Control horizontal and vertical spread, edge handling and contrast protection. `Gaussian Blur`, `Hard edge`, `Even spread`, `X only`, `Filters`
- **[Lens Blur radius, highlights and auxiliary input](./en/lens-blur/SKILL.md)** — Shape out-of-focus highlights and control blur with an auxiliary layer. `Lens Blur`, `Light points`, `Blur discs`, `Highlight band`, `Filters`
- **[Linear, circular and zoom motion blur](./en/motion-blurs/SKILL.md)** — Choose a straight trajectory, angular rotation or radial streaks. `Linear Motion Blur`, `Circular Motion Blur`, `Zoom Motion Blur`, `Angle`, `Filters`
- **[Noise reduction and median filtering](./en/noise-reduction/SKILL.md)** — Suppress fine noise without losing thin contours or repeated detail. `Noise Reduction`, `Median Blur`, `Strength`, `Noise`, `Filters`
- **[Despeckle neighborhoods and periodic FFT noise](./en/despeckle-fft/SKILL.md)** — Distinguish local outliers from periodic patterns that require frequency-domain tools. `Despeckle`, `Median`, `Adaptive`, `FFT`, `Periodic noise`
- **[Unsharp Mask radius, amount and threshold](./en/unsharp-mask/SKILL.md)** — Set the width, contrast and minimum strength of edges to sharpen. `Sharpen (Unsharp Mask)`, `Edge`, `Contrast rims`, `Threshold`, `Filters`
- **[High Pass detail layer and contrast blending](./en/high-pass/SKILL.md)** — Separate edge contrast onto a gray layer with independent opacity and masking. `High Pass`, `Texture`, `Soft light`, `Filters`
- **[Wavelet decomposition scales and residual](./en/wavelet-scales/SKILL.md)** — Separate fine texture, larger structures and overall color for selective retouching. `Wavelet-decompose`, `Frequency separation`, `Residual`, `Grain merge`, `Filters`
- **[Bump Map height, lighting and relief](./en/bump-map/SKILL.md)** — Shade one layer from a grayscale height field without moving its pixels. `Bump Map`, `Height field`, `Light angle`, `Relief`, `Filters`
- **[Displace maps and coordinate modes](./en/displace-map/SKILL.md)** — Translate grayscale variation into horizontal, vertical or polar distortion. `Displace`, `Signed map`, `Regular grid`, `Displaced grid`, `Filters`
- **[Drop Shadow offsets and expandable bounds](./en/shadow-effects/SKILL.md)** — Position a soft shadow from alpha and prevent clipping at layer edges. `Drop Shadow`, `Silhouette`, `Offset`, `Soft shadow`, `Filters`
- **[Seamless tiles and wrapped offsets](./en/tile-seamless/SKILL.md)** — Expose edge seams, repair both axes and register a reusable pattern. `Tile Seamless`, `Repeat`, `Center seam`, `Paired edges`, `Filters`
- **[Convolution coefficients and edge detection](./en/convolution/SKILL.md)** — Design a local sharpening or averaging kernel and handle boundaries explicitly. `Convolution Matrix`, `Sobel`, `Edge-Detect`, `Kernel`, `Filters`
- **[GEGL operation browser and filter presets](./en/gegl-operation/SKILL.md)** — Access installed operations outside the Filters menu and reuse parameters. `GEGL Operation`, `Find operation`, `Parameters`, `Layer effect`, `Filters`

### Output

- **[XCF masters and repeat exports](./en/xcf-export/SKILL.md)** — Keep layers, paths and effects editable while updating separate delivery files. `Save As`, `XCF`, `Save a Copy`, `Export As`, `Overwrite`
- **[PNG alpha, bit depth and compression](./en/png-alpha/SKILL.md)** — Export transparent edges without confusing compression level with color precision. `PNG`, `Alpha`, `RGB channels`, `Bit depth`, `Output`
- **[JPEG quality, subsampling and preview](./en/jpeg-quality/SKILL.md)** — Trade file size against edge detail and color resolution in a lossy export. `JPEG`, `Opaque base`, `Subsampling`, `Detail preview`, `Output`
- **[WebP lossless mode and alpha quality](./en/webp-quality/SKILL.md)** — Control color and transparency compression independently in still WebP output. `WebP`, `Image detail`, `Alpha edge`, `Quality controls`, `Output`
- **[Indexed palettes and dithering](./en/indexed-dither/SKILL.md)** — Limit a copy to a fixed palette and distribute quantization error across gradients. `Indexed`, `Colormap`, `Floyd–Steinberg`, `GIF`, `Dithering`
- **[TIFF pages, compression and CMYK output](./en/tiff-pages/SKILL.md)** — Choose a merged raster or multipage TIFF and select a print profile. `TIFF`, `Layer stack`, `TIFF pages`, `CMYK profile`, `Output`
- **[PDF page order and text rasterization](./en/pdf-pages/SKILL.md)** — Export a composite or turn layers into ordered pages while controlling font rendering. `PDF`, `Layers`, `Ordered pages`, `Text choice`, `Output`
- **[PSD layer handoff and clipping paths](./en/psd-handoff/SKILL.md)** — Prepare a layered exchange copy and choose which features to render before export. `PSD`, `Named layers`, `Clipping path`, `Composite`, `Output`
- **[GIF and WebP animation frames and timing](./en/animation-layers/SKILL.md)** — Control frame order, per-layer delays, disposal and looping. `Playback`, `GIF`, `WebP`, `Frame delay`, `Disposal`
- **[GIF frame optimization and reconstruction](./en/animation-optimize/SKILL.md)** — Reduce repeated pixel data and recover complete layers for editing. `Optimize (for GIF)`, `Unoptimize`, `Playback`, `Frames`, `Output`
- **[Print size, resolution and page placement](./en/print-resolution/SKILL.md)** — Set real-world dimensions without resampling and avoid a second scale in the printer driver. `Print Size`, `PPI`, `Print`, `Page setup`, `Output`
- **[Script-Fu Console and procedure arguments](./en/script-fu-console/SKILL.md)** — Test Scheme expressions and insert procedure signatures from the browser. `Script-Fu Console`, `Scheme`, `Procedure Browser`, `PDB`, `Output`
- **[Python-Fu Console and open image objects](./en/python-fu-console/SKILL.md)** — Inspect images and procedure calls using GIMP 3’s Python bindings. `Python Console`, `Python-Fu`, `Python 3`, `Gimp.get_images`, `PDB`
- **[Batch interpreter discovery and dry runs](./en/batch-interpreter/SKILL.md)** — Verify a batch expression interactively and select its interpreter explicitly. `Procedure Browser`, `Script-Fu`, `Batch mode`, `plug-in-script-fu-eval`, `Output`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 工作区

- **[搜索操作与设置键盘快捷键](./zh-CN/action-search/SKILL.md)** — 查找隐藏的 GEGL 操作，为常用命令分配快捷键。 `搜索并运行一个命令`, `搜索操作`, `GEGL`, `键盘快捷键`, `工作区`
- **[停靠标签与恢复工具选项](./zh-CN/dock-layout/SKILL.md)** — 找回消失的面板，在同一停靠区并排显示多组对话框。 `工具选项`, `停靠`, `单窗口模式`, `最近关闭的停靠`, `工作区`
- **[独立视图与导览定位](./zh-CN/navigation-views/SKILL.md)** — 保留全图视图，同时放大另一视图处理像素细节。 `新建视图`, `缩放`, `导览`, `点对点`, `工作区`
- **[撤消历史与保留不同版本](./zh-CN/undo-history/SKILL.md)** — 回到中间状态，保留仍需使用的后续修改。 `撤消历史`, `重做`, `再制`, `XCF`, `工作区`
- **[网格间距、参考线与吸附目标](./zh-CN/grid-guides/SKILL.md)** — 把等距网格与单条定位线结合，单独控制各类吸附。 `配置网格`, `吸附到网格`, `参考线`, `间距`, `工作区`
- **[颜色拾取与实时采样点](./zh-CN/sample-points/SKILL.md)** — 固定图像坐标，对比单层颜色与可见合成色。 `采样点`, `颜色拾取`, `位样合并`, `RGB`, `工作区`
- **[直方图通道与区间统计](./zh-CN/histogram-range/SKILL.md)** — 量化两端剪切，并比较局部选区的色调分布。 `直方图`, `强度分布`, `区间计数`, `对数刻度`, `工作区`
- **[工具预设的保存与调用](./zh-CN/tool-presets/SKILL.md)** — 指定恢复工具配置时要一起载入的颜色、笔刷和动态。 `工具预设`, `工具参数`, `附带资源`, `调用预设`, `工作区`
- **[显示滤镜的剪切警告与色觉模拟](./zh-CN/display-filters/SKILL.md)** — 标出浮点越界值，比较不同色觉条件下的颜色。 `显示滤镜`, `原视图`, `超色域警告`, `色觉模拟`, `工作区`
- **[仪表盘的缓存、交换与性能日志](./zh-CN/performance-dashboard/SKILL.md)** — 对照平铺缓存压力和磁盘交换活动定位渲染延迟。 `仪表盘`, `平铺缓存`, `交换`, `性能日志`, `工作区`

### 选区路径

- **[选区运算与固定几何尺寸](./zh-CN/selection-modes/SKILL.md)** — 组合矩形和椭圆，控制尺寸、起点与比例。 `矩形选择`, `椭圆选择`, `固定比例`, `交集`, `选区路径`
- **[自由选择与剪刀吸边](./zh-CN/free-scissors/SKILL.md)** — 混用手绘和折线轮廓，或让线段吸附高反差边缘。 `自由选择`, `剪刀选择`, `边缘检测`, `折线`, `选区路径`
- **[模糊选择与按颜色选择](./zh-CN/fuzzy-by-color/SKILL.md)** — 控制颜色容差、连通性和取样来源。 `模糊选择`, `按颜色选择`, `阈值`, `位样合并`, `选区路径`
- **[前景选择与抠图边缘细化](./zh-CN/foreground-matting/SKILL.md)** — 用前景和背景笔触标记不确定的边缘像素。 `前景选择`, `Matting Levin`, `Matting Global`, `预览蒙版`, `选区路径`
- **[快速蒙版绘制与叠色方向](./zh-CN/quick-mask/SKILL.md)** — 用笔刷、渐变和灰度值编辑部分选中的像素。 `切换快速蒙版`, `Shift+Q`, `叠色`, `羽化`, `选区路径`
- **[扩大、收缩、边界与羽化](./zh-CN/selection-edges/SKILL.md)** — 分别调整选区边缘位置和过渡柔和度。 `扩大`, `收缩`, `边界`, `羽化`, `删除孔洞`
- **[保存选区与通道运算](./zh-CN/selection-channels/SKILL.md)** — 储存柔边选区，组合选区时保留原有灰度。 `保存到通道`, `通道`, `选区蒙版`, `交集`, `选区路径`
- **[贝塞尔路径的锚点、控制柄与分段](./zh-CN/bezier-paths/SKILL.md)** — 精调曲率并连接多个分段，保留可编辑轮廓。 `路径`, `贝塞尔`, `锚点`, `控制柄`, `分段`
- **[勾画路径、填充与 SVG 交换](./zh-CN/path-strokes/SKILL.md)** — 用线条样式或绘画工具渲染路径，交换可编辑的几何轮廓。 `勾画路径`, `填充路径`, `SVG`, `线条样式`, `选区路径`
- **[选区描摹与路径回转选区](./zh-CN/selection-path-conversion/SKILL.md)** — 描摹像素边界，简化节点并转回选区。 `到路径`, `从路径创建选区`, `描摹`, `节点`, `选区路径`

### 图层合成

- **[多图层选择、移动与锁定](./zh-CN/layer-selection/SKILL.md)** — 同时移动不相邻的图层，分别保护位置、像素或透明度。 `图层`, `多选`, `图层集合`, `锁定`, `移动`
- **[图层组、通过模式与共用蒙版](./zh-CN/layer-groups/SKILL.md)** — 控制子图层混合是否影响组外的下方图层。 `新建图层组`, `通过`, `组蒙版`, `不透明度`, `图层合成`
- **[原位粘贴与浮动数据](./zh-CN/paste-floating/SKILL.md)** — 保留复制坐标、合并剪贴板图层或把像素固定到蒙版。 `粘贴`, `粘贴至原位`, `浮动选区`, `固定`, `图层合成`
- **[透明通道、锁定与载入选区](./zh-CN/layer-alpha/SKILL.md)** — 擦出透明区域，重着色时保留覆盖度，并载入现有轮廓。 `添加透明通道`, `锁定透明通道`, `透明通道到选区`, `透明`, `图层合成`
- **[图层蒙版的初始化、编辑与应用](./zh-CN/layer-masks/SKILL.md)** — 选择蒙版来源，识别当前缩略图，区分应用和删除。 `添加图层蒙版`, `编辑图层蒙版`, `应用图层蒙版`, `透明通道`, `图层合成`
- **[颜色到透明与杂边阈值](./zh-CN/color-to-alpha/SKILL.md)** — 去除背景色成分，保留边缘的中间透明度。 `颜色到透明`, `目标色`, `过渡`, `透明`, `图层合成`
- **[默认与过时混合模式及计算空间](./zh-CN/blend-spaces/SKILL.md)** — 选择颜色混合公式、计算空间与透明区域的合成方法。 `图层`, `默认`, `过时`, `混合空间`, `合成模式`
- **[非破坏性 GEGL 图层效果与顺序](./zh-CN/gegl-layer-effects/SKILL.md)** — 从 fx 列表重新打开滤镜，调整顺序，区分合并和隐藏。 `高斯模糊`, `GEGL`, `图层效果`, `fx`, `合并滤镜`
- **[从可见项新建、合并与平整](./zh-CN/visible-composite/SKILL.md)** — 区分保留来源的副本、局部合并和不透明底图。 `从可见项新建`, `合并可见图层`, `平整图像`, `透明`, `图层合成`
- **[作为图层打开与多文件堆叠](./zh-CN/import-layer-stack/SKILL.md)** — 把多个文件导入同一图像，处理大小不同的图层边界。 `作为图层打开`, `来源文件`, `图层顺序`, `画布边界`, `图层合成`
- **[图层边界与绘画时自动扩展](./zh-CN/layer-bounds/SKILL.md)** — 给现有像素留出空间，或让绘画工具在触边时扩展图层。 `图层边界大小`, `扩展图层`, `图层到图像大小`, `偏移量`, `图层合成`

### 几何变换

- **[剪裁边界与可恢复画布](./zh-CN/canvas-crop/SKILL.md)** — 缩小可见范围，在画布之外保留原始像素。 `剪裁`, `删除剪裁的像素`, `显示全部`, `画布大小`, `几何变换`
- **[缩放图像与插值选择](./zh-CN/scale-interpolation/SKILL.md)** — 选择重采样方式，限定只缩放单层或整个文档。 `缩放图像`, `NoHalo`, `LoHalo`, `插值`, `缩放图层`
- **[对齐锚点与等间距分布](./zh-CN/align-distribute/SKILL.md)** — 相对参考对象对齐所选图层或路径，为大小不同的对象分配间隔。 `对齐和分布`, `目标`, `中心线`, `等间隙`, `几何变换`
- **[测量角度与校正裁切](./zh-CN/measure-straighten/SKILL.md)** — 按参考线校平，控制旋转后的图层边界。 `测量`, `倾斜边缘`, `角度校正`, `裁切结果`, `几何变换`
- **[统一变换的控制柄与轴心](./zh-CN/unified-transform/SKILL.md)** — 在一次重采样中组合缩放、旋转、切变和透视。 `统一变换`, `轴心`, `切变`, `透视`, `缩放`
- **[正向透视与反向校正网格](./zh-CN/perspective-correction/SKILL.md)** — 把矩形投到四边形，或校直汇聚的线条。 `透视`, `原始平面`, `网格`, `校正结果`, `几何变换`
- **[控制柄变换与固定定位点](./zh-CN/handle-transform/SKILL.md)** — 用一至四个控制柄把图层配准到固定点。 `控制柄变换`, `单点平移`, `两点旋转`, `四点透视`, `几何变换`
- **[3D 变换的相机、深度与轴向](./zh-CN/transform-3d/SKILL.md)** — 通过灭点和局部坐标轴让平面图层产生透视旋转。 `3D 变换`, `灭点`, `旋转中心`, `投影平面`, `几何变换`
- **[框架变换的边界与形变](./zh-CN/cage-transform/SKILL.md)** — 移动封闭多边形的控制点，重新分配内部像素。 `框架变换`, `框架轮廓`, `顶点`, `变形框架`, `几何变换`
- **[扭曲变换与液化笔触](./zh-CN/warp-liquify/SKILL.md)** — 应用前用可回退的笔触推移、膨胀和平滑局部像素。 `扭曲变换`, `液化`, `Liquid Rescale`, `移动像素`, `平滑扭曲`

### 色彩调整

- **[位深、浮点与通道编码](./zh-CN/precision-encoding/SKILL.md)** — 分别选择存储精度与线性或感知色调间距。 `编码`, `位深`, `浮点`, `线性光`, `感知`
- **[ICC 特性文件的指定与转换](./zh-CN/icc-profiles/SKILL.md)** — 修正错误标记，或把图像转换到目标 RGB 空间。 `指定特性文件`, `ICC`, `转换到特性文件`, `sRGB`, `色彩管理`
- **[CMYK 软打样与超色域警告](./zh-CN/cmyk-proof/SKILL.md)** — 在 RGB 编辑文档中模拟特定油墨和纸张的印刷色彩。 `软打样特性文件`, `CMYK`, `启用软打样`, `ICC`, `再现意图`
- **[曝光档位与黑电平](./zh-CN/exposure/SKILL.md)** — 按档位调整亮度，保留高精度高光数据。 `曝光`, `减一档`, `基准`, `加一档`, `色彩调整`
- **[色阶的输入、伽马与输出限制](./zh-CN/levels/SKILL.md)** — 重映射黑白点，区分输入剪切和输出压缩。 `色阶`, `输入色阶`, `输出色阶`, `伽马`, `直方图`
- **[曲线锚点、斜率与通道取样](./zh-CN/curves/SKILL.md)** — 从图像色调放置控制点，用固定锚点限制调整范围。 `曲线`, `S 曲线`, `RGB`, `控制点`, `反差`
- **[阴影-高光的半径与色调范围](./zh-CN/shadows-highlights/SKILL.md)** — 打开暗部并压低亮区，同时保留中间调反差。 `阴影-高光`, `半径`, `压缩`, `局部反差`, `色彩调整`
- **[色彩平衡与色温校正](./zh-CN/color-balance/SKILL.md)** — 分开处理全局光源偏移与不同亮度范围内的偏色。 `色彩平衡`, `色温`, `保持明度`, `色偏`, `色彩调整`
- **[色相-浓度与分色饱和度](./zh-CN/hue-chroma/SKILL.md)** — 选择全局 LCh 调整或只编辑一个色相范围。 `色相-浓度`, `色相-饱和度`, `LCh`, `重叠`, `色彩调整`
- **[颜色交换与 RGB 容差](./zh-CN/color-exchange/SKILL.md)** — 替换采样颜色，分别控制各通道允许的偏差。 `颜色交换`, `来源色`, `RGB 容差`, `目标色`, `色彩调整`
- **[旋转颜色的来源与目标弧段](./zh-CN/rotate-colors/SKILL.md)** — 将一段色相映射到另一段，单独处理近中性色。 `旋转颜色`, `来源弧段`, `色轮`, `目标弧段`, `色彩调整`
- **[通道混合器的系数矩阵](./zh-CN/channel-mixer/SKILL.md)** — 用三个输入分量构造每个输出通道，控制中性灰。 `通道混合器`, `RGB 输入`, `系数矩阵`, `输出色`, `色彩调整`
- **[单色混合器的灰度权重](./zh-CN/mono-mixer/SKILL.md)** — 通过 RGB 自定义比例在黑白结果中分离相近亮度的颜色。 `单色混合器`, `灰度`, `去色`, `RGB`, `色彩调整`
- **[颜色分量的分解、编辑与重组](./zh-CN/component-edit/SKILL.md)** — 单独过滤颜色模型的某个分量，再还原到原图。 `分解`, `合成`, `重新合成`, `LAB`, `HSV`
- **[阈值区间与色相分离级别](./zh-CN/threshold-posterize/SKILL.md)** — 选择二值蒙版，或分别减少每个通道的色阶数量。 `阈值`, `色相分离`, `二值蒙版`, `量化`, `色彩调整`

### 绘画文字

- **[克隆源的对齐与合并取样](./zh-CN/clone-alignment/SKILL.md)** — 让连续笔触保持来源偏移，或每一笔回到原采样点。 `克隆`, `位样合并`, `已对齐`, `已记录`, `固定`
- **[修复工具的纹理取样与边界控制](./zh-CN/heal-sampling/SKILL.md)** — 迁移局部纹理，让修复区域适应目标周围的色调。 `修复`, `取样`, `纹理`, `融合边缘`, `绘画文字`
- **[透视克隆的平面对位](./zh-CN/perspective-clone/SKILL.md)** — 先定义纵深平面，再按透视变化复制纹理。 `透视克隆`, `平面走向`, `采样点`, `投影尺度`, `绘画文字`
- **[变亮/变暗的色调范围](./zh-CN/dodge-burn/SKILL.md)** — 逐次累积局部明暗变化，限定响应的色调区间。 `变亮/变暗`, `变暗`, `柔边笔刷`, `变亮`, `绘画文字`
- **[涂抹流量与局部模糊](./zh-CN/smudge-flow/SKILL.md)** — 混合邻近色、带入前景色或局部柔化细节。 `涂抹`, `起始色`, `拖动颜色`, `局部模糊`, `绘画文字`
- **[笔刷尖端、间距与自定义印章](./zh-CN/brush-spacing/SKILL.md)** — 控制笔刷印迹间隔，保存可重复使用的笔尖。 `笔刷`, `笔刷尖端`, `25% 间距`, `连续笔触`, `绘画文字`
- **[动态绘画的映射与压感曲线](./zh-CN/brush-dynamics/SKILL.md)** — 把笔压、速度或淡出距离连接到笔刷输出。 `动态绘画`, `笔压`, `速度`, `淡出`, `输入设备`
- **[镜面、曼陀罗与贴片对称绘画](./zh-CN/symmetry-painting/SKILL.md)** — 围绕图像中的轴线反射、旋转或重复实时笔触。 `对称绘画`, `镜面`, `曼陀罗`, `贴片`, `绘画文字`
- **[MyPaint 笔刷的半径与颜料响应](./zh-CN/mypaint-brush/SKILL.md)** — 调整 MyPaint 预设，区分它与普通笔刷动态的控制方式。 `MyPaint 笔刷`, `覆盖范围`, `笔压`, `擦除`, `绘画文字`
- **[油漆桶填充的线条检测与闭合](./zh-CN/bucket-line-art/SKILL.md)** — 以独立线稿层为边界，向另一图层填色。 `油漆桶填充`, `边界`, `闭合缺口`, `线下填色`, `绘画文字`
- **[渐变色标、中点与混合空间](./zh-CN/gradient-stops/SKILL.md)** — 在提交填充前直接在画布上编辑颜色过渡。 `渐变`, `色标`, `中点`, `RGB`, `CIE Lab`
- **[渐变映射的明暗着色](./zh-CN/gradient-map/SKILL.md)** — 按像素亮度分配渐变颜色，不受画面坐标影响。 `渐变映射`, `像素强度`, `颜色渐变`, `映射色调`, `绘画文字`
- **[可编辑文字框、间距与局部格式](./zh-CN/text-layout/SKILL.md)** — 控制换行、段落间距和局部格式，保留文字图层。 `文字`, `字体`, `字偶间距`, `行距`, `文字框`
- **[文字轮廓与独立描边](./zh-CN/text-outlines/SKILL.md)** — 将字形轮廓转为可复用路径，在独立图层绘制描边。 `文字转为路径`, `勾画路径`, `文字图层`, `描边`, `绘画文字`
- **[文字对齐路径与弯曲字形填充](./zh-CN/text-along-path/SKILL.md)** — 沿贝塞尔引导线弯曲字形轮廓，填充新生成的路径。 `文字对齐路径`, `贝塞尔`, `填充路径`, `排版`, `绘画文字`

### 滤镜

- **[高斯模糊的轴向与边缘取样](./zh-CN/gaussian-blur/SKILL.md)** — 控制横纵扩散、边界处理与反差保护。 `高斯模糊`, `硬边`, `均匀扩散`, `仅 X 轴`, `滤镜`
- **[镜头模糊的半径、高光与辅助输入](./zh-CN/lens-blur/SKILL.md)** — 控制失焦光斑，用辅助图层调节模糊。 `镜头模糊`, `亮点`, `模糊光斑`, `高光区间`, `滤镜`
- **[线性、圆周与缩放运动模糊](./zh-CN/motion-blurs/SKILL.md)** — 在直线轨迹、角向旋转和放射拖影之间选择。 `线性运动模糊`, `圆周运动模糊`, `缩放运动模糊`, `角度`, `滤镜`
- **[降噪与中值模糊](./zh-CN/noise-reduction/SKILL.md)** — 抑制细噪点，同时保留窄轮廓和重复纹理。 `降噪`, `中值模糊`, `强度`, `噪点`, `滤镜`
- **[去除斑点与周期噪声的 FFT 处理](./zh-CN/despeckle-fft/SKILL.md)** — 区分孤立异常像素和需要频域处理的周期图案。 `去除斑点`, `中值`, `自适应`, `FFT`, `周期噪声`
- **[锐化（虚光蒙版）的半径、数量与阈值](./zh-CN/unsharp-mask/SKILL.md)** — 设定要锐化的边缘宽度、反差和最小差异。 `锐化(虚光蒙版)`, `边缘`, `反差边带`, `阈值`, `滤镜`
- **[高通滤波细节层与反差混合](./zh-CN/high-pass/SKILL.md)** — 把边缘反差分离到灰色层，独立控制不透明度和蒙版。 `高通滤波`, `纹理`, `柔光`, `滤镜`
- **[小波分解的尺度层与残差](./zh-CN/wavelet-scales/SKILL.md)** — 分开处理细纹理、较大结构和整体颜色。 `小波分解`, `频率分离`, `残差`, `增益合并`, `滤镜`
- **[凹凸映射的高度、照明与浮雕](./zh-CN/bump-map/SKILL.md)** — 用灰度高度场给另一层着光，保持像素位置。 `凹凸映射`, `高度场`, `光照角度`, `浮雕`, `滤镜`
- **[置换贴图与坐标模式](./zh-CN/displace-map/SKILL.md)** — 把灰度变化转换成水平、竖直或极坐标扭曲。 `置换`, `方向贴图`, `规则网格`, `置换网格`, `滤镜`
- **[投影偏移与边界扩展](./zh-CN/shadow-effects/SKILL.md)** — 按透明轮廓定位柔和阴影，避免在图层边缘被截断。 `投影`, `轮廓`, `偏移`, `柔和阴影`, `滤镜`
- **[无缝平铺与环绕位移](./zh-CN/tile-seamless/SKILL.md)** — 显露边缘接缝，修复两个方向并保存可复用图案。 `无缝平铺`, `重复`, `中央接缝`, `边缘配对`, `滤镜`
- **[卷积矩阵的系数与边缘检测](./zh-CN/convolution/SKILL.md)** — 设计局部锐化或平均卷积核，明确边界处理。 `卷积矩阵`, `索贝尔`, `边缘检测`, `卷积核`, `滤镜`
- **[GEGL 操作浏览与滤镜预设](./zh-CN/gegl-operation/SKILL.md)** — 访问滤镜菜单以外的已安装操作，保存并复用参数。 `GEGL 操作`, `查找操作`, `参数`, `图层效果`, `滤镜`

### 输出自动化

- **[XCF 母版与重复导出](./zh-CN/xcf-export/SKILL.md)** — 保留可编辑的图层、路径和效果，单独更新交付文件。 `另存为`, `XCF`, `保存副本`, `导出为`, `覆盖`
- **[PNG 透明通道、位深与压缩](./zh-CN/png-alpha/SKILL.md)** — 导出透明边缘，区分压缩级别与颜色精度。 `PNG`, `透明通道`, `RGB 分量`, `位深`, `输出自动化`
- **[JPEG 质量、色度抽样与预览](./zh-CN/jpeg-quality/SKILL.md)** — 在有损导出中权衡文件大小、边缘细节与颜色分辨率。 `JPEG`, `不透明底`, `色度抽样`, `细节预览`, `输出自动化`
- **[WebP 无损模式与透明质量](./zh-CN/webp-quality/SKILL.md)** — 在静态 WebP 中独立控制颜色与透明度压缩。 `WebP`, `图像细节`, `透明边缘`, `质量控件`, `输出自动化`
- **[索引色板与抖动](./zh-CN/indexed-dither/SKILL.md)** — 将副本限制在固定色板内，在渐变中分散量化误差。 `索引`, `颜色表`, `Floyd–Steinberg`, `GIF`, `抖动`
- **[TIFF 页面、压缩与 CMYK 输出](./zh-CN/tiff-pages/SKILL.md)** — 选择合成位图或多页 TIFF，指定印刷特性文件。 `TIFF`, `图层堆叠`, `TIFF 页面`, `CMYK 配置`, `输出自动化`
- **[PDF 页面顺序与文字栅格化](./zh-CN/pdf-pages/SKILL.md)** — 导出合成页面或把图层依次变成页面，控制字体渲染方式。 `PDF`, `图层`, `页面顺序`, `文字处理`, `输出自动化`
- **[PSD 图层交接与剪切路径](./zh-CN/psd-handoff/SKILL.md)** — 准备分层交换副本，选择需在导出前渲染的特性。 `PSD`, `命名图层`, `剪切路径`, `合成外观`, `输出自动化`
- **[GIF 与 WebP 动画的帧顺序和延时](./zh-CN/animation-layers/SKILL.md)** — 控制逐层时长、帧处置方式与循环播放。 `回放`, `GIF`, `WebP`, `帧延时`, `帧处置`
- **[GIF 动画优化与完整帧重建](./zh-CN/animation-optimize/SKILL.md)** — 减少重复像素，恢复适合编辑的完整帧。 `优化（对 GIF）`, `反优化`, `回放`, `动画帧`, `输出自动化`
- **[打印大小、分辨率与页面定位](./zh-CN/print-resolution/SKILL.md)** — 不重采样设定实际尺寸，避免打印驱动再次缩放。 `打印大小`, `PPI`, `打印`, `页面设置`, `输出自动化`
- **[Script-Fu 控制台与过程参数](./zh-CN/script-fu-console/SKILL.md)** — 测试 Scheme 表达式，从浏览器插入过程签名。 `Script-Fu 控制台`, `Scheme`, `程序浏览器`, `PDB`, `输出自动化`
- **[Python-Fu 控制台与已打开图像对象](./zh-CN/python-fu-console/SKILL.md)** — 用 GIMP 3 的 Python 绑定检查图像和过程调用。 `Python 控制台`, `Python-Fu`, `Python 3`, `Gimp.get_images`, `PDB`
- **[批处理解释器查询与试运行](./zh-CN/batch-interpreter/SKILL.md)** — 交互验证批处理表达式，明确指定执行它的解释器。 `程序浏览器`, `Script-Fu`, `批处理`, `plug-in-script-fu-eval`, `输出自动化`
