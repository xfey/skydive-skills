# QGIS — Skills Index

Open-source desktop GIS for editing spatial data, analyzing vector and raster layers and publishing maps.

开源桌面地理信息系统，支持空间数据编辑、矢量与栅格分析、地图制图和出版。

- **Category**: `data`
- **Languages**: `en`, `zh-CN`
- **Skills**: 68

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Projects & Layers

- **[Browser favorites and relative project paths](./en/project-paths/SKILL.md)** — Control how a saved project finds file layers when folders move or a project is saved elsewhere. `Favorites`, `Relative`, `Absolute`, `Browser`, `Add to Favorites`
- **[Vector, raster and GeoPackage sources in Data Source Manager](./en/data-source-manager/SKILL.md)** — Choose a provider, open file sublayers and reuse database connections in Browser. `Vector`, `Raster`, `GeoPackage`, `Data Source Manager`, `File`
- **[Delimited text geometry from XY columns or WKT](./en/delimited-text/SKILL.md)** — Parse CSV fields, set coordinate order and distinguish a live text source from an editable copy. `Point coordinates`, `WKT`, `Attribute table`, `Add Delimited Text Layer`, `Detect field types`
- **[XYZ tiles, WMS images and WFS features](./en/web-map-services/SKILL.md)** — Choose a web layer by request type, available geometry and server limits. `XYZ`, `WMS`, `WFS`, `Browser`, `New Connection`
- **[Project CRS, layer CRS and reprojection](./en/crs-assignment/SKILL.md)** — Distinguish on-the-fly display, reinterpretation of source coordinates and a transformed output layer. `Project CRS`, `Set CRS of Layer(s)`, `Reproject layer`, `CRS`, `Set Project CRS from Layer`
- **[Datum transformations and coordinate operation grids](./en/datum-transformations/SKILL.md)** — Choose a transformation by source, destination, coverage, accuracy and local grid availability. `Area of use`, `Grid correction`, `Coordinate operation`, `Transformations`, `CRS and Transforms`
- **[Layer order, visibility and mutually exclusive groups](./en/layer-order-groups/SKILL.md)** — Separate legend organization from draw order and restrict a group to one visible child. `Layers`, `Mutually Exclusive Group`, `Layer Order`, `Add Group`, `Control rendering order`
- **[Map navigation, selection extents and spatial bookmarks](./en/navigation-bookmarks/SKILL.md)** — Recover a previous map extent and store reusable views in a project or user profile. `Canvas`, `Selection`, `Spatial bookmark`, `Space`, `Zoom to Selection`
- **[Locator prefixes and custom keyboard shortcuts](./en/locator-shortcuts/SKILL.md)** — Scope a search to commands, layers or algorithms and bind a shortcut to a recurring action. `Locator`, `Keyboard Shortcuts`, `Actions`, `Processing Algorithms`
- **[Identify Features across overlapping layers](./en/identify-features/SKILL.md)** — Choose which layers answer a map click and read derived geometry values alongside stored attributes. `Current Layer`, `Stop at first`, `Top Down`, `Identify Features`, `Identify Results`
- **[Ellipsoidal measurements and planar geometry expressions](./en/measurements/SKILL.md)** — Choose the measurement surface and units for interactive tools, areas and lengths. `$area`, `area($geometry)`, `length($geometry)`, `Measurements`, `Ellipsoid`
- **[Map themes and synchronized map views](./en/map-themes/SKILL.md)** — Reuse named layer styles and compare themes at linked centers or scales. `Map theme`, `Main map`, `New Map View`, `Layers`, `Styles`

### Attributes

