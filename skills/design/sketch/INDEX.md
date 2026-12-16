# Sketch — Skills Index

Design adaptive interfaces on macOS, share Sketch components and styles, preview interactions and hand off assets in the browser.

在 macOS 上用 Sketch 设计自适应界面、共享组件与样式、预览交互，并通过浏览器交付设计资源。

- **Category**: `design`
- **Languages**: `en`, `zh-CN`
- **Skills**: 44

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Canvas

- **[Square grids and column layouts](./en/grid-layout/SKILL.md)** — Set grid intervals, compute column spans and switch snapping references on top-level frames. `Grid Settings`, `Layout Settings`, `gutter`, `snapping`
- **[Ruler guides and distance measurements](./en/measure-guides/SKILL.md)** — Measure layer gaps and type baselines relative to the nearest frame and clear guides by axis. `rulers`, `guides`, `measure`, `baseline`
- **[Pixel preview, grid and rounding](./en/pixel-grid/SKILL.md)** — Distinguish raster preview from the pixel grid and choose whole, half or quarter pixel snapping. `Pixel Grid`, `Pixel Fitting`, `Round to Pixel`, `vector snapping`
- **[Tidy spacing and Smart Distribute handles](./en/smart-distribute/SKILL.md)** — Regularize uneven selections, adjust gaps and swap grid positions without rebuilding rows. `Smart Distribute`, `Tidy`, `Make Grid`, `reorder`
- **[Command Bar and plugin management](./en/command-plugins/SKILL.md)** — Find commands, customize the launcher, update plugins and isolate failures in Safe Mode. `Command Bar`, `plugins`, `Safe Mode`, `shortcuts`

### Layout

- **[Frames, legacy Artboards and clipping](./en/frames-artboards/SKILL.md)** — Choose drawn or wrapped frames, control overflow and resize a viewport independently of its children. `Frames`, `Artboards`, `Clip contents`, `Size to Fit`
- **[Edge pins and fixed or relative sizing](./en/frame-pins/SKILL.md)** — Anchor children, assign automatic pins and isolate position changes from width and height changes. `pinning`, `Auto Pin`, `Fix Size`, `relative sizing`
- **[Stack direction, padding and spacing](./en/stack-spacing/SKILL.md)** — Control Stack Layout flow, overlap and automatic gaps with paired or independent padding. `Stack Layout`, `padding`, `gap`, `Space Between`
- **[Stack sizing, wrap and minimums](./en/stack-sizing/SKILL.md)** — Allocate spare space with Fit, Fill, Fixed and Relative sizing and control when rows wrap. `Hug`, `Fit`, `Fill`, `Fixed`, `Wrap`
- **[Legacy Smart Layout in Symbols](./en/smart-layout/SKILL.md)** — Set directional growth, preserve padding across overrides and repair stale instance sizes. `Smart Layout`, `Symbols`, `overrides`, `minimum width`

### Vectors

- **[Vector point types and corner radii](./en/vector-points/SKILL.md)** — Control Bézier handle symmetry, split tangents and round individual straight points. `Mirrored`, `Asymmetric`, `Disconnected`, `Bézier`, `corner radius`
- **[Open paths, Scissors and Join](./en/path-surgery/SKILL.md)** — Remove individual segments, reconnect endpoints and reverse path direction for arrows. `Scissors`, `Open Path`, `Close Path`, `Join`, `Reverse Order`
- **[Editable Boolean shapes and Flatten](./en/boolean-shapes/SKILL.md)** — Choose overlap regions, change operand order and commit combined geometry to paths. `Union`, `Subtract`, `Intersect`, `Difference`, `Flatten`
- **[Outline and alpha mask boundaries](./en/mask-modes/SKILL.md)** — Control hard clipping, gradient fades and which siblings escape a mask. `Outline Mask`, `Alpha Mask`, `Ignore Underlying Mask`, `gradient`
- **[Scale, resize and outline strokes](./en/scale-outlines/SKILL.md)** — Scale borders, corners and shadows with geometry or turn a stroke into an editable filled path. `Scale`, `Outline Stroke`, `Convert to Outlines`, `radius`, `resize`
- **[Transform handles and Rotate Copies](./en/transform-copies/SKILL.md)** — Skew paired corners, isolate one vertex and arrange editable copies around a movable pivot. `Transform`, `skew`, `Rotate Copies`, `rotation`

### Components & Data

