# Microsoft Excel — Skills Index

Build workbooks with structured tables, dynamic formulas, Power Query, PivotTables and charts.

用表格、动态数组公式和 Power Query 整理数据，用数据透视表和图表制作分析报表。

- **Category**: `office`
- **Languages**: `en`, `zh-CN`
- **Skills**: 62

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Data Preparation

- **[Excel table calculated columns and filter-aware totals with SUBTOTAL](./en/structured-table-totals/SKILL.md)** — Use current-row references, automatic formula fill and SUBTOTAL function numbers 9 and 109. `Excel table`, `structured references`, `calculated column`, `Total Row`, `SUBTOTAL`
- **[UTF-8 CSV import and text column type control](./en/utf8-csv-identifiers/SKILL.md)** — Set File Origin and disable automatic type conversion to preserve Chinese text, leading zeros and long identifiers. `UTF-8`, `CSV`, `Power Query`, `leading zeros`, `text import`
- **[Text to Columns and pattern-based Flash Fill](./en/text-columns-flash-fill/SKILL.md)** — Configure delimiters and text types in the wizard, then infer new output from adjacent examples. `Text to Columns`, `Flash Fill`, `delimiters`, `leading zeros`
- **[Go To Special for blank cells and relative fill-down formulas](./en/fill-blank-labels/SKILL.md)** — Select discontiguous blanks, enter relative references in one pass and replace formulas with values before sorting. `Go To Special`, `blanks`, `fill down`, `Paste Special`, `data cleanup`
- **[Advanced Filter criteria ranges and unique record extraction](./en/advanced-filter-extract/SKILL.md)** — Repeat a field header for range tests, combine criteria by row and copy distinct results. `Advanced Filter`, `unique records`, `AND`, `OR`, `criteria range`
- **[Visible cells only and Paste Values for filtered or collapsed ranges](./en/copy-visible-summary/SKILL.md)** — Exclude hidden rows and columns and paste a contiguous snapshot without formulas. `Visible cells only`, `Go To Special`, `Paste Values`, `outline`
- **[Nested Subtotal groups and worksheet outline levels](./en/outline-nested-subtotals/SKILL.md)** — Sort outer and inner keys, preserve existing subtotals and expand or remove outline levels. `Subtotal`, `Outline`, `grouping`, `nested totals`
- **[Consolidate by row and column labels across worksheets](./en/consolidate-by-label/SKILL.md)** — Match labels across differently ordered ranges and choose between a snapshot and linked detail. `Consolidate`, `multiple worksheets`, `category labels`, `source links`, `3-D reference`
- **[Two-list reconciliation with UNIQUE, VSTACK and COUNTIF](./en/reconcile-list-counts/SKILL.md)** — Build a union of keys and filter count differences, including repeated keys present in both lists. `UNIQUE`, `VSTACK`, `COUNTIF`, `reconciliation`, `duplicate counts`
- **[Data Validation lists linked by dynamic spill references](./en/dependent-dropdowns/SKILL.md)** — Use SORT, UNIQUE and FILTER as list sources and flag stale selections with XMATCH. `dynamic arrays`, `FILTER`, `UNIQUE`, `SORT`, `Data Validation`
- **[Custom Data Validation for fixed-length unique identifiers](./en/validate-unique-codes/SKILL.md)** — Combine a formula rule and Stop alert, then audit pasted values that may bypass validation. `Data Validation`, `COUNTIF`, `unique codes`, `Stop`

### Formulas & Arrays

