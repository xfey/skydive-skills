# Autodesk AutoCAD Skills Index (English)

Precision 2D drafting, reusable DWG blocks, 3D solid modeling and scaled drawing sheets.

## Precision

- **[Workspaces, palettes and PGP aliases](./command-aliases/SKILL.md)**
  - Map command entry and palette shortcuts across platforms and reload personal aliases.
  - `Command Aliases` · `WORKSPACE` · `ALIASEDIT` · `WBLOCK` · `REINIT` · `CUI`
- **[Drawing units and insertion factors](./units-insertion/SKILL.md)**
  - Separate numeric precision, angle conventions and automatic unit conversion.
  - `Insertion Scale` · `UNITS` · `UN` · `INSUNITS` · `INSUNITSDEFSOURCE` · `INSUNITSDEFTARGET`
- **[Dynamic Input and coordinate prefixes](./dynamic-input/SKILL.md)**
  - Enter absolute points, displacements and polar steps at the cursor or command line.
  - `Dynamic Input` · `DYNMODE` · `DS` · `DYNPICOORDS` · `DSETTINGS` · `F12`
- **[Running object snaps and one-point overrides](./object-snaps/SKILL.md)**
  - Control snap candidates, cycle markers and suspend the active set without losing it.
  - `Object Snap` · `OSNAP` · `F3` · `OS` · `OSMODE` · `END`
- **[Mid Between 2 Points, From and temporary tracking](./temporary-points/SKILL.md)**
  - Construct a point from unrelated snaps, a local offset or orthogonal distances.
  - `Mid Between 2 Points` · `MTP` · `TRACKING` · `FROM` · `M2P` · `MID`
- **[Ortho, polar angles and object snap tracking](./tracking-guides/SKILL.md)**
  - Constrain a direction or intersect alignment paths acquired from existing geometry.
  - `Polar Tracking` · `POLARMODE` · `Object Snap Tracking` · `DS` · `DSETTINGS` · `F8`
- **[Window, crossing, polygon and lasso selection](./selection-windows/SKILL.md)**
  - Control whether a selection must contain an object or only touch it.
  - `Crossing Polygon` · `SELECT` · `PICKAUTO` · `WP` · `CP` · `W`
- **[Quick Select and Select Similar](./property-selection/SKILL.md)**
  - Filter by an explicit property or match examples by layer, style and name.
  - `Quick Select` · `QSELECT` · `SELECTSIMILAR` · `SELECTSIMILARMODE`
- **[Hot grips, edit modes and copies](./grip-editing/SKILL.md)**
  - Switch transformations around a grip or edit one polyline segment from its menu.
  - `Multifunctional Grips` · `GRIPS` · `GRIPMULTIFUNCTIONAL`
- **[UCS axes, named planes and plan views](./ucs-plan/SKILL.md)**
  - Orient the drawing plane independently of the camera and save it per viewport.
  - `User Coordinate System` · `UCS` · `PLAN` · `UCSFOLLOW` · `UCSVP`

## Drafting

- **[Polyline segments, widths and PEDIT joins](./polyline-edit/SKILL.md)**
  - Build one connected path and control endpoint gaps, taper and smoothing.
  - `Join` · `PLINE` · `PL` · `PE` · `PEDIT`
- **[Spline fit points and control vertices](./spline-methods/SKILL.md)**
  - Choose interpolation or a control polygon and adjust tangency and degree.
  - `Control Vertices` · `SPLINE` · `SPL` · `SPE` · `SPLINEDIT`
- **[Offset distance, through points and joins](./offset-options/SKILL.md)**
  - Place parallel curves and control their destination layer and corner treatment.
  - `Through` · `OFFSET` · `O` · `OFFSETGAPTYPE`
- **[Trim and Extend in Quick and Standard modes](./trim-extend/SKILL.md)**
  - Limit cutting edges, sweep a fence and use implied intersections.
  - `Cutting Edges` · `TRIM` · `TR` · `EX` · `EXTEND` · `TRIMEXTENDMODE`
- **[Fillet radii and chamfer setbacks](./corner-treatments/SKILL.md)**
  - Join corners sharply, with a tangent arc or with a bevel.
  - `Radius` · `FILLET` · `F` · `CHA` · `CHAMFER`