- **[Attribute table filters, form view and multi-edit](./en/attribute-table/SKILL.md)** — Switch row scope and update several attributes across selected features in one form. `Table view`, `Form view`, `Multi-edit`, `Advanced Filter (Expression)`, `Show All Features`
- **[Provider filters, table filters and temporary selections](./en/filters-selection/SKILL.md)** — Limit the records exposed by a layer or narrow only the rows shown or selected for an operation. `Provider Feature Filter`, `Table filter`, `Selection`, `Query Builder`
- **[Expression values, NULL handling and aggregate scope](./en/expression-context/SKILL.md)** — Read fields, distinguish strings from variables and evaluate a spatial aggregate in the correct feature context. `Outer feature`, `Filter`, `Aggregate`, `Select Features by Expression`, `Fields and Values`
- **[Select by expression and spatial predicate](./en/expression-spatial-selection/SKILL.md)** — Combine attribute tests with location checks using replacement, addition, removal or intersection of selections. `Select Features by Expression`, `Select by location`, `Within`, `Intersect`, `Touch`
- **[Field Calculator updates and virtual fields](./en/field-calculator/SKILL.md)** — Choose a stored result or a recalculated expression and control which rows receive values. `Update existing field`, `Create a new field`, `Virtual field`, `Field Calculator`, `Only update selected features`
- **[Attribute form widgets, defaults and constraints](./en/attribute-forms/SKILL.md)** — Control stored values, initial expressions and validation during feature entry. `Widget`, `Value Relation`, `Constraints`, `Attributes Form`, `Drag and Drop Designer`
- **[Attribute joins, calculated copies and one-to-many relations](./en/joins-relations/SKILL.md)** — Expose a single lookup value or show every related child record through a parent form. `Joins`, `Field Calculator`, `Relations`, `Foreign key`, `Join field`
- **[Virtual layers with SQLite and SpatiaLite queries](./en/virtual-layers/SKILL.md)** — Expose a live SQL result with a stable feature ID, geometry column and CRS. `SQLite`, `SpatiaLite`, `Virtual Layer`, `Query`, `Embedded layers`
- **[Refactor Fields mapping and type conversion](./en/refactor-fields/SKILL.md)** — Rebuild field order, names and types while converting values into a separate output. `Refactor fields`, `Source expression`, `Field mapping`, `Type conversion`

### Digitizing

- **[GeoPackage tables and temporary scratch layers](./en/scratch-geopackage/SKILL.md)** — Define a geometry and field schema, then choose disk storage or an in-memory working layer. `Scratch layer`, `Fields`, `GeoPackage`, `New GeoPackage Layer`, `Geometry type`
- **[Feature capture with straight, streamed and curved segments](./en/feature-capture/SKILL.md)** — Switch drawing methods within one sketch and distinguish finishing a feature from saving layer edits. `Digitize with Segment`, `Stream Digitizing`, `Digitize with Curve`, `Toggle Editing`, `Add Point Feature`
- **[Advanced Digitizing distance and angle locks](./en/advanced-digitizing/SKILL.md)** — Constrain a new segment with distance, direction, parallel or perpendicular construction. `Advanced Digitizing`, `Distance`, `Angle`, `Perpendicular`, `Parallel`
- **[Snapping tolerance, tracing and overlap control](./en/snapping-tracing/SKILL.md)** — Route a sketch along existing edges and constrain new polygons against neighboring features. `Snapping`, `Vertex`, `Segment`, `Area`, `Tracing`
- **[Vertex Tool scope, shared vertices and edit buffers](./en/vertex-editing/SKILL.md)** — Move, insert or remove vertices while keeping coincident boundaries connected. `Move`, `Insert`, `Topological Editing`, `Toggle Editing`, `Vertex Tool`
- **[Reshape, interior rings and parallel offsets](./en/reshape-rings-offset/SKILL.md)** — Replace part of a boundary, carve a hole or produce a parallel line copy. `Reshape Features`, `Add Ring`, `Offset Curve`, `Fill Ring`, `Delete Ring`
- **[Split Features, Split Parts and merge attributes](./en/split-merge/SKILL.md)** — Control whether a cut creates records or multipart geometry and resolve attributes when merging. `Split Features`, `Split Parts`, `Merge Selected Features`, `Toggle Editing`, `Edit Geometry`
- **[Topology Checker rules and geometry repair](./en/topology-repair/SKILL.md)** — Distinguish gaps between features from invalid rings and choose a repair method. `Topology Checker`, `Check validity`, `Fix geometries`, `Overlap`, `Gaps`
- **[Save Features As and package GeoPackage layers](./en/vector-export/SKILL.md)** — Export a layer subset with a new schema or package several vector layers and styles together. `Selection`, `Save Features As`, `Package layers`, `Layer name`, `Save Selected Features As`

### Symbology & Labels

