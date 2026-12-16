# Autodesk AutoCAD — Skills Index

Precision 2D drafting, reusable DWG blocks, 3D solid modeling and scaled drawing sheets.

支持精确二维制图、DWG 块复用、三维实体建模与按比例出图。

- **Category**: `3d`
- **Languages**: `en`, `zh-CN`
- **Skills**: 78

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Precision

- **[Workspaces, palettes and PGP aliases](./en/command-aliases/SKILL.md)** — Map command entry and palette shortcuts across platforms and reload personal aliases. `Command Aliases`, `WORKSPACE`, `ALIASEDIT`, `WBLOCK`, `REINIT`
- **[Drawing units and insertion factors](./en/units-insertion/SKILL.md)** — Separate numeric precision, angle conventions and automatic unit conversion. `Insertion Scale`, `UNITS`, `UN`, `INSUNITS`, `INSUNITSDEFSOURCE`
- **[Dynamic Input and coordinate prefixes](./en/dynamic-input/SKILL.md)** — Enter absolute points, displacements and polar steps at the cursor or command line. `Dynamic Input`, `DYNMODE`, `DS`, `DYNPICOORDS`, `DSETTINGS`
- **[Running object snaps and one-point overrides](./en/object-snaps/SKILL.md)** — Control snap candidates, cycle markers and suspend the active set without losing it. `Object Snap`, `OSNAP`, `F3`, `OS`, `OSMODE`
- **[Mid Between 2 Points, From and temporary tracking](./en/temporary-points/SKILL.md)** — Construct a point from unrelated snaps, a local offset or orthogonal distances. `Mid Between 2 Points`, `MTP`, `TRACKING`, `FROM`, `M2P`
- **[Ortho, polar angles and object snap tracking](./en/tracking-guides/SKILL.md)** — Constrain a direction or intersect alignment paths acquired from existing geometry. `Polar Tracking`, `POLARMODE`, `Object Snap Tracking`, `DS`, `DSETTINGS`
- **[Window, crossing, polygon and lasso selection](./en/selection-windows/SKILL.md)** — Control whether a selection must contain an object or only touch it. `Crossing Polygon`, `SELECT`, `PICKAUTO`, `WP`, `CP`
- **[Quick Select and Select Similar](./en/property-selection/SKILL.md)** — Filter by an explicit property or match examples by layer, style and name. `Quick Select`, `QSELECT`, `SELECTSIMILAR`, `SELECTSIMILARMODE`
- **[Hot grips, edit modes and copies](./en/grip-editing/SKILL.md)** — Switch transformations around a grip or edit one polyline segment from its menu. `Multifunctional Grips`, `GRIPS`, `GRIPMULTIFUNCTIONAL`
- **[UCS axes, named planes and plan views](./en/ucs-plan/SKILL.md)** — Orient the drawing plane independently of the camera and save it per viewport. `User Coordinate System`, `UCS`, `PLAN`, `UCSFOLLOW`, `UCSVP`

### Drafting

- **[Polyline segments, widths and PEDIT joins](./en/polyline-edit/SKILL.md)** — Build one connected path and control endpoint gaps, taper and smoothing. `Join`, `PLINE`, `PL`, `PE`, `PEDIT`
- **[Spline fit points and control vertices](./en/spline-methods/SKILL.md)** — Choose interpolation or a control polygon and adjust tangency and degree. `Control Vertices`, `SPLINE`, `SPL`, `SPE`, `SPLINEDIT`
- **[Offset distance, through points and joins](./en/offset-options/SKILL.md)** — Place parallel curves and control their destination layer and corner treatment. `Through`, `OFFSET`, `O`, `OFFSETGAPTYPE`
- **[Trim and Extend in Quick and Standard modes](./en/trim-extend/SKILL.md)** — Limit cutting edges, sweep a fence and use implied intersections. `Cutting Edges`, `TRIM`, `TR`, `EX`, `EXTEND`
- **[Fillet radii and chamfer setbacks](./en/corner-treatments/SKILL.md)** — Join corners sharply, with a tangent arc or with a bevel. `Radius`, `FILLET`, `F`, `CHA`, `CHAMFER`
- **[Stretch by crossing vertices](./en/stretch-selection/SKILL.md)** — Displace only selected ends while keeping adjacent segments connected. `Crossing Selection`, `STRETCH`, `S`, `SELECT`, `CP`
- **[Scale and rotate by reference](./en/reference-transforms/SKILL.md)** — Map a measured span or direction to a new length or bearing. `Reference`, `SCALE`, `SC`, `RO`, `ROTATE`
- **[ALIGN point pairs and optional scaling](./en/align-pairs/SKILL.md)** — Register geometry with one anchor, a directed span or a third plane reference. `Point Pairs`, `ALIGN`, `AL`
- **[Rectangular, polar and path arrays](./en/associative-arrays/SKILL.md)** — Control pitch, total span and orientation while retaining an editable array. `Associative Array`, `ARRAYRECT`, `ARRAYPOLAR`, `ARRAYPATH`, `ARRAYASSOCIATIVITY`
- **[Array source edits and item overrides](./en/array-items/SKILL.md)** — Propagate a source change, replace selected items and reset exceptions. `Item Overrides`, `ARRAYEDIT`, `ARRAYASSOCIATIVITY`, `ARRAYCLOSE`, `EXPLODE`
- **[Hatch boundaries, islands and gap tolerance](./en/hatch-boundaries/SKILL.md)** — Resolve nested loops, bridge small gaps and rebuild an associative boundary. `Island Detection`, `HATCH`, `H`, `HE`, `HPGAPTOL`
- **[Pattern scale, hatch origins and gradients](./en/hatch-origin/SKILL.md)** — Register repeating patterns across boundaries and set a gradient’s direction and colors. `Set Origin`, `GRADIENT`, `H`, `HE`, `GD`
- **[Boundary detection and planar regions](./en/boundary-regions/SKILL.md)** — Trace an enclosure without redrawing it and subtract holes as regions. `Region`, `BOUNDARY`, `BO`, `REG`, `REGION`
- **[Quick measurements and net area](./en/area-measure/SKILL.md)** — Read dynamic distances, sum enclosed areas and deduct openings. `Net Area`, `AREA`, `MEA`, `AA`, `MEASUREGEOM`