- **[Stretch by crossing vertices](./stretch-selection/SKILL.md)**
  - Displace only selected ends while keeping adjacent segments connected.
  - `Crossing Selection` · `STRETCH` · `S` · `SELECT` · `CP`
- **[Scale and rotate by reference](./reference-transforms/SKILL.md)**
  - Map a measured span or direction to a new length or bearing.
  - `Reference` · `SCALE` · `SC` · `RO` · `ROTATE`
- **[ALIGN point pairs and optional scaling](./align-pairs/SKILL.md)**
  - Register geometry with one anchor, a directed span or a third plane reference.
  - `Point Pairs` · `ALIGN` · `AL`
- **[Rectangular, polar and path arrays](./associative-arrays/SKILL.md)**
  - Control pitch, total span and orientation while retaining an editable array.
  - `Associative Array` · `ARRAYRECT` · `ARRAYPOLAR` · `ARRAYPATH` · `ARRAYASSOCIATIVITY`
- **[Array source edits and item overrides](./array-items/SKILL.md)**
  - Propagate a source change, replace selected items and reset exceptions.
  - `Item Overrides` · `ARRAYEDIT` · `ARRAYASSOCIATIVITY` · `ARRAYCLOSE` · `EXPLODE`
- **[Hatch boundaries, islands and gap tolerance](./hatch-boundaries/SKILL.md)**
  - Resolve nested loops, bridge small gaps and rebuild an associative boundary.
  - `Island Detection` · `HATCH` · `H` · `HE` · `HPGAPTOL` · `HATCHEDIT`
- **[Pattern scale, hatch origins and gradients](./hatch-origin/SKILL.md)**
  - Register repeating patterns across boundaries and set a gradient’s direction and colors.
  - `Set Origin` · `GRADIENT` · `H` · `HE` · `GD` · `HATCHEDIT`
- **[Boundary detection and planar regions](./boundary-regions/SKILL.md)**
  - Trace an enclosure without redrawing it and subtract holes as regions.
  - `Region` · `BOUNDARY` · `BO` · `REG` · `REGION` · `SUBTRACT`
- **[Quick measurements and net area](./area-measure/SKILL.md)**
  - Read dynamic distances, sum enclosed areas and deduct openings.
  - `Net Area` · `AREA` · `MEA` · `AA` · `MEASUREGEOM`

## Layers

- **[Layer visibility, locking and plotting](./layer-controls/SKILL.md)**
  - Separate display, regeneration, editing and output controls.
  - `Layer Properties Manager` · `LAYER` · `LA` · `LAYLOCKFADECTL`
- **[Viewport layer overrides and VP Freeze](./viewport-layers/SKILL.md)**
  - Give the same model different layer visibility and properties in each layout viewport.
  - `VP Freeze` · `VPLAYER` · `LA` · `LAYER` · `VP Color` · `VP Linetype`
- **[Layer filters and saved layer states](./layer-filters-states/SKILL.md)**
  - Limit a layer list dynamically or restore a named combination of settings.
  - `Layer States Manager` · `LAYERSTATE` · `LAS` · `LA` · `Layer Filter`
- **[Layer Walk, isolate and freeze by picking](./layer-isolation/SKILL.md)**
  - Inspect layer contents temporarily or hide everything except picked layers.
  - `Layer Walk` · `LAYWALK` · `LAYISO` · `LAYUNISO` · `LAYFRZ`
- **[Make current and merge layers](./layer-merge/SKILL.md)**
  - Distinguish changing the drawing destination from consolidating existing geometry.
  - `Merge Layers` · `LAYMCUR` · `LAYMRG`
- **[ByLayer, ByBlock and Match Properties](./property-inheritance/SKILL.md)**
  - Remove explicit overrides or copy a controlled subset of object properties.
  - `Match Properties` · `SETBYLAYER` · `MA` · `MATCHPROP` · `ByLayer` · `ByBlock`
- **[Linetype scales across model and paper](./linetype-scales/SKILL.md)**
  - Diagnose continuous-looking dashes and normalize patterns across viewport scales.
  - `Linetype Scale` · `LTSCALE` · `LT` · `LTS` · `REA` · `CELTSCALE`