- **[Categorized and graduated styles in Layer Styling](./en/categorized-graduated/SKILL.md)** — Classify discrete keys or numeric ranges and compare equal interval, quantile and Jenks breaks. `Categorized`, `Graduated`, `Equal Interval`, `Quantile`, `Jenks`
- **[Rule-based symbols, nested filters and scale visibility](./en/rule-rendering/SKILL.md)** — Layer multiple symbol rules and distinguish rule scale ranges from layer visibility limits. `Rule-based`, `ELSE`, `Scale Dependent Visibility`, `Filter`
- **[Symbol levels and feature rendering order](./en/symbol-levels/SKILL.md)** — Draw line casings in passes and sort overlapping features by attribute or expression. `Symbol Levels`, `Feature rendering order`, `Simple Line`, `Layer Rendering`
- **[Data defined overrides for size, color and rotation](./en/data-defined-overrides/SKILL.md)** — Map a property to a field or expression and scale symbol sizes over a bounded range. `Data defined override`, `Assistant`, `Size`, `scale_linear`, `Rotation`
- **[Geometry Generator symbol layers](./en/geometry-generator/SKILL.md)** — Draw derived points, boundaries and buffers inside a symbol without creating features. `Point on surface`, `Rings`, `Buffer polygon`, `Geometry Generator`, `Point / MultiPoint`
- **[Layer blending, feature blending and draw effects](./en/blending-effects/SKILL.md)** — Choose where colors combine and control the order of shadows, glows and source drawing. `Feature`, `Layer`, `Draw Effects`, `Layer Rendering`, `Multiply`
- **[Named layer styles, QML files and style transfer](./en/style-transfer/SKILL.md)** — Copy specific style categories and store reusable layer configurations outside the project. `Layer styles`, `QML`, `Copy Style`, `Style Manager`
- **[Rule-based labeling and placement candidates](./en/label-rules-placement/SKILL.md)** — Set distinct text, scale ranges and placement priorities for points, lines and polygons. `Rule-based Labeling`, `Placement`, `Around Point`, `Curved`, `Priority`
- **[Move, rotate and pin labels with auxiliary storage](./en/label-positioning/SKILL.md)** — Store manual label positions per feature, release pinned labels and reset individual overrides. `Move Label`, `Rotate Label`, `Pin`, `Auxiliary Storage`
- **[Text buffers, selective masks and label callouts](./en/label-masks-callouts/SKILL.md)** — Separate text from underlying symbols by painting a halo, suppressing chosen strokes or moving the label. `Buffer`, `Mask`, `Callouts`, `Draw text buffer`, `Enable mask`

### Vector Processing

- **[Processing Toolbox outputs, in-place edits and history](./en/processing-toolbox/SKILL.md)** — Choose a new dataset or an edit to the active layer and recover parameters from history. `New output`, `Edit Features In-Place`, `History`, `Selected features only`
- **[Buffer distance, end caps and dissolve groups](./en/buffer-dissolve/SKILL.md)** — Construct offsets in layer units and remove internal boundaries globally or by key. `Buffer`, `Separate outputs`, `Dissolve`, `Segments`, `Join style`
- **[Clip, Intersection, Difference and Union](./en/vector-overlay/SKILL.md)** — Choose a vector overlay by retained area, boundary splits and output attribute columns. `Clip`, `Intersection`, `Difference`, `Union`, `Dissolve`
- **[Spatial joins, summary rows and spatial indexes](./en/spatial-joins/SKILL.md)** — Control match cardinality, aggregation and unmatched records in Join attributes by location. `One-to-one`, `One-to-many`, `Summary`, `Create spatial index`, `Join attributes by location`
- **[Statistics by categories and geometry aggregation](./en/grouped-statistics/SKILL.md)** — Produce a grouped statistics table or build features with expressions for every output field. `Input rows`, `Statistics by categories`, `Aggregate`, `Field(s) with categories`, `Dissolve`
- **[Shortest paths and service areas on line networks](./en/network-analysis/SKILL.md)** — Route by length or time and limit reachability using directional edges and travel costs. `Shortest path`, `Fastest`, `Service area`, `Topology tolerance`, `Direction field`
- **[Batch processing rows and automatic output names](./en/batch-processing/SKILL.md)** — Fill parameter columns, derive unique output paths and reload saved batch settings. `Inputs`, `Fill Down`, `Outputs`, `Execute as Batch Process`, `Autofill settings`
- **[Model Designer inputs, dependencies and outputs](./en/model-designer/SKILL.md)** — Connect Processing algorithms into a reusable graph with exposed parameters and named outputs. `Model Designer`, `Model Input`, `Dependencies`, `Model Output`, `model3`

### Raster Analysis

