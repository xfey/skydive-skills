# Rhino 3D Skills Index (English)

NURBS, SubD and mesh modeling for precise CAD, parametric design, technical drawings and fabrication.

## Modeling Setup

- **[Model units and joining tolerances](./units-tolerances/SKILL.md)**
  - Relate document precision to feature size, intersections and edge gaps.
  - `DocumentProperties` · `Join` · `Model units` · `Absolute tolerance` · `Angle tolerance`
- **[Command prompts, aliases and portable macros](./command-aliases/SKILL.md)**
  - Bind a short alias to a sequence of English commands and options.
  - `Aliases` · `Command macro` · `Command line` · `Zoom`
- **[Viewport targets, orbit and named views](./viewport-navigation/SKILL.md)**
  - Control the orbit center and recall a camera without moving geometry.
  - `RotateView` · `Pan` · `Zoom` · `NamedView` · `NamedCPlane` · `Orbit`
- **[Layer hierarchy, object attributes and locks](./layer-hierarchy/SKILL.md)**
  - Organize objects with sublayers and distinguish inherited states from local settings.
  - `Layer` · `NamedSelections` · `Layers` · `Sublayers` · `Lock`
- **[Selection filters, sub-objects and saved sets](./selection-filters/SKILL.md)**
  - Limit picks to eligible types and recall a set independently of layers.
  - `SelectionFilter` · `SelectionFilterNone` · `NamedSelections` · `Sub-object selection` · `Window` · `Crossing`
- **[Manual and automatic construction planes](./construction-planes/SKILL.md)**
  - Set a local XY frame and control when Auto CPlane follows selection.
  - `CPlane` · `AutoAlignCPlane` · `NamedCPlane` · `3Point` · `Surface`
- **[Persistent, one-shot and projected object snaps](./object-snaps/SKILL.md)**
  - Choose Osnap targets and control whether picks retain their elevation.
  - `ShowOsnap` · `ProjectOsnap` · `Osnap` · `Object snaps` · `One-shot` · `Project`
- **[SmartTrack, Ortho and Elevator mode](./tracking-constraints/SKILL.md)**
  - Combine temporary guides, angle constraints and an explicit height pick.
  - `SmartTrack` · `Ortho` · `OrthoAngle` · `Elevator`
- **[Gumball transforms, extrusion and cut handles](./gumball-handles/SKILL.md)**
  - Read axis handles, duplicate during a drag and relocate the pivot independently.
  - `Gumball` · `GumballRelocate` · `Extrude` · `Cut` · `Snappy Dragging`
- **[Block definitions, instances and external links](./block-definitions/SKILL.md)**
  - Control shared edits and decide where an inserted definition stores its geometry.
  - `Block` · `Insert` · `BlockManager` · `BlockEdit` · `CreateUniqueBlock` · `Embedded`
- **[Grasshopper references, preview modes and Bake](./grasshopper-geometry/SKILL.md)**
  - Separate live Rhino inputs, computed viewport previews and baked document objects.
  - `Grasshopper` · `Reference` · `Preview` · `Bake`

## Curves

- **[Control points, interpolation and curve degree](./curve-construction/SKILL.md)**
  - Choose whether picks define a control polygon or points the curve must pass through.
  - `Curve` · `InterpCrv` · `PointsOn` · `Control Points` · `Interpolate Points`
- **[Radius fillets, two-distance chamfers and extensions](./curve-corners/SKILL.md)**
  - Choose the connecting geometry and control what happens to the source ends.
  - `Fillet` · `Chamfer` · `Extend`
- **[Offset corners and CurveBoolean regions](./offset-regions/SKILL.md)**
  - Control corner treatment and extract closed boundaries from overlaps.
  - `Offset` · `CurveBoolean` · `Round` · `Pick region` · `CombineRegions`
- **[Rebuilding curves by point count or tolerance](./curve-rebuild/SKILL.md)**
  - Balance curve simplicity against deviation using uniform or adaptive point placement.
  - `Rebuild` · `RebuildCrvNonUniform` · `FitCrv`
- **[Match curve ends and read curvature combs](./curve-continuity/SKILL.md)**
  - Set G0, G1 or G2 continuity and inspect the join at a common graph scale.
  - `Match` · `CurvatureGraph` · `G0 · Position` · `G1 · Tangency` · `G2 · Curvature`
- **[Adjustable curve blends and end handles](./blend-curves/SKILL.md)**
  - Insert a transition with independent G0–G4 constraints at the two ends.
  - `BlendCrv` · `CurvatureGraph` · `Tangency` · `Curvature` · `Continuity`
- **[Project directions and Pull to surface normals](./project-pull/SKILL.md)**
  - Place curves on a target using parallel rays or local closest points.
  - `Project` · `Pull` · `CPlaneZ` · `Surface normal`
- **[Intersection curves, boundaries and isocurves](./surface-curve-extraction/SKILL.md)**
  - Derive curves from shared geometry, trim boundaries, UV parameters or two views.
  - `Intersect` · `IntersectTwoSets` · `DupEdge` · `DupBorder` · `ExtractIsocurve` · `Crv2View`