- **[SUMIFS and COUNTIFS with mixed references and date boundaries](./en/monthly-criteria-report/SKILL.md)** — Lock row and column headers independently and use an exclusive upper bound for timestamps. `SUMIFS`, `COUNTIFS`, `EDATE`, `mixed references`
- **[Conditional weighted averages with SUMPRODUCT and SUMIF](./en/weighted-unit-cost/SKILL.md)** — Apply the same criterion to the weighted sum and total weight and handle zero denominators. `SUMPRODUCT`, `weighted average`, `weighted sum`, `criteria`
- **[Multi-criteria lookups and approximate matches with XLOOKUP and INDEX/MATCH](./en/multi-criteria-lookup/SKILL.md)** — Multiply Boolean arrays for exact matches and set XLOOKUP’s match mode for lower or upper bounds. `XLOOKUP`, `INDEX`, `MATCH`, `multiple criteria`, `approximate match`
- **[Elapsed time with MOD and cumulative [h]:mm formats](./en/overnight-timesheet/SKILL.md)** — Calculate midnight crossings, display totals above 24 hours and convert day fractions into decimal hours. `elapsed time`, `MOD`, `elapsed hours`, `decimal hours`
- **[WORKDAY.INTL and NETWORKDAYS.INTL with custom work calendars](./en/workday-custom-calendar/SKILL.md)** — Define a weekend mask, exclude holidays and handle irregular working weekends with a date list. `WORKDAY.INTL`, `NETWORKDAYS.INTL`, `holidays`, `deadlines`
- **[SEQUENCE and WEEKDAY for dynamic calendar grids](./en/monthly-calendar-grid/SKILL.md)** — Calculate the start of a week and apply formula rules across a six-week spill range. `SEQUENCE`, `WEEKDAY`, `calendar`, `conditional formatting`
- **[FILTER, SORTBY and TAKE for multi-key top-N results](./en/filter-ranked-orders/SKILL.md)** — Combine Boolean filters, define tie-breaking keys and limit the number of returned rows. `FILTER`, `SORTBY`, `TAKE`, `top N`, `spill range`
- **[VSTACK and HSTACK with column reordering and source labels](./en/stack-branch-tables/SKILL.md)** — Align array columns with CHOOSECOLS and generate a label for every row before stacking. `VSTACK`, `HSTACK`, `CHOOSECOLS`, `dynamic arrays`
- **[GROUPBY and PIVOTBY dynamic summaries and cross-tabs](./en/groupby-pivotby-sales/SKILL.md)** — Set field headers, sort direction, filter arrays and total depth in spill formulas. `GROUPBY`, `PIVOTBY`, `dynamic arrays`, `cross-tab`
- **[TEXTSPLIT and TEXTJOIN with mixed delimiters and deduplication](./en/split-clean-rejoin-tags/SKILL.md)** — Normalize delimiters, split into rows, trim whitespace and join distinct values in first-seen order. `TEXTSPLIT`, `TEXTJOIN`, `SUBSTITUTE`, `UNIQUE`, `tags`
- **[REGEXEXTRACT, REGEXREPLACE and REGEXTEST for text cleanup](./en/regex-order-codes/SKILL.md)** — Control match boundaries, case sensitivity and capture mode before validating the normalized text. `REGEXEXTRACT`, `REGEXREPLACE`, `REGEXTEST`, `PCRE2`
- **[LET variables and reusable named LAMBDA functions](./en/let-lambda-tier-fee/SKILL.md)** — Bind intermediate results, test parameter order and register a callable formula with Define Name. `LET`, `LAMBDA`, `Define Name`, `parameter binding`
- **[SCAN and LAMBDA for cumulative arrays and threshold detection](./en/scan-running-balance/SKILL.md)** — Supply an initial value, carry the result between rows and use XLOOKUP to locate the first threshold crossing. `SCAN`, `LAMBDA`, `accumulator`, `threshold`
- **[Formula Auditing with Trace Precedents and Evaluate Formula](./en/trace-evaluate-formula/SKILL.md)** — Follow dependency arrows and step through nested expressions to inspect a logical test. `Formula Auditing`, `Trace Precedents`, `Evaluate Formula`

### Power Query

- **[Power Query folder imports and sample file transformations](./en/power-query-folder-combine/SKILL.md)** — Filter files before combining, edit the shared transformation and retain source filenames on refresh. `Power Query`, `From Folder`, `Combine Files`, `sample file`, `refresh`
- **[Power Query type conversion by locale and error isolation](./en/power-query-locale-errors/SKILL.md)** — Apply separate date and number locales and reference the converted query to isolate invalid rows. `Power Query`, `Using Locale`, `Keep Errors`, `date conversion`
- **[Power Query Unpivot Other Columns and Append Queries](./en/power-query-unpivot-append/SKILL.md)** — Preserve key columns, convert variable headers to rows and append queries by column name. `Power Query`, `Unpivot Other Columns`, `Append Queries`, `refresh`, `data cleaning`
- **[Power Query left outer and left anti joins](./en/power-query-merge-audit/SKILL.md)** — Match single or composite keys, expand nested tables and distinguish unmatched rows from empty field values. `Power Query`, `Merge Queries`, `Left Outer`, `Left Anti`, `reconciliation`
- **[Power Query Group By and sorted record selection](./en/power-query-latest-record/SKILL.md)** — Use All Rows and Table.Sort to keep an entire record per key and resolve tied timestamps. `Power Query`, `Group By`, `All Rows`, `Table.Sort`, `deduplication`

### PivotTables