- **[Georeferencer control points, transformations and residuals](./en/georeferencer/SKILL.md)** — Pair image pixels with map coordinates and fit a transformation to scanned map distortion. `Georeferencer`, `GCP`, `Helmert`, `Polynomial`, `Thin Plate Spline`
- **[Warp reprojection and resampling kernels](./en/raster-warp/SKILL.md)** — Set the target grid and choose nearest, bilinear or cubic sampling for the band semantics. `Nearest Neighbour`, `Bilinear`, `Cubic`, `Raster projections`, `Warp (reproject)`
- **[Virtual raster mosaics, band stacks and Merge](./en/raster-mosaics/SKILL.md)** — Combine tiles through a VRT descriptor or write pixel values into a standalone raster. `VRT`, `Build virtual raster`, `Merge`, `Mosaic`, `Band stack`
- **[Clip raster by extent or by polygon mask](./en/raster-clipping/SKILL.md)** — Choose a rectangular pixel window or preserve a polygon outline using NoData or an alpha band. `Input raster`, `Clip by extent`, `Mask layer`, `Clip raster by extent`, `Clip raster by mask layer`
- **[Raster color ramps, RGB bands and contrast limits](./en/raster-renderers/SKILL.md)** — Map one band to colors, assemble an RGB composite or shade a DEM without changing cell values. `Singleband pseudocolor`, `Multiband color`, `Contrast enhancement`, `Hillshade`
- **[Raster Calculator bands, masks and output grids](./en/raster-calculator/SKILL.md)** — Evaluate band arithmetic on a defined extent and choose a disk or on-the-fly result. `Raster Calculator`, `Raster Bands`, `Mask`, `Resolution`, `NoData`
- **[Zonal statistics and point sampling of rasters](./en/zonal-sampling/SKILL.md)** — Attach band summaries to polygons or extract individual pixel values at point locations. `Zonal statistics`, `Sample raster values`, `Zonal histogram`
- **[IDW and TIN interpolation from elevation samples](./en/surface-interpolation/SKILL.md)** — Build a continuous grid with distance weighting or triangle facets and specify cell size. `IDW`, `TIN`, `Interpolation`, `Pixel size`, `Break lines`
- **[DEM hillshade, slope, aspect and contour intervals](./en/terrain-derivatives/SKILL.md)** — Select a terrain derivative and reconcile horizontal, vertical and angle units. `Slope`, `Aspect`, `Contour`, `Raster analysis`, `Hillshade`

### 3D & Temporal

- **[Elevation profiles, capture tolerance and exports](./en/elevation-profile/SKILL.md)** — Sample heights along a path and choose map coordinates or profile coordinates for export. `Capture curve`, `Profile`, `Export`, `Elevation`, `Elevation Profile`
- **[3D map terrain and vector extrusion](./en/terrain-3d/SKILL.md)** — Render a raster DEM as terrain and control how extruded polygon bases attach to it. `DEM`, `Altitude clamping`, `Extrusion`, `New 3D Map View`, `Terrain`
- **[Mesh scalar groups, vector arrows and time steps](./en/mesh-datasets/SKILL.md)** — Select mesh datasets for color and direction and synchronize them to a time window. `Scalar`, `Vectors`, `Temporal Controller`, `Add Mesh Layer`, `Datasets`
- **[Point cloud classification, density and triangulation](./en/point-cloud-rendering/SKILL.md)** — Render point attributes or a triangulated surface and balance screen error against point density. `Classification`, `Maximum error`, `Triangulation`, `Add Point Cloud Layer`, `RGB`
- **[Temporal Controller intervals and animation export](./en/temporal-controller/SKILL.md)** — Map feature timestamps to frame windows and export an ordered image sequence. `Fixed range`, `Animated`, `Cumulative range`, `Temporal`, `Dynamic Temporal Control`

### Print Layouts

- **[Print layout map extents, locked layers and styles](./en/layout-map/SKILL.md)** — Set a map item’s extent and control which parts of the project layer state it follows. `Map extent`, `Lock layers`, `Lock styles for layers`, `New Print Layout`, `Add Map`
- **[Layout legend filtering, coordinate grids and frames](./en/layout-legend-grid/SKILL.md)** — Choose which symbols enter the legend and annotate a map border in a chosen grid CRS. `Legend`, `Auto update`, `Grids`, `Frame`, `Draw Coordinates`
- **[Scale bar segments and north arrow alignment](./en/layout-map-furniture/SKILL.md)** — Link distance and direction indicators to the intended map item and account for rotation. `Map rotation`, `Scale Bar`, `North Arrow`, `Add Scale Bar`, `Map`
- **[Atlas generation, map control and filename expressions](./en/layout-atlas/SKILL.md)** — Iterate coverage features, adjust each map extent and derive page labels and export names. `Coverage layer`, `Controlled by Atlas`, `Export Atlas`, `Atlas`, `Generate an atlas`
- **[Report Organizer sections and nested field groups](./en/report-sections/SKILL.md)** — Combine static layouts with repeated feature layouts and group-level headers and footers. `Static layout`, `Field group`, `Body layouts`, `New Report`, `Report Organizer`
- **[Layout export to GeoPDF, SVG and high-resolution PNG](./en/layout-export/SKILL.md)** — Preserve georeferencing, prepare editable vector groups or calculate pixel dimensions from page size. `GeoPDF`, `SVG`, `PNG`, `Resolution`, `World file`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 工程与图层

