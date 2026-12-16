# Microsoft Power BI Desktop Skills Index (English)

Prepare data in Power Query, model relationships and DAX calculations, and build interactive reports for the Power BI service.

## Power Query

- **[Applied Steps and the query folding boundary](./applied-steps-folding/SKILL.md)**
  - Trace which transformations Power Query delegates to the source.
  - `Power Query` · `Applied Steps` · `Query folding` · `View Native Query`
- **[Column types and locale-aware conversion](./types-locale/SKILL.md)**
  - Parse dates and decimals using the source convention while preserving text identifiers.
  - `Power Query` · `Data types` · `Using Locale`
- **[Split, extract and infer text transformations](./split-extract-examples/SKILL.md)**
  - Choose whether a delimiter creates columns, rows or one derived value.
  - `Power Query` · `Split Column` · `Extract` · `Column From Examples`
- **[Pivot, unpivot and changing column sets](./pivot-unpivot/SKILL.md)**
  - Turn headers into attribute rows and resolve duplicate cells on the way back.
  - `Power Query` · `Unpivot Other Columns` · `Pivot Column`
- **[Group By with scalar and nested outputs](./group-by/SKILL.md)**
  - Combine counts, totals and retained rows at a chosen key grain.
  - `Power Query` · `Group By` · `All Rows` · `Table.Max`
- **[Merge join kinds, fuzzy keys and Append](./merge-append/SKILL.md)**
  - Match rows by key or stack tables by column name.
  - `Power Query` · `Merge Queries` · `Fuzzy matching` · `Append Queries`
- **[Folder Combine and the generated function](./folder-combine/SKILL.md)**
  - Filter the file list and edit the sample transformation applied to each binary.
  - `Power Query` · `Folder` · `Combine Files` · `Custom function`
- **[Reference, Duplicate and query load settings](./query-dependencies/SKILL.md)**
  - Branch a query and control which results enter the semantic model.
  - `Power Query` · `Reference` · `Duplicate` · `Enable load`
- **[Source parameters and connection settings](./source-parameters/SKILL.md)**
  - Switch server or folder targets without rewriting downstream transformations.
  - `Power Query` · `Manage Parameters` · `Data source settings`

## Data Modeling

- **[Desktop views and model boundaries](./desktop-views/SKILL.md)**
  - Choose a workspace for inspecting loaded rows, editing metadata or testing a query.
  - `Report view` · `Table view` · `Model view` · `DAX` · `TMDL`
- **[Import, DirectQuery and Dual in composite models](./storage-modes/SKILL.md)**
  - Route a table through memory or its source according to the query and relationships.
  - `Get data` · `Import` · `DirectQuery` · `Dual` · `Composite models`
- **[Star schema, cardinality and filter direction](./relationship-direction/SKILL.md)**
  - Choose unique keys and control how filters propagate from dimensions to facts.
  - `Star schema` · `Relationships` · `Cardinality` · `Cross-filter direction`
- **[Active paths, role-playing dates and USERELATIONSHIP](./date-roles/SKILL.md)**
  - Use an alternate date key for one measure or expose two independent date slicers.
  - `Role-playing dimensions` · `Inactive relationships` · `USERELATIONSHIP`
- **[Mark as date table and Auto date/time](./mark-date-table/SKILL.md)**
  - Set one calendar for classic time intelligence and replace hidden date hierarchies.
  - `Mark as date table` · `Auto date/time` · `Time intelligence`
- **[Model diagrams, layouts and bulk properties](./model-layouts/SKILL.md)**
  - Isolate a connected set of tables and edit common properties together.
  - `Model view` · `Layouts` · `Model explorer`
- **[Display folders, summarization and data categories](./field-properties/SKILL.md)**
  - Organize model fields and define their default aggregation, format and rendering.
  - `Display folder` · `Summarization` · `Data category` · `Image URL`
- **[Hierarchy levels and Sort by column](./hierarchy-sort/SKILL.md)**
  - Order month labels by number and control whether a drill retains parent groups.
  - `Hierarchy` · `Sort by column` · `Drill down` · `Month order`

