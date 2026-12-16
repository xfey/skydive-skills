# Microsoft Power BI Desktop — Skills Index

Prepare data in Power Query, model relationships and DAX calculations, and build interactive reports for the Power BI service.

用 Power Query 整理数据，建立模型关系、编写 DAX 计算并制作可发布到 Power BI 服务的交互式报表。

- **Category**: `data`
- **Languages**: `en`, `zh-CN`
- **Skills**: 50

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Power Query

- **[Applied Steps and the query folding boundary](./en/applied-steps-folding/SKILL.md)** — Trace which transformations Power Query delegates to the source. `Power Query`, `Applied Steps`, `Query folding`, `View Native Query`
- **[Column types and locale-aware conversion](./en/types-locale/SKILL.md)** — Parse dates and decimals using the source convention while preserving text identifiers. `Power Query`, `Data types`, `Using Locale`
- **[Split, extract and infer text transformations](./en/split-extract-examples/SKILL.md)** — Choose whether a delimiter creates columns, rows or one derived value. `Power Query`, `Split Column`, `Extract`, `Column From Examples`
- **[Pivot, unpivot and changing column sets](./en/pivot-unpivot/SKILL.md)** — Turn headers into attribute rows and resolve duplicate cells on the way back. `Power Query`, `Unpivot Other Columns`, `Pivot Column`
- **[Group By with scalar and nested outputs](./en/group-by/SKILL.md)** — Combine counts, totals and retained rows at a chosen key grain. `Power Query`, `Group By`, `All Rows`, `Table.Max`
- **[Merge join kinds, fuzzy keys and Append](./en/merge-append/SKILL.md)** — Match rows by key or stack tables by column name. `Power Query`, `Merge Queries`, `Fuzzy matching`, `Append Queries`
- **[Folder Combine and the generated function](./en/folder-combine/SKILL.md)** — Filter the file list and edit the sample transformation applied to each binary. `Power Query`, `Folder`, `Combine Files`, `Custom function`
- **[Reference, Duplicate and query load settings](./en/query-dependencies/SKILL.md)** — Branch a query and control which results enter the semantic model. `Power Query`, `Reference`, `Duplicate`, `Enable load`
- **[Source parameters and connection settings](./en/source-parameters/SKILL.md)** — Switch server or folder targets without rewriting downstream transformations. `Power Query`, `Manage Parameters`, `Data source settings`

### Data Modeling

- **[Desktop views and model boundaries](./en/desktop-views/SKILL.md)** — Choose a workspace for inspecting loaded rows, editing metadata or testing a query. `Report view`, `Table view`, `Model view`, `DAX`, `TMDL`
- **[Import, DirectQuery and Dual in composite models](./en/storage-modes/SKILL.md)** — Route a table through memory or its source according to the query and relationships. `Get data`, `Import`, `DirectQuery`, `Dual`, `Composite models`
- **[Star schema, cardinality and filter direction](./en/relationship-direction/SKILL.md)** — Choose unique keys and control how filters propagate from dimensions to facts. `Star schema`, `Relationships`, `Cardinality`, `Cross-filter direction`
- **[Active paths, role-playing dates and USERELATIONSHIP](./en/date-roles/SKILL.md)** — Use an alternate date key for one measure or expose two independent date slicers. `Role-playing dimensions`, `Inactive relationships`, `USERELATIONSHIP`
- **[Mark as date table and Auto date/time](./en/mark-date-table/SKILL.md)** — Set one calendar for classic time intelligence and replace hidden date hierarchies. `Mark as date table`, `Auto date/time`, `Time intelligence`
- **[Model diagrams, layouts and bulk properties](./en/model-layouts/SKILL.md)** — Isolate a connected set of tables and edit common properties together. `Model view`, `Layouts`, `Model explorer`
- **[Display folders, summarization and data categories](./en/field-properties/SKILL.md)** — Organize model fields and define their default aggregation, format and rendering. `Display folder`, `Summarization`, `Data category`, `Image URL`
- **[Hierarchy levels and Sort by column](./en/hierarchy-sort/SKILL.md)** — Order month labels by number and control whether a drill retains parent groups. `Hierarchy`, `Sort by column`, `Drill down`, `Month order`