- **[浏览器收藏夹与工程相对路径](./zh-CN/project-paths/SKILL.md)** — 控制移动文件夹或另存工程后定位文件图层的方式。 `收藏夹`, `相对`, `绝对`, `浏览器`, `添加到收藏夹`
- **[数据源管理器中的矢量、栅格与地理包](./zh-CN/data-source-manager/SKILL.md)** — 选择提供程序，加载文件子图层并在浏览器中复用数据库连接。 `矢量`, `栅格`, `地理包`, `数据源管理器`, `文件`
- **[从分隔文本的 XY 列或 WKT 创建几何](./zh-CN/delimited-text/SKILL.md)** — 解析 CSV 字段，指定坐标顺序，区分文本源和可编辑副本。 `点坐标`, `熟知文本`, `属性表`, `添加分隔文本图层`, `检测字段类型`
- **[XYZ 切片、WMS 图像与 WFS 要素](./zh-CN/web-map-services/SKILL.md)** — 根据请求方式、几何需求和服务限制选择网络图层。 `XYZ 切片`, `WMS`, `WFS`, `浏览器`, `新建连接`
- **[工程 CRS、图层 CRS 与重投影](./zh-CN/crs-assignment/SKILL.md)** — 区分动态投影显示、重新解释源坐标和生成坐标转换后的图层。 `工程 CRS`, `设置图层CRS`, `重投影图层`, `CRS`, `根据图层设置工程CRS`
- **[基准面变换与坐标运算格网](./zh-CN/datum-transformations/SKILL.md)** — 根据源和目标坐标系、覆盖范围、精度与本地格网选择变换。 `适用区域`, `格网改正`, `坐标运算`, `变换`, `CRS和转换`
- **[图层顺序、可见性与互斥组](./zh-CN/layer-order-groups/SKILL.md)** — 分开管理图例结构与绘制顺序，并限制组内同时可见的子项数。 `图层`, `互斥组`, `图层顺序`, `添加组`, `控制渲染顺序`
- **[地图导航、选中范围与空间书签](./zh-CN/navigation-bookmarks/SKILL.md)** — 恢复先前的地图范围，将常用范围存进工程或用户配置。 `画布`, `选中要素`, `空间书签`, `空格`, `缩放到选中要素的范围`
- **[搜索栏前缀与自定义键盘快捷键](./zh-CN/locator-shortcuts/SKILL.md)** — 用前缀限定命令、图层或算法搜索范围，给常用操作分配快捷键。 `搜索`, `键盘快捷键`, `操作`, `处理算法`
- **[跨重叠图层识别要素](./zh-CN/identify-features/SKILL.md)** — 选择响应地图点击的图层，对照几何派生值与存储属性。 `当前图层`, `至第一个停止`, `从上往下`, `识别要素`, `识别结果`
- **[椭球测量与平面几何表达式](./zh-CN/measurements/SKILL.md)** — 为交互测量、面积和长度计算选择测量面及单位。 `$area`, `area($geometry)`, `length($geometry)`, `测量`, `椭球`
- **[地图主题与同步地图视图](./zh-CN/map-themes/SKILL.md)** — 复用命名样式，在中心或比例尺联动的地图视图中比较主题。 `地图主题`, `主地图`, `新建地图视图`, `图层`, `样式`

### 属性表

- **[属性表过滤、表单视图与多编辑](./zh-CN/attribute-table/SKILL.md)** — 切换行范围，用一张表单批量更新所选要素的多个属性。 `表视图`, `表单视图`, `多编辑`, `高级过滤（表达式）`, `显示所有要素`
- **[提供程序过滤、属性表过滤与临时选择](./zh-CN/filters-selection/SKILL.md)** — 限定图层对外提供的记录，或只缩小表中显示和操作的行集。 `提供程序的要素过滤`, `表格过滤`, `选择集`, `查询构建器`
- **[表达式取值、空值处理与聚合范围](./zh-CN/expression-context/SKILL.md)** — 读取字段，区分字符串与变量，在正确的要素上下文中计算空间聚合。 `外层要素`, `过滤`, `聚合`, `按表达式选择要素`, `字段和值`
- **[按表达式与空间谓词选择要素](./zh-CN/expression-spatial-selection/SKILL.md)** — 按属性和位置筛选，通过替换、添加、移除或取交集组合选集。 `按表达式选择要素`, `按位置选择`, `内含于`, `相交`, `接触`
- **[字段计算器更新与虚拟字段](./zh-CN/field-calculator/SKILL.md)** — 选择写入固定结果或保留动态表达式，并控制赋值行范围。 `更新现有字段`, `新建字段`, `虚拟字段`, `字段计算器`, `仅更新选中的要素`
- **[属性表单控件、默认值与约束](./zh-CN/attribute-forms/SKILL.md)** — 配置录入时的存储值、初值表达式与校验方式。 `控件`, `值关系`, `限制`, `属性表单`, `拖放式设计器`
- **[属性连接、计算副本与一对多关系](./zh-CN/joins-relations/SKILL.md)** — 引用单条查找值，或在父表单中显示所有关联的子记录。 `连接`, `字段计算器`, `关系`, `外键`, `连接字段`
- **[使用 SQLite 与 SpatiaLite 查询虚拟图层](./zh-CN/virtual-layers/SKILL.md)** — 通过 SQL 构建动态查询层，指定稳定要素 ID、几何列与 CRS。 `SQLite`, `SpatiaLite`, `虚拟图层`, `查询`, `嵌入式图层`
- **[重构字段的映射与类型转换](./zh-CN/refactor-fields/SKILL.md)** — 在独立输出中重排、重命名字段，转换类型与数值。 `重构字段`, `源表达式`, `字段映射`, `类型转换`

