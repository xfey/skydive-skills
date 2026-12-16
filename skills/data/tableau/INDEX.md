# Tableau Desktop — Skills Index

Model data, build visual analyses and publish interactive dashboards with Tableau Desktop.

使用 Tableau Desktop 建立数据模型、开展可视化分析并发布交互式仪表板。

- **Category**: `data`
- **Languages**: `en`, `zh-CN`
- **Skills**: 74

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Data Modeling

- **[Data Interpreter and metadata inspection](./en/interpreter-metadata/SKILL.md)** — Isolate file tables, adjust detected ranges and correct inferred types before building a view. `Data Interpreter`, `Subtables`, `Data types`
- **[Logical relationships and performance options](./en/relationships/SKILL.md)** — Relate tables at independent grains and tune matching assumptions on each end of the relationship. `Relationships`, `Cardinality`, `Referential Integrity`
- **[Multiple base tables and shared dimensions](./en/multi-fact-model/SKILL.md)** — Connect independent fact tables through a shared table and align measures on its dimensions. `Multi-fact`, `Base tables`, `Stitching`
- **[Physical joins and row multiplication](./en/physical-joins/SKILL.md)** — Choose which unmatched keys survive and predict row counts before aggregating joined fields. `Join clauses`, `Inner`, `Left`, `Right`, `Full outer`
- **[Manual and wildcard unions](./en/wildcard-union/SKILL.md)** — Append rows across matching files or sheets and reconcile columns with different headers. `Union`, `Wildcard`, `Table Name`
- **[Pivot columns to rows and split strings](./en/pivot-split/SKILL.md)** — Reshape repeated columns into name/value pairs or separate delimited values into new fields. `Pivot`, `Split`, `Custom Split`
- **[Data blending and active linking fields](./en/data-blending/SKILL.md)** — Combine separate aggregate results on a worksheet and diagnose missing or ambiguous secondary values. `Primary`, `Secondary`, `Blend relationships`
- **[Live queries, extract filters and aggregation](./en/extract-storage/SKILL.md)** — Control which rows and which level of detail a local Hyper extract retains. `Live`, `Extract`, `Hyper`, `Aggregation`
- **[Incremental refresh and the historical window](./en/incremental-refresh/SKILL.md)** — Set a high-water mark, replace equal keys or reload a recent period of a Hyper extract. `Hyper`, `Incremental refresh`, `Subrange`
- **[Data source filters across related tables](./en/source-filter-scope/SKILL.md)** — Choose a per-table or pervasive restriction before worksheet filters run. `Data source filter`, `Scope`, `Logical table`
- **[Replace a data source and repair field references](./en/replace-source/SKILL.md)** — Redirect worksheets to a replacement connection and map renamed fields without rebuilding the view. `Replace Data Source`, `Replace References`, `Invalid fields`
- **[Data pane roles, aliases and default properties](./en/field-properties/SKILL.md)** — Separate a field’s name, member labels, display role and default behavior in new views. `Aliases`, `Default Properties`, `Image Role`, `Folders`

### Charts & Visuals