### DAX & Calculations

- **[Measures, calculated columns and calculated tables](./en/model-calculations/SKILL.md)** — Choose an evaluation context and decide which results to store in an Import model. `DAX`, `Measures`, `Calculated columns`, `Calculated tables`, `Row context`
- **[CALCULATE, context transition and visual totals](./en/calculate-context/SKILL.md)** — Choose which filters a denominator removes and which selections it retains. `CALCULATE`, `Filter context`, `ALLSELECTED`, `ALLEXCEPT`, `REMOVEFILTERS`
- **[SUMX, AVERAGEX, RANKX and VAR debugging](./en/iterators-variables/SKILL.md)** — Set the iteration grain, choose tie behavior and inspect intermediate DAX results. `DAX`, `SUMX`, `AVERAGEX`, `RANKX`, `VAR`
- **[Year-to-date, prior periods and rolling windows](./en/time-intelligence/SKILL.md)** — Build classic date-column measures with cumulative, shifted and trailing periods. `Time intelligence`, `TOTALYTD`, `SAMEPERIODLASTYEAR`, `DATEADD`, `DATESINPERIOD`
- **[Calculation groups and dynamic format strings](./en/calculation-groups/SKILL.md)** — Apply a reusable time transformation to explicit measures and format each item independently. `Calculation group`, `Calculation items`, `SELECTEDMEASURE`, `Dynamic format string`
- **[Visual calculations over the displayed matrix](./en/visual-calculations/SKILL.md)** — Compute running totals, moving averages and parent shares along a visual axis. `Visual calculations`, `RUNNINGSUM`, `MOVINGAVERAGE`, `PREVIOUS`, `COLLAPSE`
- **[DAX query view and query-scoped measures](./en/dax-query-view/SKILL.md)** — Run table expressions and promote selected measure definitions to an editable model. `DAX query view`, `EVALUATE`, `DEFINE MEASURE`, `Quick queries`
- **[TMDL view for bulk metadata edits](./en/tmdl-scripts/SKILL.md)** — Script selected objects, compare the model diff and apply formatting changes. `TMDL view`, `createOrReplace`, `Metadata`, `formatString`
- **[Numeric range parameters and what-if measures](./en/numeric-range/SKILL.md)** — Generate selectable values and feed the current choice into a measure. `What-if`, `Numeric range`, `SELECTEDVALUE`

### Visuals & Analytics

- **[On-object interaction and field wells](./en/on-object-building/SKILL.md)** — Switch from automatic visual suggestions to explicit axis, legend and value assignments. `On-object interaction`, `Visualizations`, `Field wells`
- **[Conditional colors, data bars, icons and links](./en/conditional-formatting/SKILL.md)** — Drive a table or matrix cell's appearance from an aggregated value or DAX expression. `Conditional formatting`, `Data bars`, `Icons`, `Field value`, `Web URL`
- **[Small multiples and synchronized axes](./en/small-multiples/SKILL.md)** — Partition one chart into comparable panels and control grid density. `Small multiples`, `Grid`, `Axes`
- **[Reference lines, trends and error bars](./en/analytics-lines/SKILL.md)** — Compare a series with a fixed target, a dynamic statistic or per-point bounds. `Analytics`, `Constant line`, `Trend line`, `Error bars`
- **[Line chart forecasts and anomaly detection](./en/forecast-anomalies/SKILL.md)** — Separate a future confidence band from unusual points in observed history. `Forecast`, `Anomaly detection`, `Line chart`
- **[Dynamic titles and smart narrative values](./en/dynamic-text/SKILL.md)** — Bind a visual title and editable narrative text to filter-aware measures. `Dynamic titles`, `Smart narrative`, `SELECTEDVALUE`
- **[JSON report themes and visual overrides](./en/report-themes/SKILL.md)** — Transfer palette and style defaults and restore inheritance for edited properties. `Report themes`, `JSON`, `dataColors`, `visualStyles`
- **[Mobile layout and independent format overrides](./en/mobile-layout/SKILL.md)** — Arrange existing visuals on a phone canvas and detach individual style properties. `Mobile layout`, `Page visuals`, `Formatting`