### 数字化

- **[地理包表与临时图层](./zh-CN/scratch-geopackage/SKILL.md)** — 定义几何与字段结构，选择磁盘存储或内存临时图层。 `临时图层`, `字段`, `地理包`, `新建地理包图层`, `几何图形类型`
- **[用直线、流数字化与曲线采集要素](./zh-CN/feature-capture/SKILL.md)** — 在同一草图中切换绘制方式，区分完成单个要素和保存图层编辑。 `线段数字化`, `流数字化`, `曲线数字化`, `切换编辑模式`, `添加点要素`
- **[高级数字化的距离与角度锁定](./zh-CN/advanced-digitizing/SKILL.md)** — 按距离、方向、平行或垂直条件约束新线段。 `高级数字化`, `距离`, `角度`, `垂直`, `平行`
- **[捕捉容差、追踪与重叠控制](./zh-CN/snapping-tracing/SKILL.md)** — 沿现有边线追踪草图，并用相邻要素限制新多边形范围。 `捕捉`, `顶点`, `线段`, `多边形`, `追踪`
- **[顶点工具范围、共享顶点与编辑缓冲区](./zh-CN/vertex-editing/SKILL.md)** — 移动、插入或删除顶点，并保持重合边界相连。 `移动`, `插入`, `拓扑编辑`, `切换编辑模式`, `顶点工具 (当前图层)`
- **[重塑要素、内环与平行偏移](./zh-CN/reshape-rings-offset/SKILL.md)** — 替换部分边界，挖出内孔，或生成平行线副本。 `重塑要素`, `添加环`, `偏移曲线`, `填充环`, `删除环`
- **[分割要素、分割部件与合并属性](./zh-CN/split-merge/SKILL.md)** — 控制切割后生成记录还是多部件几何，并在合并时处理属性。 `分割要素`, `分割部件`, `合并所选要素`, `切换编辑模式`, `编辑几何图形`
- **[拓扑检查器规则与几何修正](./zh-CN/topology-repair/SKILL.md)** — 区分要素间空隙与无效环，并选择几何修正方式。 `拓扑检查器`, `检查有效性`, `修正几何图形`, `重叠`, `空隙`
- **[要素另存为与地理包图层打包](./zh-CN/vector-export/SKILL.md)** — 导出单层子集并调整结构，或把多个矢量层及样式打包保存。 `选择集`, `要素另存为`, `打包图层`, `图层名`, `选中的要素另存为`

### 符号与标注