## DAX & Calculations

- **[Measures, calculated columns and calculated tables](./model-calculations/SKILL.md)**
  - Choose an evaluation context and decide which results to store in an Import model.
  - `DAX` · `Measures` · `Calculated columns` · `Calculated tables` · `Row context`
- **[CALCULATE, context transition and visual totals](./calculate-context/SKILL.md)**
  - Choose which filters a denominator removes and which selections it retains.
  - `CALCULATE` · `Filter context` · `ALLSELECTED` · `ALLEXCEPT` · `REMOVEFILTERS`
- **[SUMX, AVERAGEX, RANKX and VAR debugging](./iterators-variables/SKILL.md)**
  - Set the iteration grain, choose tie behavior and inspect intermediate DAX results.
  - `DAX` · `SUMX` · `AVERAGEX` · `RANKX` · `VAR`
- **[Year-to-date, prior periods and rolling windows](./time-intelligence/SKILL.md)**
  - Build classic date-column measures with cumulative, shifted and trailing periods.
  - `Time intelligence` · `TOTALYTD` · `SAMEPERIODLASTYEAR` · `DATEADD` · `DATESINPERIOD`
- **[Calculation groups and dynamic format strings](./calculation-groups/SKILL.md)**
  - Apply a reusable time transformation to explicit measures and format each item independently.
  - `Calculation group` · `Calculation items` · `SELECTEDMEASURE` · `Dynamic format string`
- **[Visual calculations over the displayed matrix](./visual-calculations/SKILL.md)**
  - Compute running totals, moving averages and parent shares along a visual axis.
  - `Visual calculations` · `RUNNINGSUM` · `MOVINGAVERAGE` · `PREVIOUS` · `COLLAPSE`
- **[DAX query view and query-scoped measures](./dax-query-view/SKILL.md)**
  - Run table expressions and promote selected measure definitions to an editable model.
  - `DAX query view` · `EVALUATE` · `DEFINE MEASURE` · `Quick queries`
- **[TMDL view for bulk metadata edits](./tmdl-scripts/SKILL.md)**
  - Script selected objects, compare the model diff and apply formatting changes.
  - `TMDL view` · `createOrReplace` · `Metadata` · `formatString`
- **[Numeric range parameters and what-if measures](./numeric-range/SKILL.md)**
  - Generate selectable values and feed the current choice into a measure.
  - `What-if` · `Numeric range` · `SELECTEDVALUE`

## Visuals & Analytics

- **[On-object interaction and field wells](./on-object-building/SKILL.md)**
  - Switch from automatic visual suggestions to explicit axis, legend and value assignments.
  - `On-object interaction` · `Visualizations` · `Field wells`
- **[Conditional colors, data bars, icons and links](./conditional-formatting/SKILL.md)**
  - Drive a table or matrix cell's appearance from an aggregated value or DAX expression.
  - `Conditional formatting` · `Data bars` · `Icons` · `Field value` · `Web URL`
- **[Small multiples and synchronized axes](./small-multiples/SKILL.md)**
  - Partition one chart into comparable panels and control grid density.
  - `Small multiples` · `Grid` · `Axes`
- **[Reference lines, trends and error bars](./analytics-lines/SKILL.md)**
  - Compare a series with a fixed target, a dynamic statistic or per-point bounds.
  - `Analytics` · `Constant line` · `Trend line` · `Error bars`
- **[Line chart forecasts and anomaly detection](./forecast-anomalies/SKILL.md)**
  - Separate a future confidence band from unusual points in observed history.
  - `Forecast` · `Anomaly detection` · `Line chart`
- **[Dynamic titles and smart narrative values](./dynamic-text/SKILL.md)**
  - Bind a visual title and editable narrative text to filter-aware measures.
  - `Dynamic titles` · `Smart narrative` · `SELECTEDVALUE`
- **[JSON report themes and visual overrides](./report-themes/SKILL.md)**
  - Transfer palette and style defaults and restore inheritance for edited properties.
  - `Report themes` · `JSON` · `dataColors` · `visualStyles`