### Layers

- **[Layer visibility, locking and plotting](./en/layer-controls/SKILL.md)** — Separate display, regeneration, editing and output controls. `Layer Properties Manager`, `LAYER`, `LA`, `LAYLOCKFADECTL`
- **[Viewport layer overrides and VP Freeze](./en/viewport-layers/SKILL.md)** — Give the same model different layer visibility and properties in each layout viewport. `VP Freeze`, `VPLAYER`, `LA`, `LAYER`, `VP Color`
- **[Layer filters and saved layer states](./en/layer-filters-states/SKILL.md)** — Limit a layer list dynamically or restore a named combination of settings. `Layer States Manager`, `LAYERSTATE`, `LAS`, `LA`, `Layer Filter`
- **[Layer Walk, isolate and freeze by picking](./en/layer-isolation/SKILL.md)** — Inspect layer contents temporarily or hide everything except picked layers. `Layer Walk`, `LAYWALK`, `LAYISO`, `LAYUNISO`, `LAYFRZ`
- **[Make current and merge layers](./en/layer-merge/SKILL.md)** — Distinguish changing the drawing destination from consolidating existing geometry. `Merge Layers`, `LAYMCUR`, `LAYMRG`
- **[ByLayer, ByBlock and Match Properties](./en/property-inheritance/SKILL.md)** — Remove explicit overrides or copy a controlled subset of object properties. `Match Properties`, `SETBYLAYER`, `MA`, `MATCHPROP`, `ByLayer`
- **[Linetype scales across model and paper](./en/linetype-scales/SKILL.md)** — Diagnose continuous-looking dashes and normalize patterns across viewport scales. `Linetype Scale`, `LTSCALE`, `LT`, `LTS`, `REA`

### Blocks

- **[Block definitions, insertion and Write Block](./en/block-definitions/SKILL.md)** — Choose a reusable base point and distinguish local definitions from external DWG files. `Write Block`, `BLOCK`, `B`, `I`, `W`
- **[Block Editor, layer 0 and reference properties](./en/block-inheritance/SKILL.md)** — Predict which nested components respond to insertion layers or instance colors. `Layer 0`, `BEDIT`, `BE`, `BSAVE`, `BCLOSE`
- **[Dynamic blocks with linear stretch grips](./en/dynamic-stretch/SKILL.md)** — Bind a distance parameter to a stretch frame and constrain its grip values. `Linear Parameter`, `BPARAMETER`, `Dynamic Blocks`, `BACTION`, `BEDIT`
- **[Flip, alignment and polar stretch](./en/dynamic-orientation/SKILL.md)** — Drive a reflection, automatic orientation or two-axis grip from a block parameter. `Polar Stretch`, `BPARAMETER`, `Dynamic Blocks`, `BACTION`, `BEDIT`
- **[Dynamic block visibility states](./en/dynamic-visibility/SKILL.md)** — Store alternative geometry sets under one definition and switch them per insertion. `Visibility States`, `BVSTATE`, `Dynamic Blocks`, `BVS`, `BPARAMETER`
- **[Lookup actions and reverse lookup](./en/lookup-tables/SKILL.md)** — Map dynamic properties to named rows or let a grip assign a complete row. `Reverse Lookup`, `BLOOKUPTABLE`, `Dynamic Blocks`, `BTABLE`, `BPARAMETER`
- **[Attribute definitions, instance values and sync](./en/block-attributes/SKILL.md)** — Keep tags, prompts, default values and per-reference edits separate. `Attribute Definition`, `ATTDEF`, `ATT`, `EATTEDIT`, `BATTMAN`
- **[BURST and EXPLODE on attributed blocks](./en/burst-explode/SKILL.md)** — Retain displayed attribute values as text or recover definition objects. `Explode Attributes to Text`, `BURST`, `X`, `EXPLODE`, `EATTEDIT`
- **[Count areas, instance review and count tables](./en/count-palette/SKILL.md)** — Inspect highlighted occurrences and insert selected totals into a drawing. `Count Palette`, `COUNT`, `COUNTLIST`, `REGEN`
- **[Data Extraction to a table and CSV](./en/data-extraction/SKILL.md)** — Group attribute rows, preserve counts and reuse extraction settings across drawings. `Data Extraction`, `DATAEXTRACTION`, `DX`, `DXEX`, `CSV`

