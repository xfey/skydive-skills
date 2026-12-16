# Figma — Skills Index

Design responsive interfaces, build shared component libraries, and prototype interactions for developer handoff in Figma.

用 Figma 设计响应式界面、搭建共享组件库、制作交互原型并交付开发。

- **Category**: `design`
- **Languages**: `en`, `zh-CN`
- **Skills**: 58

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Vector Design

- **[Vector networks, Bend handles and regional fills](./en/vector-junctions/SKILL.md)** — Join multiple segments at shared vertices, adjust Bézier continuity and fill enclosed regions independently. `vector networks`, `Pen`, `Bend`, `Paint`
- **[Ellipse Arc controls and segment geometry](./en/arc-donut/SKILL.md)** — Use Start, Sweep and Ratio to calculate arc coverage, ring thickness and adjacent segment offsets. `Arc`, `ellipse`, `sweep`, `ratio`
- **[Boolean operations, Outline stroke and Flatten](./en/boolean-search-icon/SKILL.md)** — Control how overlapping geometry combines and decide when to convert editable operands into vector paths. `Boolean operations`, `Subtract selection`, `Outline stroke`, `Flatten`, `SVG`
- **[Shape builder region extraction, subtraction and merging](./en/shape-builder/SKILL.md)** — Operate directly on intersection regions with click, modifier-click and drag gestures. `Shape builder`, `extract region`, `vector editing`
- **[Simplify vector, Delete and heal, and Offset vector](./en/offset-sticker/SKILL.md)** — Reduce point count locally or globally and expand or contract a contour by a constant distance. `Simplify vector`, `offset vector`, `delete and heal`, `join`
- **[Dashed strokes, caps and Variable width](./en/route-strokes/SKILL.md)** — Set dash rhythm, adjust cap geometry and taper a solid stroke with width points. `dashed stroke`, `variable width`, `taper`, `caps`
- **[Radial repeat and editable transform groups](./en/radial-repeat/SKILL.md)** — Adjust repetition count and spacing in Figma Draw and expand a live transform into independent layers. `Figma Draw`, `radial repeat`, `transforms`, `gap`
- **[Text on a path and baseline placement](./en/curved-label/SKILL.md)** — Attach editable text to a vector contour and control its position and distance from the original shape. `text on a path`, `circular type`, `baseline`, `Figma Draw`

### Type & Effects

- **[Variable font axes and text style reuse](./en/variable-type/SKILL.md)** — Adjust width, weight and optical size through the font’s supported axes and reuse the settings in a text style. `variable fonts`, `width axis`, `weight`, `typography`
- **[OpenType tabular figures and reusable text styles](./en/tabular-prices/SKILL.md)** — Set figure width and alignment, then save typography settings without tying them to a text box size. `OpenType`, `tabular numbers`, `text styles`, `lining figures`
- **[Text truncation, Max lines and resizing](./en/truncate-titles/SKILL.md)** — Combine Truncate text with constrained width and automatic height to control multiline overflow. `truncation`, `max lines`, `ellipsis`, `Auto Layout`
- **[Pattern fills and shared source layers](./en/pattern-source/SKILL.md)** — Reference one source from multiple fills or strokes while controlling tiling and scale per layer. `pattern fill`, `tile`, `source`, `Figma Draw`
- **[Mask types, layer order and alpha gradients](./en/alpha-mask/SKILL.md)** — Control mask boundaries and opacity falloff while editing the image crop independently. `alpha mask`, `gradient`, `image crop`, `mask group`
- **[Blend modes and group isolation](./en/blend-isolation/SKILL.md)** — Choose the compositing scope for layers, individual paints and effects through the parent blend mode. `blend modes`, `Multiply`, `Pass through`, `isolation`
- **[Background blur, Layer blur and Glass effects](./en/glass-panel/SKILL.md)** — Separate foreground and background blur, adjust frosted transparency and control edge refraction. `glassmorphism`, `Background blur`, `glass`, `refraction`
- **[3D transform, depth and parent perspective](./en/perspective-cards/SKILL.md)** — Rotate editable layers in a shared 3D space and control perspective distance independently of layer depth. `3D transform`, `perspective`, `depth`, `backface`
- **[Figma Motion path trim and stroke keyframes](./en/motion-stroke/SKILL.md)** — Animate the visible interval of a stroke with independent start and end keyframes and export its timeline. `Figma Motion`, `path trim`, `keyframes`, `animated GIF`

