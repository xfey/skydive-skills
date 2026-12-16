# Microsoft Excel Skills Index (English)

Build workbooks with structured tables, dynamic formulas, Power Query, PivotTables and charts.

## Data Preparation

- **[Excel table calculated columns and filter-aware totals with SUBTOTAL](./structured-table-totals/SKILL.md)**
  - Use current-row references, automatic formula fill and SUBTOTAL function numbers 9 and 109.
  - `Excel table` · `structured references` · `calculated column` · `Total Row` · `SUBTOTAL`
- **[UTF-8 CSV import and text column type control](./utf8-csv-identifiers/SKILL.md)**
  - Set File Origin and disable automatic type conversion to preserve Chinese text, leading zeros and long identifiers.
  - `UTF-8` · `CSV` · `Power Query` · `leading zeros` · `text import`
- **[Text to Columns and pattern-based Flash Fill](./text-columns-flash-fill/SKILL.md)**
  - Configure delimiters and text types in the wizard, then infer new output from adjacent examples.
  - `Text to Columns` · `Flash Fill` · `delimiters` · `leading zeros`
- **[Go To Special for blank cells and relative fill-down formulas](./fill-blank-labels/SKILL.md)**
  - Select discontiguous blanks, enter relative references in one pass and replace formulas with values before sorting.
  - `Go To Special` · `blanks` · `fill down` · `Paste Special` · `data cleanup`
- **[Advanced Filter criteria ranges and unique record extraction](./advanced-filter-extract/SKILL.md)**
  - Repeat a field header for range tests, combine criteria by row and copy distinct results.
  - `Advanced Filter` · `unique records` · `AND` · `OR` · `criteria range`
- **[Visible cells only and Paste Values for filtered or collapsed ranges](./copy-visible-summary/SKILL.md)**
  - Exclude hidden rows and columns and paste a contiguous snapshot without formulas.
  - `Visible cells only` · `Go To Special` · `Paste Values` · `outline`
- **[Nested Subtotal groups and worksheet outline levels](./outline-nested-subtotals/SKILL.md)**
  - Sort outer and inner keys, preserve existing subtotals and expand or remove outline levels.
  - `Subtotal` · `Outline` · `grouping` · `nested totals`
- **[Consolidate by row and column labels across worksheets](./consolidate-by-label/SKILL.md)**
  - Match labels across differently ordered ranges and choose between a snapshot and linked detail.
  - `Consolidate` · `multiple worksheets` · `category labels` · `source links` · `3-D reference`
- **[Two-list reconciliation with UNIQUE, VSTACK and COUNTIF](./reconcile-list-counts/SKILL.md)**
  - Build a union of keys and filter count differences, including repeated keys present in both lists.
  - `UNIQUE` · `VSTACK` · `COUNTIF` · `reconciliation` · `duplicate counts`
- **[Data Validation lists linked by dynamic spill references](./dependent-dropdowns/SKILL.md)**
  - Use SORT, UNIQUE and FILTER as list sources and flag stale selections with XMATCH.
  - `dynamic arrays` · `FILTER` · `UNIQUE` · `SORT` · `Data Validation` · `dependent dropdown`
- **[Custom Data Validation for fixed-length unique identifiers](./validate-unique-codes/SKILL.md)**
  - Combine a formula rule and Stop alert, then audit pasted values that may bypass validation.
  - `Data Validation` · `COUNTIF` · `unique codes` · `Stop`

## Formulas & Arrays

- **[SUMIFS and COUNTIFS with mixed references and date boundaries](./monthly-criteria-report/SKILL.md)**
  - Lock row and column headers independently and use an exclusive upper bound for timestamps.
  - `SUMIFS` · `COUNTIFS` · `EDATE` · `mixed references`
- **[Conditional weighted averages with SUMPRODUCT and SUMIF](./weighted-unit-cost/SKILL.md)**
  - Apply the same criterion to the weighted sum and total weight and handle zero denominators.
  - `SUMPRODUCT` · `weighted average` · `weighted sum` · `criteria`
- **[Multi-criteria lookups and approximate matches with XLOOKUP and INDEX/MATCH](./multi-criteria-lookup/SKILL.md)**
  - Multiply Boolean arrays for exact matches and set XLOOKUP’s match mode for lower or upper bounds.
  - `XLOOKUP` · `INDEX` · `MATCH` · `multiple criteria` · `approximate match`