### References

- **[Xref attachments, overlays and saved paths](./en/xref-paths/SKILL.md)** — Control nested DWG propagation and repair links after moving a drawing tree. `Relative Path`, `XREF`, `XR`, `XA`, `XATTACH`
- **[Bind versus Insert for xref names](./en/xref-bind/SKILL.md)** — Embed a DWG while preserving or merging dependent names. `Bind`, `XREF`, `XR`, `ZIP`, `ETRANSMIT`
- **[XCLIP boundaries and inverted masks](./en/xclip/SKILL.md)** — Hide either side of a reference boundary and control the printed frame. `Invert Clip`, `XCLIP`, `XC`, `XCLIPFRAME`, `FRAME`
- **[In-place editing and the reference working set](./en/reference-edit/SKILL.md)** — Edit against host geometry or open the source separately and reload it. `Working Set`, `REFEDIT`, `REFSET`, `REFCLOSE`, `XOPEN`
- **[PDF underlays, snapping and calibration](./en/pdf-underlay/SKILL.md)** — Reference a page, snap to vector features and calibrate from a known span. `PDF Underlay`, `PDFATTACH`, `DI`, `PDFOSNAP`, `UOSNAP`
- **[PDF geometry and SHX text recognition](./en/pdf-import/SKILL.md)** — Convert page vectors and recover stroke-based text as editable MTEXT. `SHX Text`, `PDFIMPORT`, `PDFSHXTEXT`, `TXT2MTXT`
- **[Raster attachment, clipping and frame output](./en/raster-images/SKILL.md)** — Position a linked image and crop its displayed area without resampling. `Raster Image`, `IMAGEATTACH`, `IAT`, `ICL`, `IMAGECLIP`
- **[Purge definitions and remove duplicate geometry](./en/purge-overkill/SKILL.md)** — Separate unused records from coincident lines and overlapping segments. `Duplicate Objects`, `PURGE`, `PU`, `OVERKILL`
- **[Drawing audit and file recovery](./en/drawing-recovery/SKILL.md)** — Check an open database or recover a damaged drawing and its references. `Drawing Recovery`, `AUDIT`, `RECOVER`, `RECOVERALL`, `AUDITCTL`
- **[Flatten to world XY and diagnose stray Z](./en/flatten-elevation/SKILL.md)** — Resolve false top-view intersections and distinguish elevation from projection. `Elevation`, `FLATTEN`, `DI`, `PLAN`, `UCS`
- **[DWG Compare, imports and snapshots](./en/dwg-compare/SKILL.md)** — Read difference sets, bring selected changes into the host and export a comparison. `DWG Compare`, `COMPARE`, `COMPAREIMPORT`, `COMPAREEXPORT`, `COMPARECLOSE`
- **[Trace markup and drawing edit modes](./en/trace-markup/SKILL.md)** — Switch the editable target between a feedback overlay and its host drawing. `Trace`, `TRACE`, `TRACEFRONT`, `TRACEBACK`

### Annotation

- **[Annotative sizes, scale lists and visibility](./en/annotation-scales/SKILL.md)** — Keep printed sizes constant and diagnose missing viewport annotations. `Annotative`, `CANNOSCALE`, `OBJECTSCALE`, `ANNOAUTOSCALE`, `ANNOALLVISIBLE`
- **[Dimension fit, units and tolerances](./en/dimension-styles/SKILL.md)** — Separate graphic scale, measurement conversion and tolerance display. `Tolerances`, `DIMSTYLE`, `D`, `DIMSCALE`, `DIMLFAC`
- **[Smart DIM previews and associative measurement](./en/smart-dimensions/SKILL.md)** — Infer dimension type from geometry and reconnect detached extension origins. `Associative Dimensions`, `DIM`, `DRE`, `DIMASSOC`, `DIMREASSOCIATE`
- **[Continued dimensions, baselines and breaks](./en/dimension-chains/SKILL.md)** — Share an origin or chain segments and regularize line spacing and crossings. `Baseline Spacing`, `DIMCONTINUE`, `DCO`, `DBA`, `DIMBASELINE`
- **[Multileader styles, landings and branches](./en/multileader-styles/SKILL.md)** — Control arrow geometry, landing gaps and multiple pointers sharing one note. `Multileader Style`, `MLEADER`, `MLS`, `MLD`, `MLE`
- **[Align and collect multileaders](./en/multileader-layout/SKILL.md)** — Distribute separate labels or collect block symbols on one leader. `Collect Multileaders`, `MLEADERALIGN`, `MLA`, `MLC`, `MLEADERCOLLECT`
- **[MTEXT columns and stacked fractions](./en/mtext-columns/SKILL.md)** — Control paragraph flow, column height and fraction separators in one text object. `Stack Properties`, `MTEXT`, `MT`, `MTEXTCOLUMN`
- **[Object fields and update events](./en/linked-fields/SKILL.md)** — Reference a measured property in text and control when it recalculates. `Insert Field`, `FIELD`, `UPDATEFIELD`, `FIELDEVAL`
- **[Table styles, formulas and cell references](./en/table-formulas/SKILL.md)** — Calculate ranges and control which cell addresses move when copied. `Cell Formulas`, `TABLE`, `TB`, `TS`, `TABLESTYLE`
- **[Excel data links and write-back](./en/excel-links/SKILL.md)** — Link a worksheet range and choose the direction of a table update. `Excel Data Link`, `DATALINK`, `DL`, `TB`, `DLU`

