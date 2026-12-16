# Rhino 3D 技能索引（简体中文）

结合 NURBS、细分曲面与网格的三维 CAD 软件，支持精确建模、参数化设计、工程制图与数字制造。

## 建模设置

- **[模型单位、绝对公差与角度公差](./units-tolerances/SKILL.md)**
  - 用最小特征尺寸和接缝间隙判断文件公差是否合适。
  - `DocumentProperties` · `Join` · `模型单位` · `绝对公差` · `角度公差`
- **[指令行、别名与跨语言巨集](./command-aliases/SKILL.md)**
  - 用别名调用一串英文指令和选项，让巨集跨语言运行。
  - `别名` · `指令巨集` · `指令行` · `Zoom`
- **[工作视窗目标点、旋转与已命名视图](./viewport-navigation/SKILL.md)**
  - 调整视图旋转中心，用已命名视图恢复摄影机位置。
  - `RotateView` · `Pan` · `Zoom` · `NamedView` · `NamedCPlane` · `平移`
- **[图层层级、物件属性与锁定](./layer-hierarchy/SKILL.md)**
  - 用子图层组织物件，区分父图层控制的状态和本层设置。
  - `Layer` · `NamedSelections` · `图层` · `子图层` · `锁定`
- **[选取过滤器、子物件与已命名选集](./selection-filters/SKILL.md)**
  - 按类型限制点选和框选，跨图层保存并调用选集。
  - `SelectionFilter` · `SelectionFilterNone` · `NamedSelections` · `子物件` · `框选` · `跨选`
- **[工作平面定位与自动对齐](./construction-planes/SKILL.md)**
  - 设定局部 XY 坐标系，控制自动工作平面何时跟随选取。
  - `CPlane` · `AutoAlignCPlane` · `NamedCPlane` · `三点` · `曲面`
- **[持续性、单次性与投影物件锁点](./object-snaps/SKILL.md)**
  - 管理对象捕捉的目标类型，决定锁点是否保留高度。
  - `ShowOsnap` · `ProjectOsnap` · `Osnap` · `物件锁点` · `对象捕捉` · `单次性物件锁点`
- **[智慧轨迹、正交与垂直模式](./tracking-constraints/SKILL.md)**
  - 结合临时轨迹线、角度限制和独立高度指定空间点。
  - `SmartTrack` · `Ortho` · `OrthoAngle` · `智慧轨迹` · `正交` · `垂直模式`
- **[操作轴的变换、挤出与切割控制杆](./gumball-handles/SKILL.md)**
  - 区分轴上的控制杆，在拖动中复制物件或单独定位操作轴。
  - `Gumball` · `GumballRelocate` · `操作轴` · `挤出控制杆` · `切割控制杆` · `可锁点`
- **[图块定义、引例与外部连结](./block-definitions/SKILL.md)**
  - 管理图块共享编辑，指定插入定义的几何储存位置。
  - `Block` · `Insert` · `BlockManager` · `BlockEdit` · `CreateUniqueBlock` · `置入`
- **[Grasshopper 几何引用、预览模式与烘焙](./grasshopper-geometry/SKILL.md)**
  - 区分来自 Rhino 的引用、运算预览和烘焙后的文件物件。
  - `Grasshopper` · `引用` · `预览` · `烘焙`

## 曲线

- **[控制点曲线、内插曲线与阶数](./curve-construction/SKILL.md)**
  - 决定输入点是控制多边形顶点，还是曲线必须通过的位置。
  - `Curve` · `InterpCrv` · `PointsOn` · `控制点` · `内插点`
- **[曲线圆角、双距离斜角与延伸](./curve-corners/SKILL.md)**
  - 选择转角连接形式，并控制原曲线端部的保留方式。
  - `Fillet` · `Chamfer` · `Extend` · `曲线圆角` · `曲线斜角` · `延伸`
- **[偏移转角与曲线布尔区域](./offset-regions/SKILL.md)**
  - 设置偏移转角，从重叠曲线提取封闭边界。
  - `Offset` · `CurveBoolean` · `圆角` · `选择区域` · `结合区域`
