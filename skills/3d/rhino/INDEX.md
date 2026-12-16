# Rhino 3D — Skills Index

NURBS, SubD and mesh modeling for precise CAD, parametric design, technical drawings and fabrication.

结合 NURBS、细分曲面与网格的三维 CAD 软件，支持精确建模、参数化设计、工程制图与数字制造。

- **Category**: `3d`
- **Languages**: `en`, `zh-CN`
- **Skills**: 54

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Modeling Setup

- **[Model units and joining tolerances](./en/units-tolerances/SKILL.md)** — Relate document precision to feature size, intersections and edge gaps. `DocumentProperties`, `Join`, `Model units`, `Absolute tolerance`, `Angle tolerance`
- **[Command prompts, aliases and portable macros](./en/command-aliases/SKILL.md)** — Bind a short alias to a sequence of English commands and options. `Aliases`, `Command macro`, `Command line`, `Zoom`
- **[Viewport targets, orbit and named views](./en/viewport-navigation/SKILL.md)** — Control the orbit center and recall a camera without moving geometry. `RotateView`, `Pan`, `Zoom`, `NamedView`, `NamedCPlane`
- **[Layer hierarchy, object attributes and locks](./en/layer-hierarchy/SKILL.md)** — Organize objects with sublayers and distinguish inherited states from local settings. `Layer`, `NamedSelections`, `Layers`, `Sublayers`, `Lock`
- **[Selection filters, sub-objects and saved sets](./en/selection-filters/SKILL.md)** — Limit picks to eligible types and recall a set independently of layers. `SelectionFilter`, `SelectionFilterNone`, `NamedSelections`, `Sub-object selection`, `Window`
- **[Manual and automatic construction planes](./en/construction-planes/SKILL.md)** — Set a local XY frame and control when Auto CPlane follows selection. `CPlane`, `AutoAlignCPlane`, `NamedCPlane`, `3Point`, `Surface`
- **[Persistent, one-shot and projected object snaps](./en/object-snaps/SKILL.md)** — Choose Osnap targets and control whether picks retain their elevation. `ShowOsnap`, `ProjectOsnap`, `Osnap`, `Object snaps`, `One-shot`
- **[SmartTrack, Ortho and Elevator mode](./en/tracking-constraints/SKILL.md)** — Combine temporary guides, angle constraints and an explicit height pick. `SmartTrack`, `Ortho`, `OrthoAngle`, `Elevator`
- **[Gumball transforms, extrusion and cut handles](./en/gumball-handles/SKILL.md)** — Read axis handles, duplicate during a drag and relocate the pivot independently. `Gumball`, `GumballRelocate`, `Extrude`, `Cut`, `Snappy Dragging`
- **[Block definitions, instances and external links](./en/block-definitions/SKILL.md)** — Control shared edits and decide where an inserted definition stores its geometry. `Block`, `Insert`, `BlockManager`, `BlockEdit`, `CreateUniqueBlock`
- **[Grasshopper references, preview modes and Bake](./en/grasshopper-geometry/SKILL.md)** — Separate live Rhino inputs, computed viewport previews and baked document objects. `Grasshopper`, `Reference`, `Preview`, `Bake`

### Curves

- **[Control points, interpolation and curve degree](./en/curve-construction/SKILL.md)** — Choose whether picks define a control polygon or points the curve must pass through. `Curve`, `InterpCrv`, `PointsOn`, `Control Points`, `Interpolate Points`
- **[Radius fillets, two-distance chamfers and extensions](./en/curve-corners/SKILL.md)** — Choose the connecting geometry and control what happens to the source ends. `Fillet`, `Chamfer`, `Extend`
- **[Offset corners and CurveBoolean regions](./en/offset-regions/SKILL.md)** — Control corner treatment and extract closed boundaries from overlaps. `Offset`, `CurveBoolean`, `Round`, `Pick region`, `CombineRegions`
- **[Rebuilding curves by point count or tolerance](./en/curve-rebuild/SKILL.md)** — Balance curve simplicity against deviation using uniform or adaptive point placement. `Rebuild`, `RebuildCrvNonUniform`, `FitCrv`
- **[Match curve ends and read curvature combs](./en/curve-continuity/SKILL.md)** — Set G0, G1 or G2 continuity and inspect the join at a common graph scale. `Match`, `CurvatureGraph`, `G0 · Position`, `G1 · Tangency`, `G2 · Curvature`
- **[Adjustable curve blends and end handles](./en/blend-curves/SKILL.md)** — Insert a transition with independent G0–G4 constraints at the two ends. `BlendCrv`, `CurvatureGraph`, `Tangency`, `Curvature`, `Continuity`
- **[Project directions and Pull to surface normals](./en/project-pull/SKILL.md)** — Place curves on a target using parallel rays or local closest points. `Project`, `Pull`, `CPlaneZ`, `Surface normal`
- **[Intersection curves, boundaries and isocurves](./en/surface-curve-extraction/SKILL.md)** — Derive curves from shared geometry, trim boundaries, UV parameters or two views. `Intersect`, `IntersectTwoSets`, `DupEdge`, `DupBorder`, `ExtractIsocurve`