### Layouts

- **[Model space, paper space and layout viewports](./en/layout-spaces/SKILL.md)** — Place a paper sheet around independent live views of full-size geometry. `Paper Space`, `LAYOUT`, `LO`, `MV`, `MS`
- **[Rectangular, polygonal and clipped viewports](./en/viewport-boundaries/SKILL.md)** — Create a shaped layout window or replace the boundary of an existing view. `Layout Viewports`, `MVIEW`, `MV`, `VPCLIP`
- **[Viewport scale and display locking](./en/viewport-scale/SKILL.md)** — Set an exact paper-to-model ratio, center the view and prevent accidental zoom changes. `Display Locked`, `MVIEW`, `PS`, `CANNOSCALE`, `ZOOM`
- **[CHSPACE transfers through a viewport](./en/change-space/SKILL.md)** — Move selected geometry between spaces while preserving its plotted position and size. `Change Space`, `CHSPACE`, `PS`, `MSPACE`, `PSPACE`
- **[Named page setups and Plot settings](./en/page-setup/SKILL.md)** — Store device, media, area and scale settings and reuse them across layouts. `Page Setup Manager`, `PAGESETUP`, `PLOT`
- **[CTB, STB, screening and style conversion](./en/plot-styles/SKILL.md)** — Map indexed colors or names to printed weights and convert the drawing mode. `Screening`, `CTB`, `STB`, `PSTYLEMODE`, `CONVERTCTB`
- **[Sheet Set Manager and layout membership](./en/sheet-sets/SKILL.md)** — Organize layouts from several DWGs into a numbered sheet list. `Sheet Set Manager`, `SHEETSET`, `SSM`, `DST`
- **[Publish a multi-sheet PDF and reuse the sheet list](./en/batch-publish/SKILL.md)** — Choose layout order, page overrides and single-file output for repeat publishing. `Multi-sheet PDF`, `PUBLISH`, `PDF`, `DSD`
- **[eTransmit dependencies and portable paths](./en/transmittal/SKILL.md)** — Package linked DWGs, images, plot tables and required fonts together. `Transmittal Setup`, `ETRANSMIT`, `ZIP`, `XREF`

### 3D Modeling

- **[Constrained orbit, ViewCube and visual styles](./en/orbit-styles/SKILL.md)** — Navigate a 3D model and change edge visibility in one viewport. `ViewCube`, `3DORBIT`, `ORBIT`, `CUBE`, `VS`
- **[Extrusion profiles and Presspull targets](./en/extrude-presspull/SKILL.md)** — Predict surfaces, solids and face offsets from the selected geometry. `Taper Angle`, `EXTRUDE`, `EXT`, `PRESSPULL`, `DELOBJ`
- **[Revolve axes and angular extent](./en/revolve-axis/SKILL.md)** — Sweep a profile about a directed axis to form a partial or full revolution. `Axis of Revolution`, `REVOLVE`, `REV`, `DELOBJ`
- **[Sweep paths and loft guides](./en/sweep-loft/SKILL.md)** — Move a profile along a curve or interpolate between ordered cross sections. `Guides`, `SWEEP`, `LOFT`
- **[Solid Boolean operations and slicing](./en/solid-booleans/SKILL.md)** — Retain combined, remaining or shared volume and split a solid by a plane. `Boolean Operations`, `UNION`, `UNI`, `SU`, `IN`
- **[Flatshot blocks and projected drawing views](./en/orthographic-views/SKILL.md)** — Generate a fixed 2D projection or a family of model-derived layout views. `Projected View`, `FLATSHOT`, `FSHOT`, `VIEWBASE`, `VIEWPROJ`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 精确绘图