### Auto Layout

- **[Distribute horizontal spacing and pixel snapping](./en/pixel-distribution/SKILL.md)** — Calculate fractional gaps, control pixel snapping and preserve outer bounds during distribution. `snap to pixel grid`, `distribute spacing`, `fractional pixels`, `alignment`
- **[Layout guide columns and resize constraints](./en/responsive-columns/SKILL.md)** — Calculate column spans from margins and gutters and anchor child edges to stretch columns. `layout guide`, `layout grid`, `constraints`, `breakpoints`, `Stretch`
- **[Suggest auto layout and nested frame correction](./en/suggest-layout/SKILL.md)** — Infer layout groups from freeform layers and correct flow, nesting and sizing at each level. `Suggest auto layout`, `flow`, `freeform`, `nested frames`
- **[Nested Auto Layout sizing and Ignore auto layout](./en/responsive-card/SKILL.md)** — Resolve width and height across nested frames and position independent layers with constraints. `Auto Layout`, `Fill container`, `Hug contents`, `Ignore auto layout`, `Fixed`
- **[Negative gaps and Canvas stacking order](./en/avatar-stack/SKILL.md)** — Set an explicit overlap and choose which end of an Auto Layout stack draws on top. `negative gap`, `canvas stacking`, `overlap`, `Auto Layout`
- **[Auto Layout Wrap and min/max sizing](./en/wrap-cards/SKILL.md)** — Control line breaks with Wrap and bound the width of flexible children with min and max values. `Auto Layout`, `Wrap`, `min width`, `max width`, `Fill container`
- **[Grid Auto Layout tracks, fractions and spans](./en/grid-dashboard/SKILL.md)** — Combine fixed and fractional tracks and span a child across multiple rows or columns. `Auto Layout`, `Grid`, `column span`, `row span`, `fr`

### Components & Libraries

- **[Component properties and variant sets](./en/button-properties/SKILL.md)** — Configure variant axes and bind text, layer visibility and nested instance swaps to independent controls. `component properties`, `variants`, `Boolean`, `Instance swap`, `Text`
- **[Expose nested instance properties](./en/expose-nested/SKILL.md)** — Surface a child’s variant and text controls on the parent and coordinate them with Boolean visibility. `nested instances`, `expose properties`, `Boolean`, `component properties`
- **[Slot properties and instance content limits](./en/component-slots/SKILL.md)** — Convert nested frames into slots and configure preferred instances, sizing and layer-count guidance. `slots`, `component properties`, `preferred instances`, `slot limits`
- **[Batch renaming and Multi-edit variants](./en/batch-edit-variants/SKILL.md)** — Normalize layer paths, edit matching layers across variants and number independent selections. `Rename layers`, `multi-edit variants`, `matching layers`, `batch rename`, `component maintenance`
- **[Library publishing and selective asset updates](./en/library-handoff/SKILL.md)** — Publish style changes, enable a library in another file and inspect the values accepted by that file. `library`, `text styles`, `publish`, `Dev Mode`, `Ready for dev`
- **[Moving published components between libraries](./en/move-library-components/SKILL.md)** — Preserve instance connections with Move to this file and distinguish a move from publishing a copy. `libraries`, `move components`, `dependencies`, `publish`
- **[Swap library matching and style overrides](./en/swap-libraries/SKILL.md)** — Match assets across published libraries, handle missing references and control overrides during replacement. `swap library`, `overrides`, `asset matching`, `team libraries`

### Variables

- **[Color variable aliases and mode inheritance](./en/variable-themes/SKILL.md)** — Reference base colors from semantic variables and resolve explicit and inherited modes through the layer hierarchy. `variables`, `design tokens`, `aliases`, `dark mode`, `color system`
- **[Selection colors and bulk variable binding](./en/selection-recolor/SKILL.md)** — Isolate layers by paint, replace raw fills and strokes and distinguish style and variable references. `Selection colors`, `color variables`, `migration`, `styles`
- **[Number variables for spacing, radius and responsive typography](./en/breakpoint-modes/SKILL.md)** — Bind layout and typography fields to number variables and switch their values through a parent frame’s mode. `variable modes`, `breakpoints`, `spacing`, `radius`, `typography`
- **[Mixed variable types and local mode overrides](./en/validation-modes/SKILL.md)** — Synchronize color, text and visibility with one collection mode while keeping sibling instances independent. `form validation`, `Boolean variables`, `string variables`, `error state`
- **[Variable scope and platform code syntax](./en/variable-code-syntax/SKILL.md)** — Filter eligible properties with Scope and expose platform-specific variable references in Dev Mode. `variable scope`, `code syntax`, `CSS`, `Dev Mode`
- **[Tokens Studio variable import and JSON view](./en/token-json/SKILL.md)** — Map Figma collections and modes to plugin token sets and extract their JSON with aliases intact. `Tokens Studio`, `design tokens`, `JSON`, `variables`

