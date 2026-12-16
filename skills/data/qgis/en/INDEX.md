# QGIS Skills Index (English)

Open-source desktop GIS for editing spatial data, analyzing vector and raster layers and publishing maps.

## Projects & Layers

- **[Browser favorites and relative project paths](./project-paths/SKILL.md)**
  - Control how a saved project finds file layers when folders move or a project is saved elsewhere.
  - `Favorites` · `Relative` · `Absolute` · `Browser` · `Add to Favorites`
- **[Vector, raster and GeoPackage sources in Data Source Manager](./data-source-manager/SKILL.md)**
  - Choose a provider, open file sublayers and reuse database connections in Browser.
  - `Vector` · `Raster` · `GeoPackage` · `Data Source Manager` · `File`
- **[Delimited text geometry from XY columns or WKT](./delimited-text/SKILL.md)**
  - Parse CSV fields, set coordinate order and distinguish a live text source from an editable copy.
  - `Point coordinates` · `WKT` · `Attribute table` · `Add Delimited Text Layer` · `Detect field types`
- **[XYZ tiles, WMS images and WFS features](./web-map-services/SKILL.md)**
  - Choose a web layer by request type, available geometry and server limits.
  - `XYZ` · `WMS` · `WFS` · `Browser` · `New Connection`
- **[Project CRS, layer CRS and reprojection](./crs-assignment/SKILL.md)**
  - Distinguish on-the-fly display, reinterpretation of source coordinates and a transformed output layer.
  - `Project CRS` · `Set CRS of Layer(s)` · `Reproject layer` · `CRS` · `Set Project CRS from Layer`
- **[Datum transformations and coordinate operation grids](./datum-transformations/SKILL.md)**
  - Choose a transformation by source, destination, coverage, accuracy and local grid availability.
  - `Area of use` · `Grid correction` · `Coordinate operation` · `Transformations` · `CRS and Transforms`
- **[Layer order, visibility and mutually exclusive groups](./layer-order-groups/SKILL.md)**
  - Separate legend organization from draw order and restrict a group to one visible child.
  - `Layers` · `Mutually Exclusive Group` · `Layer Order` · `Add Group` · `Control rendering order`
- **[Map navigation, selection extents and spatial bookmarks](./navigation-bookmarks/SKILL.md)**
  - Recover a previous map extent and store reusable views in a project or user profile.
  - `Canvas` · `Selection` · `Spatial bookmark` · `Space` · `Zoom to Selection`
- **[Locator prefixes and custom keyboard shortcuts](./locator-shortcuts/SKILL.md)**
  - Scope a search to commands, layers or algorithms and bind a shortcut to a recurring action.
  - `Locator` · `Keyboard Shortcuts` · `Actions` · `Processing Algorithms`
- **[Identify Features across overlapping layers](./identify-features/SKILL.md)**
  - Choose which layers answer a map click and read derived geometry values alongside stored attributes.
  - `Current Layer` · `Stop at first` · `Top Down` · `Identify Features` · `Identify Results`
- **[Ellipsoidal measurements and planar geometry expressions](./measurements/SKILL.md)**
  - Choose the measurement surface and units for interactive tools, areas and lengths.
  - `$area` · `area($geometry)` · `length($geometry)` · `Measurements` · `Ellipsoid`
- **[Map themes and synchronized map views](./map-themes/SKILL.md)**
  - Reuse named layer styles and compare themes at linked centers or scales.
  - `Map theme` · `Main map` · `New Map View` · `Layers` · `Styles`

## Attributes

- **[Attribute table filters, form view and multi-edit](./attribute-table/SKILL.md)**
  - Switch row scope and update several attributes across selected features in one form.
  - `Table view` · `Form view` · `Multi-edit` · `Advanced Filter (Expression)` · `Show All Features`
- **[Provider filters, table filters and temporary selections](./filters-selection/SKILL.md)**
  - Limit the records exposed by a layer or narrow only the rows shown or selected for an operation.
  - `Provider Feature Filter` · `Table filter` · `Selection` · `Query Builder`
- **[Expression values, NULL handling and aggregate scope](./expression-context/SKILL.md)**
  - Read fields, distinguish strings from variables and evaluate a spatial aggregate in the correct feature context.
  - `Outer feature` · `Filter` · `Aggregate` · `Select Features by Expression` · `Fields and Values`
- **[Select by expression and spatial predicate](./expression-spatial-selection/SKILL.md)**
  - Combine attribute tests with location checks using replacement, addition, removal or intersection of selections.
  - `Select Features by Expression` · `Select by location` · `Within` · `Intersect` · `Touch`