- **[Elapsed time with MOD and cumulative [h]:mm formats](./overnight-timesheet/SKILL.md)**
  - Calculate midnight crossings, display totals above 24 hours and convert day fractions into decimal hours.
  - `elapsed time` · `MOD` · `elapsed hours` · `decimal hours`
- **[WORKDAY.INTL and NETWORKDAYS.INTL with custom work calendars](./workday-custom-calendar/SKILL.md)**
  - Define a weekend mask, exclude holidays and handle irregular working weekends with a date list.
  - `WORKDAY.INTL` · `NETWORKDAYS.INTL` · `holidays` · `deadlines`
- **[SEQUENCE and WEEKDAY for dynamic calendar grids](./monthly-calendar-grid/SKILL.md)**
  - Calculate the start of a week and apply formula rules across a six-week spill range.
  - `SEQUENCE` · `WEEKDAY` · `calendar` · `conditional formatting`
- **[FILTER, SORTBY and TAKE for multi-key top-N results](./filter-ranked-orders/SKILL.md)**
  - Combine Boolean filters, define tie-breaking keys and limit the number of returned rows.
  - `FILTER` · `SORTBY` · `TAKE` · `top N` · `spill range`
- **[VSTACK and HSTACK with column reordering and source labels](./stack-branch-tables/SKILL.md)**
  - Align array columns with CHOOSECOLS and generate a label for every row before stacking.
  - `VSTACK` · `HSTACK` · `CHOOSECOLS` · `dynamic arrays`
- **[GROUPBY and PIVOTBY dynamic summaries and cross-tabs](./groupby-pivotby-sales/SKILL.md)**
  - Set field headers, sort direction, filter arrays and total depth in spill formulas.
  - `GROUPBY` · `PIVOTBY` · `dynamic arrays` · `cross-tab`
- **[TEXTSPLIT and TEXTJOIN with mixed delimiters and deduplication](./split-clean-rejoin-tags/SKILL.md)**
  - Normalize delimiters, split into rows, trim whitespace and join distinct values in first-seen order.
  - `TEXTSPLIT` · `TEXTJOIN` · `SUBSTITUTE` · `UNIQUE` · `tags`
- **[REGEXEXTRACT, REGEXREPLACE and REGEXTEST for text cleanup](./regex-order-codes/SKILL.md)**
  - Control match boundaries, case sensitivity and capture mode before validating the normalized text.
  - `REGEXEXTRACT` · `REGEXREPLACE` · `REGEXTEST` · `PCRE2`
- **[LET variables and reusable named LAMBDA functions](./let-lambda-tier-fee/SKILL.md)**
  - Bind intermediate results, test parameter order and register a callable formula with Define Name.
  - `LET` · `LAMBDA` · `Define Name` · `parameter binding`
- **[SCAN and LAMBDA for cumulative arrays and threshold detection](./scan-running-balance/SKILL.md)**
  - Supply an initial value, carry the result between rows and use XLOOKUP to locate the first threshold crossing.
  - `SCAN` · `LAMBDA` · `accumulator` · `threshold`
- **[Formula Auditing with Trace Precedents and Evaluate Formula](./trace-evaluate-formula/SKILL.md)**
  - Follow dependency arrows and step through nested expressions to inspect a logical test.
  - `Formula Auditing` · `Trace Precedents` · `Evaluate Formula`

## Power Query

- **[Power Query folder imports and sample file transformations](./power-query-folder-combine/SKILL.md)**
  - Filter files before combining, edit the shared transformation and retain source filenames on refresh.
  - `Power Query` · `From Folder` · `Combine Files` · `sample file` · `refresh`
- **[Power Query type conversion by locale and error isolation](./power-query-locale-errors/SKILL.md)**
  - Apply separate date and number locales and reference the converted query to isolate invalid rows.
  - `Power Query` · `Using Locale` · `Keep Errors` · `date conversion`
- **[Power Query Unpivot Other Columns and Append Queries](./power-query-unpivot-append/SKILL.md)**
  - Preserve key columns, convert variable headers to rows and append queries by column name.
  - `Power Query` · `Unpivot Other Columns` · `Append Queries` · `refresh` · `data cleaning`
- **[Power Query left outer and left anti joins](./power-query-merge-audit/SKILL.md)**
  - Match single or composite keys, expand nested tables and distinguish unmatched rows from empty field values.
  - `Power Query` · `Merge Queries` · `Left Outer` · `Left Anti` · `reconciliation`