- **[图层样式中的分类与渐进渲染](./zh-CN/categorized-graduated/SKILL.md)** — 按离散键或数值区间分类，比较等间距、分位数与自然间断点。 `分类`, `渐进`, `等间距`, `分位数`, `自然间断点`
- **[基于规则的符号、嵌套过滤与比例可见性](./zh-CN/rule-rendering/SKILL.md)** — 叠加多条符号规则，区分规则比例范围和整个图层的可见范围。 `基于规则`, `ELSE`, `依赖可见比例`, `过滤`
- **[符号层级与要素渲染顺序](./zh-CN/symbol-levels/SKILL.md)** — 分轮绘制线条外框，并按属性或表达式控制重叠要素的先后次序。 `符号层级`, `要素渲染顺序`, `简单线`, `图层渲染`
- **[大小、颜色与旋转的数据定义重设](./zh-CN/data-defined-overrides/SKILL.md)** — 用字段或表达式控制属性，并把符号大小映射到限定区间。 `数据定义重设`, `助理`, `大小`, `scale_linear`, `旋转`
- **[几何图形生成器符号图层](./zh-CN/geometry-generator/SKILL.md)** — 在符号内绘制派生点、边界与缓冲区，保留原始要素。 `面内点`, `环线`, `缓冲面`, `符号图层类型`, `几何图形生成器`
- **[图层混合、要素混合与绘制效果](./zh-CN/blending-effects/SKILL.md)** — 选择颜色合成的位置，控制阴影、发光和原图的绘制次序。 `要素`, `图层`, `绘制效果`, `图层渲染`, `正片叠底`
- **[命名图层样式、QML 文件与样式传递](./zh-CN/style-transfer/SKILL.md)** — 复制指定样式类别，将可复用图层配置保存到工程外。 `图层样式`, `QML`, `复制样式`, `样式管理器`
- **[基于规则标注与候选位置](./zh-CN/label-rules-placement/SKILL.md)** — 分别控制点、线、面标注的文本、比例范围与位置优先级。 `基于规则标注`, `位置`, `点周围`, `弯曲`, `优先级`
- **[用附加存储移动、旋转和固定标注](./zh-CN/label-positioning/SKILL.md)** — 按要素存储手动位置，解除固定并清除单项重设。 `移动标注`, `旋转标注`, `固定标注`, `附加存储`
- **[文字描边、选择性掩膜与标注牵引线](./zh-CN/label-masks-callouts/SKILL.md)** — 用描边、隐藏指定笔画或移动标注的方式分隔文字与底层符号。 `描边`, `掩膜`, `牵引线`, `绘制文本描边`, `启用掩膜`

### 矢量处理

- **[工具箱输出、原位编辑与历史记录](./zh-CN/processing-toolbox/SKILL.md)** — 选择创建数据集或直接修改活动图层，并从历史记录找回参数。 `新输出`, `原位编辑要素`, `历史记录`, `仅选中的要素`
- **[缓冲距离、末端点样式与分组融合](./zh-CN/buffer-dissolve/SKILL.md)** — 按图层单位生成缓冲区，整体或按键消除内部边界。 `缓冲区`, `独立输出`, `融合`, `线段`, `连接样式`
- **[裁剪、相交、差集与联合](./zh-CN/vector-overlay/SKILL.md)** — 根据保留区域、边界切分和输出字段选择矢量叠加算法。 `裁剪`, `相交`, `差集`, `联合`, `融合`
- **[空间连接、汇总行与空间索引](./zh-CN/spatial-joins/SKILL.md)** — 设置按位置连接属性的匹配数量、汇总方式和未匹配记录处理。 `一对一`, `一对多`, `汇总`, `创建空间索引`, `按位置连接属性`
- **[按类别统计与几何聚合](./zh-CN/grouped-statistics/SKILL.md)** — 生成分组统计表，或用表达式逐字段构建聚合要素。 `输入行`, `按类别统计`, `聚合`, `类别字段`, `融合`
- **[线网最短路径与服务区](./zh-CN/network-analysis/SKILL.md)** — 按长度或时间寻路，用有向边与出行成本限定可达范围。 `最短路径`, `最快`, `服务区`, `拓扑容差`, `方向字段`
- **[批处理行与自动输出命名](./zh-CN/batch-processing/SKILL.md)** — 填充参数列，为各行生成独立输出路径并重载批处理设置。 `输入`, `向下填充`, `输出`, `以批处理方式执行`, `自动填充设置`
- **[模型构建器的输入、依赖与输出](./zh-CN/model-designer/SKILL.md)** — 用参数和命名输出把数据处理算法连接成可复用模型。 `模型构建器`, `模型输入`, `依赖`, `模型输出`, `model3`

### 栅格分析