- **[Dimensions, measures and blue or green pills](./en/field-roles/SKILL.md)** — Choose grouping or aggregation independently from the header or axis a field draws. `Discrete`, `Continuous`, `Drop Field`, `Aggregation`
- **[Marks card channels and level of detail](./en/marks-encoding/SKILL.md)** — Control mark count, appearance and drawing order with the channels available for each mark type. `Marks`, `Detail`, `Path`, `Angle`, `Shape`
- **[Measure Names, Measure Values and shared axes](./en/measure-values/SKILL.md)** — Build a multi-measure crosstab or draw several measures on a single continuous scale. `Measure Names`, `Measure Values`, `Combined axis`
- **[Stacked, side-by-side and overlaid bars](./en/bar-layouts/SKILL.md)** — Move the grouping dimension between Color and a shelf to change the comparison baseline. `Stack Marks`, `Bar`, `Color`
- **[Dual axes, independent Marks cards and synchronization](./en/dual-axis/SKILL.md)** — Overlay bars and lines, control their drawing order and align scales when units agree. `Dual Axis`, `Synchronize Axis`, `Combo chart`
- **[Highlight tables, heat maps and treemaps](./en/highlight-heatmap/SKILL.md)** — Use fixed cells, scaled squares or packed rectangles to separate color from magnitude. `Square`, `Heat map`, `Treemap`
- **[Show Me, scatter plots and mark granularity](./en/show-me-scatter/SKILL.md)** — Use selection requirements to build a scatter plot and switch between aggregate, member and row marks. `Show Me`, `Scatter plot`, `Aggregate Measures`
- **[Numeric bins and histogram counts](./en/bins-histogram/SKILL.md)** — Choose an interval width and count records or distinct keys inside each bin. `Bins`, `Histogram`, `Count`
- **[Box plots, whisker rules and underlying marks](./en/box-plot/SKILL.md)** — Set the observation grain, compare quartiles and choose between Tukey whiskers and full extent. `Box plot`, `IQR`, `Outliers`
- **[Bullet bars, target lines and distribution bands](./en/bullet-graph/SKILL.md)** — Assign actual and target measures to separate layers and adjust target-relative bands per cell. `Bullet graph`, `Reference line`, `Distribution`
- **[Gantt start dates and duration units](./en/gantt-duration/SKILL.md)** — Anchor interval bars on continuous dates and size them with day or fractional-day calculations. `Gantt Bar`, `DATEDIFF`, `Size`
- **[Donut charts with a dual-axis center](./en/donut-chart/SKILL.md)** — Overlay a smaller solid mark on a segmented pie while keeping the center label at total grain. `Pie`, `Dual Axis`, `Circle`
- **[Waterfall bars from a running total](./en/waterfall/SKILL.md)** — Anchor each step at its cumulative endpoint and extend a Gantt bar back to the previous level. `Gantt Bar`, `Running Total`, `Waterfall`
- **[Small multiples with a wrapping trellis](./en/trellis/SKILL.md)** — Wrap a sorted member list into a fixed number of columns and compare panels with common axes. `Trellis`, `INDEX`, `Specific Dimensions`

### Filters, Sets & Dates

- **[Order of operations and context filters](./en/filter-order/SKILL.md)** — Choose which filters change a ranking population, an LOD denominator or only the displayed marks. `Order of operations`, `Context`, `FIXED`, `Top N`, `Table calculation`
- **[Worksheet scope and cascading filter cards](./en/filter-scope/SKILL.md)** — Share a selection across sheets and constrain a dependent card’s available values. `Apply to Worksheets`, `Only Relevant Values`, `Filter card`
- **[Wildcard, condition and parameterized Top N filters](./en/top-condition/SKILL.md)** — Match text, test aggregates and vary the number of ranked dimension members with a parameter. `Top N`, `Wildcard`, `Condition`, `Context`
- **[Date parts, truncated dates and missing periods](./en/date-levels/SKILL.md)** — Pool periods across years or keep a chronological series and expose gaps along its axis. `Date part`, `Date value`, `DATEPART`, `DATETRUNC`
- **[Relative date windows and latest-date presets](./en/date-filters/SKILL.md)** — Distinguish a rolling calendar period from a fixed interval and a workbook’s latest available date. `Relative Date`, `Range of Dates`, `Latest date`
- **[Member groups and drillable hierarchies](./en/groups-hierarchies/SKILL.md)** — Recode selected dimension members or expose successive levels of an ordered field hierarchy. `Groups`, `Hierarchy`, `Drill down`
- **[Fixed selections, computed sets and set controls](./en/set-membership/SKILL.md)** — Capture selected members, recalculate membership from conditions or expose an editable set control. `Set`, `In/Out`, `Show Set`, `Top N`
- **[Combined sets and directional differences](./en/combined-sets/SKILL.md)** — Combine two sets from one dimension and distinguish shared members from either directional remainder. `Combined set`, `Intersection`, `Union`, `Difference`
- **[Nested, field and manual sorting](./en/sort-scope/SKILL.md)** — Rank members separately in each pane, enforce one global order or arrange headers by hand. `Nested sort`, `Field sort`, `Manual sort`
- **[Fixed, independent and parameter-driven axes](./en/axis-ranges/SKILL.md)** — Control scale, tick intervals and interactive limits without removing records from calculations. `Edit Axis`, `Tick Marks`, `Dynamic Axis Range`
- **[Color scale bounds and selective mark labels](./en/color-labels/SKILL.md)** — Anchor a diverging palette and label only endpoints, extrema or selected marks. `Edit Colors`, `Palette`, `Mark labels`
- **[Custom number sections, zeros and null display](./en/number-formats/SKILL.md)** — Format positive, negative and zero values separately and choose how nulls break a line. `Custom format`, `Special Values`, `Number Format`