- **[Symbol sources, instances and detach scope](./en/symbol-source/SKILL.md)** — Edit one source, nest linked instances and choose which links survive detaching. `Symbols`, `Master`, `Source`, `Instance`, `Detach from Symbol`
- **[Instance overrides and source permissions](./en/symbol-overrides/SKILL.md)** — Swap nested components, text, images and styles and limit which override fields appear. `overrides`, `Text Style`, `Layer Style`, `nested Symbol`, `Data`
- **[Variant properties and conflicts](./en/component-variants/SKILL.md)** — Combine existing sources without losing instances and identify duplicate property combinations. `variants`, `properties`, `conflicts`, `matching layers`
- **[Data feeds, random order and refresh](./en/data-refresh/SKILL.md)** — Populate text and image layers from built-in or local feeds and refresh individual overrides. `Data`, `Refresh Data`, `randomize`, `images`, `TXT`
- **[Linked JSON and nested layer names](./en/linked-json/SKILL.md)** — Bind complete records to groups or instances so related text and images refresh together. `Linked Data`, `JSON`, `layer names`, `Data`

### Libraries

- **[Assets view and component groups](./en/assets-view/SKILL.md)** — Jump between canvas sources and the former Components View, filter by type and group reusable assets. `Components View`, `Assets`, `groups`, `templates`
- **[Local, Workspace and document Libraries](./en/library-scope/SKILL.md)** — Enable shared assets globally or per document and distinguish source editing from unlinking. `Libraries`, `Workspace`, `Document Libraries`, `Unlink`
- **[Selective Library updates and replacements](./en/library-updates/SKILL.md)** — Review incoming changes, defer individual components and swap matching assets across libraries. `Update Components`, `Replace Library`, `swap`, `starred version`
- **[Text and Layer Style synchronization](./en/shared-styles/SKILL.md)** — Publish local edits, discard overrides or keep a layer’s appearance while breaking its style link. `Text Styles`, `Layer Styles`, `Update`, `Reset Overrides`, `Detach`
- **[Color Variables, presets and Tints](./en/color-tints/SKILL.md)** — Link swatches, preserve opacity during replacement and recolor nested components with a solid Tint. `Color Variables`, `global swatches`, `document presets`, `Tint`

### Style & Type

- **[Multiple fills and gradient stops](./en/fill-stack/SKILL.md)** — Layer translucent gradients over image fills and position stops with keyboard increments. `fills`, `gradient`, `image fill`, `opacity`
- **[Border placement, dashes and arrowheads](./en/border-settings/SKILL.md)** — Control stroke extents, custom sides, corner joins and the direction of line endpoints. `Borders`, `Dash`, `Gap`, `Points`, `caps`
- **[Drop shadows, inner shadows and spread](./en/shadow-layers/SKILL.md)** — Separate offset, blur and spread and convert stacked shadows between inner and outer edges. `Shadows`, `Inner Shadows`, `Blur`, `Spread`
- **[Layer, background and progressive blur](./en/progressive-blur/SKILL.md)** — Choose the blurred surface and shape the falloff with linear or radial stops. `Layer Blur`, `Background Blur`, `Progressive Blur`, `Saturation`
- **[Glass optics and surface controls](./en/glass-effect/SKILL.md)** — Tune blur, distortion, edge depth and color fringing independently of glass brightness. `Glass`, `Distortion`, `Depth`, `Chromatic aberration`
- **[Text sizing, baselines and OpenType](./en/text-sizing/SKILL.md)** — Map auto width and height to Fit or Fixed axes and control line metrics and font features. `Auto Width`, `Auto Height`, `Fixed Size`, `OpenType`, `baseline`
- **[Text on Path and glyph outlines](./en/text-path/SKILL.md)** — Snap live type to a shape, release it or edit individual letters as vectors. `Text on Path`, `Convert to Outlines`, `glyphs`

### Prototyping