- **[工作空间、选项板与 PGP 命令别名](./zh-CN/command-aliases/SKILL.md)** — 区分两平台的命令输入与选项板快捷键，加载自定义别名。 `命令别名`, `WORKSPACE`, `ALIASEDIT`, `WBLOCK`, `REINIT`
- **[图形单位与插入比例](./zh-CN/units-insertion/SKILL.md)** — 区分数值精度、角度约定与自动单位换算。 `插入比例`, `UNITS`, `UN`, `INSUNITS`, `INSUNITSDEFSOURCE`
- **[动态输入与坐标前缀](./zh-CN/dynamic-input/SKILL.md)** — 在光标旁或命令行输入绝对点、位移和极坐标。 `动态输入`, `DYNMODE`, `DS`, `DYNPICOORDS`, `DSETTINGS`
- **[执行对象捕捉与单点替代](./zh-CN/object-snaps/SKILL.md)** — 控制捕捉候选点，循环切换标记，暂停并保留捕捉组合。 `对象捕捉`, `OSNAP`, `F3`, `OS`, `OSMODE`
- **[两点的中点、基点偏移与临时追踪](./zh-CN/temporary-points/SKILL.md)** — 由独立捕捉点、局部偏移或连续正交距离确定一点。 `两点的中点`, `MTP`, `TRACKING`, `FROM`, `M2P`
- **[正交、极轴角与对象捕捉追踪](./zh-CN/tracking-guides/SKILL.md)** — 约束方向或从现有几何对象获取对齐路径并取交点。 `极轴追踪`, `POLARMODE`, `对象捕捉追踪`, `DS`, `DSETTINGS`
- **[窗口、窗交、多边形与套索选择](./zh-CN/selection-windows/SKILL.md)** — 按完整包含或相交规则确定选择集。 `圈交`, `SELECT`, `PICKAUTO`, `WP`, `CP`
- **[快速选择与选择类似对象](./zh-CN/property-selection/SKILL.md)** — 按特性条件过滤，或按样本的图层、样式与名称匹配。 `快速选择`, `QSELECT`, `SELECTSIMILAR`, `SELECTSIMILARMODE`
- **[热夹点、编辑模式与复制](./zh-CN/grip-editing/SKILL.md)** — 围绕夹点切换变换，或通过菜单编辑单个多段线线段。 `多功能夹点`, `GRIPS`, `GRIPMULTIFUNCTIONAL`
- **[UCS 轴向、命名坐标系与平面视图](./zh-CN/ucs-plan/SKILL.md)** — 分别控制绘图平面与观察方向，并按视口保存坐标系。 `用户坐标系`, `UCS`, `PLAN`, `UCSFOLLOW`, `UCSVP`

### 绘制修改

- **[多段线线段、宽度与合并](./zh-CN/polyline-edit/SKILL.md)** — 创建连续路径，控制端点间隙、变宽与平滑方式。 `合并`, `PLINE`, `PL`, `PE`, `PEDIT`
- **[样条曲线拟合点与控制点](./zh-CN/spline-methods/SKILL.md)** — 选择插值或控制多边形，调整相切方向与次数。 `控制点`, `SPLINE`, `SPL`, `SPE`, `SPLINEDIT`
- **[偏移距离、通过点与转角连接](./zh-CN/offset-options/SKILL.md)** — 生成平行曲线，控制目标图层与转角处理。 `通过`, `OFFSET`, `O`, `OFFSETGAPTYPE`
- **[修剪与延伸的快速和标准模式](./zh-CN/trim-extend/SKILL.md)** — 限定剪切边，扫过多个目标，使用假想交点。 `剪切边`, `TRIM`, `TR`, `EX`, `EXTEND`
- **[圆角半径与倒角距离](./zh-CN/corner-treatments/SKILL.md)** — 用尖角、相切圆弧或斜边连接转角。 `半径`, `FILLET`, `F`, `CHA`, `CHAMFER`
- **[窗交顶点拉伸](./zh-CN/stretch-selection/SKILL.md)** — 仅移动选中的端点并保持相邻段连接。 `窗交选择`, `STRETCH`, `S`, `SELECT`, `CP`
- **[参照缩放与参照旋转](./zh-CN/reference-transforms/SKILL.md)** — 将实测跨度或方向映射到目标长度或方位。 `参照`, `SCALE`, `SC`, `RO`, `ROTATE`
- **[ALIGN 点对与可选缩放](./zh-CN/align-pairs/SKILL.md)** — 用锚点、有向跨度或第三个平面参照对齐几何对象。 `点对`, `ALIGN`, `AL`
- **[矩形、环形与路径阵列](./zh-CN/associative-arrays/SKILL.md)** — 控制间距、总跨度与朝向，保留可编辑阵列。 `关联阵列`, `ARRAYRECT`, `ARRAYPOLAR`, `ARRAYPATH`, `ARRAYASSOCIATIVITY`
- **[阵列源编辑与项目替代](./zh-CN/array-items/SKILL.md)** — 传播源修改，替换指定项目并重置例外。 `项目替代`, `ARRAYEDIT`, `ARRAYASSOCIATIVITY`, `ARRAYCLOSE`, `EXPLODE`
- **[图案填充边界、孤岛与间隙](./zh-CN/hatch-boundaries/SKILL.md)** — 处理嵌套环、微小间隙并重建关联边界。 `孤岛检测`, `HATCH`, `H`, `HE`, `HPGAPTOL`
- **[图案比例、填充原点与渐变色](./zh-CN/hatch-origin/SKILL.md)** — 使相邻边界内的重复图案对齐，设定渐变方向与颜色。 `设定原点`, `GRADIENT`, `H`, `HE`, `GD`
- **[边界检测与二维面域](./zh-CN/boundary-regions/SKILL.md)** — 从现有围合线提取轮廓，用面域差集扣孔。 `面域`, `BOUNDARY`, `BO`, `REG`, `REGION`
- **[快速测量与净面积](./zh-CN/area-measure/SKILL.md)** — 动态读取距离，累加封闭面积并扣除开口。 `净面积`, `AREA`, `MEA`, `AA`, `MEASUREGEOM`