### Calculations & LOD

- **[Row formulas, aggregate ratios and ATTR](./en/calculation-grain/SKILL.md)** — Control when division and null handling occur and detect multiple dimension values within a mark. `Calculated field`, `ATTR`, `IFNULL`, `ZN`
- **[FIXED, INCLUDE and EXCLUDE granularity](./en/lod-grain/SKILL.md)** — Declare an independent grain or add and remove dimensions relative to the current view. `LOD`, `Level of detail`, `FIXED`, `INCLUDE`, `EXCLUDE`
- **[Stable denominators and repeated LOD values](./en/lod-denominator/SKILL.md)** — Compare each mark with a fixed population and avoid double-counting a coarser result. `Percent of Total`, `FIXED`, `Context`, `Replication`
- **[Quick table calculations and secondary comparisons](./en/quick-table-calcs/SKILL.md)** — Transform a measure in place and compare cumulative values with a second table calculation. `Running Total`, `Percent of Total`, `Difference`
- **[Compute Using, addressing and partition boundaries](./en/compute-using/SKILL.md)** — Trace the sequence of marks and choose where a table calculation resets. `Specific Dimensions`, `At the Level`, `Restarting Every`
- **[INDEX, ranking ties and late filters](./en/rank-index/SKILL.md)** — Distinguish mark position from value rank and retain the full population for late comparisons. `INDEX`, `RANK`, `RANK_DENSE`, `Table calculation filter`
- **[LOOKUP offsets and moving windows](./en/window-offsets/SKILL.md)** — Locate a neighbor, sum a bounded frame or average the last three marks in partition order. `LOOKUP`, `WINDOW_SUM`, `WINDOW_AVG`, `Moving Average`
- **[Grand totals, subtotals and two-pass aggregation](./en/totals/SKILL.md)** — Choose total direction and distinguish recalculation on underlying rows from aggregation of visible cells. `Totals`, `Subtotals`, `Total Using`
- **[Parameter domains and dynamic opening values](./en/dynamic-parameters/SKILL.md)** — Configure a typed scalar, a refreshed list or range and a view-independent opening default. `Create Parameter`, `Current value`, `Dynamic parameter`
- **[Measure switching and dynamic axis titles](./en/metric-switch/SKILL.md)** — Map parameter keys to aggregate formulas and keep the axis title aligned with the selected measure. `Parameter`, `CASE`, `Axis title`

### Analytics & Maps

- **[Reference lines, parameter bands and distributions](./en/reference-bands/SKILL.md)** — Scope benchmarks to the table, pane or cell and bind thresholds to parameter controls. `Analytics`, `Constant Line`, `Average Line`, `Reference Band`, `Distribution Band`
- **[Trend models, confidence bands and fit statistics](./en/trend-lines/SKILL.md)** — Choose a model family, split fits by color and read model diagnostics for the included marks. `Trend Lines`, `R²`, `p-value`, `Polynomial`
- **[Exponential smoothing and forecast intervals](./en/forecast/SKILL.md)** — Set the time grain, exclude incomplete periods and compare smoothing models and uncertainty. `Forecast`, `Seasonality`, `Prediction interval`
- **[K-means clusters and saved group membership](./en/clusters/SKILL.md)** — Choose clustering variables and cluster count, inspect centers and save assignments for reuse. `Cluster`, `k-means`, `Refit`
- **[Geographic roles, ambiguous locations and territories](./en/geocoding-territories/SKILL.md)** — Resolve place names with geographic context and group recognized areas into reusable boundaries. `Geographic Role`, `Edit Locations`, `Territories`
- **[Background map styles, Mapbox and WMS](./en/background-maps/SKILL.md)** — Switch basemaps and manage the service layers drawn behind analytical marks. `Map Layers`, `Mapbox`, `WMS`
- **[Map marks layers and dual-axis overlays](./en/map-layers/SKILL.md)** — Overlay polygons and symbols, control selection by layer and compare the two-axis alternative. `Marks layers`, `Layer Control`, `Dual-axis map`
- **[Points, connecting lines, buffers and distances](./en/spatial-functions/SKILL.md)** — Build spatial fields from coordinates and distinguish numeric distance from buffer geometry. `MAKEPOINT`, `MAKELINE`, `BUFFER`, `DISTANCE`
- **[Spatial joins with Intersects](./en/spatial-joins/SKILL.md)** — Match coordinates to polygons in the physical layer and account for unmatched or multiply matched points. `Intersects`, `Spatial join`, `MAKEPOINT`