- **[Links, Hotspots and back navigation](./en/links-hotspots/SKILL.md)** — Choose a visible trigger or invisible hit area and distinguish history from frame order. `Links`, `Hotspots`, `Previous Frame`, `Back`, `Target Artboard`
- **[Smart Animate and layer visibility](./en/smart-animate/SKILL.md)** — Match layers across frames, diagnose dissolves and trigger local visibility changes. `Smart Animate`, `Dissolve`, `Slide`, `Visibility`, `Hover`
- **[Overlay anchors, triggers and dismissal](./en/overlay-options/SKILL.md)** — Position overlays against a screen or trigger and control outside clicks and stacking. `Overlay`, `Backdrop`, `Origin`, `Offset`, `Trigger`
- **[Scroll areas and fixed elements](./en/scroll-areas/SKILL.md)** — Define viewport overflow, nest independent scroll directions and pin layers or Hotspots. `Scroll Area`, `viewport`, `Fix position when scrolling`, `pins`
- **[Start Points and prototype preview](./en/prototype-preview/SKILL.md)** — Launch multiple flows, pin a preview while editing and share a browser player with optional hints. `Start Point`, `Preview`, `Follow Selection`, `sharing`

### Export & Handoff

- **[Export presets, scales and filenames](./en/export-presets/SKILL.md)** — Combine density and target-size exports with prefixes, suffixes and reusable preset sets. `Make Exportable`, `PNG`, `JPG`, `WebP`, `SVG`
- **[Slice bounds, trimming and isolation](./en/slice-bounds/SKILL.md)** — Export a fixed rectangle, exclude unrelated overlaps and preserve or trim transparent margins. `Slice`, `Trim Transparent Pixels`, `Export Group Contents Only`, `Background Color`
- **[Workspace links and handoff access](./en/workspace-sharing/SKILL.md)** — Link to a document, frame or exact canvas position and scope browser review and downloads. `Workspace`, `Share`, `permissions`, `Copy Link`
- **[Comment pins and resolved threads](./en/comment-threads/SKILL.md)** — Anchor feedback to a frame, return to a thread and reopen resolved comments on Mac or web. `comments`, `pins`, `resolve`, `threads`
- **[Version history and starred releases](./en/version-history/SKILL.md)** — Create named checkpoints, retrieve earlier copies and control which versions reach viewers and libraries. `Versions`, `starred version`, `history`, `download`
- **[Web Inspect, assets and design tokens](./en/inspect-assets/SKILL.md)** — Measure nested layers in the browser, copy CSS and download individual assets, ZIP bundles or tokens. `Inspect`, `developer handoff`, `CSS`, `JSON`, `tokens`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 画布与工具

- **[方格网与分栏布局](./zh-CN/grid-layout/SKILL.md)** — 设置网格间距，计算跨栏宽度，在顶层框架上切换吸附基准。 `网格`, `布局设置`, `栏间距`, `吸附`
- **[标尺参考线与间距测量](./zh-CN/measure-guides/SKILL.md)** — 以最近的框架为基准测量图层间距和文字基线，按方向清除参考线。 `标尺`, `参考线`, `测距`, `基线`
- **[像素预览、网格与取整](./zh-CN/pixel-grid/SKILL.md)** — 区分栅格预览与像素网格，为锚点选择整像素、半像素或四分之一像素吸附。 `像素网格`, `像素对齐`, `取整`, `锚点吸附`
- **[Tidy 整理与智能分布手柄](./zh-CN/smart-distribute/SKILL.md)** — 整理间距不一的选区，拖动间隙并在保留行列结构的情况下交换位置。 `智能分布`, `整理`, `网格`, `换位`
- **[命令栏与插件管理](./zh-CN/command-plugins/SKILL.md)** — 搜索命令、自定义唤起键、更新插件并通过安全模式排查异常。 `命令栏`, `插件`, `安全模式`, `快捷键`

### 响应式布局

- **[框架、旧版画板与裁切](./zh-CN/frames-artboards/SKILL.md)** — 区分绘制和包裹生成的框架，控制溢出并独立调整可视区域。 `框架`, `画板`, `裁切内容`, `适应内容`
- **[边缘固定与相对尺寸](./zh-CN/frame-pins/SKILL.md)** — 设置子层锚边和自动固定，分别控制位置与宽高变化。 `固定边`, `自动固定`, `固定尺寸`, `相对尺寸`
- **[堆栈方向、内边距与间距](./zh-CN/stack-spacing/SKILL.md)** — 设置堆栈排列方向、重叠与自动间距，联动或独立调整各边内边距。 `堆栈布局`, `内边距`, `间距`, `两端对齐`
- **[堆栈尺寸、换行与上下限](./zh-CN/stack-sizing/SKILL.md)** — 用 Fit、Fill、Fixed 和 Relative 分配空间，控制换行时机与尺寸上下限。 `适应内容`, `填满`, `固定尺寸`, `换行`, `最小尺寸`
- **[旧版智能布局与组件伸缩](./zh-CN/smart-layout/SKILL.md)** — 设置伸展方向，在覆盖内容时保留内边距，并修正实例尺寸。 `智能布局`, `组件`, `覆盖`, `最小宽度`