- **[PivotTable grouping by date periods and numeric intervals](./en/pivot-group-dates-bands/SKILL.md)** — Combine date levels and define numeric start, end and interval settings on separate axes. `PivotTable`, `Group`, `quarters`, `bins`, `frequency`
- **[PivotTable Show Values As for parent shares and running totals](./en/pivot-parent-running-total/SKILL.md)** — Repeat a value field to compare raw totals, each item's share of its parent and a running total by base field. `PivotTable`, `Show Values As`, `parent row`, `running total`
- **[PivotTable Difference From and % Difference From for year-over-year comparisons](./en/pivot-year-over-year/SKILL.md)** — Set the base field and previous item to compare corresponding periods and handle missing or zero baselines. `PivotTable`, `YoY`, `Difference From`, `previous year`
- **[PivotTable worksheets with Show Report Filter Pages](./en/pivot-report-filter-pages/SKILL.md)** — Generate a sheet for each report filter item and distinguish refreshing data from creating new sheets. `PivotTable`, `Show Report Filter Pages`, `split worksheets`
- **[PivotChart ranking with Top 10 value filters](./en/pivotchart-top-products/SKILL.md)** — Rank aggregated items by a value field and update the chart with report filters. `PivotChart`, `Top 10`, `Value Filters`, `ranking`
- **[PivotTable calculated fields and slicer report connections](./en/pivot-slicer-dashboard/SKILL.md)** — Create a calculated field and link a slicer to PivotTables that share a cache. `PivotTable`, `slicer`, `calculated field`, `Report Connections`, `dashboard`
- **[PivotTable Timeline filters and GETPIVOTDATA references](./en/pivot-timeline-kpi/SKILL.md)** — Filter a continuous date range and retrieve visible values by field and item instead of worksheet position. `PivotTable`, `Timeline`, `GETPIVOTDATA`, `dashboard`
- **[Data Model relationships and multi-table PivotTables](./en/data-model-relationships/SKILL.md)** — Map foreign keys to unique primary keys and aggregate related tables in Excel for Windows. `Data Model`, `relationships`, `PivotTable`, `foreign key`
- **[Power Pivot DAX measures for ratios of totals](./en/power-pivot-margin-measure/SKILL.md)** — Use SUM and DIVIDE to recalculate ratios for subtotals, grand totals and filtered contexts. `Power Pivot`, `DAX`, `measures`, `DIVIDE`, `ratio of totals`

### Charts & Formatting

- **[Custom number formats for scaling, conditional colors and Chinese units](./en/custom-number-units/SKILL.md)** — Compare display scaling with numeric conversion for 万 and 亿, and use color and condition codes. `Custom number format`, `millions`, `万`, `亿`, `color codes`
- **[Formula-based conditional formatting with mixed references and rule priority](./en/conditional-formatting-rows/SKILL.md)** — Anchor columns for row-wide fills, set Applies to ranges and control how overlapping rules combine. `conditional formatting`, `mixed references`, `TODAY`, `COUNTIF`, `duplicates`
- **[Sparkline groups, shared axis bounds and point markers](./en/sparklines-shared-scale/SKILL.md)** — Compare multiple rows on a common scale and mark each series minimum. `Sparklines`, `line`, `shared axis`, `low point`
- **[Combo charts with a secondary axis and independent scales](./en/secondary-axis-combo/SKILL.md)** — Assign a percentage series to the secondary axis and configure bounds, major units and number formats independently. `combo chart`, `secondary axis`, `clustered column`, `percentage`, `axis bounds`
- **[Dynamic chart series with INDEX-based named ranges](./en/dynamic-named-chart/SKILL.md)** — Use a shared row count to extend named ranges for series values and categories together. `Defined names`, `INDEX`, `dynamic chart`, `COUNTA`
- **[Gantt charts with stacked bars and a hidden start series](./en/gantt-stacked-bars/SKILL.md)** — Use dates as offsets, reverse the category order and set the date axis minimum. `Gantt chart`, `stacked bar`, `dates`, `axis minimum`
- **[Waterfall charts with intermediate totals and connectors](./en/waterfall-profit-bridge/SKILL.md)** — Set individual data points as totals so intermediate and final values start at the baseline. `Waterfall`, `Set as Total`, `connector lines`, `running totals`
- **[Histogram bin widths and overflow thresholds](./en/histogram-bin-limits/SKILL.md)** — Set fixed intervals and check which bins include observations exactly on a boundary. `Histogram`, `bin width`, `outliers`, `frequency`

### What-If Analysis