### Dashboards & Actions

- **[Tiled layout containers, fixed sizes and padding](./en/layout-containers/SKILL.md)** — Nest horizontal and vertical containers, distribute sibling views and separate inner and outer spacing. `Horizontal`, `Vertical`, `Item Hierarchy`, `Padding`
- **[Floating placement, object order and pixel nudges](./en/floating-layout/SKILL.md)** — Position overlays precisely and control the relationship between dashboard size and object bounds. `Floating`, `Tiled`, `Layout`, `Grid`
- **[Device Designer and layout inheritance](./en/device-layouts/SKILL.md)** — Prepare device-specific layouts and predict which one a browser frame displays. `Device Preview`, `Default`, `Desktop`, `Tablet`, `Phone`
- **[Show/Hide buttons and navigation objects](./en/dashboard-buttons/SKILL.md)** — Toggle a whole container or navigate without selecting a data mark. `Show/Hide`, `Navigation`, `Container`
- **[Dynamic Zone Visibility and sheet swapping](./en/zone-visibility/SKILL.md)** — Switch entire sheets or containers with complementary Boolean fields and a single parameter. `Control visibility using value`, `Boolean`, `Sheet swap`
- **[Viz in Tooltip size and filter fields](./en/viz-tooltip/SKILL.md)** — Embed a target worksheet in a tooltip and control the dimensions passed by each hovered mark. `Viz in Tooltip`, `Insert Sheets`, `All Fields`
- **[Dashboard filter and highlight actions](./en/filter-highlight-actions/SKILL.md)** — Map selected source keys to targets, choose a trigger and determine what remains on clearing. `Filter action`, `Highlight action`, `Selected Fields`
- **[Parameter actions and multi-mark aggregation](./en/parameter-action/SKILL.md)** — Write one value from a selection into a parameter and define the result when marks are cleared. `Change Parameter`, `Source Field`, `Aggregation`
- **[Set actions and asymmetric drill-down](./en/set-actions/SKILL.md)** — Expand selected parents only and control how repeated selections or clearing change membership. `Change Set Values`, `Drill-down`, `Selection`
- **[Go to Sheet and field-driven URL actions](./en/navigation-actions/SKILL.md)** — Route a mark to a workbook destination or substitute its field values into a URL. `Go to Sheet`, `Go to URL`, `Web Page`
- **[Pages shelf playback and mark history](./en/pages-history/SKILL.md)** — Step through discrete states and retain previous marks or connecting trails during playback. `Pages`, `Show History`, `Trails`
- **[Story point state and presentation controls](./en/story-points/SKILL.md)** — Save alternate view states as story points and present them with the navigator. `Story`, `Update`, `Presentation Mode`

### Publish & Performance

- **[Performance Recording and event diagnosis](./en/performance-recording/SKILL.md)** — Isolate a slow operation and distinguish database work from layout and rendering time. `Performance Summary`, `Timeline`, `Query`, `Optimizer`
- **[Workbook links and portable TWBX packages](./en/packaged-workbook/SKILL.md)** — Bundle local files and extracts and redirect published connections to local copies for offline use. `TWB`, `TWBX`, `Local copy`, `Hyper`
- **[Crosstab export, view data and source CSV](./en/export-data/SKILL.md)** — Choose between a formatted matrix, the data supporting a view and all rows in a data source. `Crosstab`, `CSV`, `View Data`, `Excel`
- **[Image, PDF and PowerPoint export controls](./en/export-views/SKILL.md)** — Select visual elements, page scaling and slide dimensions for static view exports. `Export Image`, `Page Setup`, `Print to PDF`, `PowerPoint`
- **[Publish workbooks to Tableau Server or Cloud](./en/publish-workbook/SKILL.md)** — Choose project, sheet visibility, connection ownership and refresh behavior during publication. `Publish Workbook`, `Authentication`, `Refresh`, `Permissions`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 数据源与建模