### 矢量编辑

- **[矢量锚点类型与独立圆角](./zh-CN/vector-points/SKILL.md)** — 控制贝塞尔手柄对称性，拆分切线并单独调整直线锚点的圆角。 `镜像`, `非对称`, `断开`, `贝塞尔`, `圆角`
- **[开放路径、剪刀与连接](./zh-CN/path-surgery/SKILL.md)** — 移除指定线段，重连端点并反转路径箭头方向。 `剪刀`, `打开路径`, `闭合路径`, `连接`, `反转方向`
- **[可编辑布尔运算与路径拼合](./zh-CN/boolean-shapes/SKILL.md)** — 按重叠区域选择运算，调整子形状层序，再将组合结果固化为路径。 `并集`, `相减`, `交集`, `差集`, `拼合`
- **[轮廓蒙版与透明度蒙版](./zh-CN/mask-modes/SKILL.md)** — 控制硬边裁切、渐隐范围及同级图层是否受蒙版影响。 `轮廓蒙版`, `透明度蒙版`, `忽略下方蒙版`, `渐变`
- **[等比缩放、改尺寸与描边转轮廓](./zh-CN/scale-outlines/SKILL.md)** — 让描边、圆角和阴影随几何尺寸等比变化，或把描边转成可编辑的填充路径。 `缩放`, `描边轮廓`, `转轮廓`, `圆角`, `调整尺寸`
- **[变形手柄与旋转复制](./zh-CN/transform-copies/SKILL.md)** — 联动变形或单独移动角点，围绕可移动的中心旋转复制图层。 `变形`, `斜切`, `旋转复制`, `旋转中心`

### 组件与数据

- **[源组件、实例与分离范围](./zh-CN/symbol-source/SKILL.md)** — 编辑源组件、嵌套实例，并决定分离后保留哪些关联。 `组件`, `主组件`, `源组件`, `实例`, `分离`
- **[实例覆盖与源组件权限](./zh-CN/symbol-overrides/SKILL.md)** — 替换嵌套组件、文字、图片和样式，限制实例可用的覆盖字段。 `覆盖`, `文本样式`, `图层样式`, `嵌套组件`, `数据`
- **[变体属性与冲突处理](./zh-CN/component-variants/SKILL.md)** — 合并现有源组件并保留实例关联，定位重复的属性组合。 `变体`, `属性`, `冲突`, `匹配图层`
- **[数据源、随机顺序与刷新](./zh-CN/data-refresh/SKILL.md)** — 用内置或本地数据填充文字和图片，单独刷新实例覆盖项。 `数据`, `刷新数据`, `随机`, `图片`, `文本文件`
- **[关联 JSON 与嵌套图层命名](./zh-CN/linked-json/SKILL.md)** — 将整条记录映射到组或实例，让关联的文字与图片同步刷新。 `关联数据`, `JSON`, `图层命名`, `数据源`

### 库与样式

- **[资源视图与组件分组](./zh-CN/assets-view/SKILL.md)** — 在画布源组件与原组件视图间跳转，按类型筛选并整理可复用资源。 `组件视图`, `资源`, `分组`, `模板`
- **[本地库、工作区库与文档库](./zh-CN/library-scope/SKILL.md)** — 全局或按文档启用共享资源，区分修改库源与解除关联。 `组件库`, `工作区`, `文档库`, `解除关联`
- **[按需更新与替换库组件](./zh-CN/library-updates/SKILL.md)** — 逐项审阅变更，暂缓部分更新，并在库之间替换同名同路径资源。 `组件更新`, `替换库`, `切换组件`, `星标版本`
- **[文本与图层样式同步](./zh-CN/shared-styles/SKILL.md)** — 将本地修改同步到样式、还原覆盖，或保留外观并解除样式关联。 `文本样式`, `图层样式`, `同步更新`, `重置覆盖`, `分离`
- **[颜色变量、预设与着色](./zh-CN/color-tints/SKILL.md)** — 关联色样，替换颜色时保留透明度，用纯色 Tint 统一嵌套组件配色。 `颜色变量`, `全局色样`, `文档预设`, `着色`

### 外观与文字