### Prototyping

- **[Prototype flow starting points and keyboard triggers](./en/prototype-flows/SKILL.md)** — Define separate entry frames, record Keyboard/Gamepad triggers and copy flow-specific links. `flow starting point`, `prototype testing`, `Keyboard/Gamepad`, `presentation`
- **[Section navigation and scroll state in prototypes](./en/section-returns/SKILL.md)** — Target a section to resume its last visited frame and control scroll restoration separately. `sections`, `prototype navigation`, `preserve scroll`, `state`
- **[Nested horizontal and vertical scroll overflow](./en/carousel-overflow/SKILL.md)** — Configure independent scroll axes, clipped viewports and programmatic scrolling to child layers. `carousel`, `horizontal scroll`, `nested overflow`, `Scroll to`
- **[Sticky and Fixed positioning with Scroll to](./en/sticky-anchors/SKILL.md)** — Choose scroll behavior, control sticky stacking and reserve space above anchor targets. `sticky`, `Scroll to`, `anchors`, `prototype`
- **[Open overlay, Swap overlay and Close overlay](./en/overlay-dialogs/SKILL.md)** — Control overlay transitions, backdrop opacity and dismissal without replacing the underlying frame. `modal`, `drawer`, `overlay`, `swap overlay`
- **[Manual overlay positioning and popover bounds](./en/popover-menu/SKILL.md)** — Align a popover to its trigger, preserve offsets on swaps and control the area that receives outside clicks. `popover`, `manual position`, `submenu`, `overlay`
- **[Interactive variants, Change to and state retention](./en/interactive-switch/SKILL.md)** — Connect variants inside a component set and control when navigation preserves or resets instance state. `interactive components`, `Change to`, `Smart animate`, `prototype`, `state management`
- **[Smart animate layer matching and On drag interactions](./en/swipe-reveal/SKILL.md)** — Match nested layers across frames, interpolate position and control the end of a drag transition. `Smart animate`, `On drag`, `drag transition`, `Clip content`, `micro-interactions`
- **[Prototype variables, Set variable and If/Else expressions](./en/cart-conditionals/SKILL.md)** — Bind a variable to multiple layers, calculate new values and route actions through Conditional branches. `prototype variables`, `Set variable`, `Conditional`, `expressions`, `If Else`
- **[String bindings and Set variable mode in prototypes](./en/locale-prototype/SKILL.md)** — Use a language collection to switch multiple text bindings and resolve page-level overrides. `localization`, `string variables`, `Set variable mode`, `prototype`
- **[Video fill interactions and playback state](./en/video-player/SKILL.md)** — Control autoplay, looping, seeking and playback continuity across prototype frames. `video`, `playback`, `Smart animate`, `media controls`
- **[Prototype accessibility and screen reader order](./en/screen-reader/SKILL.md)** — Map layer names and actions to accessible roles and control the order of keyboard navigation. `accessibility`, `screen reader`, `reading order`, `prototype`

### Collaboration & Handoff