- **[数据解释器与元数据检查](./zh-CN/interpreter-metadata/SKILL.md)** — 从文件中识别子表，调整检测范围，在建视图前修正推断的数据类型。 `数据解释器`, `子表`, `数据类型`
- **[逻辑表关系与性能选项](./zh-CN/relationships/SKILL.md)** — 在保留各表粒度的同时设置关联键，分别指定两端的唯一性与匹配情况。 `关系`, `基数`, `引用完整性`
- **[多个基表与共享维度](./zh-CN/multi-fact-model/SKILL.md)** — 借助共享表关联独立事实表，按公共维度对齐度量。 `多事实`, `基表`, `拼接`
- **[物理联接与行数膨胀](./zh-CN/physical-joins/SKILL.md)** — 按未匹配键的保留规则选择联接类型，预判聚合前的记录数。 `联接子句`, `内部联接`, `左联接`, `右联接`, `完全外部联接`
- **[手动并集与通配符并集](./zh-CN/wildcard-union/SKILL.md)** — 按名称模式追加文件或工作表中的行，并合并表头不一致的列。 `并集`, `通配符`, `表名称`
- **[列转行与字符串拆分](./zh-CN/pivot-split/SKILL.md)** — 将重复列转换成名称和值两列，或按分隔符生成新字段。 `行转置为列`, `拆分`, `自定义拆分`
- **[数据混合与活动链接字段](./zh-CN/data-blending/SKILL.md)** — 在工作表中混合独立聚合结果，定位辅助值缺失或多值的原因。 `主数据源`, `辅助数据源`, `混合关系`
- **[实时查询、数据提取筛选器与聚合](./zh-CN/extract-storage/SKILL.md)** — 控制本地 Hyper 数据提取保留的行和详细级别。 `实时`, `数据提取`, `Hyper`, `聚合`
- **[增量刷新与历史回刷窗口](./zh-CN/incremental-refresh/SKILL.md)** — 设置增量边界，替换同值行或重载近期的数据提取记录。 `Hyper`, `增量刷新`, `日期范围`
- **[关系模型中的数据源筛选范围](./zh-CN/source-filter-scope/SKILL.md)** — 在工作表筛选前，选择仅约束单表或同时约束相关表。 `数据源筛选器`, `范围`, `逻辑表`
- **[替换数据源与修复字段引用](./zh-CN/replace-source/SKILL.md)** — 将工作表指向新数据源，重新映射改名字段并保留视图布局。 `替换数据源`, `替换引用`, `无效字段`
- **[数据窗格中的角色、别名与默认属性](./zh-CN/field-properties/SKILL.md)** — 分别控制字段名称、成员标签、显示角色与新视图的默认行为。 `别名`, `默认属性`, `图像角色`, `文件夹`

### 图表与标记

- **[维度、度量与蓝绿字段胶囊](./zh-CN/field-roles/SKILL.md)** — 分别决定字段如何分组或聚合，以及在视图中生成标题还是轴。 `离散`, `连续`, `放置字段`, `聚合`
- **[标记卡编码与详细级别](./zh-CN/marks-encoding/SKILL.md)** — 利用各标记类型提供的属性控制标记数量、外观与绘制顺序。 `标记`, `详细信息`, `路径`, `角度`, `形状`
- **[度量名称、度量值与共享轴](./zh-CN/measure-values/SKILL.md)** — 构建多度量交叉表，或让多个度量共用一个连续刻度。 `度量名称`, `度量值`, `混合轴`
- **[堆叠、并排与重叠条形图](./zh-CN/bar-layouts/SKILL.md)** — 在颜色和功能区之间移动分组维度，改变条形的比较基线。 `堆叠标记`, `条形`, `颜色`
- **[双轴、独立标记卡与轴同步](./zh-CN/dual-axis/SKILL.md)** — 叠加条形与折线，调整前后层次，并在单位相同时对齐刻度。 `双轴`, `同步轴`, `组合图`
- **[突出显示表、热图与树状图](./zh-CN/highlight-heatmap/SKILL.md)** — 用固定单元格、可变方块或紧密排列的矩形分别表达颜色与大小。 `方形`, `热图`, `树状图`
- **[智能显示、散点图与标记粒度](./zh-CN/show-me-scatter/SKILL.md)** — 按选字段要求生成散点图，在汇总、成员与原始行粒度之间切换。 `智能显示`, `散点图`, `聚合度量`
- **[数值数据桶与直方图计数](./zh-CN/bins-histogram/SKILL.md)** — 指定区间宽度，按桶统计记录数或不同键的数量。 `数据桶`, `直方图`, `计数`
- **[盒形图、须的范围与基础标记](./zh-CN/box-plot/SKILL.md)** — 指定观测粒度，比较四分位点，在 1.5 倍四分位距和数据全距间选择须的范围。 `盒形图`, `四分位距`, `异常值`
- **[标靶图中的条形、目标线与分布带](./zh-CN/bullet-graph/SKILL.md)** — 分别指定实际值与目标值的图层，按单元格调整相对目标的区间。 `标靶图`, `参考线`, `分布带`
- **[甘特条形图的开始日期与持续时间单位](./zh-CN/gantt-duration/SKILL.md)** — 在连续日期上定位区间起点，用天数或不足一天的时长控制条形长度。 `甘特条形图`, `DATEDIFF`, `大小`
- **[用双轴叠出环形图中心](./zh-CN/donut-chart/SKILL.md)** — 在分片饼图上叠加较小的实心标记，使中心标签保持总计粒度。 `饼图`, `双轴`, `圆`
- **[用汇总计算和甘特条形构建瀑布图](./zh-CN/waterfall/SKILL.md)** — 将每一步定位在累计终点，用甘特条形反向延伸至上一个累计值。 `甘特条形图`, `汇总`, `瀑布图`
- **[自动换行的小多图矩阵](./zh-CN/trellis/SKILL.md)** — 将有序成员按固定列数折行，以统一轴范围比较各窗格。 `小多图`, `INDEX`, `特定维度`