### Surfaces

- **[Boundary surfaces and revolved profiles](./en/boundary-surfaces/SKILL.md)** — Choose planar trimming, edge interpolation or an axis-driven surface. `PlanarSrf`, `EdgeSrf`, `Revolve`, `RailRevolve`
- **[Loft seams, section styles and refitting](./en/loft-seams/SKILL.md)** — Align section directions and control interpolation and point structure across a loft. `Loft`, `Seam`, `Rebuild`, `Refit`
- **[Sweep frames, two-rail scaling and slashes](./en/sweep-rails/SKILL.md)** — Select a rail strategy and prevent unintended rotation or height changes. `Sweep1`, `Sweep2`, `NetworkSrf`
- **[Curve networks and flexible Patch fitting](./en/network-patch/SKILL.md)** — Fit an ordered UV network or approximate unordered curves and point samples. `NetworkSrf`, `Patch`, `Curve Network`, `Stiffness`, `Tolerance`
- **[Trim boundaries, underlying surfaces and merging](./en/trimmed-surfaces/SKILL.md)** — Distinguish removing visible regions from reducing or merging the underlying surface. `Trim`, `Split`, `Untrim`, `ShrinkTrimmedSrf`, `MergeSrf`
- **[MatchSrf edge correspondence and G2 continuity](./en/surface-matching/SKILL.md)** — Reshape an untrimmed edge while preserving the far edge and controlling isocurve flow. `MatchSrf`, `Zebra`, `CurvatureGraph`, `G2`, `Continuity`
- **[BlendSrf continuity, bulge and section alignment](./en/surface-blends/SKILL.md)** — Bridge two surface edges with independent continuity and editable shape curves. `BlendSrf`, `Zebra`, `End influence`, `Add Shapes`
- **[Surface fillets, edge handles and rail types](./en/surface-fillets/SKILL.md)** — Choose a fillet input and specify whether radius or rail spacing governs the blend. `FilletSrf`, `VariableFilletSrf`, `FilletEdge`, `RollingBall`, `DistBetweenRails`
- **[Developable unrolling and compound flattening](./en/surface-flattening/SKILL.md)** — Choose a flattening method by Gaussian curvature and control allowed distortion. `CurvatureAnalysis`, `UnrollSrf`, `Squish`, `SquishBack`

### Solid Modeling

- **[ExtrudeCrv profiles and PushPull regions](./en/extrude-pushpull/SKILL.md)** — Choose between a separate extrusion and an interactive face addition or recess. `ExtrudeCrv`, `PushPull`, `Extrusion`, `Extend`, `Solid`
- **[Boolean regions, operand order and failure diagnosis](./en/boolean-solids/SKILL.md)** — Read union, difference, intersection and split results by retained volume. `BooleanUnion`, `BooleanIntersection`, `BooleanDifference`, `BooleanSplit`, `Boolean2Objects`
- **[OffsetSrf walls, Shell openings and planar caps](./en/offset-shell/SKILL.md)** — Build thickness from an open skin or hollow a closed polysurface by removing faces. `OffsetSrf`, `Shell`, `Cap`, `BothSides`, `Solid`
- **[Solid grips, face movement and WireCut depth](./en/solid-face-editing/SKILL.md)** — Change a polysurface through edge endpoints, a whole face or a swept cutting profile. `SolidPtOn`, `MoveFace`, `WireCut`
- **[FlowAlongSrf mapping and CageEdit falloff](./en/flow-cage/SKILL.md)** — Map geometry by surface coordinates or distribute deformation through a control cage. `FlowAlongSrf`, `Dir`, `CageEdit`, `UDT`, `UV`
- **[Naked edges, non-manifold junctions and closed solids](./en/edge-diagnostics/SKILL.md)** — Distinguish invalid geometry from open boundaries and choose a repair by edge incidence. `Check`, `SelBadObjects`, `SelOpenPolysrf`, `ShowEdges`, `Cap`