### 图层特性

- **[图层可见性、锁定与打印](./zh-CN/layer-controls/SKILL.md)** — 分别控制显示、重生成、编辑和输出。 `图层特性管理器`, `LAYER`, `LA`, `LAYLOCKFADECTL`
- **[视口图层替代与视口冻结](./zh-CN/viewport-layers/SKILL.md)** — 在各布局视口内独立控制同一模型的图层显示与特性。 `视口冻结`, `VPLAYER`, `LA`, `LAYER`, `VP Freeze`
- **[图层过滤器与图层状态](./zh-CN/layer-filters-states/SKILL.md)** — 动态限制图层列表，或恢复一组命名设置。 `图层状态管理器`, `LAYERSTATE`, `LAS`, `LA`, `Layer Filter`
- **[图层漫游、隔离与点选冻结](./zh-CN/layer-isolation/SKILL.md)** — 临时查看图层内容，或只显示点选对象所在的层。 `图层漫游`, `LAYWALK`, `LAYISO`, `LAYUNISO`, `LAYFRZ`
- **[置为当前与合并图层](./zh-CN/layer-merge/SKILL.md)** — 区分切换新对象目标层与合并现有图形。 `合并图层`, `LAYMCUR`, `LAYMRG`
- **[随层、随块与特性匹配](./zh-CN/property-inheritance/SKILL.md)** — 去除显式替代，或有选择地复制对象特性。 `特性匹配`, `SETBYLAYER`, `MA`, `MATCHPROP`, `ByLayer`
- **[模型与图纸空间的线型比例](./zh-CN/linetype-scales/SKILL.md)** — 判断虚线显示为实线的原因，统一不同视口的线型节距。 `线型比例`, `LTSCALE`, `LT`, `LTS`, `REA`

### 块与属性

- **[块定义、插入与写块](./zh-CN/block-definitions/SKILL.md)** — 选取可复用的基点，区分图内定义和独立 DWG 文件。 `写块`, `BLOCK`, `B`, `I`, `W`
- **[块编辑器、0 层与参照特性](./zh-CN/block-inheritance/SKILL.md)** — 判断块内构件如何响应插入层与实例颜色。 `0 层`, `BEDIT`, `BE`, `BSAVE`, `BCLOSE`
- **[动态块的线性拉伸夹点](./zh-CN/dynamic-stretch/SKILL.md)** — 将距离参数绑定到拉伸框并约束夹点取值。 `线性参数`, `BPARAMETER`, `动态块`, `BACTION`, `BEDIT`
- **[翻转、对齐与极轴拉伸](./zh-CN/dynamic-orientation/SKILL.md)** — 用块参数控制镜像、自动定向或双自由度夹点。 `极轴拉伸`, `BPARAMETER`, `动态块`, `BACTION`, `BEDIT`
- **[动态块可见性状态](./zh-CN/dynamic-visibility/SKILL.md)** — 在同一定义中保存多组几何显示方案，逐实例切换。 `可见性状态`, `BVSTATE`, `动态块`, `BVS`, `BPARAMETER`
- **[查寻动作与反向查寻](./zh-CN/lookup-tables/SKILL.md)** — 将动态特性映射为命名行，或用夹点赋予整行参数。 `反向查寻`, `BLOOKUPTABLE`, `动态块`, `BTABLE`, `BPARAMETER`
- **[属性定义、实例值与同步](./zh-CN/block-attributes/SKILL.md)** — 分别管理标记、提示、默认值与单个参照的属性值。 `属性定义`, `ATTDEF`, `ATT`, `EATTEDIT`, `BATTMAN`
- **[带属性块的 BURST 与 EXPLODE](./zh-CN/burst-explode/SKILL.md)** — 将显示的属性值保留为文字，或还原为定义对象。 `属性转文字`, `BURST`, `X`, `EXPLODE`, `EATTEDIT`
- **[计数区域、实例复核与计数表](./zh-CN/count-palette/SKILL.md)** — 查看高亮实例并将选定计数插入图形。 `计数选项板`, `COUNT`, `COUNTLIST`, `REGEN`
- **[数据提取到表格与 CSV](./zh-CN/data-extraction/SKILL.md)** — 按属性分组，保留计数并跨图复用提取设置。 `数据提取`, `DATAEXTRACTION`, `DX`, `DXEX`, `CSV`