### 筛选、集与日期

- **[操作顺序与上下文筛选器](./zh-CN/filter-order/SKILL.md)** — 判断筛选器改变的是排名范围、详细级别表达式的分母，还是最终显示的标记。 `操作顺序`, `上下文`, `FIXED`, `前 N 个`, `表计算`
- **[筛选器的工作表范围与级联列表](./zh-CN/filter-scope/SKILL.md)** — 跨工作表共享选择，并限制下级筛选器卡可选的值。 `应用于工作表`, `仅相关值`, `筛选器卡`
- **[通配符、条件与参数化前 N 个筛选器](./zh-CN/top-condition/SKILL.md)** — 匹配文本、检验聚合条件，并用参数改变排名入选的维度成员数。 `前 N 个`, `通配符`, `条件`, `上下文`
- **[日期部分、日期截断与缺失时段](./zh-CN/date-levels/SKILL.md)** — 跨年汇总同一时段，或保留时间顺序并显示轴上缺失的时段。 `日期部分`, `日期值`, `DATEPART`, `DATETRUNC`
- **[相对日期窗口与最新日期预设](./zh-CN/date-filters/SKILL.md)** — 区分滚动日历周期、固定区间与工作簿中最新的可用日期。 `相对日期`, `日期范围`, `最新日期`
- **[成员分组与分层结构下钻](./zh-CN/groups-hierarchies/SKILL.md)** — 把选定成员合并为新类别，或将多个字段组织成可逐层展开的结构。 `组`, `分层结构`, `下钻`
- **[固定集、计算集与集控件](./zh-CN/set-membership/SKILL.md)** — 捕获所选成员、按条件重算成员资格，或提供可编辑的集控件。 `集`, `集内/外`, `显示集`, `前 N 个`
- **[合并集与有方向的差集](./zh-CN/combined-sets/SKILL.md)** — 合并同一维度的两个集，区分共同成员与两个方向的剩余成员。 `合并集`, `交集`, `并集`, `差集`
- **[嵌套排序、字段排序与手动排序](./zh-CN/sort-scope/SKILL.md)** — 按窗格分别排名、全局统一次序或手动排列标题。 `嵌套排序`, `字段排序`, `手动排序`
- **[固定轴、独立轴与参数驱动的轴范围](./zh-CN/axis-ranges/SKILL.md)** — 控制轴标度、刻度间隔与交互边界，保留计算所需的记录。 `编辑轴`, `刻度线`, `动态轴范围`
- **[色阶边界与选择性标记标签](./zh-CN/color-labels/SKILL.md)** — 固定发散调色板的中心，仅标注端点、极值或所选标记。 `编辑颜色`, `调色板`, `标记标签`
- **[自定义数字分段、零值与 Null 显示](./zh-CN/number-formats/SKILL.md)** — 分别设置正数、负数与零值格式，并指定折线如何处理 Null。 `自定义格式`, `特殊值`, `数字格式`