- **[PMT, IPMT and PPMT for fixed-payment amortization](./en/loan-amortization/SKILL.md)** — Align rate and period units, apply cash-flow signs and calculate principal outstanding by period. `PMT`, `IPMT`, `PPMT`, `amortization`
- **[XIRR and XNPV for irregular cash-flow dates](./en/irregular-cash-flows/SKILL.md)** — Pair amounts with dates, set a discount rate and check the XIRR result against a zero net present value. `XIRR`, `XNPV`, `cash flow`, `annual return`
- **[Goal Seek for a single changing input](./en/goal-seek-break-even/SKILL.md)** — Work backward from a formula target, keep or revert the solution and check integer boundaries. `Goal Seek`, `What-If Analysis`, `target value`
- **[One- and two-variable Data Tables for sensitivity analysis](./en/what-if-data-tables/SKILL.md)** — Map row and column test values to model inputs and recalculate a complete sensitivity matrix. `What-If Analysis`, `Data Table`, `sensitivity`, `two variables`
- **[Scenario Manager input sets and summary reports](./en/scenario-comparison/SKILL.md)** — Store multiple input sets, switch the active values and compare result cells in a static summary. `Scenario Manager`, `What-If Analysis`, `Scenario Summary`
- **[Solver linear optimization with integer constraints](./en/solver-production-mix/SKILL.md)** — Connect a SUMPRODUCT objective to variable cells and configure Simplex LP bounds and integer constraints. `Solver`, `Simplex LP`, `SUMPRODUCT`, `integer constraints`
- **[Analysis ToolPak linear regression and residual plots](./en/regression-analysis-toolpak/SKILL.md)** — Set dependent and independent ranges, interpret coefficients and inspect the residual output. `Analysis ToolPak`, `Regression`, `coefficients`, `residuals`
- **[Forecast Sheet seasonality, backtesting and FORECAST.ETS](./en/seasonal-forecast-sheet/SKILL.md)** — Set forecast dates and interval bounds, then compare withheld observations with predictions. `Forecast Sheet`, `FORECAST.ETS`, `seasonality`, `confidence interval`

### Workbook Tools

- **[Freeze Panes and saved filter layouts in Custom Views](./en/freeze-compare-views/SKILL.md)** — Choose the first scrolling cell on either platform and save hidden rows, columns and filters on Windows. `Freeze Panes`, `Custom Views`, `filters`, `hidden columns`
- **[Sheet View and Show Changes in shared workbooks](./en/shared-sheet-views/SKILL.md)** — Save independent sorts and filters and inspect shared cell edits by range. `Sheet View`, `Show Changes`, `co-authoring`, `OneDrive`
- **[Grouped worksheets for simultaneous formula and format edits](./en/grouped-sheet-formulas/SKILL.md)** — Select contiguous or separate tabs and apply the same relative formulas to matching ranges. `Group worksheets`, `Ungroup Sheets`, `formulas`, `monthly templates`
- **[Workbook Links source replacement and external reference repair](./en/repair-workbook-links/SKILL.md)** — Locate linked formulas, refresh their values and distinguish replacing a source from breaking a link. `Workbook Links`, `Change Source`, `external references`
- **[Protect Sheet with unlocked input ranges and hidden formulas](./en/protect-input-cells/SKILL.md)** — Set cell protection flags, restrict selection and control which ranges remain editable. `Protect Sheet`, `Locked`, `Hidden`, `input cells`
- **[Macro Recorder relative references and storage options](./en/record-relative-macro/SKILL.md)** — Record offsets from the active cell and choose between a macro-enabled file and the Personal Macro Workbook. `Macro Recorder`, `relative references`, `VBA`, `xlsm`
- **[Print area, repeating titles and single-page width scaling](./en/print-repeating-headers/SKILL.md)** — Repeat headers across vertical page breaks while constraining only the printed width. `Print Area`, `Print Titles`, `Page Setup`, `scaling`, `pagination`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 数据准备