- **[多重填充与渐变色标](./zh-CN/fill-stack/SKILL.md)** — 在图片填充上叠加半透明渐变，用键盘精确定位色标。 `填充`, `渐变`, `图片填充`, `不透明度`
- **[描边位置、虚线与箭头](./zh-CN/border-settings/SKILL.md)** — 控制描边占位、单边线、转角连接及线段端点方向。 `描边`, `虚线`, `间隔`, `箭头`, `端帽`
- **[投影、内阴影与扩展量](./zh-CN/shadow-layers/SKILL.md)** — 分别调整偏移、模糊与扩展量，在内外边缘间转换多重阴影。 `投影`, `内阴影`, `模糊`, `扩展`
- **[图层模糊、背景模糊与渐进模糊](./zh-CN/progressive-blur/SKILL.md)** — 选择被模糊的对象，使用线性或径向控制点调整模糊变化范围。 `图层模糊`, `背景模糊`, `渐进模糊`, `饱和度`
- **[玻璃效果的折射与表面控制](./zh-CN/glass-effect/SKILL.md)** — 分别调整玻璃效果的模糊、扭曲、边缘厚度、色散和亮度。 `玻璃`, `扭曲`, `深度`, `色散`
- **[文本尺寸、基线与 OpenType](./zh-CN/text-sizing/SKILL.md)** — 用 Fit 和 Fixed 组合自动宽高，调整行高基线与字体特性。 `自动宽度`, `自动高度`, `固定尺寸`, `字体特性`, `基线`
- **[沿路径排字与字形转轮廓](./zh-CN/text-path/SKILL.md)** — 让可编辑文本吸附形状路径，解除吸附或将单字转为矢量编辑。 `路径文字`, `转轮廓`, `字形`

### 交互原型

- **[链接、热区与返回导航](./zh-CN/links-hotspots/SKILL.md)** — 选择可见触发层或隐形热区，区分历史返回与画布顺序。 `链接`, `热区`, `上一帧`, `返回`, `目标画板`
- **[智能动画与图层显隐](./zh-CN/smart-animate/SKILL.md)** — 跨框架匹配图层，定位溶解过渡原因，并触发局部显隐变化。 `智能动画`, `溶解`, `滑动`, `可见性`, `悬停`
- **[浮层锚点、触发与关闭](./zh-CN/overlay-options/SKILL.md)** — 让浮层相对屏幕或触发层定位，控制外部点击与多层叠放。 `浮层`, `背景遮罩`, `原点`, `偏移`, `触发器`
- **[滚动区域与固定元素](./zh-CN/scroll-areas/SKILL.md)** — 设定视口溢出范围，嵌套不同滚动方向并固定图层或热区。 `滚动区域`, `视口`, `固定位置`, `固定边`
- **[原型起点与预览](./zh-CN/prototype-preview/SKILL.md)** — 设置多条流程起点，编辑时锁定预览，并控制网页播放提示。 `原型起点`, `预览`, `跟随选择`, `分享`

### 导出与交付

- **[导出预设、倍率与文件名](./zh-CN/export-presets/SKILL.md)** — 混合使用倍率和目标尺寸导出，通过前后缀与预设组复用命名规则。 `导出预设`, `倍率`, `前缀`, `后缀`, `矢量格式`
- **[切片边界、裁边与组隔离](./zh-CN/slice-bounds/SKILL.md)** — 按矩形区域导出，排除外部重叠图层，按需保留或裁去透明边距。 `切片`, `透明像素`, `仅导出组内容`, `背景色`
- **[工作区链接与交付权限](./zh-CN/workspace-sharing/SKILL.md)** — 链接到文档、框架或精确画布位置，设置网页审阅与下载范围。 `工作区`, `分享`, `权限`, `复制链接`
- **[评论标记与已解决讨论](./zh-CN/comment-threads/SKILL.md)** — 将反馈定位到框架，在 Mac 和网页中返回讨论并重新打开已解决评论。 `评论`, `定位点`, `解决`, `讨论串`
- **[版本历史与星标发布](./zh-CN/version-history/SKILL.md)** — 创建带说明的版本，下载旧副本，控制查看者和库使用者收到的版本。 `版本`, `星标`, `历史`, `下载`
- **[网页检查、资源与设计令牌](./zh-CN/inspect-assets/SKILL.md)** — 在浏览器测量嵌套层、复制 CSS，下载单项资源、ZIP 包或设计令牌。 `检查模式`, `开发交付`, `CSS`, `JSON`, `设计令牌`