### Filters & Interactivity

- **[Filter scopes, locks and hidden cards](./en/filter-scopes/SKILL.md)** — Apply report, page and visual constraints while controlling which cards readers can change. `Filters pane`, `Visual filters`, `Page filters`, `Lock filter`
- **[Slicer styles, hierarchies and relative dates](./en/slicer-styles/SKILL.md)** — Match categorical, numeric and rolling date selections to the field type. `Slicer`, `Dropdown`, `Between`, `Relative date`, `Hierarchy`
- **[Sync slicers and page visibility](./en/sync-slicers/SKILL.md)** — Share a selection across pages independently of where the control is shown. `Sync slicers`, `Visibility`, `Page filters`
- **[Edit interactions by source and target](./en/edit-interactions/SKILL.md)** — Assign filter, highlight or no response separately for each directed visual pair. `Edit interactions`, `Cross-filter`, `Cross-highlight`
- **[Field parameters for dynamic axes and measures](./en/field-parameters/SKILL.md)** — Bind two independent slicers to the grouping and value fields of one visual. `Field parameters`, `Dynamic axis`, `NAMEOF`, `Measure switcher`
- **[Bookmarks and Selection pane visibility toggles](./en/bookmark-visibility/SKILL.md)** — Toggle layers with buttons while preserving the reader's slicer choices. `Bookmarks`, `Selection pane`, `Selected visuals`, `Buttons`
- **[Page navigators and conditional button destinations](./en/button-navigation/SKILL.md)** — Choose automatic page links, bookmark groups or a destination driven by a measure. `Page navigation`, `Bookmark navigator`, `Button action`
- **[Drillthrough filters, extra context and Back](./en/drillthrough-pages/SKILL.md)** — Pass a selected key to a detail page and choose which surrounding filters travel with it. `Drillthrough`, `Keep all filters`, `Back button`
- **[Report page tooltips and field matching](./en/report-page-tooltips/SKILL.md)** — Build a compact hover page and control its automatic or explicit assignment. `Report page tooltip`, `Tooltip fields`, `Hover`
- **[Keyboard focus, visual layers and stacking order](./en/keyboard-focus/SKILL.md)** — Navigate report sections and data points, then adjust placement from the keyboard. `Windows`, `Keyboard shortcuts`, `Selection pane`

### Performance & Publish

- **[Performance Analyzer timings and DAX replay](./en/performance-analyzer/SKILL.md)** — Separate model latency, rendering and waiting before editing a visual query. `Performance Analyzer`, `Copy query`, `DAX query view`
- **[Static and dynamic row-level security](./en/row-level-security/SKILL.md)** — Define model roles, test a user principal name and assign service members. `RLS`, `Manage roles`, `View as roles`, `USERPRINCIPALNAME`
- **[Incremental refresh windows and partition boundaries](./en/incremental-refresh/SKILL.md)** — Bind RangeStart and RangeEnd, then separate retained history from the refresh interval. `Incremental refresh`, `RangeStart`, `RangeEnd`, `Partitions`
- **[PBIX files, PBIT templates and PBIP projects](./en/project-formats/SKILL.md)** — Choose a working file, a reusable definition or a Git-friendly folder structure. `PBIX`, `PBIT`, `PBIP`, `Git`, `TMDL`
- **[PDF pages and static PowerPoint export](./en/export-pdf-powerpoint/SKILL.md)** — Choose the Desktop or service export path and control the captured report state. `Export`, `PDF`, `PowerPoint`, `Current values`
- **[Publish to a workspace and replace a semantic model](./en/publish-workspace/SKILL.md)** — Distinguish local model publication, connected reports and service-side refresh. `Publish`, `Workspace`, `Semantic model`, `Power BI service`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### Power Query 清洗