### SubD & Meshes

- **[SubD cages, MultiPipe junctions and reflection](./en/subd-form/SKILL.md)** — Set initial topology and maintain symmetry while editing the smooth limit form. `SubDBox`, `SubDDisplayToggle`, `MultiPipe`, `Reflect`, `RemoveSymmetry`
- **[InsertEdge, Slide and bevel support loops](./en/subd-edge-loops/SKILL.md)** — Place new loops and adjust edge spacing with proportional or absolute offsets. `InsertEdge`, `Slide`, `Bevel`
- **[Weighted soft creases and hard SubD edges](./en/subd-creases/SKILL.md)** — Vary sharpness along an edge chain while retaining a continuous soft transition. `Crease`, `RemoveCrease`, `SubDCrease`, `SelSubDEdges`, `ShowEdges`
- **[Bridge strips and Stitch locations](./en/subd-bridge-stitch/SKILL.md)** — Connect equal-count boundaries with new faces or move paired components together. `Bridge`, `Stitch`, `SubD`, `Edge Loop`, `Alignment`
- **[ToNURBS face packing and extraordinary vertices](./en/subd-to-nurbs/SKILL.md)** — Control patch count and smoothness near irregular SubD vertices during conversion. `ToNURBS`, `Zebra`, `SubD`, `Face packing`, `Extraordinary Vertex`
- **[QuadRemesh density, guides and SubD output](./en/quad-remesh/SKILL.md)** — Guide edge flow and distribute a target quad budget before converting to SubD. `QuadRemesh`, `Guide Curves`, `SubD`, `Symmetry`, `Adaptive Size`
- **[ShrinkWrap resolution, offset and watertight output](./en/shrinkwrap-mesh/SKILL.md)** — Wrap fragmented geometry into a printable mesh while controlling feature loss. `ShrinkWrap`, `ShowEdges`, `QuadRemesh`, `Watertight Mesh`, `3D printing`
- **[Mesh repair, normals and mesh Booleans](./en/mesh-repair/SKILL.md)** — Resolve mesh defects by category and select a Boolean that returns mesh parts. `MeshRepair`, `MeshBooleanUnion`, `MeshBooleanDifference`, `MeshBooleanIntersection`, `MeshBooleanSplit`
- **[STL and 3MF tessellation and OBJ attributes](./en/mesh-export/SKILL.md)** — Set mesh chord error and preserve the attributes needed by a printer or polygon editor. `Export`, `Mesh`, `STL`, `3MF`, `OBJ`

### Display & Rendering

- **[Viewport display modes and visibility controls](./en/display-modes/SKILL.md)** — Switch between construction, material and illustration views and customize visible edges. `SetDisplayMode`, `Shaded`, `Rendered`, `Arctic`, `Technical`
- **[Surface directions, zebra stripes and environment maps](./en/surface-reflections/SKILL.md)** — Inspect UV orientation and distinguish gaps, tangent breaks and curvature changes in reflections. `Dir`, `Zebra`, `EMap`, `G0`, `G1`
- **[Curvature ranges and draft-angle thresholds](./en/curvature-draft/SKILL.md)** — Read principal bending and signed draft against a defined pull direction. `CurvatureAnalysis`, `DraftAngleAnalysis`, `Gaussian`, `Mean`, `Radius`
- **[Mapping channels, projection widgets and UV islands](./en/texture-mapping/SKILL.md)** — Place textures with projection primitives or edit seams and islands in UV space. `ApplyPlanarMapping`, `ApplyBoxMapping`, `ApplyCylindricalMapping`, `Unwrap`, `UVEditor`
- **[Physically based materials, environments and rendering](./en/render-materials/SKILL.md)** — Assign materials by layer or object and control reflected lighting with environment settings. `Materials`, `Environments`, `Render`, `BatchRenderNamedViews`, `PBR`