## Surfaces

- **[Boundary surfaces and revolved profiles](./boundary-surfaces/SKILL.md)**
  - Choose planar trimming, edge interpolation or an axis-driven surface.
  - `PlanarSrf` · `EdgeSrf` · `Revolve` · `RailRevolve`
- **[Loft seams, section styles and refitting](./loft-seams/SKILL.md)**
  - Align section directions and control interpolation and point structure across a loft.
  - `Loft` · `Seam` · `Rebuild` · `Refit`
- **[Sweep frames, two-rail scaling and slashes](./sweep-rails/SKILL.md)**
  - Select a rail strategy and prevent unintended rotation or height changes.
  - `Sweep1` · `Sweep2` · `NetworkSrf`
- **[Curve networks and flexible Patch fitting](./network-patch/SKILL.md)**
  - Fit an ordered UV network or approximate unordered curves and point samples.
  - `NetworkSrf` · `Patch` · `Curve Network` · `Stiffness` · `Tolerance`
- **[Trim boundaries, underlying surfaces and merging](./trimmed-surfaces/SKILL.md)**
  - Distinguish removing visible regions from reducing or merging the underlying surface.
  - `Trim` · `Split` · `Untrim` · `ShrinkTrimmedSrf` · `MergeSrf`
- **[MatchSrf edge correspondence and G2 continuity](./surface-matching/SKILL.md)**
  - Reshape an untrimmed edge while preserving the far edge and controlling isocurve flow.
  - `MatchSrf` · `Zebra` · `CurvatureGraph` · `G2` · `Continuity` · `Isocurves`
- **[BlendSrf continuity, bulge and section alignment](./surface-blends/SKILL.md)**
  - Bridge two surface edges with independent continuity and editable shape curves.
  - `BlendSrf` · `Zebra` · `End influence` · `Add Shapes`
- **[Surface fillets, edge handles and rail types](./surface-fillets/SKILL.md)**
  - Choose a fillet input and specify whether radius or rail spacing governs the blend.
  - `FilletSrf` · `VariableFilletSrf` · `FilletEdge` · `RollingBall` · `DistBetweenRails` · `AddHandle`
- **[Developable unrolling and compound flattening](./surface-flattening/SKILL.md)**
  - Choose a flattening method by Gaussian curvature and control allowed distortion.
  - `CurvatureAnalysis` · `UnrollSrf` · `Squish` · `SquishBack`

## Solid Modeling

- **[ExtrudeCrv profiles and PushPull regions](./extrude-pushpull/SKILL.md)**
  - Choose between a separate extrusion and an interactive face addition or recess.
  - `ExtrudeCrv` · `PushPull` · `Extrusion` · `Extend` · `Solid`
- **[Boolean regions, operand order and failure diagnosis](./boolean-solids/SKILL.md)**
  - Read union, difference, intersection and split results by retained volume.
  - `BooleanUnion` · `BooleanIntersection` · `BooleanDifference` · `BooleanSplit` · `Boolean2Objects` · `Intersect`
- **[OffsetSrf walls, Shell openings and planar caps](./offset-shell/SKILL.md)**
  - Build thickness from an open skin or hollow a closed polysurface by removing faces.
  - `OffsetSrf` · `Shell` · `Cap` · `BothSides` · `Solid`
- **[Solid grips, face movement and WireCut depth](./solid-face-editing/SKILL.md)**
  - Change a polysurface through edge endpoints, a whole face or a swept cutting profile.
  - `SolidPtOn` · `MoveFace` · `WireCut`
- **[FlowAlongSrf mapping and CageEdit falloff](./flow-cage/SKILL.md)**
  - Map geometry by surface coordinates or distribute deformation through a control cage.
  - `FlowAlongSrf` · `Dir` · `CageEdit` · `UDT` · `UV` · `Deformation`
- **[Naked edges, non-manifold junctions and closed solids](./edge-diagnostics/SKILL.md)**
  - Distinguish invalid geometry from open boundaries and choose a repair by edge incidence.
  - `Check` · `SelBadObjects` · `SelOpenPolysrf` · `ShowEdges` · `Cap` · `Join`

## SubD & Meshes

- **[SubD cages, MultiPipe junctions and reflection](./subd-form/SKILL.md)**
  - Set initial topology and maintain symmetry while editing the smooth limit form.
  - `SubDBox` · `SubDDisplayToggle` · `MultiPipe` · `Reflect` · `RemoveSymmetry` · `Box`
- **[InsertEdge, Slide and bevel support loops](./subd-edge-loops/SKILL.md)**
  - Place new loops and adjust edge spacing with proportional or absolute offsets.
  - `InsertEdge` · `Slide` · `Bevel`
- **[Weighted soft creases and hard SubD edges](./subd-creases/SKILL.md)**
  - Vary sharpness along an edge chain while retaining a continuous soft transition.
  - `Crease` · `RemoveCrease` · `SubDCrease` · `SelSubDEdges` · `ShowEdges` · `SubD`