- **[Mobile layout and independent format overrides](./mobile-layout/SKILL.md)**
  - Arrange existing visuals on a phone canvas and detach individual style properties.
  - `Mobile layout` · `Page visuals` · `Formatting`

## Filters & Interactivity

- **[Filter scopes, locks and hidden cards](./filter-scopes/SKILL.md)**
  - Apply report, page and visual constraints while controlling which cards readers can change.
  - `Filters pane` · `Visual filters` · `Page filters` · `Lock filter`
- **[Slicer styles, hierarchies and relative dates](./slicer-styles/SKILL.md)**
  - Match categorical, numeric and rolling date selections to the field type.
  - `Slicer` · `Dropdown` · `Between` · `Relative date` · `Hierarchy`
- **[Sync slicers and page visibility](./sync-slicers/SKILL.md)**
  - Share a selection across pages independently of where the control is shown.
  - `Sync slicers` · `Visibility` · `Page filters`
- **[Edit interactions by source and target](./edit-interactions/SKILL.md)**
  - Assign filter, highlight or no response separately for each directed visual pair.
  - `Edit interactions` · `Cross-filter` · `Cross-highlight`
- **[Field parameters for dynamic axes and measures](./field-parameters/SKILL.md)**
  - Bind two independent slicers to the grouping and value fields of one visual.
  - `Field parameters` · `Dynamic axis` · `NAMEOF` · `Measure switcher`
- **[Bookmarks and Selection pane visibility toggles](./bookmark-visibility/SKILL.md)**
  - Toggle layers with buttons while preserving the reader's slicer choices.
  - `Bookmarks` · `Selection pane` · `Selected visuals` · `Buttons`
- **[Page navigators and conditional button destinations](./button-navigation/SKILL.md)**
  - Choose automatic page links, bookmark groups or a destination driven by a measure.
  - `Page navigation` · `Bookmark navigator` · `Button action`
- **[Drillthrough filters, extra context and Back](./drillthrough-pages/SKILL.md)**
  - Pass a selected key to a detail page and choose which surrounding filters travel with it.
  - `Drillthrough` · `Keep all filters` · `Back button`
- **[Report page tooltips and field matching](./report-page-tooltips/SKILL.md)**
  - Build a compact hover page and control its automatic or explicit assignment.
  - `Report page tooltip` · `Tooltip fields` · `Hover`
- **[Keyboard focus, visual layers and stacking order](./keyboard-focus/SKILL.md)**
  - Navigate report sections and data points, then adjust placement from the keyboard.
  - `Windows` · `Keyboard shortcuts` · `Selection pane`

## Performance & Publish

- **[Performance Analyzer timings and DAX replay](./performance-analyzer/SKILL.md)**
  - Separate model latency, rendering and waiting before editing a visual query.
  - `Performance Analyzer` · `Copy query` · `DAX query view`
- **[Static and dynamic row-level security](./row-level-security/SKILL.md)**
  - Define model roles, test a user principal name and assign service members.
  - `RLS` · `Manage roles` · `View as roles` · `USERPRINCIPALNAME`
- **[Incremental refresh windows and partition boundaries](./incremental-refresh/SKILL.md)**
  - Bind RangeStart and RangeEnd, then separate retained history from the refresh interval.
  - `Incremental refresh` · `RangeStart` · `RangeEnd` · `Partitions`
- **[PBIX files, PBIT templates and PBIP projects](./project-formats/SKILL.md)**
  - Choose a working file, a reusable definition or a Git-friendly folder structure.
  - `PBIX` · `PBIT` · `PBIP` · `Git` · `TMDL`
- **[PDF pages and static PowerPoint export](./export-pdf-powerpoint/SKILL.md)**
  - Choose the Desktop or service export path and control the captured report state.
  - `Export` · `PDF` · `PowerPoint` · `Current values`
- **[Publish to a workspace and replace a semantic model](./publish-workspace/SKILL.md)**
  - Distinguish local model publication, connected reports and service-side refresh.
  - `Publish` · `Workspace` · `Semantic model` · `Power BI service`