### Drafting & Layouts

- **[Clipping depth, section styles and drawings](./en/clipping-sections/SKILL.md)** — Scope clipping by view and object, style cut boundaries and extract section drawings. `ClippingPlane`, `ClippingSections`, `Layer`, `ClippingDrawings`, `UpdateClippingDrawings`
- **[Make2D projections, line classes and registration](./en/make2d-projection/SKILL.md)** — Create current-view or four-view vector drawings and organize visible, hidden and tangent edges. `Make2D`, `Intersect`, `View`, `Third angle · USA`, `First angle · Europe`
- **[Layout detail scale, locking and layer overrides](./en/layout-detail-scale/SKILL.md)** — Set paper-to-model distances and isolate layer appearance per detail. `Layout`, `Detail`, `Layer`, `Detail Scale`, `Lock`
- **[Annotation scales, dimensions and print weights](./en/annotation-print/SKILL.md)** — Keep text size consistent across detail scales and preview plotted linework. `DocumentProperties`, `Dim`, `DimAligned`, `PrintDisplay`, `Print`
- **[DWG and DXF schemes, AI scale and SVG output](./en/vector-export/SKILL.md)** — Transfer planar CAD curves or scaled graphics without applying sheet scale twice. `Make2D`, `Export`, `DWG`, `DXF`, `AI`
- **[3DM copies and STEP or IGES exchange](./en/cad-exchange/SKILL.md)** — Preserve native document data or configure CAD transfer units, trims and schema. `SaveAs`, `SaveACopy`, `Export`, `StepUnitsAndTolerance`, `3DM`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 建模设置

- **[模型单位、绝对公差与角度公差](./zh-CN/units-tolerances/SKILL.md)** — 用最小特征尺寸和接缝间隙判断文件公差是否合适。 `DocumentProperties`, `Join`, `模型单位`, `绝对公差`, `角度公差`
- **[指令行、别名与跨语言巨集](./zh-CN/command-aliases/SKILL.md)** — 用别名调用一串英文指令和选项，让巨集跨语言运行。 `别名`, `指令巨集`, `指令行`, `Zoom`
- **[工作视窗目标点、旋转与已命名视图](./zh-CN/viewport-navigation/SKILL.md)** — 调整视图旋转中心，用已命名视图恢复摄影机位置。 `RotateView`, `Pan`, `Zoom`, `NamedView`, `NamedCPlane`
- **[图层层级、物件属性与锁定](./zh-CN/layer-hierarchy/SKILL.md)** — 用子图层组织物件，区分父图层控制的状态和本层设置。 `Layer`, `NamedSelections`, `图层`, `子图层`, `锁定`
- **[选取过滤器、子物件与已命名选集](./zh-CN/selection-filters/SKILL.md)** — 按类型限制点选和框选，跨图层保存并调用选集。 `SelectionFilter`, `SelectionFilterNone`, `NamedSelections`, `子物件`, `框选`
- **[工作平面定位与自动对齐](./zh-CN/construction-planes/SKILL.md)** — 设定局部 XY 坐标系，控制自动工作平面何时跟随选取。 `CPlane`, `AutoAlignCPlane`, `NamedCPlane`, `三点`, `曲面`
- **[持续性、单次性与投影物件锁点](./zh-CN/object-snaps/SKILL.md)** — 管理对象捕捉的目标类型，决定锁点是否保留高度。 `ShowOsnap`, `ProjectOsnap`, `Osnap`, `物件锁点`, `对象捕捉`
- **[智慧轨迹、正交与垂直模式](./zh-CN/tracking-constraints/SKILL.md)** — 结合临时轨迹线、角度限制和独立高度指定空间点。 `SmartTrack`, `Ortho`, `OrthoAngle`, `智慧轨迹`, `正交`
- **[操作轴的变换、挤出与切割控制杆](./zh-CN/gumball-handles/SKILL.md)** — 区分轴上的控制杆，在拖动中复制物件或单独定位操作轴。 `Gumball`, `GumballRelocate`, `操作轴`, `挤出控制杆`, `切割控制杆`
- **[图块定义、引例与外部连结](./zh-CN/block-definitions/SKILL.md)** — 管理图块共享编辑，指定插入定义的几何储存位置。 `Block`, `Insert`, `BlockManager`, `BlockEdit`, `CreateUniqueBlock`
- **[Grasshopper 几何引用、预览模式与烘焙](./zh-CN/grasshopper-geometry/SKILL.md)** — 区分来自 Rhino 的引用、运算预览和烘焙后的文件物件。 `Grasshopper`, `引用`, `预览`, `烘焙`