- **[Excel 表格：结构化引用、计算列与筛选汇总](./zh-CN/structured-table-totals/SKILL.md)** — 用当前行引用自动填充计算列，对比 SUBTOTAL 参数 9 和 109 对隐藏行的处理。 `Excel 表格`, `结构化引用`, `计算列`, `汇总行`, `SUBTOTAL`
- **[UTF-8 CSV 导入：字符编码与文本列类型](./zh-CN/utf8-csv-identifiers/SKILL.md)** — 指定文件编码并控制类型检测，保留中文、前导零和超过 15 位的编号。 `UTF-8`, `CSV`, `Power Query`, `前导零`, `中文乱码`
- **[分列与快速填充：分隔符、列类型和示例模式](./zh-CN/text-columns-flash-fill/SKILL.md)** — 用分列向导控制分隔符和列类型，再通过相邻示例提取或重排字段。 `分列`, `快速填充`, `分隔符号`, `前导零`
- **[定位条件：批量填充空值与选择性粘贴数值](./zh-CN/fill-blank-labels/SKILL.md)** — 定位不连续的空单元格，批量引用上一行，在排序前将公式转换为数值。 `定位条件`, `空值`, `批量填充`, `选择性粘贴`, `数据清洗`
- **[高级筛选：与或条件区域及不重复记录提取](./zh-CN/advanced-filter-extract/SKILL.md)** — 用重复表头限定区间，按行组合与或条件，将不重复结果复制到其他区域。 `高级筛选`, `不重复记录`, `与或条件`, `条件区域`
- **[定位可见单元格：复制折叠或筛选后的数值](./zh-CN/copy-visible-summary/SKILL.md)** — 排除隐藏行列，将可见结果紧凑粘贴为不带公式的数值。 `可见单元格`, `定位条件`, `粘贴数值`, `分级显示`
- **[分类汇总：嵌套分组与分级显示](./zh-CN/outline-nested-subtotals/SKILL.md)** — 按外层和内层键排序，保留已有分类汇总，按级别展开或移除汇总。 `分类汇总`, `分级显示`, `分组`, `多级汇总`
- **[合并计算：按首行与最左列跨表汇总](./zh-CN/consolidate-by-label/SKILL.md)** — 按标签匹配顺序不同的区域，区分静态汇总、源数据链接和同位置求和。 `合并计算`, `多工作表汇总`, `分类汇总`, `源数据链接`, `三维引用`
- **[双表核对：合并唯一键与比较出现次数](./zh-CN/reconcile-list-counts/SKILL.md)** — 合并两列键并去重，按出现次数筛出缺项和重复次数不一致的记录。 `UNIQUE`, `VSTACK`, `COUNTIF`, `对账`, `重复次数`
- **[数据验证：用溢出引用建立联动下拉列表](./zh-CN/dependent-dropdowns/SKILL.md)** — 用 SORT、UNIQUE、FILTER 生成两级序列来源，借助 XMATCH 检出已失效的选择。 `动态数组`, `FILTER`, `UNIQUE`, `SORT`, `数据验证`
- **[自定义数据验证：限定位数、字符类型与唯一性](./zh-CN/validate-unique-codes/SKILL.md)** — 组合文本、长度和重复检查，设置停止警告，并复核可能绕过验证的粘贴数据。 `数据验证`, `COUNTIF`, `唯一编号`, `停止`

### 公式与数组