### 计算与表计算

- **[行级公式、聚合比率与 ATTR](./zh-CN/calculation-grain/SKILL.md)** — 控制除法与空值处理的计算阶段，并识别一个标记中存在多个维度值的情况。 `计算字段`, `ATTR`, `IFNULL`, `ZN`
- **[FIXED、INCLUDE 与 EXCLUDE 的粒度](./zh-CN/lod-grain/SKILL.md)** — 独立声明计算粒度，或相对当前视图添加、移除维度。 `LOD`, `详细级别`, `FIXED`, `INCLUDE`, `EXCLUDE`
- **[固定分母与重复的详细级别结果](./zh-CN/lod-denominator/SKILL.md)** — 让标记与固定总体比较，避免重复计入更粗粒度的结果。 `总额百分比`, `FIXED`, `上下文`, `复制`
- **[快速表计算与从属比较](./zh-CN/quick-table-calcs/SKILL.md)** — 就地转换度量，再对累计结果应用第二层表计算。 `汇总`, `总额百分比`, `差异`
- **[计算依据、寻址与分区边界](./zh-CN/compute-using/SKILL.md)** — 追踪标记遍历次序，指定表计算从哪里重新开始。 `特定维度`, `所在级别`, `重新启动间隔`
- **[INDEX、并列排名与后置筛选](./zh-CN/rank-index/SKILL.md)** — 区分标记位置与数值名次，在后置筛选时保留完整计算范围。 `INDEX`, `RANK`, `RANK_DENSE`, `表计算筛选器`
- **[LOOKUP 偏移与移动窗口](./zh-CN/window-offsets/SKILL.md)** — 按分区顺序查找相邻值、求指定区间的和或计算最近三个标记的平均值。 `LOOKUP`, `WINDOW_SUM`, `WINDOW_AVG`, `移动平均`
- **[总计、小计与两次聚合](./zh-CN/totals/SKILL.md)** — 选择合计方向，区分基于底层行重算与对可见单元格再次聚合。 `合计`, `小计`, `汇总依据`
- **[参数值域与动态初始值](./zh-CN/dynamic-parameters/SKILL.md)** — 设置单个参数的类型、动态列表或范围，以及与视图无关的打开时默认值。 `创建参数`, `当前值`, `动态参数`
- **[度量切换与动态轴标题](./zh-CN/metric-switch/SKILL.md)** — 用参数键选择聚合公式，使轴标题随所选度量更新。 `参数`, `CASE`, `轴标题`

### 统计与地图

- **[参考线、参数区间与参考分布](./zh-CN/reference-bands/SKILL.md)** — 按表、区或单元格设置基准，通过参数控件调节阈值。 `分析`, `常量线`, `平均线`, `参考区间`, `分布区间`
- **[趋势模型、置信区间与拟合统计量](./zh-CN/trend-lines/SKILL.md)** — 选择模型类型，按颜色分别拟合，并查看入模标记的诊断统计量。 `趋势线`, `R²`, `p 值`, `多项式`
- **[指数平滑与预测区间](./zh-CN/forecast/SKILL.md)** — 指定时间粒度、排除未完结周期，比较平滑模型和预测的不确定性。 `预测`, `季节性`, `预测区间`
- **[K 均值群集与保存的组成员](./zh-CN/clusters/SKILL.md)** — 选择聚类变量和群集数，查看中心并保存成员分配以供复用。 `群集`, `K 均值`, `重新调整`
- **[地理角色、位置歧义与自定义区域](./zh-CN/geocoding-territories/SKILL.md)** — 借助上级地理信息消除地名歧义，将识别出的区域合成可复用边界。 `地理角色`, `编辑位置`, `区域`
- **[背景地图样式、Mapbox 与 WMS](./zh-CN/background-maps/SKILL.md)** — 切换底图，管理分析标记背后的地图服务图层。 `地图层`, `Mapbox`, `WMS`
- **[地图标记层与双轴叠加](./zh-CN/map-layers/SKILL.md)** — 叠加面与符号，分层控制选择，并掌握双轴地图的配置。 `标记层`, `图层控件`, `双轴地图`
- **[空间点、连线、缓冲区与距离](./zh-CN/spatial-functions/SKILL.md)** — 用坐标生成空间字段，分别计算数值距离和缓冲区几何。 `MAKEPOINT`, `MAKELINE`, `BUFFER`, `DISTANCE`
- **[使用相交条件进行空间联接](./zh-CN/spatial-joins/SKILL.md)** — 在物理层将坐标匹配到多边形，并处理未匹配与多重匹配的点。 `相交`, `空间联接`, `MAKEPOINT`