### 曲线

- **[控制点曲线、内插曲线与阶数](./zh-CN/curve-construction/SKILL.md)** — 决定输入点是控制多边形顶点，还是曲线必须通过的位置。 `Curve`, `InterpCrv`, `PointsOn`, `控制点`, `内插点`
- **[曲线圆角、双距离斜角与延伸](./zh-CN/curve-corners/SKILL.md)** — 选择转角连接形式，并控制原曲线端部的保留方式。 `Fillet`, `Chamfer`, `Extend`, `曲线圆角`, `曲线斜角`
- **[偏移转角与曲线布尔区域](./zh-CN/offset-regions/SKILL.md)** — 设置偏移转角，从重叠曲线提取封闭边界。 `Offset`, `CurveBoolean`, `圆角`, `选择区域`, `结合区域`
- **[重建点数与公差逼近](./zh-CN/curve-rebuild/SKILL.md)** — 用均匀或自适应布点平衡控制点数量与偏差。 `Rebuild`, `RebuildCrvNonUniform`, `FitCrv`, `重建`, `重新逼近公差`
- **[匹配曲线端点与判读曲率图形](./zh-CN/curve-continuity/SKILL.md)** — 设置 G0、G1 或 G2 连续性，以相同缩放比观察接点。 `Match`, `CurvatureGraph`, `G0 · 位置`, `G1 · 正切`, `G2 · 曲率`
- **[可调式混接曲线与端部控制杆](./zh-CN/blend-curves/SKILL.md)** — 在两端分别指定 G0 至 G4 连续性，插入过渡曲线。 `BlendCrv`, `CurvatureGraph`, `正切`, `曲率`, `连续性`
- **[定向投影与沿曲面法线拉回](./zh-CN/project-pull/SKILL.md)** — 通过平行投射或局部最近点将曲线放到目标表面。 `Project`, `Pull`, `工作平面Z`, `曲面法线`
- **[交线、边框与结构线提取](./zh-CN/surface-curve-extraction/SKILL.md)** — 按相交关系、修剪边界、UV 参数或两个视图生成曲线。 `Intersect`, `IntersectTwoSets`, `DupEdge`, `DupBorder`, `ExtractIsocurve`

### 曲面

- **[边界建面与轮廓旋转成形](./zh-CN/boundary-surfaces/SKILL.md)** — 根据平面边界、空间边缘或旋转轴选择建面方法。 `PlanarSrf`, `EdgeSrf`, `Revolve`, `RailRevolve`, `平面曲线`
- **[放样接缝、型式与断面逼近](./zh-CN/loft-seams/SKILL.md)** — 对齐断面方向，控制放样曲面的插值与控制点结构。 `Loft`, `放样`, `接缝`, `重建点数`, `重新逼近公差`
- **[扫掠方向、双轨缩放与控制断面](./zh-CN/sweep-rails/SKILL.md)** — 按路径约束选择扫掠方式，控制断面转动和高度变化。 `Sweep1`, `Sweep2`, `NetworkSrf`, `单轨扫掠`, `双轨扫掠`
- **[网线公差与嵌面拟合](./zh-CN/network-patch/SKILL.md)** — 对有序双向网线或散布的曲线与点进行曲面拟合。 `NetworkSrf`, `Patch`, `网线`, `嵌面`, `硬度`
- **[修剪边界、底层曲面与合并](./zh-CN/trimmed-surfaces/SKILL.md)** — 区分删除可见区域、缩小底层曲面与合并曲面。 `Trim`, `Split`, `Untrim`, `ShrinkTrimmedSrf`, `MergeSrf`
- **[曲面匹配的边缘对应与 G2 连续性](./zh-CN/surface-matching/SKILL.md)** — 调整未修剪边缘的衔接方式，维持另一端并控制结构线走向。 `MatchSrf`, `Zebra`, `CurvatureGraph`, `G2`, `连续性`
- **[混接曲面连续性、凸度与断面对齐](./zh-CN/surface-blends/SKILL.md)** — 用可编辑的断面连接两条曲面边缘，分别控制两侧连续性。 `BlendSrf`, `Zebra`, `端部影响`, `加入断面`
- **[曲面圆角、边缘控制杆与路径类型](./zh-CN/surface-fillets/SKILL.md)** — 按输入类型选择圆角工具，用半径或路径间距控制过渡。 `FilletSrf`, `VariableFilletSrf`, `FilletEdge`, `滚球`, `路径间距`
- **[可展开曲面摊平与双曲面压平](./zh-CN/surface-flattening/SKILL.md)** — 根据高斯曲率选择摊平方法并控制允许的变形。 `CurvatureAnalysis`, `UnrollSrf`, `Squish`, `SquishBack`, `摊平可展开的曲面`