- **[SUMIFS 与 COUNTIFS：多条件汇总与日期区间](./zh-CN/monthly-criteria-report/SKILL.md)** — 分别锁定行列标题，以含起点、不含终点的时间区间统计金额和笔数。 `SUMIFS`, `COUNTIFS`, `EDATE`, `混合引用`
- **[SUMPRODUCT 与 SUMIF：按条件计算加权平均值](./zh-CN/weighted-unit-cost/SKILL.md)** — 为加权和与权重合计指定相同条件，处理权重合计为零的情形。 `SUMPRODUCT`, `加权平均`, `加权和`, `条件汇总`
- **[多条件查找与区间近似匹配（XLOOKUP / INDEX+MATCH）](./zh-CN/multi-criteria-lookup/SKILL.md)** — 将多个条件相乘定位匹配行，按区间下限或上限设置 XLOOKUP 的匹配模式。 `XLOOKUP`, `INDEX`, `MATCH`, `多条件查找`, `近似匹配`
- **[跨日时间差：MOD 与累计时长格式 [h]:mm](./zh-CN/overnight-timesheet/SKILL.md)** — 处理跨零点时间差，显示超过 24 小时的合计，并将日期小数换算成小时数。 `时间差`, `MOD`, `跨日`, `累计时长`
- **[WORKDAY.INTL 与 NETWORKDAYS.INTL：自定义工作日历](./zh-CN/workday-custom-calendar/SKILL.md)** — 用七位掩码自定义周末，排除节假日，用实际工作日清单处理调休补班。 `WORKDAY.INTL`, `NETWORKDAYS.INTL`, `调休`, `工作日`
- **[SEQUENCE 与 WEEKDAY：动态月历与日期标记](./zh-CN/monthly-calendar-grid/SKILL.md)** — 按指定星期计算月历起点，用条件格式标记六周溢出区域中的跨月日期和指定日期。 `SEQUENCE`, `WEEKDAY`, `动态日历`, `条件格式`
- **[FILTER、SORTBY 与 TAKE：多条件筛选和前 N 项](./zh-CN/filter-ranked-orders/SKILL.md)** — 组合布尔条件，设置同值时的次级排序键，限制返回行数并处理空结果。 `FILTER`, `SORTBY`, `TAKE`, `前十名`, `溢出区域`
- **[VSTACK 与 HSTACK：列重排、数组拼接与来源标记](./zh-CN/stack-branch-tables/SKILL.md)** — 用 CHOOSECOLS 统一列序，逐行生成来源标签，避免数组高度不一致产生填充值。 `VSTACK`, `HSTACK`, `CHOOSECOLS`, `动态数组`
- **[GROUPBY 与 PIVOTBY：动态分组汇总与交叉表](./zh-CN/groupby-pivotby-sales/SKILL.md)** — 控制标题、排序方向、筛选数组和总计层级，生成自动重算的汇总区域。 `GROUPBY`, `PIVOTBY`, `动态数组`, `交叉汇总`
- **[TEXTSPLIT 与 TEXTJOIN：混合分隔符拆分、去重和合并](./zh-CN/split-clean-rejoin-tags/SKILL.md)** — 统一中英文分隔符，纵向拆分并清除空格，再按首次出现顺序合并不重复项。 `TEXTSPLIT`, `TEXTJOIN`, `SUBSTITUTE`, `UNIQUE`, `标签清洗`
- **[正则文本处理：提取、替换与整串验证](./zh-CN/regex-order-codes/SKILL.md)** — 设置匹配边界、大小写和返回模式，清理分隔符后验证完整字符串。 `REGEXEXTRACT`, `REGEXREPLACE`, `REGEXTEST`, `正则表达式`
- **[LET 与 LAMBDA：局部变量与工作簿自定义函数](./zh-CN/let-lambda-tier-fee/SKILL.md)** — 用 LET 保存中间结果，就地测试 LAMBDA 参数顺序，再通过定义名称注册函数。 `LET`, `LAMBDA`, `定义名称`, `参数绑定`
- **[SCAN 与 LAMBDA：逐行累计与首次越界定位](./zh-CN/scan-running-balance/SKILL.md)** — 指定初值并逐行传递累计结果，用 XLOOKUP 查找首次越界的位置。 `SCAN`, `LAMBDA`, `累计值`, `阈值`
- **[公式审核：追踪引用、追踪从属与公式求值](./zh-CN/trace-evaluate-formula/SKILL.md)** — 沿箭头追踪多级依赖，分步查看嵌套表达式和逻辑测试的求值过程。 `公式审核`, `追踪引用单元格`, `公式求值`

### 获取和转换

- **[Power Query：从文件夹合并文件与转换示例文件](./zh-CN/power-query-folder-combine/SKILL.md)** — 先筛选文件清单，再编辑共用的示例转换，刷新时保留每行来源文件名。 `Power Query`, `从文件夹`, `合并文件`, `示例文件`, `刷新`
- **[Power Query：按区域设置转换类型与保留错误](./zh-CN/power-query-locale-errors/SKILL.md)** — 分别设置日期和数字的源地区，引用转换结果，单独保留出错行。 `Power Query`, `使用区域设置`, `保留错误`, `日期转换`
- **[Power Query：逆透视其他列与追加查询](./zh-CN/power-query-unpivot-append/SKILL.md)** — 保留标识列，将其余列的标题转为行值，再按列名对齐并追加查询。 `Power Query`, `逆透视其他列`, `追加查询`, `数据清洗`, `全部刷新`
- **[Power Query：左外部联接与左反联接](./zh-CN/power-query-merge-audit/SKILL.md)** — 按单键或复合键匹配，展开嵌套表，区分未匹配记录与已匹配的空字段。 `Power Query`, `合并查询`, `左外部`, `左反`, `对账`
- **[Power Query：分组依据与组内排序取首行](./zh-CN/power-query-latest-record/SKILL.md)** — 用所有行保留组内明细，通过 Table.Sort 多列排序，为每个键取出完整记录。 `Power Query`, `分组依据`, `所有行`, `Table.Sort`, `去重`

### 数据透视表