### 仪表板与交互

- **[平铺布局容器、固定尺寸与内外边距](./zh-CN/layout-containers/SKILL.md)** — 嵌套水平和垂直容器，分配同级视图并分别调整内外间距。 `水平`, `垂直`, `项目分层结构`, `边距`
- **[浮动定位、对象层次与像素微调](./zh-CN/floating-layout/SKILL.md)** — 精确定位叠加对象，控制仪表板尺寸与对象边界的关系。 `浮动`, `平铺`, `布局`, `网格`
- **[设备设计器与布局继承](./zh-CN/device-layouts/SKILL.md)** — 制作各设备专用布局，判断浏览器框架将显示哪种布局。 `设备预览`, `默认`, `台式机`, `平板电脑`, `手机`
- **[显示/隐藏按钮与导航对象](./zh-CN/dashboard-buttons/SKILL.md)** — 切换整个容器的可见性，或直接导航而无需选择数据标记。 `显示/隐藏`, `导航`, `容器`
- **[动态区域可见性与工作表切换](./zh-CN/zone-visibility/SKILL.md)** — 用一个参数和互补的布尔字段切换整张工作表或整个容器。 `使用值控制可见性`, `布尔值`, `工作表切换`
- **[工具提示中的可视化及其尺寸与筛选字段](./zh-CN/viz-tooltip/SKILL.md)** — 在工具提示中嵌入目标工作表，并指定悬停标记传递的维度。 `工具提示内部可视化项`, `插入工作表`, `所有字段`
- **[仪表板筛选与突出显示动作](./zh-CN/filter-highlight-actions/SKILL.md)** — 把源标记的键映射至目标，选择触发方式并定义清除选择后的结果。 `筛选动作`, `突出显示动作`, `选定的字段`
- **[参数动作与多标记聚合](./zh-CN/parameter-action/SKILL.md)** — 从选中标记写入单个参数值，并定义清除选择后的行为。 `更改参数`, `源字段`, `聚合`
- **[集动作与非对称下钻](./zh-CN/set-actions/SKILL.md)** — 只展开选中的父成员，指定连续选择与清除选择如何改变集。 `更改集值`, `下钻`, `选择`
- **[转到工作表与字段驱动的 URL 动作](./zh-CN/navigation-actions/SKILL.md)** — 通过标记跳转到工作簿内目标，或将字段值代入 URL。 `转到工作表`, `转到 URL`, `网页`
- **[页面功能区播放与标记历史记录](./zh-CN/pages-history/SKILL.md)** — 按离散状态逐页播放，保留先前标记或连接轨迹。 `页面`, `显示历史记录`, `轨迹`
- **[故事点状态与演示控制](./zh-CN/story-points/SKILL.md)** — 将不同视图状态保存为故事点，并通过导航器演示。 `故事`, `更新`, `演示模式`

### 发布与性能

- **[性能记录与事件诊断](./zh-CN/performance-recording/SKILL.md)** — 隔离耗时操作，区分数据库查询、布局与渲染开销。 `性能摘要`, `时间表`, `查询`, `优化器`
- **[工作簿链接与便携式 TWBX 包](./zh-CN/packaged-workbook/SKILL.md)** — 打包本地文件和数据提取，并将已发布连接改指本地副本供离线使用。 `TWB`, `TWBX`, `本地副本`, `数据提取`
- **[交叉表导出、视图数据与源 CSV](./zh-CN/export-data/SKILL.md)** — 分别导出格式化矩阵、视图使用的数据或数据源中的全部记录。 `交叉表`, `CSV`, `查看数据`, `Excel`
- **[图像、PDF 与 PowerPoint 导出控制](./zh-CN/export-views/SKILL.md)** — 为静态视图导出指定图像元素、页面缩放和幻灯片尺寸。 `导出图像`, `页面设置`, `打印为 PDF`, `PowerPoint`
- **[将工作簿发布到 Tableau Server 或 Cloud](./zh-CN/publish-workbook/SKILL.md)** — 发布时设置项目、工作表可见性、连接管理方式和刷新行为。 `发布工作簿`, `身份验证`, `刷新`, `权限`