### 实体建模

- **[曲线直线挤出与区域推拉](./zh-CN/extrude-pushpull/SKILL.md)** — 在独立挤出物件和直接增减面上体积之间选择。 `ExtrudeCrv`, `PushPull`, `挤出`, `延伸`, `实体`
- **[布尔区域、运算顺序与失败诊断](./zh-CN/boolean-solids/SKILL.md)** — 根据保留体积判断联集、差集、交集和布尔运算分割的结果。 `BooleanUnion`, `BooleanIntersection`, `BooleanDifference`, `BooleanSplit`, `Boolean2Objects`
- **[偏移曲面侧壁、薄壳开口与平面加盖](./zh-CN/offset-shell/SKILL.md)** — 从开放表皮生成厚度，或移除指定面形成薄壳。 `OffsetSrf`, `Shell`, `Cap`, `两侧`, `实体`
- **[实体控制点、移动面与线切割深度](./zh-CN/solid-face-editing/SKILL.md)** — 通过边缘端点、整个面或切割轮廓修改多重曲面。 `SolidPtOn`, `MoveFace`, `WireCut`, `打开点`, `将面移动`
- **[沿着曲面流动与变形控制器衰减](./zh-CN/flow-cage/SKILL.md)** — 按曲面坐标映射几何，或通过控制器分配变形。 `FlowAlongSrf`, `Dir`, `CageEdit`, `UDT`, `UV`
- **[外露边缘、非流形接缝与封闭实体修复](./zh-CN/edge-diagnostics/SKILL.md)** — 区分损坏物件和开放边界，按边缘连接的面数选择修复方法。 `Check`, `SelBadObjects`, `SelOpenPolysrf`, `ShowEdges`, `Cap`

### 细分与网格

- **[细分控制网、多管相交与镜面对称](./zh-CN/subd-form/SKILL.md)** — 设置初始拓扑，在编辑光滑极限曲面时保持对称。 `SubDBox`, `SubDDisplayToggle`, `MultiPipe`, `Reflect`, `RemoveSymmetry`
- **[插入边缘、滑动与斜角支撑回路](./zh-CN/subd-edge-loops/SKILL.md)** — 以比例或绝对偏移放置新回路并调整边缘间距。 `InsertEdge`, `Slide`, `Bevel`, `插入边缘`, `滑动`
- **[细分软锐边权重与硬锐边](./zh-CN/subd-creases/SKILL.md)** — 沿边链调整锐度，在软锐边处保留连续过渡。 `Crease`, `RemoveCrease`, `SubDCrease`, `SelSubDEdges`, `ShowEdges`
- **[桥接面带与缝合位置](./zh-CN/subd-bridge-stitch/SKILL.md)** — 为等边数边界增加连接面，或把成对元素移到同一位置。 `Bridge`, `Stitch`, `细分物件`, `边缘循环`, `调整对齐`
- **[转为 NURBS 的面封装与星点连续性](./zh-CN/subd-to-nurbs/SKILL.md)** — 细分转曲面时控制面片数量与星点附近的连续性。 `ToNURBS`, `Zebra`, `细分物件`, `面封装`, `星点`
- **[四边面重构密度、导向曲线与细分输出](./zh-CN/quad-remesh/SKILL.md)** — 转换细分物件前，控制四边面数量分配和边缘走向。 `QuadRemesh`, `导向曲线`, `细分物件`, `对称轴`, `自适应大小`
- **[收缩包裹分辨率、偏移与水密网格](./zh-CN/shrinkwrap-mesh/SKILL.md)** — 把破碎几何包裹为可打印网格，控制细节损失。 `ShrinkWrap`, `ShowEdges`, `QuadRemesh`, `水密网格`, `3D 打印`
- **[网格修复、法线与网格布尔运算](./zh-CN/mesh-repair/SKILL.md)** — 按缺陷类型修复网格，选择输出网格分件的布尔运算。 `MeshRepair`, `MeshBooleanUnion`, `MeshBooleanDifference`, `MeshBooleanIntersection`, `MeshBooleanSplit`
- **[STL、3MF 网格精度与 OBJ 属性](./zh-CN/mesh-export/SKILL.md)** — 设置网格弦高误差，保留打印或多边形编辑需要的属性。 `Export`, `Mesh`, `STL`, `3MF`, `OBJ`