- **[Field Calculator updates and virtual fields](./field-calculator/SKILL.md)**
  - Choose a stored result or a recalculated expression and control which rows receive values.
  - `Update existing field` · `Create a new field` · `Virtual field` · `Field Calculator` · `Only update selected features`
- **[Attribute form widgets, defaults and constraints](./attribute-forms/SKILL.md)**
  - Control stored values, initial expressions and validation during feature entry.
  - `Widget` · `Value Relation` · `Constraints` · `Attributes Form` · `Drag and Drop Designer`
- **[Attribute joins, calculated copies and one-to-many relations](./joins-relations/SKILL.md)**
  - Expose a single lookup value or show every related child record through a parent form.
  - `Joins` · `Field Calculator` · `Relations` · `Foreign key` · `Join field`
- **[Virtual layers with SQLite and SpatiaLite queries](./virtual-layers/SKILL.md)**
  - Expose a live SQL result with a stable feature ID, geometry column and CRS.
  - `SQLite` · `SpatiaLite` · `Virtual Layer` · `Query` · `Embedded layers`
- **[Refactor Fields mapping and type conversion](./refactor-fields/SKILL.md)**
  - Rebuild field order, names and types while converting values into a separate output.
  - `Refactor fields` · `Source expression` · `Field mapping` · `Type conversion`

## Digitizing

- **[GeoPackage tables and temporary scratch layers](./scratch-geopackage/SKILL.md)**
  - Define a geometry and field schema, then choose disk storage or an in-memory working layer.
  - `Scratch layer` · `Fields` · `GeoPackage` · `New GeoPackage Layer` · `Geometry type`
- **[Feature capture with straight, streamed and curved segments](./feature-capture/SKILL.md)**
  - Switch drawing methods within one sketch and distinguish finishing a feature from saving layer edits.
  - `Digitize with Segment` · `Stream Digitizing` · `Digitize with Curve` · `Toggle Editing` · `Add Point Feature`
- **[Advanced Digitizing distance and angle locks](./advanced-digitizing/SKILL.md)**
  - Constrain a new segment with distance, direction, parallel or perpendicular construction.
  - `Advanced Digitizing` · `Distance` · `Angle` · `Perpendicular` · `Parallel`
- **[Snapping tolerance, tracing and overlap control](./snapping-tracing/SKILL.md)**
  - Route a sketch along existing edges and constrain new polygons against neighboring features.
  - `Snapping` · `Vertex` · `Segment` · `Area` · `Tracing` · `Avoid Overlap`
- **[Vertex Tool scope, shared vertices and edit buffers](./vertex-editing/SKILL.md)**
  - Move, insert or remove vertices while keeping coincident boundaries connected.
  - `Move` · `Insert` · `Topological Editing` · `Toggle Editing` · `Vertex Tool`
- **[Reshape, interior rings and parallel offsets](./reshape-rings-offset/SKILL.md)**
  - Replace part of a boundary, carve a hole or produce a parallel line copy.
  - `Reshape Features` · `Add Ring` · `Offset Curve` · `Fill Ring` · `Delete Ring`
- **[Split Features, Split Parts and merge attributes](./split-merge/SKILL.md)**
  - Control whether a cut creates records or multipart geometry and resolve attributes when merging.
  - `Split Features` · `Split Parts` · `Merge Selected Features` · `Toggle Editing` · `Edit Geometry`
- **[Topology Checker rules and geometry repair](./topology-repair/SKILL.md)**
  - Distinguish gaps between features from invalid rings and choose a repair method.
  - `Topology Checker` · `Check validity` · `Fix geometries` · `Overlap` · `Gaps`
- **[Save Features As and package GeoPackage layers](./vector-export/SKILL.md)**
  - Export a layer subset with a new schema or package several vector layers and styles together.
  - `Selection` · `Save Features As` · `Package layers` · `Layer name` · `Save Selected Features As`

## Symbology & Labels

- **[Categorized and graduated styles in Layer Styling](./categorized-graduated/SKILL.md)**
  - Classify discrete keys or numeric ranges and compare equal interval, quantile and Jenks breaks.
  - `Categorized` · `Graduated` · `Equal Interval` · `Quantile` · `Jenks`
- **[Rule-based symbols, nested filters and scale visibility](./rule-rendering/SKILL.md)**
  - Layer multiple symbol rules and distinguish rule scale ranges from layer visibility limits.
  - `Rule-based` · `ELSE` · `Scale Dependent Visibility` · `Filter`
- **[Symbol levels and feature rendering order](./symbol-levels/SKILL.md)**
  - Draw line casings in passes and sort overlapping features by attribute or expression.
  - `Symbol Levels` · `Feature rendering order` · `Simple Line` · `Layer Rendering`