- **[数据透视表：日期周期与数值区间组合](./zh-CN/pivot-group-dates-bands/SKILL.md)** — 组合年、季度等时间层级，在另一轴设置数值区间的起点、终点和步长。 `数据透视表`, `组合`, `季度`, `区间`, `频数`
- **[数据透视表值显示方式：父行汇总百分比与累计值](./zh-CN/pivot-parent-running-total/SKILL.md)** — 重复添加值字段，并排显示原值、父项占比和按基本字段计算的累计值。 `数据透视表`, `值显示方式`, `父行汇总百分比`, `累计`
- **[数据透视表：用差异与差异百分比计算同比](./zh-CN/pivot-year-over-year/SKILL.md)** — 设置基本字段和上一项，对齐同期数据并识别基期缺失或为零的情况。 `数据透视表`, `同比`, `差异百分比`, `上一个`
- **[数据透视表：按报表筛选项拆分工作表](./zh-CN/pivot-report-filter-pages/SKILL.md)** — 按筛选字段的项目批量生成同布局分表，区分刷新现有数据和新增工作表。 `数据透视表`, `显示报表筛选页`, `拆分工作表`
- **[数据透视图：前 N 项值筛选与动态排序](./zh-CN/pivotchart-top-products/SKILL.md)** — 按值字段的汇总结果筛选前 N 项，随报表筛选条件切换图表排名。 `数据透视图`, `前十项`, `值筛选`, `排名`
- **[数据透视表：计算字段与切片器报表连接](./zh-CN/pivot-slicer-dashboard/SKILL.md)** — 用源字段建立计算字段，通过报表连接让切片器控制共用缓存的多张数据透视表。 `数据透视表`, `切片器`, `计算字段`, `报表连接`, `仪表板`
- **[数据透视表：日程表筛选与 GETPIVOTDATA 取值](./zh-CN/pivot-timeline-kpi/SKILL.md)** — 用日程表筛选连续日期区间，按字段名和项目名提取可见汇总值。 `数据透视表`, `日程表`, `GETPIVOTDATA`, `看板`
- **[数据模型：一对多关系与多表数据透视表](./zh-CN/data-model-relationships/SKILL.md)** — 在 Windows 版中关联外键与唯一主键，跨表拖放字段并识别未匹配记录。 `数据模型`, `关系`, `数据透视表`, `外键`
- **[Power Pivot：用 DAX 度量值计算汇总比率](./zh-CN/power-pivot-margin-measure/SKILL.md)** — 用 SUM 和 DIVIDE 按当前筛选上下文重算小计、总计和比率，处理零分母。 `Power Pivot`, `DAX`, `度量值`, `DIVIDE`, `汇总比率`

### 图表与格式

- **[自定义数字格式：百万缩放、万亿单位与条件颜色](./zh-CN/custom-number-units/SKILL.md)** — 区分逗号显示缩放和万、亿数值换算，设置正负零分段及条件颜色代码。 `自定义数字格式`, `百万`, `万`, `亿`, `颜色代码`
- **[条件格式公式：混合引用整行高亮与多规则优先级](./zh-CN/conditional-formatting-rows/SKILL.md)** — 用混合引用按行判断，设置规则应用范围，控制填充色与字体规则的优先级和叠加方式。 `条件格式`, `混合引用`, `TODAY`, `COUNTIF`, `重复值`
- **[迷你图：组合、统一纵轴与数据点标记](./zh-CN/sparklines-shared-scale/SKILL.md)** — 为多行迷你图统一纵轴上下限，标记各系列最低点以比较波动幅度。 `迷你图`, `折线`, `统一坐标轴`, `低点`
- **[组合图：次坐标轴与双轴刻度设置](./zh-CN/secondary-axis-combo/SKILL.md)** — 将百分比系列绘制在次坐标轴上，分别设置两轴的边界、主要单位和数字格式。 `组合图`, `次坐标轴`, `簇状柱形图`, `折线图`, `百分比`
- **[动态图表：用 INDEX 定义可扩展的系列与轴标签](./zh-CN/dynamic-named-chart/SKILL.md)** — 用同一行数计算两个名称的引用终点，使系列值和分类轴标签同步扩展。 `定义名称`, `INDEX`, `动态图表`, `COUNTA`
- **[甘特图：堆积条形图、隐藏起始系列与日期轴](./zh-CN/gantt-stacked-bars/SKILL.md)** — 用日期序列号控制偏移，反转类别顺序并设置时间轴下限。 `甘特图`, `堆积条形图`, `日期`, `坐标轴最小值`
- **[瀑布图：增减项、中间汇总与连接线](./zh-CN/waterfall-profit-bridge/SKILL.md)** — 将指定数据点设为汇总，使小计和总计从零轴起算，保留中间变动柱。 `瀑布图`, `设为汇总`, `连接线`, `累计变动`
- **[直方图：箱宽度、下溢箱与溢出箱](./zh-CN/histogram-bin-limits/SKILL.md)** — 设置固定区间和两端阈值，用边界值核对各箱的计数规则。 `直方图`, `箱宽度`, `异常值`, `频数`