- **[应用的步骤与查询折叠边界](./zh-CN/applied-steps-folding/SKILL.md)** — 逐步定位 Power Query 能交给数据源执行的转换。 `Power Query`, `应用的步骤`, `查询折叠`, `查看本机查询`
- **[列类型与区域设置转换](./zh-CN/types-locale/SKILL.md)** — 按源数据的日期和小数写法解析文本，保留标识符的前导零。 `Power Query`, `数据类型`, `使用区域设置`
- **[拆分列、提取文本与从示例添加列](./zh-CN/split-extract-examples/SKILL.md)** — 按分隔符生成多列、多行或一个派生值。 `Power Query`, `拆分列`, `提取`, `从示例添加列`
- **[透视、逆透视与动态列集](./zh-CN/pivot-unpivot/SKILL.md)** — 把列标题转成属性行，转回宽表时处理重复单元格。 `Power Query`, `逆透视列`, `取消透视其他列`, `透视列`
- **[分组依据与嵌套表输出](./zh-CN/group-by/SKILL.md)** — 按指定键组合计数、总和与明细子表。 `Power Query`, `分组依据`, `所有行`, `Table.Max`
- **[合并查询的联接类型、模糊键与追加查询](./zh-CN/merge-append/SKILL.md)** — 按键匹配行，或按列名纵向堆叠表。 `Power Query`, `合并查询`, `模糊匹配`, `追加查询`
- **[文件夹合并与自动生成的函数](./zh-CN/folder-combine/SKILL.md)** — 先筛选文件列表，再编辑逐个处理二进制文件的示例转换。 `Power Query`, `文件夹`, `合并文件`, `自定义函数`
- **[引用、复制与查询加载设置](./zh-CN/query-dependencies/SKILL.md)** — 建立查询分支，控制哪些结果进入语义模型。 `Power Query`, `引用`, `复制`, `启用加载`
- **[数据源参数与连接设置](./zh-CN/source-parameters/SKILL.md)** — 切换服务器或文件夹，复用后续转换步骤。 `Power Query`, `管理参数`, `数据源设置`

### 数据建模

- **[Desktop 各视图的操作范围](./zh-CN/desktop-views/SKILL.md)** — 按任务选择视图，区分已加载的行、模型定义与查询结果。 `报表视图`, `表视图`, `模型视图`, `DAX`, `TMDL`
- **[复合模型中的导入、DirectQuery 与双重存储](./zh-CN/storage-modes/SKILL.md)** — 根据查询涉及的表和关系，判断数据来自缓存还是源端。 `获取数据`, `导入`, `DirectQuery`, `双模式`, `复合模型`
- **[星型架构、基数与交叉筛选方向](./zh-CN/relationship-direction/SKILL.md)** — 确定唯一键并控制维度筛选向事实表的传播。 `星型架构`, `关系`, `基数`, `交叉筛选方向`
- **[活动路径、角色扮演日期维度与 USERELATIONSHIP](./zh-CN/date-roles/SKILL.md)** — 为一个度量值切换日期键，或提供两个独立的日期切片器。 `角色扮演维度`, `非活动关系`, `USERELATIONSHIP`
- **[标记为日期表与自动日期/时间](./zh-CN/mark-date-table/SKILL.md)** — 为经典时间智能指定统一日历，替换隐藏的日期层次结构。 `标记为日期表`, `自动日期/时间`, `时间智能`
- **[模型关系图、布局与批量属性](./zh-CN/model-layouts/SKILL.md)** — 单独查看一组相关表，并批量修改共同属性。 `模型视图`, `布局`, `模型资源管理器`
- **[显示文件夹、汇总与数据类别](./zh-CN/field-properties/SKILL.md)** — 组织模型字段，设置默认汇总方式、显示格式与呈现方式。 `显示文件夹`, `汇总`, `数据类别`, `图像 URL`
- **[层次结构与按列排序](./zh-CN/hierarchy-sort/SKILL.md)** — 按月份编号排列月份名称，控制下钻时是否保留父级分组。 `层次结构`, `按列排序`, `向下钻取`, `月份排序`

### DAX 与计算