### 参照与修复

- **[外部参照附着、覆盖与路径](./zh-CN/xref-paths/SKILL.md)** — 控制嵌套 DWG 传递，修复目录迁移后的链接。 `相对路径`, `XREF`, `XR`, `XA`, `XATTACH`
- **[外部参照绑定与插入的命名规则](./zh-CN/xref-bind/SKILL.md)** — 嵌入 DWG 并选择保留或合并依赖名称。 `绑定`, `XREF`, `XR`, `ZIP`, `ETRANSMIT`
- **[XCLIP 边界与反向剪裁](./zh-CN/xclip/SKILL.md)** — 控制参照边界内外的显示和边框打印。 `反向剪裁`, `XCLIP`, `XC`, `XCLIPFRAME`, `FRAME`
- **[在位编辑参照与工作集](./zh-CN/reference-edit/SKILL.md)** — 参照主图进行编辑，或单独打开源图并重载。 `工作集`, `REFEDIT`, `REFSET`, `REFCLOSE`, `XOPEN`
- **[PDF 参考底图、捕捉与校准](./zh-CN/pdf-underlay/SKILL.md)** — 参照页面，捕捉矢量特征并按已知跨度校准。 `PDF 参考底图`, `PDFATTACH`, `DI`, `PDFOSNAP`, `UOSNAP`
- **[PDF 几何输入与 SHX 文字识别](./zh-CN/pdf-import/SKILL.md)** — 转换页面矢量，将笔画文字识别为可编辑的多行文字。 `SHX 文字`, `PDFIMPORT`, `PDFSHXTEXT`, `TXT2MTXT`
- **[光栅图像附着、剪裁与边框输出](./zh-CN/raster-images/SKILL.md)** — 定位链接图像，在不重采样的情况下裁切显示范围。 `光栅图像`, `IMAGEATTACH`, `IAT`, `ICL`, `IMAGECLIP`
- **[清理定义与删除重复对象](./zh-CN/purge-overkill/SKILL.md)** — 分开处理未使用的记录、重合线与重叠线段。 `重复对象`, `PURGE`, `PU`, `OVERKILL`
- **[图形核查与文件修复](./zh-CN/drawing-recovery/SKILL.md)** — 检查已打开的图形数据库，或修复损坏的图形及参照。 `图形修复`, `AUDIT`, `RECOVER`, `RECOVERALL`, `AUDITCTL`
- **[投影到世界 XY 平面与排查异常 Z 值](./zh-CN/flatten-elevation/SKILL.md)** — 处理俯视假交点，区分标高修改与视图投影。 `标高`, `FLATTEN`, `DI`, `PLAN`, `UCS`
- **[DWG 比较、输入与快照](./zh-CN/dwg-compare/SKILL.md)** — 查看差异集，将选定改动引入主图并输出比较快照。 `DWG 比较`, `COMPARE`, `COMPAREIMPORT`, `COMPAREEXPORT`, `COMPARECLOSE`
- **[跟踪标记与图形编辑模式](./zh-CN/trace-markup/SKILL.md)** — 在反馈覆盖层与主图之间切换编辑目标。 `跟踪`, `TRACE`, `TRACEFRONT`, `TRACEBACK`

### 注释标注

- **[注释性尺寸、比例列表与可见性](./zh-CN/annotation-scales/SKILL.md)** — 保持打印大小一致，定位视口中注释消失的原因。 `注释性`, `CANNOSCALE`, `OBJECTSCALE`, `ANNOAUTOSCALE`, `ANNOALLVISIBLE`
- **[标注调整、单位与公差](./zh-CN/dimension-styles/SKILL.md)** — 区分标注图形比例、测量值换算与公差显示。 `公差`, `DIMSTYLE`, `D`, `DIMSCALE`, `DIMLFAC`
- **[智能 DIM 预览与关联测量](./zh-CN/smart-dimensions/SKILL.md)** — 按几何对象推断标注类型，重新关联脱离的尺寸界线原点。 `关联标注`, `DIM`, `DRE`, `DIMASSOC`, `DIMREASSOCIATE`
- **[连续标注、基线标注与折断](./zh-CN/dimension-chains/SKILL.md)** — 共用原点或串联各段，整理尺寸线间距与交叉处。 `基线间距`, `DIMCONTINUE`, `DCO`, `DBA`, `DIMBASELINE`
- **[多重引线样式、基线与分支](./zh-CN/multileader-styles/SKILL.md)** — 控制箭头、基线间隙与共用注释的多个指向。 `多重引线样式`, `MLEADER`, `MLS`, `MLD`, `MLE`
- **[多重引线对齐与合并](./zh-CN/multileader-layout/SKILL.md)** — 分布独立标签，或将多个块符号集中到一根引线。 `合并多重引线`, `MLEADERALIGN`, `MLA`, `MLC`, `MLEADERCOLLECT`
- **[多行文字分栏与堆叠分数](./zh-CN/mtext-columns/SKILL.md)** — 控制同一文字对象的段落流向、栏高与分数分隔符。 `堆叠特性`, `MTEXT`, `MT`, `MTEXTCOLUMN`
- **[对象字段与更新事件](./zh-CN/linked-fields/SKILL.md)** — 在文字中引用实测特性并控制重算时机。 `插入字段`, `FIELD`, `UPDATEFIELD`, `FIELDEVAL`
- **[表格样式、公式与单元引用](./zh-CN/table-formulas/SKILL.md)** — 计算区域汇总，控制复制公式时的地址变化。 `单元公式`, `TABLE`, `TB`, `TS`, `TABLESTYLE`
- **[Excel 数据链接与回写](./zh-CN/excel-links/SKILL.md)** — 链接工作表区域，选择表格的数据更新方向。 `Excel 数据链接`, `DATALINK`, `DL`, `TB`, `DLU`