### 模拟分析

- **[PMT、IPMT 与 PPMT：等额本息与逐期摊还](./zh-CN/loan-amortization/SKILL.md)** — 统一利率和期数单位，处理现金流方向，逐期拆分本息并计算剩余本金。 `PMT`, `IPMT`, `PPMT`, `等额本息`
- **[XIRR 与 XNPV：不定期现金流的年化收益与折现](./zh-CN/irregular-cash-flows/SKILL.md)** — 按日期匹配现金流，指定折现率，并用净现值为零的条件复核内部收益率。 `XIRR`, `XNPV`, `不定期现金流`, `年化收益率`
- **[单变量求解：目标单元格、目标值与可变单元格](./zh-CN/goal-seek-break-even/SKILL.md)** — 从公式目标值反推单个输入，选择保留或还原结果并检查整数边界。 `单变量求解`, `模拟分析`, `目标值`
- **[模拟运算表：单变量与双变量敏感性分析](./zh-CN/what-if-data-tables/SKILL.md)** — 区分行输入与列输入，指定模型变量和输出公式，生成敏感性矩阵。 `模拟分析`, `模拟运算表`, `敏感性分析`, `双变量`
- **[方案管理器：可变单元格与方案摘要](./zh-CN/scenario-comparison/SKILL.md)** — 保存多组输入值，切换活动方案并在静态摘要中比较结果单元格。 `方案管理器`, `模拟分析`, `方案摘要`
- **[规划求解：线性目标、约束条件与整数解](./zh-CN/solver-production-mix/SKILL.md)** — 用 SUMPRODUCT 关联目标与决策变量，设置线性约束、非负下限和整数条件。 `规划求解`, `单纯线性规划`, `SUMPRODUCT`, `整数约束`
- **[分析工具库：线性回归与残差图](./zh-CN/regression-analysis-toolpak/SKILL.md)** — 指定因变量与自变量区域，读取回归系数，检查预测值和残差分布。 `分析工具库`, `回归`, `系数`, `残差`
- **[预测工作表：季节性、回测与 FORECAST.ETS](./zh-CN/seasonal-forecast-sheet/SKILL.md)** — 指定预测起止日期、季节周期和置信区间，留出历史数据检验预测偏差。 `预测工作表`, `FORECAST.ETS`, `季节性`, `置信区间`

### 工作簿工具

- **[冻结窗格与自定义视图：行列锁定及筛选布局](./zh-CN/freeze-compare-views/SKILL.md)** — 按活动单元格同时冻结行列，在 Windows 版保存隐藏行列及筛选设置。 `冻结窗格`, `自定义视图`, `筛选`, `隐藏列`
- **[协作工作簿：工作表视图与显示更改](./zh-CN/shared-sheet-views/SKILL.md)** — 单独保存排序和筛选布局，按区域追踪共享单元格的修改记录。 `工作表视图`, `显示更改`, `共同创作`, `OneDrive`
- **[工作表组合：跨表同步填充公式与设置格式](./zh-CN/grouped-sheet-formulas/SKILL.md)** — 组合相邻或不相邻的工作表，同步编辑相同位置并保留各表的相对引用。 `工作表组合`, `取消组合工作表`, `批量公式`, `月报模板`
- **[工作簿链接：查找外部引用、更新与更改源](./zh-CN/repair-workbook-links/SKILL.md)** — 定位外部公式并刷新数值，区分更改源和断开链接对公式的影响。 `工作簿链接`, `更改源`, `外部引用`
- **[保护工作表：解锁输入区域与隐藏公式](./zh-CN/protect-input-cells/SKILL.md)** — 设置锁定和隐藏属性，限制可选区域，保留允许编辑的单元格。 `保护工作表`, `锁定`, `隐藏`, `录入区域`
- **[录制宏：相对引用与宏保存位置](./zh-CN/record-relative-macro/SKILL.md)** — 以活动单元格为起点录制相对操作，区分当前工作簿和个人宏工作簿。 `录制宏`, `相对引用`, `VBA`, `启用宏的工作簿`
- **[页面设置：打印区域、重复标题与单页宽度缩放](./zh-CN/print-repeating-headers/SKILL.md)** — 设置顶端标题行，限制横向页数并保留纵向分页，区分自动缩放与手动分页符。 `打印区域`, `打印标题`, `顶端标题行`, `页面设置`, `缩放`