- **[重建点数与公差逼近](./curve-rebuild/SKILL.md)**
  - 用均匀或自适应布点平衡控制点数量与偏差。
  - `Rebuild` · `RebuildCrvNonUniform` · `FitCrv` · `重建` · `重新逼近公差`
- **[匹配曲线端点与判读曲率图形](./curve-continuity/SKILL.md)**
  - 设置 G0、G1 或 G2 连续性，以相同缩放比观察接点。
  - `Match` · `CurvatureGraph` · `G0 · 位置` · `G1 · 正切` · `G2 · 曲率`
- **[可调式混接曲线与端部控制杆](./blend-curves/SKILL.md)**
  - 在两端分别指定 G0 至 G4 连续性，插入过渡曲线。
  - `BlendCrv` · `CurvatureGraph` · `正切` · `曲率` · `连续性`
- **[定向投影与沿曲面法线拉回](./project-pull/SKILL.md)**
  - 通过平行投射或局部最近点将曲线放到目标表面。
  - `Project` · `Pull` · `工作平面Z` · `曲面法线`
- **[交线、边框与结构线提取](./surface-curve-extraction/SKILL.md)**
  - 按相交关系、修剪边界、UV 参数或两个视图生成曲线。
  - `Intersect` · `IntersectTwoSets` · `DupEdge` · `DupBorder` · `ExtractIsocurve` · `Crv2View`

## 曲面

- **[边界建面与轮廓旋转成形](./boundary-surfaces/SKILL.md)**
  - 根据平面边界、空间边缘或旋转轴选择建面方法。
  - `PlanarSrf` · `EdgeSrf` · `Revolve` · `RailRevolve` · `平面曲线` · `边缘曲线`
- **[放样接缝、型式与断面逼近](./loft-seams/SKILL.md)**
  - 对齐断面方向，控制放样曲面的插值与控制点结构。
  - `Loft` · `放样` · `接缝` · `重建点数` · `重新逼近公差`
- **[扫掠方向、双轨缩放与控制断面](./sweep-rails/SKILL.md)**
  - 按路径约束选择扫掠方式，控制断面转动和高度变化。
  - `Sweep1` · `Sweep2` · `NetworkSrf` · `单轨扫掠` · `双轨扫掠` · `网线`
- **[网线公差与嵌面拟合](./network-patch/SKILL.md)**
  - 对有序双向网线或散布的曲线与点进行曲面拟合。
  - `NetworkSrf` · `Patch` · `网线` · `嵌面` · `硬度` · `公差`
- **[修剪边界、底层曲面与合并](./trimmed-surfaces/SKILL.md)**
  - 区分删除可见区域、缩小底层曲面与合并曲面。
  - `Trim` · `Split` · `Untrim` · `ShrinkTrimmedSrf` · `MergeSrf` · `修剪`
- **[曲面匹配的边缘对应与 G2 连续性](./surface-matching/SKILL.md)**
  - 调整未修剪边缘的衔接方式，维持另一端并控制结构线走向。
  - `MatchSrf` · `Zebra` · `CurvatureGraph` · `G2` · `连续性` · `结构线`
- **[混接曲面连续性、凸度与断面对齐](./surface-blends/SKILL.md)**
  - 用可编辑的断面连接两条曲面边缘，分别控制两侧连续性。
  - `BlendSrf` · `Zebra` · `端部影响` · `加入断面`
- **[曲面圆角、边缘控制杆与路径类型](./surface-fillets/SKILL.md)**
  - 按输入类型选择圆角工具，用半径或路径间距控制过渡。
  - `FilletSrf` · `VariableFilletSrf` · `FilletEdge` · `滚球` · `路径间距` · `新增控制杆`
- **[可展开曲面摊平与双曲面压平](./surface-flattening/SKILL.md)**
  - 根据高斯曲率选择摊平方法并控制允许的变形。
  - `CurvatureAnalysis` · `UnrollSrf` · `Squish` · `SquishBack` · `摊平可展开的曲面` · `压平双曲面`