### 显示与渲染

- **[工作视窗显示模式与可见性控制](./zh-CN/display-modes/SKILL.md)** — 在建模、材质与线稿视图之间切换并自定义边缘显示。 `SetDisplayMode`, `著色模式`, `渲染模式`, `极地模式`, `工程图模式`
- **[曲面方向、斑马纹与环境贴图](./zh-CN/surface-reflections/SKILL.md)** — 检查 UV 朝向，从反射条纹判读位置、正切与曲率变化。 `Dir`, `Zebra`, `EMap`, `G0 位置`, `G1 正切`
- **[曲率范围与拔模角度阈值](./zh-CN/curvature-draft/SKILL.md)** — 读取主曲率，并按指定脱模方向判断拔模角正负。 `CurvatureAnalysis`, `DraftAngleAnalysis`, `高斯`, `平均`, `半径`
- **[贴图轴通道、投影控件与 UV 岛](./zh-CN/texture-mapping/SKILL.md)** — 通过投影体放置贴图，或在 UV 空间编辑接缝与贴图岛。 `ApplyPlanarMapping`, `ApplyBoxMapping`, `ApplyCylindricalMapping`, `Unwrap`, `UVEditor`
- **[物理基础材质、环境与渲染](./zh-CN/render-materials/SKILL.md)** — 按图层或物件赋予材质，用环境设置控制反射与照明。 `Materials`, `Environments`, `Render`, `BatchRenderNamedViews`, `物理基础材质`

### 制图与布局

- **[截平面厚度、剖面类型与图纸](./zh-CN/clipping-sections/SKILL.md)** — 按视图和物件限制截断范围，指定剖面样式并生成图纸。 `ClippingPlane`, `ClippingSections`, `Layer`, `ClippingDrawings`, `UpdateClippingDrawings`
- **[建立 2D 图面、线条分类与对位](./zh-CN/make2d-projection/SKILL.md)** — 生成当前视图或四视图矢量线稿，分层管理可见线、隐藏线与正切边缘。 `Make2D`, `Intersect`, `视图`, `第三角 · 美国`, `第一角 · 欧洲`
- **[图纸配置子视图比例、锁定与图层覆盖](./zh-CN/layout-detail-scale/SKILL.md)** — 设置纸上尺寸与模型尺寸的对应关系，逐个子视图控制图层显示。 `Layout`, `Detail`, `Layer`, `子视图`, `缩放比`
- **[注解比例、尺寸标注与打印线宽](./zh-CN/annotation-print/SKILL.md)** — 统一不同比例子视图中的文字大小，预览打印线条。 `DocumentProperties`, `Dim`, `DimAligned`, `PrintDisplay`, `Print`
- **[DWG 与 DXF 导出配置、AI 比例和 SVG 输出](./zh-CN/vector-export/SKILL.md)** — 传递平面 CAD 曲线或定比矢量图，避免重复套用出图比例。 `Make2D`, `Export`, `DWG`, `DXF`, `AI`
- **[3DM 副本与 STEP、IGES 交换](./zh-CN/cad-exchange/SKILL.md)** — 保留原生文件数据，或为 CAD 交换设置单位、修剪信息和配置。 `SaveAs`, `SaveACopy`, `Export`, `StepUnitsAndTolerance`, `3DM`