- **[度量值、计算列与计算表](./zh-CN/model-calculations/SKILL.md)** — 按求值上下文和存储需求选择导入模型的计算方式。 `DAX`, `度量值`, `计算列`, `计算表`, `行上下文`
- **[CALCULATE、上下文转换与视觉对象总计](./zh-CN/calculate-context/SKILL.md)** — 指定分母移除哪些筛选，以及保留哪些外部选择。 `CALCULATE`, `筛选上下文`, `ALLSELECTED`, `ALLEXCEPT`, `REMOVEFILTERS`
- **[SUMX、AVERAGEX、RANKX 与 VAR 调试](./zh-CN/iterators-variables/SKILL.md)** — 选择迭代粒度和并列排名规则，检查 DAX 中间结果。 `DAX`, `SUMX`, `AVERAGEX`, `RANKX`, `VAR`
- **[年初至今、同期与滚动窗口](./zh-CN/time-intelligence/SKILL.md)** — 使用经典日期列写法构建累计、平移与滚动期间度量值。 `时间智能`, `TOTALYTD`, `SAMEPERIODLASTYEAR`, `DATEADD`, `DATESINPERIOD`
- **[计算组与动态格式字符串](./zh-CN/calculation-groups/SKILL.md)** — 对多个显式度量值复用时间计算，并单独指定各计算项的格式。 `计算组`, `计算项`, `SELECTEDMEASURE`, `动态格式字符串`
- **[基于视觉对象矩阵的视觉计算](./zh-CN/visual-calculations/SKILL.md)** — 沿视觉对象的轴计算累计、移动平均和父级占比。 `视觉计算`, `RUNNINGSUM`, `MOVINGAVERAGE`, `PREVIOUS`, `COLLAPSE`
- **[DAX 查询视图与查询范围度量值](./zh-CN/dax-query-view/SKILL.md)** — 运行表表达式，将选定的度量值定义写入可编辑模型。 `DAX 查询视图`, `EVALUATE`, `DEFINE MEASURE`, `快速查询`
- **[用 TMDL 视图批量编辑元数据](./zh-CN/tmdl-scripts/SKILL.md)** — 生成所选对象的脚本，对比模型差异后应用格式更改。 `TMDL 视图`, `createOrReplace`, `元数据`, `formatString`
- **[数值范围参数与假设分析度量值](./zh-CN/numeric-range/SKILL.md)** — 生成可选数列，将当前选值传给度量值。 `假设分析`, `数值范围`, `SELECTEDVALUE`

### 视觉对象与分析

- **[对象内交互与字段分配](./zh-CN/on-object-building/SKILL.md)** — 在自动建议图表与手动指定轴、图例和值之间切换。 `对象内交互`, `可视化效果`, `字段区域`
- **[条件格式中的颜色、数据条、图标与链接](./zh-CN/conditional-formatting/SKILL.md)** — 用聚合值或 DAX 表达式控制表格及矩阵单元格的外观。 `条件格式`, `数据条`, `图标`, `字段值`, `Web URL`
- **[多重小图与同步坐标轴](./zh-CN/small-multiples/SKILL.md)** — 按类别拆分图表，用统一坐标轴比较各面板并调整网格密度。 `多重小图`, `网格`, `坐标轴`
- **[参考线、趋势线与误差线](./zh-CN/analytics-lines/SKILL.md)** — 用固定目标、动态统计量或逐点上下界比较序列。 `分析`, `常量线`, `趋势线`, `误差线`
- **[折线图预测与异常检测](./zh-CN/forecast-anomalies/SKILL.md)** — 区分未来预测的置信区间与历史观测中的异常点。 `预测`, `异常检测`, `折线图`
- **[动态标题与智能叙述中的值](./zh-CN/dynamic-text/SKILL.md)** — 将视觉对象标题与可编辑叙述绑定到响应筛选的度量值。 `动态标题`, `智能叙述`, `SELECTEDVALUE`
- **[JSON 报表主题与视觉对象局部格式](./zh-CN/report-themes/SKILL.md)** — 迁移调色板和样式默认值，让单独修改的属性重新继承主题。 `报表主题`, `JSON`, `dataColors`, `visualStyles`
- **[移动布局与独立格式设置](./zh-CN/mobile-layout/SKILL.md)** — 在手机画布重新排布已有视觉对象，单独调整格式属性。 `移动布局`, `页面视觉对象`, `格式`