- **[Power Query Group By and sorted record selection](./power-query-latest-record/SKILL.md)**
  - Use All Rows and Table.Sort to keep an entire record per key and resolve tied timestamps.
  - `Power Query` · `Group By` · `All Rows` · `Table.Sort` · `deduplication`

## PivotTables

- **[PivotTable grouping by date periods and numeric intervals](./pivot-group-dates-bands/SKILL.md)**
  - Combine date levels and define numeric start, end and interval settings on separate axes.
  - `PivotTable` · `Group` · `quarters` · `bins` · `frequency`
- **[PivotTable Show Values As for parent shares and running totals](./pivot-parent-running-total/SKILL.md)**
  - Repeat a value field to compare raw totals, each item's share of its parent and a running total by base field.
  - `PivotTable` · `Show Values As` · `parent row` · `running total`
- **[PivotTable Difference From and % Difference From for year-over-year comparisons](./pivot-year-over-year/SKILL.md)**
  - Set the base field and previous item to compare corresponding periods and handle missing or zero baselines.
  - `PivotTable` · `YoY` · `Difference From` · `previous year`
- **[PivotTable worksheets with Show Report Filter Pages](./pivot-report-filter-pages/SKILL.md)**
  - Generate a sheet for each report filter item and distinguish refreshing data from creating new sheets.
  - `PivotTable` · `Show Report Filter Pages` · `split worksheets`
- **[PivotChart ranking with Top 10 value filters](./pivotchart-top-products/SKILL.md)**
  - Rank aggregated items by a value field and update the chart with report filters.
  - `PivotChart` · `Top 10` · `Value Filters` · `ranking`
- **[PivotTable calculated fields and slicer report connections](./pivot-slicer-dashboard/SKILL.md)**
  - Create a calculated field and link a slicer to PivotTables that share a cache.
  - `PivotTable` · `slicer` · `calculated field` · `Report Connections` · `dashboard`
- **[PivotTable Timeline filters and GETPIVOTDATA references](./pivot-timeline-kpi/SKILL.md)**
  - Filter a continuous date range and retrieve visible values by field and item instead of worksheet position.
  - `PivotTable` · `Timeline` · `GETPIVOTDATA` · `dashboard`
- **[Data Model relationships and multi-table PivotTables](./data-model-relationships/SKILL.md)**
  - Map foreign keys to unique primary keys and aggregate related tables in Excel for Windows.
  - `Data Model` · `relationships` · `PivotTable` · `foreign key`
- **[Power Pivot DAX measures for ratios of totals](./power-pivot-margin-measure/SKILL.md)**
  - Use SUM and DIVIDE to recalculate ratios for subtotals, grand totals and filtered contexts.
  - `Power Pivot` · `DAX` · `measures` · `DIVIDE` · `ratio of totals`

## Charts & Formatting

- **[Custom number formats for scaling, conditional colors and Chinese units](./custom-number-units/SKILL.md)**
  - Compare display scaling with numeric conversion for 万 and 亿, and use color and condition codes.
  - `Custom number format` · `millions` · `万` · `亿` · `color codes`
- **[Formula-based conditional formatting with mixed references and rule priority](./conditional-formatting-rows/SKILL.md)**
  - Anchor columns for row-wide fills, set Applies to ranges and control how overlapping rules combine.
  - `conditional formatting` · `mixed references` · `TODAY` · `COUNTIF` · `duplicates` · `deadlines`
- **[Sparkline groups, shared axis bounds and point markers](./sparklines-shared-scale/SKILL.md)**
  - Compare multiple rows on a common scale and mark each series minimum.
  - `Sparklines` · `line` · `shared axis` · `low point`
- **[Combo charts with a secondary axis and independent scales](./secondary-axis-combo/SKILL.md)**
  - Assign a percentage series to the secondary axis and configure bounds, major units and number formats independently.
  - `combo chart` · `secondary axis` · `clustered column` · `percentage` · `axis bounds`
- **[Dynamic chart series with INDEX-based named ranges](./dynamic-named-chart/SKILL.md)**
  - Use a shared row count to extend named ranges for series values and categories together.
  - `Defined names` · `INDEX` · `dynamic chart` · `COUNTA`
- **[Gantt charts with stacked bars and a hidden start series](./gantt-stacked-bars/SKILL.md)**
  - Use dates as offsets, reverse the category order and set the date axis minimum.
  - `Gantt chart` · `stacked bar` · `dates` · `axis minimum`