- **[FigJam Mermaid import and connector routing](./en/figjam-flow/SKILL.md)** — Convert Mermaid syntax into editable nodes and control connector bends, labels and endpoint snapping. `FigJam`, `Mermaid`, `connectors`, `flowchart`
- **[FigJam CSV import, sticky conversion and voting](./en/figjam-voting/SKILL.md)** — Convert cell data into grouped stickies and control vote allocation, visibility and results. `FigJam`, `CSV`, `stickies`, `voting`, `affinity mapping`
- **[Branch updates, conflict resolution and merge review](./en/branch-review/SKILL.md)** — Apply updates from main, resolve conflicting edits and distinguish review, merge and library publication. `branching`, `merge`, `conflicts`, `review`
- **[Version history, duplication and selective recovery](./en/recover-layer/SKILL.md)** — Name a checkpoint, browse autosaves and recover selected layers without reverting the whole file. `version history`, `duplicate`, `restore`, `autosave`
- **[Measurements, annotations and Dev resource links](./en/handoff-annotations/SKILL.md)** — Save measurements, reference live layer properties and attach implementation links at component or instance scope. `annotations`, `measurement`, `Dev resources`, `Ready for dev`
- **[Dev Mode focus view and interactive inspection](./en/focus-inspection/SKILL.md)** — Preview frame dimensions and variable modes locally and trace resolved values in Inspect. `focus view`, `Dev Mode`, `responsive inspection`, `variables`
- **[Dev Mode version comparison and code differences](./en/compare-changes/SKILL.md)** — Inspect added, edited and deleted layers with Compare changes, Overlay and Compare code. `Compare changes`, `Dev Mode`, `overlay`, `version history`
- **[Color profile assignment, conversion and export overrides](./en/color-profiles/SKILL.md)** — Control sRGB and Display P3 output separately from file-wide changes to color values or appearance. `color management`, `Display P3`, `sRGB`, `export settings`
- **[Batch export configurations for PNG, SVG and PDF](./en/export-presets/SKILL.md)** — Combine output scales, suffixes, vector options and frame bounds in reusable export settings. `export presets`, `SVG`, `PNG`, `PDF`, `batch export`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 矢量绘制

- **[矢量网络的分支节点、Bend 手柄与分区填色](./zh-CN/vector-junctions/SKILL.md)** — 在共享节点上连接多段路径，调整贝塞尔曲线连续性，对闭合区域分别填色。 `矢量网络`, `钢笔`, `弯曲工具`, `区域填色`
- **[椭圆弧段的起始角、扫过比例与内径](./zh-CN/arc-donut/SKILL.md)** — 用 Start、Sweep、Ratio 计算弧段覆盖范围、环宽及相邻弧段的起始位置。 `圆弧工具`, `椭圆`, `扫过角度`, `内径比例`
- **[布尔运算、描边轮廓化与路径拼合](./zh-CN/boolean-search-icon/SKILL.md)** — 按重叠区域和层级选择布尔操作，区分描边轮廓化与合并矢量路径的作用。 `布尔运算`, `减去顶层`, `描边轮廓化`, `拼合`, `SVG`
- **[形状生成器的区域提取、减去与合并](./zh-CN/shape-builder/SKILL.md)** — 通过单击、修饰键单击及拖动，分别处理相交路径形成的区域。 `形状生成器`, `提取区域`, `矢量编辑`
- **[矢量路径简化、删除并修复与轮廓偏移](./zh-CN/offset-sticker/SKILL.md)** — 局部或整体减少节点，让路径按固定距离外扩或内缩。 `简化路径`, `偏移路径`, `删除并修复`, `连接方式`
- **[虚线描边、端点与可变宽度](./zh-CN/route-strokes/SKILL.md)** — 设置虚线节奏与端点形状，通过宽度节点控制实线的渐细变化。 `虚线描边`, `可变宽度`, `锥形线条`, `端点`
- **[径向重复与可编辑变换组](./zh-CN/radial-repeat/SKILL.md)** — 在 Figma Draw 调整重复数量与间距，将实时变换展开为独立图层。 `Figma Draw`, `径向重复`, `变换`, `间距`
- **[路径文字与基线定位](./zh-CN/curved-label/SKILL.md)** — 把可编辑文字附着到矢量轮廓，调整沿线位置及与原形状之间的距离。 `路径文字`, `环形排版`, `基线`, `弧形文字`

### 文字与效果