## 实体建模

- **[曲线直线挤出与区域推拉](./extrude-pushpull/SKILL.md)**
  - 在独立挤出物件和直接增减面上体积之间选择。
  - `ExtrudeCrv` · `PushPull` · `挤出` · `延伸` · `实体`
- **[布尔区域、运算顺序与失败诊断](./boolean-solids/SKILL.md)**
  - 根据保留体积判断联集、差集、交集和布尔运算分割的结果。
  - `BooleanUnion` · `BooleanIntersection` · `BooleanDifference` · `BooleanSplit` · `Boolean2Objects` · `Intersect`
- **[偏移曲面侧壁、薄壳开口与平面加盖](./offset-shell/SKILL.md)**
  - 从开放表皮生成厚度，或移除指定面形成薄壳。
  - `OffsetSrf` · `Shell` · `Cap` · `两侧` · `实体` · `薄壳`
- **[实体控制点、移动面与线切割深度](./solid-face-editing/SKILL.md)**
  - 通过边缘端点、整个面或切割轮廓修改多重曲面。
  - `SolidPtOn` · `MoveFace` · `WireCut` · `打开点` · `将面移动` · `线切割`
- **[沿着曲面流动与变形控制器衰减](./flow-cage/SKILL.md)**
  - 按曲面坐标映射几何，或通过控制器分配变形。
  - `FlowAlongSrf` · `Dir` · `CageEdit` · `UDT` · `UV` · `变形`
- **[外露边缘、非流形接缝与封闭实体修复](./edge-diagnostics/SKILL.md)**
  - 区分损坏物件和开放边界，按边缘连接的面数选择修复方法。
  - `Check` · `SelBadObjects` · `SelOpenPolysrf` · `ShowEdges` · `Cap` · `Join`

## 细分与网格

- **[细分控制网、多管相交与镜面对称](./subd-form/SKILL.md)**
  - 设置初始拓扑，在编辑光滑极限曲面时保持对称。
  - `SubDBox` · `SubDDisplayToggle` · `MultiPipe` · `Reflect` · `RemoveSymmetry` · `平坦`
- **[插入边缘、滑动与斜角支撑回路](./subd-edge-loops/SKILL.md)**
  - 以比例或绝对偏移放置新回路并调整边缘间距。
  - `InsertEdge` · `Slide` · `Bevel` · `插入边缘` · `滑动` · `斜角`
- **[细分软锐边权重与硬锐边](./subd-creases/SKILL.md)**
  - 沿边链调整锐度，在软锐边处保留连续过渡。
  - `Crease` · `RemoveCrease` · `SubDCrease` · `SelSubDEdges` · `ShowEdges` · `细分物件`
- **[桥接面带与缝合位置](./subd-bridge-stitch/SKILL.md)**
  - 为等边数边界增加连接面，或把成对元素移到同一位置。
  - `Bridge` · `Stitch` · `细分物件` · `边缘循环` · `调整对齐`
- **[转为 NURBS 的面封装与星点连续性](./subd-to-nurbs/SKILL.md)**
  - 细分转曲面时控制面片数量与星点附近的连续性。
  - `ToNURBS` · `Zebra` · `细分物件` · `面封装` · `星点`
- **[四边面重构密度、导向曲线与细分输出](./quad-remesh/SKILL.md)**
  - 转换细分物件前，控制四边面数量分配和边缘走向。
  - `QuadRemesh` · `导向曲线` · `细分物件` · `对称轴` · `自适应大小`
- **[收缩包裹分辨率、偏移与水密网格](./shrinkwrap-mesh/SKILL.md)**
  - 把破碎几何包裹为可打印网格，控制细节损失。
  - `ShrinkWrap` · `ShowEdges` · `QuadRemesh` · `水密网格` · `3D 打印`