- **[Waterfall charts with intermediate totals and connectors](./waterfall-profit-bridge/SKILL.md)**
  - Set individual data points as totals so intermediate and final values start at the baseline.
  - `Waterfall` · `Set as Total` · `connector lines` · `running totals`
- **[Histogram bin widths and overflow thresholds](./histogram-bin-limits/SKILL.md)**
  - Set fixed intervals and check which bins include observations exactly on a boundary.
  - `Histogram` · `bin width` · `outliers` · `frequency`

## What-If Analysis

- **[PMT, IPMT and PPMT for fixed-payment amortization](./loan-amortization/SKILL.md)**
  - Align rate and period units, apply cash-flow signs and calculate principal outstanding by period.
  - `PMT` · `IPMT` · `PPMT` · `amortization`
- **[XIRR and XNPV for irregular cash-flow dates](./irregular-cash-flows/SKILL.md)**
  - Pair amounts with dates, set a discount rate and check the XIRR result against a zero net present value.
  - `XIRR` · `XNPV` · `cash flow` · `annual return`
- **[Goal Seek for a single changing input](./goal-seek-break-even/SKILL.md)**
  - Work backward from a formula target, keep or revert the solution and check integer boundaries.
  - `Goal Seek` · `What-If Analysis` · `target value`
- **[One- and two-variable Data Tables for sensitivity analysis](./what-if-data-tables/SKILL.md)**
  - Map row and column test values to model inputs and recalculate a complete sensitivity matrix.
  - `What-If Analysis` · `Data Table` · `sensitivity` · `two variables`
- **[Scenario Manager input sets and summary reports](./scenario-comparison/SKILL.md)**
  - Store multiple input sets, switch the active values and compare result cells in a static summary.
  - `Scenario Manager` · `What-If Analysis` · `Scenario Summary`
- **[Solver linear optimization with integer constraints](./solver-production-mix/SKILL.md)**
  - Connect a SUMPRODUCT objective to variable cells and configure Simplex LP bounds and integer constraints.
  - `Solver` · `Simplex LP` · `SUMPRODUCT` · `integer constraints`
- **[Analysis ToolPak linear regression and residual plots](./regression-analysis-toolpak/SKILL.md)**
  - Set dependent and independent ranges, interpret coefficients and inspect the residual output.
  - `Analysis ToolPak` · `Regression` · `coefficients` · `residuals`
- **[Forecast Sheet seasonality, backtesting and FORECAST.ETS](./seasonal-forecast-sheet/SKILL.md)**
  - Set forecast dates and interval bounds, then compare withheld observations with predictions.
  - `Forecast Sheet` · `FORECAST.ETS` · `seasonality` · `confidence interval`

## Workbook Tools

- **[Freeze Panes and saved filter layouts in Custom Views](./freeze-compare-views/SKILL.md)**
  - Choose the first scrolling cell on either platform and save hidden rows, columns and filters on Windows.
  - `Freeze Panes` · `Custom Views` · `filters` · `hidden columns`
- **[Sheet View and Show Changes in shared workbooks](./shared-sheet-views/SKILL.md)**
  - Save independent sorts and filters and inspect shared cell edits by range.
  - `Sheet View` · `Show Changes` · `co-authoring` · `OneDrive`
- **[Grouped worksheets for simultaneous formula and format edits](./grouped-sheet-formulas/SKILL.md)**
  - Select contiguous or separate tabs and apply the same relative formulas to matching ranges.
  - `Group worksheets` · `Ungroup Sheets` · `formulas` · `monthly templates`
- **[Workbook Links source replacement and external reference repair](./repair-workbook-links/SKILL.md)**
  - Locate linked formulas, refresh their values and distinguish replacing a source from breaking a link.
  - `Workbook Links` · `Change Source` · `external references`
- **[Protect Sheet with unlocked input ranges and hidden formulas](./protect-input-cells/SKILL.md)**
  - Set cell protection flags, restrict selection and control which ranges remain editable.
  - `Protect Sheet` · `Locked` · `Hidden` · `input cells`
- **[Macro Recorder relative references and storage options](./record-relative-macro/SKILL.md)**
  - Record offsets from the active cell and choose between a macro-enabled file and the Personal Macro Workbook.
  - `Macro Recorder` · `relative references` · `VBA` · `xlsm`
- **[Print area, repeating titles and single-page width scaling](./print-repeating-headers/SKILL.md)**
  - Repeat headers across vertical page breaks while constraining only the printed width.
  - `Print Area` · `Print Titles` · `Page Setup` · `scaling` · `pagination`