- **[可变字体的字重、字宽轴与文字样式复用](./zh-CN/variable-type/SKILL.md)** — 按字体支持的轴调整字宽、字重与光学字号，并将轴参数保存为文字样式。 `可变字体`, `字宽轴`, `字重轴`, `文字样式`
- **[OpenType 等宽数字与文字样式复用](./zh-CN/tabular-prices/SKILL.md)** — 设置数字字宽和对齐方式，保存可复用的排版属性，单独控制文本框尺寸。 `OpenType`, `等宽数字`, `文字样式`, `齐线数字`
- **[文字截断、最大行数与文本框缩放](./zh-CN/truncate-titles/SKILL.md)** — 结合 Truncate text、限宽与自动高度，控制多行文字溢出与省略号。 `文字截断`, `最大行数`, `省略号`, `自动布局`
- **[图案填充与共享源图层](./zh-CN/pattern-source/SKILL.md)** — 让多个填充或描边引用同一图案源，各层独立控制平铺与缩放。 `图案填充`, `平铺`, `图案源`, `Figma Draw`
- **[蒙版类型、图层顺序与透明度渐变](./zh-CN/alpha-mask/SKILL.md)** — 控制蒙版作用范围与渐隐位置，独立调整图片裁剪。 `透明蒙版`, `渐变`, `图片裁剪`, `蒙版组`
- **[混合模式与父组隔离（Pass through / Normal）](./zh-CN/blend-isolation/SKILL.md)** — 分别设置图层、单项填充与效果的混合模式，通过父级限制混合范围。 `混合模式`, `正片叠底`, `穿透`, `混合隔离`
- **[背景模糊、图层模糊与玻璃折射](./zh-CN/glass-panel/SKILL.md)** — 区分前景与背景的模糊范围，调整磨砂透明度和玻璃边缘折射。 `毛玻璃`, `背景模糊`, `玻璃效果`, `折射`
- **[三维变换、深度与父画框透视](./zh-CN/perspective-cards/SKILL.md)** — 在共用三维空间旋转可编辑图层，独立设置透视距离与图层深度。 `三维变换`, `透视`, `深度`, `背面`
- **[Figma Motion 路径修剪与描边关键帧](./zh-CN/motion-stroke/SKILL.md)** — 为描边起点和终点分别设置关键帧，控制路径可见区间并导出动画。 `Figma Motion`, `路径修剪`, `关键帧`, `动图导出`

### 自动布局

- **[水平等距分布与像素吸附](./zh-CN/pixel-distribution/SKILL.md)** — 计算小数间距，控制像素吸附，并在等距分布时保留两端边界。 `像素吸附`, `水平等距分布`, `半像素`, `对齐`
- **[布局参考线的分栏与缩放约束（Layout guide）](./zh-CN/responsive-columns/SKILL.md)** — 按边距、栏间距计算跨栏宽度，并将子层边缘约束到拉伸分栏。 `布局网格`, `栅格系统`, `约束`, `响应式断点`, `Layout guide`
- **[自动布局推断与嵌套画框修正（Suggest auto layout）](./zh-CN/suggest-layout/SKILL.md)** — 从自由排版推断自动布局分组，逐层修正排列方向、嵌套与尺寸规则。 `建议自动布局`, `排列方向`, `自由布局`, `嵌套画框`
- **[嵌套自动布局的 Fill、Hug、Fixed 与忽略自动布局](./zh-CN/responsive-card/SKILL.md)** — 逐层设置宽高的填充、适应与固定规则，用约束定位脱离自动布局的图层。 `自动布局`, `填充容器`, `适应内容`, `绝对定位`, `固定尺寸`
- **[自动布局负间距与画布堆叠顺序](./zh-CN/avatar-stack/SKILL.md)** — 用明确的负间距控制重叠量，在画布上切换首项或末项置顶。 `负间距`, `堆叠顺序`, `重叠`, `自动布局`
- **[自动布局换行与最小、最大尺寸](./zh-CN/wrap-cards/SKILL.md)** — 用 Wrap 控制换行，用最小值与最大值限制填充子层的宽度。 `自动布局`, `自动换行`, `最小宽度`, `最大宽度`, `填充容器`
- **[自动布局网格的轨道、比例与跨格](./zh-CN/grid-dashboard/SKILL.md)** — 混用固定与比例轨道，设置子层跨行、跨列及单元格填充方式。 `自动布局`, `网格`, `跨列`, `跨行`, `fr`

### 组件与库