- **[Data defined overrides for size, color and rotation](./data-defined-overrides/SKILL.md)**
  - Map a property to a field or expression and scale symbol sizes over a bounded range.
  - `Data defined override` · `Assistant` · `Size` · `scale_linear` · `Rotation`
- **[Geometry Generator symbol layers](./geometry-generator/SKILL.md)**
  - Draw derived points, boundaries and buffers inside a symbol without creating features.
  - `Point on surface` · `Rings` · `Buffer polygon` · `Geometry Generator` · `Point / MultiPoint`
- **[Layer blending, feature blending and draw effects](./blending-effects/SKILL.md)**
  - Choose where colors combine and control the order of shadows, glows and source drawing.
  - `Feature` · `Layer` · `Draw Effects` · `Layer Rendering` · `Multiply`
- **[Named layer styles, QML files and style transfer](./style-transfer/SKILL.md)**
  - Copy specific style categories and store reusable layer configurations outside the project.
  - `Layer styles` · `QML` · `Copy Style` · `Style Manager`
- **[Rule-based labeling and placement candidates](./label-rules-placement/SKILL.md)**
  - Set distinct text, scale ranges and placement priorities for points, lines and polygons.
  - `Rule-based Labeling` · `Placement` · `Around Point` · `Curved` · `Priority`
- **[Move, rotate and pin labels with auxiliary storage](./label-positioning/SKILL.md)**
  - Store manual label positions per feature, release pinned labels and reset individual overrides.
  - `Move Label` · `Rotate Label` · `Pin` · `Auxiliary Storage`
- **[Text buffers, selective masks and label callouts](./label-masks-callouts/SKILL.md)**
  - Separate text from underlying symbols by painting a halo, suppressing chosen strokes or moving the label.
  - `Buffer` · `Mask` · `Callouts` · `Draw text buffer` · `Enable mask`

## Vector Processing

- **[Processing Toolbox outputs, in-place edits and history](./processing-toolbox/SKILL.md)**
  - Choose a new dataset or an edit to the active layer and recover parameters from history.
  - `New output` · `Edit Features In-Place` · `History` · `Selected features only`
- **[Buffer distance, end caps and dissolve groups](./buffer-dissolve/SKILL.md)**
  - Construct offsets in layer units and remove internal boundaries globally or by key.
  - `Buffer` · `Separate outputs` · `Dissolve` · `Segments` · `Join style`
- **[Clip, Intersection, Difference and Union](./vector-overlay/SKILL.md)**
  - Choose a vector overlay by retained area, boundary splits and output attribute columns.
  - `Clip` · `Intersection` · `Difference` · `Union` · `Dissolve`
- **[Spatial joins, summary rows and spatial indexes](./spatial-joins/SKILL.md)**
  - Control match cardinality, aggregation and unmatched records in Join attributes by location.
  - `One-to-one` · `One-to-many` · `Summary` · `Create spatial index` · `Join attributes by location`
- **[Statistics by categories and geometry aggregation](./grouped-statistics/SKILL.md)**
  - Produce a grouped statistics table or build features with expressions for every output field.
  - `Input rows` · `Statistics by categories` · `Aggregate` · `Field(s) with categories` · `Dissolve`
- **[Shortest paths and service areas on line networks](./network-analysis/SKILL.md)**
  - Route by length or time and limit reachability using directional edges and travel costs.
  - `Shortest path` · `Fastest` · `Service area` · `Topology tolerance` · `Direction field`
- **[Batch processing rows and automatic output names](./batch-processing/SKILL.md)**
  - Fill parameter columns, derive unique output paths and reload saved batch settings.
  - `Inputs` · `Fill Down` · `Outputs` · `Execute as Batch Process` · `Autofill settings`
- **[Model Designer inputs, dependencies and outputs](./model-designer/SKILL.md)**
  - Connect Processing algorithms into a reusable graph with exposed parameters and named outputs.
  - `Model Designer` · `Model Input` · `Dependencies` · `Model Output` · `model3`

## Raster Analysis

- **[Georeferencer control points, transformations and residuals](./georeferencer/SKILL.md)**
  - Pair image pixels with map coordinates and fit a transformation to scanned map distortion.
  - `Georeferencer` · `GCP` · `Helmert` · `Polynomial` · `Thin Plate Spline`
- **[Warp reprojection and resampling kernels](./raster-warp/SKILL.md)**
  - Set the target grid and choose nearest, bilinear or cubic sampling for the band semantics.
  - `Nearest Neighbour` · `Bilinear` · `Cubic` · `Raster projections` · `Warp (reproject)`
- **[Virtual raster mosaics, band stacks and Merge](./raster-mosaics/SKILL.md)**
  - Combine tiles through a VRT descriptor or write pixel values into a standalone raster.
  - `VRT` · `Build virtual raster` · `Merge` · `Mosaic` · `Band stack`