- **[Bridge strips and Stitch locations](./subd-bridge-stitch/SKILL.md)**
  - Connect equal-count boundaries with new faces or move paired components together.
  - `Bridge` · `Stitch` · `SubD` · `Edge Loop` · `Alignment`
- **[ToNURBS face packing and extraordinary vertices](./subd-to-nurbs/SKILL.md)**
  - Control patch count and smoothness near irregular SubD vertices during conversion.
  - `ToNURBS` · `Zebra` · `SubD` · `Face packing` · `Extraordinary Vertex`
- **[QuadRemesh density, guides and SubD output](./quad-remesh/SKILL.md)**
  - Guide edge flow and distribute a target quad budget before converting to SubD.
  - `QuadRemesh` · `Guide Curves` · `SubD` · `Symmetry` · `Adaptive Size`
- **[ShrinkWrap resolution, offset and watertight output](./shrinkwrap-mesh/SKILL.md)**
  - Wrap fragmented geometry into a printable mesh while controlling feature loss.
  - `ShrinkWrap` · `ShowEdges` · `QuadRemesh` · `Watertight Mesh` · `3D printing`
- **[Mesh repair, normals and mesh Booleans](./mesh-repair/SKILL.md)**
  - Resolve mesh defects by category and select a Boolean that returns mesh parts.
  - `MeshRepair` · `MeshBooleanUnion` · `MeshBooleanDifference` · `MeshBooleanIntersection` · `MeshBooleanSplit` · `ShowEdges`
- **[STL and 3MF tessellation and OBJ attributes](./mesh-export/SKILL.md)**
  - Set mesh chord error and preserve the attributes needed by a printer or polygon editor.
  - `Export` · `Mesh` · `STL` · `3MF` · `OBJ` · `Tessellation`

## Display & Rendering

- **[Viewport display modes and visibility controls](./display-modes/SKILL.md)**
  - Switch between construction, material and illustration views and customize visible edges.
  - `SetDisplayMode` · `Shaded` · `Rendered` · `Arctic` · `Technical` · `Monochrome`
- **[Surface directions, zebra stripes and environment maps](./surface-reflections/SKILL.md)**
  - Inspect UV orientation and distinguish gaps, tangent breaks and curvature changes in reflections.
  - `Dir` · `Zebra` · `EMap` · `G0` · `G1` · `G2`
- **[Curvature ranges and draft-angle thresholds](./curvature-draft/SKILL.md)**
  - Read principal bending and signed draft against a defined pull direction.
  - `CurvatureAnalysis` · `DraftAngleAnalysis` · `Gaussian` · `Mean` · `Radius`
- **[Mapping channels, projection widgets and UV islands](./texture-mapping/SKILL.md)**
  - Place textures with projection primitives or edit seams and islands in UV space.
  - `ApplyPlanarMapping` · `ApplyBoxMapping` · `ApplyCylindricalMapping` · `Unwrap` · `UVEditor` · `UV`
- **[Physically based materials, environments and rendering](./render-materials/SKILL.md)**
  - Assign materials by layer or object and control reflected lighting with environment settings.
  - `Materials` · `Environments` · `Render` · `BatchRenderNamedViews` · `PBR` · `Roughness`

## Drafting & Layouts

- **[Clipping depth, section styles and drawings](./clipping-sections/SKILL.md)**
  - Scope clipping by view and object, style cut boundaries and extract section drawings.
  - `ClippingPlane` · `ClippingSections` · `Layer` · `ClippingDrawings` · `UpdateClippingDrawings` · `Section Style`
- **[Make2D projections, line classes and registration](./make2d-projection/SKILL.md)**
  - Create current-view or four-view vector drawings and organize visible, hidden and tangent edges.
  - `Make2D` · `Intersect` · `View` · `Third angle · USA` · `First angle · Europe`
- **[Layout detail scale, locking and layer overrides](./layout-detail-scale/SKILL.md)**
  - Set paper-to-model distances and isolate layer appearance per detail.
  - `Layout` · `Detail` · `Layer` · `Detail Scale` · `Lock` · `Print Width`
- **[Annotation scales, dimensions and print weights](./annotation-print/SKILL.md)**
  - Keep text size consistent across detail scales and preview plotted linework.
  - `DocumentProperties` · `Dim` · `DimAligned` · `PrintDisplay` · `Print` · `Annotation Styles`
- **[DWG and DXF schemes, AI scale and SVG output](./vector-export/SKILL.md)**
  - Transfer planar CAD curves or scaled graphics without applying sheet scale twice.
  - `Make2D` · `Export` · `DWG` · `DXF` · `AI` · `SVG`
- **[3DM copies and STEP or IGES exchange](./cad-exchange/SKILL.md)**
  - Preserve native document data or configure CAD transfer units, trims and schema.
  - `SaveAs` · `SaveACopy` · `Export` · `StepUnitsAndTolerance` · `3DM` · `STEP`