- **[组件属性与变体集（Text / Boolean / Instance swap）](./zh-CN/button-properties/SKILL.md)** — 定义变体维度，分别绑定文字、图层显隐与嵌套实例替换属性。 `组件属性`, `变体`, `布尔属性`, `实例交换`, `文本属性`
- **[在父实例中显示嵌套实例属性（Expose properties）](./zh-CN/expose-nested/SKILL.md)** — 在父级集中显示子实例的变体与文字控件，并与布尔显隐属性联动。 `嵌套实例`, `暴露属性`, `布尔属性`, `组件属性`
- **[插槽属性与实例内容限制（Slot）](./zh-CN/component-slots/SKILL.md)** — 把嵌套画框转为插槽，配置首选实例、尺寸规则与图层数量提示。 `插槽`, `组件属性`, `首选实例`, `插槽限制`
- **[批量重命名与变体多重编辑](./zh-CN/batch-edit-variants/SKILL.md)** — 统一图层路径，联动编辑变体中的匹配层，为独立选区批量编号。 `批量重命名`, `多重编辑`, `匹配图层`, `变体`, `组件维护`
- **[团队库发布与选择性更新](./zh-CN/library-handoff/SKILL.md)** — 发布样式变更，在引用文件启用团队库，按资源接受更新并查看生效属性。 `团队库`, `文字样式`, `发布更新`, `开发模式`, `设计交付`
- **[已发布组件的跨库迁移与关联保留](./zh-CN/move-library-components/SKILL.md)** — 通过 Move to this file 保留已有实例关联，区分迁移与发布独立副本。 `团队库`, `迁移组件`, `组件依赖`, `发布`
- **[组件库替换、同名匹配与样式覆盖](./zh-CN/swap-libraries/SKILL.md)** — 按名称匹配已发布库的资源，处理失效引用与实例样式覆盖。 `切换组件库`, `样式覆盖`, `资源匹配`, `团队库`

### 变量

- **[颜色变量别名与模式继承](./zh-CN/variable-themes/SKILL.md)** — 用语义变量引用基础色，按图层层级解析显式模式与继承模式。 `变量`, `设计令牌`, `变量别名`, `深色模式`, `主题切换`
- **[选区颜色与批量变量绑定](./zh-CN/selection-recolor/SKILL.md)** — 按颜色筛选图层，批量替换原始填充与描边，区分样式和变量引用。 `选区颜色`, `颜色变量`, `样式迁移`, `批量换色`
- **[间距、圆角与响应式排版的数值变量](./zh-CN/breakpoint-modes/SKILL.md)** — 把布局与排版字段绑定到数值变量，按父画框模式切换断点参数。 `变量模式`, `响应式断点`, `间距`, `圆角`, `字号`
- **[混合类型变量绑定与局部模式覆盖](./zh-CN/validation-modes/SKILL.md)** — 用同一集合模式联动颜色、文字与显隐，同时让同级实例保持独立。 `表单校验`, `布尔变量`, `字符串变量`, `错误提示`
- **[变量作用域与各平台代码语法](./zh-CN/variable-code-syntax/SKILL.md)** — 用 Scope 限定可绑定的属性，在 Dev Mode 显示对应平台的变量引用。 `变量作用域`, `代码语法`, `CSS`, `开发模式`
- **[Tokens Studio 变量导入与 JSON 视图](./zh-CN/token-json/SKILL.md)** — 将 Figma 集合与模式映射为插件令牌集，按集提取 JSON 并保留引用关系。 `Tokens Studio`, `设计令牌`, `JSON`, `变量导出`

### 原型设计