- **[网格修复、法线与网格布尔运算](./mesh-repair/SKILL.md)**
  - 按缺陷类型修复网格，选择输出网格分件的布尔运算。
  - `MeshRepair` · `MeshBooleanUnion` · `MeshBooleanDifference` · `MeshBooleanIntersection` · `MeshBooleanSplit` · `ShowEdges`
- **[STL、3MF 网格精度与 OBJ 属性](./mesh-export/SKILL.md)**
  - 设置网格弦高误差，保留打印或多边形编辑需要的属性。
  - `Export` · `Mesh` · `STL` · `3MF` · `OBJ` · `网格精度`

## 显示与渲染

- **[工作视窗显示模式与可见性控制](./display-modes/SKILL.md)**
  - 在建模、材质与线稿视图之间切换并自定义边缘显示。
  - `SetDisplayMode` · `著色模式` · `渲染模式` · `极地模式` · `工程图模式` · `单色模式`
- **[曲面方向、斑马纹与环境贴图](./surface-reflections/SKILL.md)**
  - 检查 UV 朝向，从反射条纹判读位置、正切与曲率变化。
  - `Dir` · `Zebra` · `EMap` · `G0 位置` · `G1 正切` · `G2 曲率`
- **[曲率范围与拔模角度阈值](./curvature-draft/SKILL.md)**
  - 读取主曲率，并按指定脱模方向判断拔模角正负。
  - `CurvatureAnalysis` · `DraftAngleAnalysis` · `高斯` · `平均` · `半径`
- **[贴图轴通道、投影控件与 UV 岛](./texture-mapping/SKILL.md)**
  - 通过投影体放置贴图，或在 UV 空间编辑接缝与贴图岛。
  - `ApplyPlanarMapping` · `ApplyBoxMapping` · `ApplyCylindricalMapping` · `Unwrap` · `UVEditor` · `贴图轴`
- **[物理基础材质、环境与渲染](./render-materials/SKILL.md)**
  - 按图层或物件赋予材质，用环境设置控制反射与照明。
  - `Materials` · `Environments` · `Render` · `BatchRenderNamedViews` · `物理基础材质` · `粗糙度`

## 制图与布局

- **[截平面厚度、剖面类型与图纸](./clipping-sections/SKILL.md)**
  - 按视图和物件限制截断范围，指定剖面样式并生成图纸。
  - `ClippingPlane` · `ClippingSections` · `Layer` · `ClippingDrawings` · `UpdateClippingDrawings` · `剖面类型`
- **[建立 2D 图面、线条分类与对位](./make2d-projection/SKILL.md)**
  - 生成当前视图或四视图矢量线稿，分层管理可见线、隐藏线与正切边缘。
  - `Make2D` · `Intersect` · `视图` · `第三角 · 美国` · `第一角 · 欧洲`
- **[图纸配置子视图比例、锁定与图层覆盖](./layout-detail-scale/SKILL.md)**
  - 设置纸上尺寸与模型尺寸的对应关系，逐个子视图控制图层显示。
  - `Layout` · `Detail` · `Layer` · `子视图` · `缩放比` · `锁定`
- **[注解比例、尺寸标注与打印线宽](./annotation-print/SKILL.md)**
  - 统一不同比例子视图中的文字大小，预览打印线条。
  - `DocumentProperties` · `Dim` · `DimAligned` · `PrintDisplay` · `Print` · `注解样式`
- **[DWG 与 DXF 导出配置、AI 比例和 SVG 输出](./vector-export/SKILL.md)**
  - 传递平面 CAD 曲线或定比矢量图，避免重复套用出图比例。
  - `Make2D` · `Export` · `DWG` · `DXF` · `AI` · `SVG`
- **[3DM 副本与 STEP、IGES 交换](./cad-exchange/SKILL.md)**
  - 保留原生文件数据，或为 CAD 交换设置单位、修剪信息和配置。
  - `SaveAs` · `SaveACopy` · `Export` · `StepUnitsAndTolerance` · `3DM` · `STEP`