## Blocks

- **[Block definitions, insertion and Write Block](./block-definitions/SKILL.md)**
  - Choose a reusable base point and distinguish local definitions from external DWG files.
  - `Write Block` · `BLOCK` · `B` · `I` · `W` · `WBLOCK`
- **[Block Editor, layer 0 and reference properties](./block-inheritance/SKILL.md)**
  - Predict which nested components respond to insertion layers or instance colors.
  - `Layer 0` · `BEDIT` · `BE` · `BSAVE` · `BCLOSE` · `ByLayer`
- **[Dynamic blocks with linear stretch grips](./dynamic-stretch/SKILL.md)**
  - Bind a distance parameter to a stretch frame and constrain its grip values.
  - `Linear Parameter` · `BPARAMETER` · `Dynamic Blocks` · `BACTION` · `BEDIT` · `BTESTBLOCK`
- **[Flip, alignment and polar stretch](./dynamic-orientation/SKILL.md)**
  - Drive a reflection, automatic orientation or two-axis grip from a block parameter.
  - `Polar Stretch` · `BPARAMETER` · `Dynamic Blocks` · `BACTION` · `BEDIT`
- **[Dynamic block visibility states](./dynamic-visibility/SKILL.md)**
  - Store alternative geometry sets under one definition and switch them per insertion.
  - `Visibility States` · `BVSTATE` · `Dynamic Blocks` · `BVS` · `BPARAMETER` · `BEDIT`
- **[Lookup actions and reverse lookup](./lookup-tables/SKILL.md)**
  - Map dynamic properties to named rows or let a grip assign a complete row.
  - `Reverse Lookup` · `BLOOKUPTABLE` · `Dynamic Blocks` · `BTABLE` · `BPARAMETER` · `BEDIT`
- **[Attribute definitions, instance values and sync](./block-attributes/SKILL.md)**
  - Keep tags, prompts, default values and per-reference edits separate.
  - `Attribute Definition` · `ATTDEF` · `ATT` · `EATTEDIT` · `BATTMAN` · `ATTSYNC`
- **[BURST and EXPLODE on attributed blocks](./burst-explode/SKILL.md)**
  - Retain displayed attribute values as text or recover definition objects.
  - `Explode Attributes to Text` · `BURST` · `X` · `EXPLODE` · `EATTEDIT` · `BEDIT`
- **[Count areas, instance review and count tables](./count-palette/SKILL.md)**
  - Inspect highlighted occurrences and insert selected totals into a drawing.
  - `Count Palette` · `COUNT` · `COUNTLIST` · `REGEN`
- **[Data Extraction to a table and CSV](./data-extraction/SKILL.md)**
  - Group attribute rows, preserve counts and reuse extraction settings across drawings.
  - `Data Extraction` · `DATAEXTRACTION` · `DX` · `DXEX` · `CSV`

## References

- **[Xref attachments, overlays and saved paths](./xref-paths/SKILL.md)**
  - Control nested DWG propagation and repair links after moving a drawing tree.
  - `Relative Path` · `XREF` · `XR` · `XA` · `XATTACH` · `Overlay`
- **[Bind versus Insert for xref names](./xref-bind/SKILL.md)**
  - Embed a DWG while preserving or merging dependent names.
  - `Bind` · `XREF` · `XR` · `ZIP` · `ETRANSMIT`
- **[XCLIP boundaries and inverted masks](./xclip/SKILL.md)**
  - Hide either side of a reference boundary and control the printed frame.
  - `Invert Clip` · `XCLIP` · `XC` · `XCLIPFRAME` · `FRAME`
- **[In-place editing and the reference working set](./reference-edit/SKILL.md)**
  - Edit against host geometry or open the source separately and reload it.
  - `Working Set` · `REFEDIT` · `REFSET` · `REFCLOSE` · `XOPEN` · `XREF`
- **[PDF underlays, snapping and calibration](./pdf-underlay/SKILL.md)**
  - Reference a page, snap to vector features and calibrate from a known span.
  - `PDF Underlay` · `PDFATTACH` · `DI` · `PDFOSNAP` · `UOSNAP` · `PDFCLIP`