- **[原型流程起点、直达链接与键盘触发](./zh-CN/prototype-flows/SKILL.md)** — 设置多个流程入口，录入 Keyboard/Gamepad 触发键，分别复制起点链接。 `流程起点`, `原型测试`, `键盘交互`, `演示模式`
- **[原型分区导航与滚动状态记忆](./zh-CN/section-returns/SKILL.md)** — 用分区作为跳转目标，返回上次访问的画框，并独立控制滚动位置恢复。 `分区`, `原型导航`, `保留滚动位置`, `状态记忆`
- **[横向与纵向滚动嵌套（Overflow）](./zh-CN/carousel-overflow/SKILL.md)** — 为嵌套视口分别指定滚动轴与裁剪范围，用 Scroll to 定位子层。 `轮播`, `横向滚动`, `嵌套滚动`, `滚动到目标`
- **[吸顶、固定定位与 Scroll to 锚点跳转](./zh-CN/sticky-anchors/SKILL.md)** — 设置滚动行为与吸顶遮挡顺序，为页内跳转目标预留顶部空间。 `吸顶`, `锚点跳转`, `页内滚动`, `原型`
- **[原型浮层的打开、替换与关闭](./zh-CN/overlay-dialogs/SKILL.md)** — 设置浮层过渡、背景遮罩与关闭方式，保持底层画框不变。 `模态弹窗`, `侧抽屉`, `浮层`, `替换浮层`
- **[浮层手动定位与弹出区域边界](./zh-CN/popover-menu/SKILL.md)** — 对齐浮层与触发控件，保持替换位置，并确定外部点击的判定范围。 `气泡菜单`, `手动定位`, `二级菜单`, `浮层`
- **[交互变体、Change to 与跨画框状态保留](./zh-CN/interactive-switch/SKILL.md)** — 连接同一组件集内的变体，控制跨画框跳转时沿用或重置实例状态。 `交互组件`, `状态保留`, `变体切换`, `智能动画`, `原型状态`
- **[智能动画与拖拽交互（Smart animate / On drag）](./zh-CN/swipe-reveal/SKILL.md)** — 按名称和层级跨画框匹配图层，插值位置并控制拖拽松手后的过渡。 `智能动画`, `拖拽交互`, `拖拽过渡`, `裁剪内容`, `微交互`
- **[原型变量与条件表达式（Set variable / If-Else）](./zh-CN/cart-conditionals/SKILL.md)** — 让多层共享变量，用表达式更新数值，并通过 Conditional 分支控制动作执行。 `原型变量`, `条件判断`, `表达式`, `If Else`, `Set variable`
- **[原型字符串绑定与模式切换（Set variable mode）](./zh-CN/locale-prototype/SKILL.md)** — 通过独立语言集合批量切换文本，排查页面模式与局部覆盖的优先级。 `多语言`, `字符串变量`, `原型交互`, `切换模式`
- **[视频填充交互与播放状态](./zh-CN/video-player/SKILL.md)** — 设置视频自动播放、循环与时间跳转，控制跨画框的进度保留。 `视频原型`, `播放进度`, `智能动画`, `播放控件`
- **[原型无障碍语义与屏幕阅读顺序](./zh-CN/screen-reader/SKILL.md)** — 将图层名称与交互动作映射为无障碍语义，控制键盘遍历顺序。 `无障碍`, `屏幕阅读器`, `朗读顺序`, `原型测试`

### 协作与交付

- **[FigJam 的 Mermaid 导入与连接线路由](./zh-CN/figjam-flow/SKILL.md)** — 将 Mermaid 语法转为可编辑节点，调整连接线转折、标签和端点吸附。 `FigJam`, `Mermaid`, `流程图`, `连接线`
- **[FigJam 表格导入、便签转换与投票设置](./zh-CN/figjam-voting/SKILL.md)** — 将单元格转换为分组便签，控制每人票数、投票可见性与结果查看。 `FigJam`, `CSV 导入`, `便签`, `投票`, `亲和图`
- **[分支同步、冲突处理与合并评审](./zh-CN/branch-review/SKILL.md)** — 同步主文件更新，逐项解决冲突，区分分支评审、合并与组件库发布。 `文件分支`, `合并`, `冲突解决`, `设计评审`
- **[版本历史、版本复制与局部恢复](./zh-CN/recover-layer/SKILL.md)** — 命名版本节点、浏览自动保存记录，从历史副本取回指定图层且保留最新改动。 `版本历史`, `复制版本`, `恢复画框`, `自动保存`
- **[间距标注、属性注释与开发资源链接](./zh-CN/handoff-annotations/SKILL.md)** — 保存尺寸标注、引用实时图层属性，按组件或实例范围关联实现链接。 `设计标注`, `间距测量`, `开发资源`, `开发交付`
- **[开发模式聚焦视图与交互检查](./zh-CN/focus-inspection/SKILL.md)** — 在本地预览画框尺寸和变量模式，追踪 Inspect 中的解析值。 `聚焦视图`, `开发模式`, `响应式检查`, `变量模式`
- **[开发模式的版本对比与代码差异](./zh-CN/compare-changes/SKILL.md)** — 通过 Compare changes、Overlay 与 Compare code 查看图层增删和代码变化。 `对比更改`, `开发模式`, `叠加对比`, `版本历史`
- **[色彩配置的指定、转换与导出覆盖](./zh-CN/color-profiles/SKILL.md)** — 区分文件级色值与外观转换，单独控制 sRGB 和 Display P3 导出配置。 `色彩管理`, `Display P3`, `sRGB`, `导出设置`
- **[PNG、SVG 与 PDF 的批量导出配置](./zh-CN/export-presets/SKILL.md)** — 组合导出倍率、文件后缀、矢量选项与画框边界，复用多规格导出配置。 `导出预设`, `SVG`, `PNG`, `PDF`, `批量导出`