### 布局出图

- **[模型空间、图纸空间与布局视口](./zh-CN/layout-spaces/SKILL.md)** — 在图纸上布置原尺寸模型的多个独立实时视图。 `图纸空间`, `LAYOUT`, `LO`, `MV`, `MS`
- **[矩形、多边形与剪裁视口](./zh-CN/viewport-boundaries/SKILL.md)** — 创建异形布局窗口或重定义已有视口边界。 `布局视口`, `MVIEW`, `MV`, `VPCLIP`
- **[视口比例与显示锁定](./zh-CN/viewport-scale/SKILL.md)** — 指定准确的图纸与模型比例，定位视图并锁定缩放。 `显示锁定`, `MVIEW`, `PS`, `CANNOSCALE`, `ZOOM`
- **[通过视口转换对象空间](./zh-CN/change-space/SKILL.md)** — 在两个空间之间迁移对象并保持其图纸位置与大小。 `转换空间`, `CHSPACE`, `PS`, `MSPACE`, `PSPACE`
- **[命名页面设置与打印参数](./zh-CN/page-setup/SKILL.md)** — 保存打印设备、图纸、区域与比例设置并跨布局复用。 `页面设置管理器`, `PAGESETUP`, `PLOT`
- **[CTB、STB、淡显与打印样式转换](./zh-CN/plot-styles/SKILL.md)** — 按索引色或名称映射打印线宽并转换图形模式。 `淡显`, `CTB`, `STB`, `PSTYLEMODE`, `CONVERTCTB`
- **[图纸集管理器与布局归属](./zh-CN/sheet-sets/SKILL.md)** — 将多个 DWG 的布局组织为有编号的图纸列表。 `图纸集管理器`, `SHEETSET`, `SSM`, `DST`
- **[批量发布多页 PDF 与复用图纸列表](./zh-CN/batch-publish/SKILL.md)** — 安排布局顺序、替代页面设置并合并输出，以便重复发布。 `多页 PDF`, `PUBLISH`, `PDF`, `DSD`
- **[电子传递依赖文件与路径](./zh-CN/transmittal/SKILL.md)** — 将链接图形、图像、打印样式表和所需字体一起打包。 `传递设置`, `ETRANSMIT`, `ZIP`, `XREF`

### 三维建模

- **[受约束动态观察、ViewCube 与视觉样式](./zh-CN/orbit-styles/SKILL.md)** — 调整三维观察方向与单个视口中的边线显示。 `ViewCube`, `3DORBIT`, `ORBIT`, `CUBE`, `VS`
- **[拉伸轮廓与按住并拖动的目标](./zh-CN/extrude-presspull/SKILL.md)** — 由选择对象判断生成曲面、实体还是偏移面。 `倾斜角`, `EXTRUDE`, `EXT`, `PRESSPULL`, `DELOBJ`
- **[旋转轴与旋转角度](./zh-CN/revolve-axis/SKILL.md)** — 围绕有向轴旋转轮廓，生成部分或完整回转体。 `旋转轴`, `REVOLVE`, `REV`, `DELOBJ`
- **[扫掠路径与放样导向](./zh-CN/sweep-loft/SKILL.md)** — 沿曲线移动轮廓，或在有序横截面之间插值。 `导向`, `SWEEP`, `LOFT`
- **[实体布尔运算与剖切](./zh-CN/solid-booleans/SKILL.md)** — 保留合并体、差集或公共体积，并用平面分割实体。 `布尔运算`, `UNION`, `UNI`, `SU`, `IN`
- **[平面摄影块与工程投影视图](./zh-CN/orthographic-views/SKILL.md)** — 生成固定二维投影或由模型派生的一组布局视图。 `投影视图`, `FLATSHOT`, `FSHOT`, `VIEWBASE`, `VIEWPROJ`