- **[PDF geometry and SHX text recognition](./pdf-import/SKILL.md)**
  - Convert page vectors and recover stroke-based text as editable MTEXT.
  - `SHX Text` · `PDFIMPORT` · `PDFSHXTEXT` · `TXT2MTXT`
- **[Raster attachment, clipping and frame output](./raster-images/SKILL.md)**
  - Position a linked image and crop its displayed area without resampling.
  - `Raster Image` · `IMAGEATTACH` · `IAT` · `ICL` · `IMAGECLIP` · `IMAGEFRAME`
- **[Purge definitions and remove duplicate geometry](./purge-overkill/SKILL.md)**
  - Separate unused records from coincident lines and overlapping segments.
  - `Duplicate Objects` · `PURGE` · `PU` · `OVERKILL`
- **[Drawing audit and file recovery](./drawing-recovery/SKILL.md)**
  - Check an open database or recover a damaged drawing and its references.
  - `Drawing Recovery` · `AUDIT` · `RECOVER` · `RECOVERALL` · `AUDITCTL`
- **[Flatten to world XY and diagnose stray Z](./flatten-elevation/SKILL.md)**
  - Resolve false top-view intersections and distinguish elevation from projection.
  - `Elevation` · `FLATTEN` · `DI` · `PLAN` · `UCS` · `DIST`
- **[DWG Compare, imports and snapshots](./dwg-compare/SKILL.md)**
  - Read difference sets, bring selected changes into the host and export a comparison.
  - `DWG Compare` · `COMPARE` · `COMPAREIMPORT` · `COMPAREEXPORT` · `COMPARECLOSE`
- **[Trace markup and drawing edit modes](./trace-markup/SKILL.md)**
  - Switch the editable target between a feedback overlay and its host drawing.
  - `Trace` · `TRACE` · `TRACEFRONT` · `TRACEBACK`

## Annotation

- **[Annotative sizes, scale lists and visibility](./annotation-scales/SKILL.md)**
  - Keep printed sizes constant and diagnose missing viewport annotations.
  - `Annotative` · `CANNOSCALE` · `OBJECTSCALE` · `ANNOAUTOSCALE` · `ANNOALLVISIBLE`
- **[Dimension fit, units and tolerances](./dimension-styles/SKILL.md)**
  - Separate graphic scale, measurement conversion and tolerance display.
  - `Tolerances` · `DIMSTYLE` · `D` · `DIMSCALE` · `DIMLFAC` · `DIMALT`
- **[Smart DIM previews and associative measurement](./smart-dimensions/SKILL.md)**
  - Infer dimension type from geometry and reconnect detached extension origins.
  - `Associative Dimensions` · `DIM` · `DRE` · `DIMASSOC` · `DIMREASSOCIATE` · `DIMALIGNED`
- **[Continued dimensions, baselines and breaks](./dimension-chains/SKILL.md)**
  - Share an origin or chain segments and regularize line spacing and crossings.
  - `Baseline Spacing` · `DIMCONTINUE` · `DCO` · `DBA` · `DIMBASELINE` · `DIMSPACE`
- **[Multileader styles, landings and branches](./multileader-styles/SKILL.md)**
  - Control arrow geometry, landing gaps and multiple pointers sharing one note.
  - `Multileader Style` · `MLEADER` · `MLS` · `MLD` · `MLE` · `MLEADERSTYLE`
- **[Align and collect multileaders](./multileader-layout/SKILL.md)**
  - Distribute separate labels or collect block symbols on one leader.
  - `Collect Multileaders` · `MLEADERALIGN` · `MLA` · `MLC` · `MLEADERCOLLECT`
- **[MTEXT columns and stacked fractions](./mtext-columns/SKILL.md)**
  - Control paragraph flow, column height and fraction separators in one text object.
  - `Stack Properties` · `MTEXT` · `MT` · `MTEXTCOLUMN`
- **[Object fields and update events](./linked-fields/SKILL.md)**
  - Reference a measured property in text and control when it recalculates.
  - `Insert Field` · `FIELD` · `UPDATEFIELD` · `FIELDEVAL`
- **[Table styles, formulas and cell references](./table-formulas/SKILL.md)**
  - Calculate ranges and control which cell addresses move when copied.
  - `Cell Formulas` · `TABLE` · `TB` · `TS` · `TABLESTYLE` · `B3`