- **[Clip raster by extent or by polygon mask](./raster-clipping/SKILL.md)**
  - Choose a rectangular pixel window or preserve a polygon outline using NoData or an alpha band.
  - `Input raster` · `Clip by extent` · `Mask layer` · `Clip raster by extent` · `Clip raster by mask layer`
- **[Raster color ramps, RGB bands and contrast limits](./raster-renderers/SKILL.md)**
  - Map one band to colors, assemble an RGB composite or shade a DEM without changing cell values.
  - `Singleband pseudocolor` · `Multiband color` · `Contrast enhancement` · `Hillshade`
- **[Raster Calculator bands, masks and output grids](./raster-calculator/SKILL.md)**
  - Evaluate band arithmetic on a defined extent and choose a disk or on-the-fly result.
  - `Raster Calculator` · `Raster Bands` · `Mask` · `Resolution` · `NoData`
- **[Zonal statistics and point sampling of rasters](./zonal-sampling/SKILL.md)**
  - Attach band summaries to polygons or extract individual pixel values at point locations.
  - `Zonal statistics` · `Sample raster values` · `Zonal histogram`
- **[IDW and TIN interpolation from elevation samples](./surface-interpolation/SKILL.md)**
  - Build a continuous grid with distance weighting or triangle facets and specify cell size.
  - `IDW` · `TIN` · `Interpolation` · `Pixel size` · `Break lines`
- **[DEM hillshade, slope, aspect and contour intervals](./terrain-derivatives/SKILL.md)**
  - Select a terrain derivative and reconcile horizontal, vertical and angle units.
  - `Slope` · `Aspect` · `Contour` · `Raster analysis` · `Hillshade`

## 3D & Temporal

- **[Elevation profiles, capture tolerance and exports](./elevation-profile/SKILL.md)**
  - Sample heights along a path and choose map coordinates or profile coordinates for export.
  - `Capture curve` · `Profile` · `Export` · `Elevation` · `Elevation Profile`
- **[3D map terrain and vector extrusion](./terrain-3d/SKILL.md)**
  - Render a raster DEM as terrain and control how extruded polygon bases attach to it.
  - `DEM` · `Altitude clamping` · `Extrusion` · `New 3D Map View` · `Terrain`
- **[Mesh scalar groups, vector arrows and time steps](./mesh-datasets/SKILL.md)**
  - Select mesh datasets for color and direction and synchronize them to a time window.
  - `Scalar` · `Vectors` · `Temporal Controller` · `Add Mesh Layer` · `Datasets`
- **[Point cloud classification, density and triangulation](./point-cloud-rendering/SKILL.md)**
  - Render point attributes or a triangulated surface and balance screen error against point density.
  - `Classification` · `Maximum error` · `Triangulation` · `Add Point Cloud Layer` · `RGB`
- **[Temporal Controller intervals and animation export](./temporal-controller/SKILL.md)**
  - Map feature timestamps to frame windows and export an ordered image sequence.
  - `Fixed range` · `Animated` · `Cumulative range` · `Temporal` · `Dynamic Temporal Control`

## Print Layouts

- **[Print layout map extents, locked layers and styles](./layout-map/SKILL.md)**
  - Set a map item’s extent and control which parts of the project layer state it follows.
  - `Map extent` · `Lock layers` · `Lock styles for layers` · `New Print Layout` · `Add Map`
- **[Layout legend filtering, coordinate grids and frames](./layout-legend-grid/SKILL.md)**
  - Choose which symbols enter the legend and annotate a map border in a chosen grid CRS.
  - `Legend` · `Auto update` · `Grids` · `Frame` · `Draw Coordinates`
- **[Scale bar segments and north arrow alignment](./layout-map-furniture/SKILL.md)**
  - Link distance and direction indicators to the intended map item and account for rotation.
  - `Map rotation` · `Scale Bar` · `North Arrow` · `Add Scale Bar` · `Map`
- **[Atlas generation, map control and filename expressions](./layout-atlas/SKILL.md)**
  - Iterate coverage features, adjust each map extent and derive page labels and export names.
  - `Coverage layer` · `Controlled by Atlas` · `Export Atlas` · `Atlas` · `Generate an atlas`
- **[Report Organizer sections and nested field groups](./report-sections/SKILL.md)**
  - Combine static layouts with repeated feature layouts and group-level headers and footers.
  - `Static layout` · `Field group` · `Body layouts` · `New Report` · `Report Organizer`
- **[Layout export to GeoPDF, SVG and high-resolution PNG](./layout-export/SKILL.md)**
  - Preserve georeferencing, prepare editable vector groups or calculate pixel dimensions from page size.
  - `GeoPDF` · `SVG` · `PNG` · `Resolution` · `World file`