### 筛选与交互导航

- **[筛选范围、锁定与隐藏筛选卡](./zh-CN/filter-scopes/SKILL.md)** — 按报表、页和视觉对象施加限制，控制读者可修改的筛选卡。 `筛选器窗格`, `视觉对象筛选器`, `页面筛选器`, `锁定筛选器`
- **[切片器样式、层次结构与相对日期](./zh-CN/slicer-styles/SKILL.md)** — 按字段类型配置分类、数值区间或滚动日期选择。 `切片器`, `下拉列表`, `介于`, `相对日期`, `层次结构`
- **[同步切片器与页面可见性](./zh-CN/sync-slicers/SKILL.md)** — 独立设置哪些页共享选择、哪些页显示控件。 `同步切片器`, `可见性`, `页面筛选器`
- **[按来源和目标编辑交互](./zh-CN/edit-interactions/SKILL.md)** — 逐对指定视觉对象之间的筛选、突出显示或无交互行为。 `编辑交互`, `交叉筛选`, `交叉突出显示`
- **[字段参数切换动态轴与度量值](./zh-CN/field-parameters/SKILL.md)** — 用两个独立切片器切换同一视觉对象的分组与值字段。 `字段参数`, `动态轴`, `NAMEOF`, `度量值切换`
- **[书签与选择窗格的显隐切换](./zh-CN/bookmark-visibility/SKILL.md)** — 用按钮切换图层，同时保留读者的切片器选择。 `书签`, `选择窗格`, `所选视觉对象`, `按钮`
- **[页面导航器与动态按钮目标](./zh-CN/button-navigation/SKILL.md)** — 选择自动页面链接、书签组或由度量值决定的跳转目标。 `页面导航`, `书签导航器`, `按钮操作`
- **[钻取筛选器、附加上下文与返回按钮](./zh-CN/drillthrough-pages/SKILL.md)** — 将所选键传给明细页，控制一并传递的其他筛选条件。 `钻取`, `钻取筛选器`, `返回按钮`
- **[报表工具提示页与字段匹配](./zh-CN/report-page-tooltips/SKILL.md)** — 设计紧凑的悬停页面，设置自动匹配或手动指定。 `报表工具提示`, `工具提示字段`, `悬停`
- **[键盘焦点、视觉对象层级与叠放顺序](./zh-CN/keyboard-focus/SKILL.md)** — 用键盘在报表区域和数据点之间移动，并调整画布对象的位置。 `Windows`, `键盘快捷方式`, `选择窗格`

### 性能、安全与发布

- **[性能分析器计时与 DAX 查询重放](./zh-CN/performance-analyzer/SKILL.md)** — 区分模型耗时、渲染与等待，重放视觉对象生成的查询。 `性能分析器`, `复制查询`, `DAX 查询视图`
- **[静态与动态行级安全性](./zh-CN/row-level-security/SKILL.md)** — 定义模型角色，模拟用户主体名称并在服务中分配成员。 `行级安全性`, `RLS`, `管理角色`, `以角色身份查看`, `USERPRINCIPALNAME`
- **[增量刷新窗口与分区边界](./zh-CN/incremental-refresh/SKILL.md)** — 绑定 RangeStart 和 RangeEnd，区分历史保留期与刷新期。 `增量刷新`, `RangeStart`, `RangeEnd`, `分区`
- **[PBIX 文件、PBIT 模板与 PBIP 项目](./zh-CN/project-formats/SKILL.md)** — 选择工作文件、可复用定义或便于 Git 比较的项目目录。 `PBIX`, `PBIT`, `PBIP`, `Git`, `TMDL`
- **[导出 PDF 页面与静态 PowerPoint](./zh-CN/export-pdf-powerpoint/SKILL.md)** — 选择 Desktop 或服务端导出路径，控制要保留的报表状态。 `导出`, `PDF`, `PowerPoint`, `当前值`
- **[发布到工作区与替换语义模型](./zh-CN/publish-workspace/SKILL.md)** — 区分本地模型发布、连接已有模型的报表和服务端刷新。 `发布`, `工作区`, `语义模型`, `Power BI 服务`