- **[Excel data links and write-back](./excel-links/SKILL.md)**
  - Link a worksheet range and choose the direction of a table update.
  - `Excel Data Link` · `DATALINK` · `DL` · `TB` · `DLU` · `DATALINKUPDATE`

## Layouts

- **[Model space, paper space and layout viewports](./layout-spaces/SKILL.md)**
  - Place a paper sheet around independent live views of full-size geometry.
  - `Paper Space` · `LAYOUT` · `LO` · `MV` · `MS` · `PS`
- **[Rectangular, polygonal and clipped viewports](./viewport-boundaries/SKILL.md)**
  - Create a shaped layout window or replace the boundary of an existing view.
  - `Layout Viewports` · `MVIEW` · `MV` · `VPCLIP`
- **[Viewport scale and display locking](./viewport-scale/SKILL.md)**
  - Set an exact paper-to-model ratio, center the view and prevent accidental zoom changes.
  - `Display Locked` · `MVIEW` · `PS` · `CANNOSCALE` · `ZOOM` · `PSPACE`
- **[CHSPACE transfers through a viewport](./change-space/SKILL.md)**
  - Move selected geometry between spaces while preserving its plotted position and size.
  - `Change Space` · `CHSPACE` · `PS` · `MSPACE` · `PSPACE`
- **[Named page setups and Plot settings](./page-setup/SKILL.md)**
  - Store device, media, area and scale settings and reuse them across layouts.
  - `Page Setup Manager` · `PAGESETUP` · `PLOT`
- **[CTB, STB, screening and style conversion](./plot-styles/SKILL.md)**
  - Map indexed colors or names to printed weights and convert the drawing mode.
  - `Screening` · `CTB` · `STB` · `PSTYLEMODE` · `CONVERTCTB` · `CONVERTPSTYLES`
- **[Sheet Set Manager and layout membership](./sheet-sets/SKILL.md)**
  - Organize layouts from several DWGs into a numbered sheet list.
  - `Sheet Set Manager` · `SHEETSET` · `SSM` · `DST`
- **[Publish a multi-sheet PDF and reuse the sheet list](./batch-publish/SKILL.md)**
  - Choose layout order, page overrides and single-file output for repeat publishing.
  - `Multi-sheet PDF` · `PUBLISH` · `PDF` · `DSD`
- **[eTransmit dependencies and portable paths](./transmittal/SKILL.md)**
  - Package linked DWGs, images, plot tables and required fonts together.
  - `Transmittal Setup` · `ETRANSMIT` · `ZIP` · `XREF`

## 3D Modeling

- **[Constrained orbit, ViewCube and visual styles](./orbit-styles/SKILL.md)**
  - Navigate a 3D model and change edge visibility in one viewport.
  - `ViewCube` · `3DORBIT` · `ORBIT` · `CUBE` · `VS` · `VSCURRENT`
- **[Extrusion profiles and Presspull targets](./extrude-presspull/SKILL.md)**
  - Predict surfaces, solids and face offsets from the selected geometry.
  - `Taper Angle` · `EXTRUDE` · `EXT` · `PRESSPULL` · `DELOBJ`
- **[Revolve axes and angular extent](./revolve-axis/SKILL.md)**
  - Sweep a profile about a directed axis to form a partial or full revolution.
  - `Axis of Revolution` · `REVOLVE` · `REV` · `DELOBJ`
- **[Sweep paths and loft guides](./sweep-loft/SKILL.md)**
  - Move a profile along a curve or interpolate between ordered cross sections.
  - `Guides` · `SWEEP` · `LOFT`
- **[Solid Boolean operations and slicing](./solid-booleans/SKILL.md)**
  - Retain combined, remaining or shared volume and split a solid by a plane.
  - `Boolean Operations` · `UNION` · `UNI` · `SU` · `IN` · `SL`
- **[Flatshot blocks and projected drawing views](./orthographic-views/SKILL.md)**
  - Generate a fixed 2D projection or a family of model-derived layout views.
  - `Projected View` · `FLATSHOT` · `FSHOT` · `VIEWBASE` · `VIEWPROJ` · `VIEWEDIT`