- **[配准工具的地面控制点、变换与残差](./zh-CN/georeferencer/SKILL.md)** — 配对影像像素与地图坐标，根据扫描图变形选择拟合方式。 `配准工具`, `地面控制点`, `赫尔默特`, `多项式`, `薄板样条法`
- **[栅格变形重投影与重采样核](./zh-CN/raster-warp/SKILL.md)** — 设置目标格网，根据波段含义选最近邻、双线性或三次方重采样。 `最近邻采样`, `双线性`, `三次方`, `栅格投影`, `变形 (重投影)`
- **[虚拟栅格镶嵌、波段堆叠与合并](./zh-CN/raster-mosaics/SKILL.md)** — 通过 VRT 描述文件组合切片，或将像元写入独立栅格。 `VRT`, `构建虚拟栅格`, `合并`, `镶嵌`, `波段堆叠`
- **[按矩形范围或面掩膜裁剪栅格](./zh-CN/raster-clipping/SKILL.md)** — 选择矩形像元窗口，或用无数据值或透明度波段保留多边形轮廓。 `输入栅格`, `按范围裁剪`, `掩膜图层`, `按范围裁剪栅格`, `按掩膜图层裁剪栅格`
- **[栅格色带、RGB 波段与对比度范围](./zh-CN/raster-renderers/SKILL.md)** — 把单波段映射到颜色，组合 RGB 或渲染高程阴影，保留原像元值。 `单波段伪彩色`, `多波段彩色`, `对比度增强`, `山体阴影`
- **[栅格计算器的波段、掩膜与输出格网](./zh-CN/raster-calculator/SKILL.md)** — 在指定范围进行波段运算，选择写入磁盘或生成动态结果。 `栅格计算器`, `栅格波段`, `掩膜`, `分辨率`, `无数据值`
- **[栅格分区统计与点位取样](./zh-CN/zonal-sampling/SKILL.md)** — 把波段统计量附到多边形，或在点位提取像元值。 `分区统计`, `对栅格值取样`, `区域直方图`
- **[高程样点的 IDW 与 TIN 插值](./zh-CN/surface-interpolation/SKILL.md)** — 用距离加权或三角面生成连续格网并指定像元尺寸。 `IDW`, `TIN`, `插值`, `像素大小`, `断裂线`
- **[高程模型的山体阴影、坡度、坡向与等值距](./zh-CN/terrain-derivatives/SKILL.md)** — 选取地形派生量，协调水平、垂直与角度单位。 `坡度`, `坡向`, `等值线`, `栅格分析`, `山体阴影`

### 三维与时态

- **[高程剖面、捕捉容差与导出](./zh-CN/elevation-profile/SKILL.md)** — 沿路径提取高度，选择按地图坐标或剖面坐标导出。 `捕捉曲线`, `剖面`, `导出`, `高程`, `高程剖面`
- **[3D 地图地形与矢量拉伸](./zh-CN/terrain-3d/SKILL.md)** — 用栅格 DEM 渲染地形，控制拉伸多边形底部与地面的关系。 `DEM`, `海拔限制`, `拉伸`, `新建3D地图视图`, `地形`
- **[网孔标量组、矢量箭头与时间步长](./zh-CN/mesh-datasets/SKILL.md)** — 选择网孔数据集控制颜色与方向，并与时间窗同步。 `标量`, `矢量`, `时态控制器`, `添加网孔图层`, `数据集`
- **[点云分类、显示密度与三角化](./zh-CN/point-cloud-rendering/SKILL.md)** — 按点属性或三角化表面渲染，协调屏幕误差与显示密度。 `分类`, `最大误差`, `三角化`, `添加点云图层`, `RGB`
- **[时态控制器的时间间隔与动画导出](./zh-CN/temporal-controller/SKILL.md)** — 将要素时间映射到各帧时间窗并导出有序图像序列。 `固定范围`, `动画时态导航`, `累计范围`, `时态`, `动态时态控制`

### 打印布局

- **[打印布局地图范围、锁定图层与样式](./zh-CN/layout-map/SKILL.md)** — 设定地图项范围，控制它跟随工程图层状态的方式。 `地图范围`, `锁定图层`, `锁定图层样式`, `新建打印布局`, `添加地图`
- **[布局图例过滤、坐标网格与框架](./zh-CN/layout-legend-grid/SKILL.md)** — 控制图例符号范围，按指定网格 CRS 在图框旁标记坐标。 `图例`, `自动更新`, `网格`, `框架`, `绘制坐标`
- **[比例尺分段与指北针对齐](./zh-CN/layout-map-furniture/SKILL.md)** — 将距离与方向指示项链接到指定地图项，处理地图旋转。 `地图旋转`, `比例尺`, `指北针`, `添加比例尺`, `地图`
- **[生成地图集、地图控制与文件名表达式](./zh-CN/layout-atlas/SKILL.md)** — 遍历覆盖要素，调整逐页范围，生成页面标注和导出文件名。 `Coverage图层`, `受控于地图集`, `导出地图集`, `地图集`, `生成地图集`
- **[报告文柜的段落与嵌套字段组](./zh-CN/report-sections/SKILL.md)** — 组合静态布局、逐要素重复的布局和组级页眉页脚。 `静态布局`, `字段组`, `主体布局`, `新建报告`, `报告文柜`
- **[布局导出为 GeoPDF、SVG 与高分辨率 PNG](./zh-CN/layout-export/SKILL.md)** — 保留配准信息，生成可编辑矢量群组，或按页面大小计算像素尺寸。 `地理空间PDF`, `SVG`, `PNG`, `分辨率`, `坐标信息文件`
