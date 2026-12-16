# Bambu Studio Skills Index (English)

Prepare multi-plate 3D prints, tune FDM toolpaths, map AMS filaments and control Bambu Lab printers.

## Prepare

- **[3MF projects and geometry import](./project-files/SKILL.md)**
  - Choose what survives a transfer between projects and save a reusable plate layout.
  - `.3mf` · `Open as project` · `Import geometry only` · `Save Project` · `⌘S` · `Ctrl+S`
- **[STEP tessellation and assembly positions](./step-import/SKILL.md)**
  - Balance chord error and triangle count when converting CAD surfaces for slicing.
  - `.step` · `.stp` · `Linear Deflection` · `Angle Deflection` · `Preferences`
- **[Plate selection, locking and slicing](./plates/SKILL.md)**
  - Move objects across plates and control which layout participates in global operations.
  - `Add plate` · `Lock current plate` · `Slice plate` · `Slice all` · `Preview`
- **[Auto-arrange scope, spacing and rotation](./arrange/SKILL.md)**
  - Pack one plate or redistribute unlocked objects while controlling separation.
  - `Arrange all objects` · `Shift+A` · `Arrange objects on selected plates` · `Arrange options` · `Spacing` · `Auto rotate for arrangement`
- **[Build plate type and temperature lookup](./bed-type/SKILL.md)**
  - Match the working surface to the filament temperature row and per-plate override.
  - `Printer` · `Bed type` · `Cool Plate` · `Engineering Plate` · `Bambu Cool Plate SuperTack` · `Textured PEI Plate`
- **[Auto orientation and Lay on face](./orient-face/SKILL.md)**
  - Compare automatic orientation with placing a specific planar face on the bed.
  - `Auto orient` · `Lay on face` · `Rotate`
- **[Move and rotate in local or world axes](./move-rotate/SKILL.md)**
  - Position a part relative to its parent and distinguish translation from rotation.
  - `Move` · `Position` · `World coordinates` · `Object coordinates` · `Objects` · `Rotate`
- **[Uniform scale, axis ratios and exact size](./scale-size/SKILL.md)**
  - Set a bounding dimension in millimetres or rescale independent axes by percentage.
  - `Scale` · `Size` · `uniform scale`
- **[Measure edges, diameters and offsets](./measure/SKILL.md)**
  - Read geometric features and separate true distance from its XYZ components.
  - `Measure` · `Shift + left-click` · `Esc` · `Distance XYZ`

## Geometry

- **[Split shells and merge objects](./split-merge/SKILL.md)**
  - Keep multipart registration for coloring or separate shells for independent placement.
  - `Split to objects` · `Split to parts` · `Objects` · `Cut` · `Merge` · `Merge into Single Part`
- **[Assemble by points or faces](./assemble/SKILL.md)**
  - Constrain relative distance, face alignment and center coincidence between parts.
  - `Assemble` · `Merge` · `Point and point assembly` · `Shift` · `Face and face assembly` · `Parallel`
- **[Planar cut and output orientation](./planar-cut/SKILL.md)**
  - Position the plane, retain selected sides and choose separate objects or registered parts.
  - `Cut` · `Mode` · `Planar` · `Height` · `Movement` · `Shift`
- **[Plug, dowel and snap connectors](./cut-connectors/SKILL.md)**
  - Lay out connector holes and tune lateral clearance separately from seating depth.
  - `Cut` · `Planar` · `Add connectors` · `Cut to parts` · `Plug` · `Dowel`
- **[Dovetail groove and sliding clearance](./dovetail/SKILL.md)**
  - Shape an interlocking cut and reserve enough material around the socket.
  - `Cut` · `Mode` · `Dovetail` · `Groove` · `Width` · `Depth`
- **[Mesh Boolean operands and results](./mesh-boolean/SKILL.md)**
  - Control operand order for difference and distinguish union from intersection.
  - `Mesh Boolean` · `Union` · `Merge` · `Difference` · `Intersection` · `Keep original models`
- **[Editable cavities with negative parts](./negative-parts/SKILL.md)**
  - Subtract a primitive or imported mesh only from its parent at slice time.
  - `Add negative part` · `Cylinder` · `Load...` · `Objects` · `Slice plate` · `Preview`
- **[Local infill, wall and speed modifiers](./modifiers/SKILL.md)**
  - Override process values inside an overlap or across a band of heights.
  - `Add modifier` · `Cube` · `Objects` · `Strength` · `Sparse infill density` · `Wall loops`
- **[Raised, engraved and flush text](./text-shape/SKILL.md)**
  - Control font, surface wrap and how glyphs intersect a model.
  - `Text shape` · `Input text` · `Font size` · `Text Gap` · `Angle` · `Mode`
- **[SVG relief, cutouts and surface projection](./svg-shapes/SKILL.md)**
  - Scale vector outlines, place them on curved faces and switch volume roles.
  - `Add part` · `SVG` · `Add SVG part` · `Edit SVG` · `Depth` · `Use surface`
- **[Non-manifold repair and mesh simplification](./mesh-repair/SKILL.md)**
  - Resolve open boundaries and reduce triangle count without losing critical edges.
  - `Objects` · `Fix model` · `Simplify Model` · `Detail level` · `Decimate ratio` · `Show wireframe`

## Quality

- **[Global process and object overrides](./process-scope/SKILL.md)**
  - Apply shared defaults, edit several objects and trace an unexpected local value.
  - `Objects` · `Strength` · `Wall loops` · `Sparse infill density` · `Plate Settings`
- **[Layer height and extrusion width](./layer-profile/SKILL.md)**
  - Separate vertical sampling from the width of each type of extrusion.
  - `Quality` · `Layer height` · `Initial layer height` · `Line width` · `Default` · `Initial layer`
- **[Adaptive layer height and Z curve editing](./variable-layers/SKILL.md)**
  - Concentrate thin layers on slopes, brush a height band and smooth transitions.
  - `Variable layer height` · `Quality / Speed` · `Adaptive` · `Shift + left` · `Shift + right` · `Radius`
- **[Classic and Arachne thin walls](./wall-generator/SKILL.md)**
  - Compare fixed extrusion widths and variable-width paths at tapered edges.
  - `Quality` · `Wall generator` · `Classic` · `Strength` · `Detect thin wall` · `Arachne`
- **[Wall order and overhang anchoring](./wall-order/SKILL.md)**
  - Choose which perimeter prints first and where the outside line finds support.
  - `Quality` · `Order of walls` · `Strength` · `Wall loops` · `inner/outer` · `outer/inner`
- **[Seam position and painted constraints](./seam-placement/SKILL.md)**
  - Steer layer starts with automatic placement, enforced regions and blockers.
  - `Quality` · `Seam` · `Seam position` · `Aligned` · `Nearest` · `Back`
- **[Scarf seam ramps and corner selection](./scarf-seams/SKILL.md)**
  - Set the material ramp and let the process decide where to use it.
  - `Filament` · `Filament settings` · `Filament scarf seam settings` · `Scarf seam type` · `Contour` · `Contour and hole`
- **[Ironing scope, flow and pass spacing](./ironing/SKILL.md)**
  - Smooth exposed horizontal faces while controlling material buildup and extra time.
  - `Quality` · `Ironing` · `Ironing Type` · `Top surfaces` · `Topmost surface` · `All solid layer`
- **[Hole, contour and elephant foot compensation](./xy-compensation/SKILL.md)**
  - Correct measured radial errors separately from first-layer spread.
  - `Quality` · `Precision` · `X-Y hole compensation` · `X-Y contour compensation` · `Elephant foot compensation` · `Preview`

## Strength

- **[Wall loops and solid shell thickness](./shells/SKILL.md)**
  - Size perimeter bands and maintain a minimum roof or floor thickness.
  - `Strength` · `Walls` · `Wall loops` · `Top/bottom shells` · `Top shell layers` · `Bottom shell layers`
- **[Sparse infill density and pattern geometry](./infill-patterns/SKILL.md)**
  - Compare continuous, crossing and branching paths under a solid roof.
  - `Strength` · `Sparse infill` · `Sparse infill density` · `Sparse infill pattern` · `Rectilinear` · `Cubic`
- **[Infill combination and wall contact](./combine-infill/SKILL.md)**
  - Print thicker sparse layers while preserving fine perimeter steps.
  - `Strength` · `Infill combination` · `Preview` · `Flow` · `Infill/Wall overlap`
- **[Feature speeds and acceleration limits](./speed-acceleration/SKILL.md)**
  - Set wall and travel targets and understand speed loss on short segments.
  - `Speed` · `Other layers speed` · `Initial layer speed` · `Outer wall` · `Inner wall` · `Top surface`
- **[Overhang speed bands and bridges](./overhang-speed/SKILL.md)**
  - Read unsupported line percentages and tune complete spans separately.
  - `Speed` · `Slow down for overhang` · `Overhang speed` · `0 mm/s` · `Bridge` · `Preview`
- **[Spiral vase and continuous Z motion](./spiral-vase/SKILL.md)**
  - Convert a single outline into a continuous wall while retaining a solid base.
  - `Others` · `Special mode` · `Spiral vase` · `Wall loops` · `Top shell layers` · `Sparse infill density`
- **[By layer or by object and head clearance](./sequence/SKILL.md)**
  - Order complete objects and interpret the XY and height limits of sequential printing.
  - `Others` · `Special mode` · `Print sequence` · `By layer` · `By object` · `Objects`
- **[Fuzzy skin texture and dimensional limits](./fuzzy-skin/SKILL.md)**
  - Restrict surface noise to selected outlines and control the scale of texture.
  - `Others` · `Special mode` · `Fuzzy Skin` · `Contour` · `Contour and hole` · `All walls`

## Supports

- **[Normal or tree supports and automatic detection](./support-types/SKILL.md)**
  - Choose support geometry, overhang threshold and allowed contact origins.
  - `Support` · `Enable support` · `Type` · `normal(auto)` · `tree(auto)` · `Threshold angle`
- **[Tree styles and branch geometry](./tree-styles/SKILL.md)**
  - Choose Slim, Strong, Organic or Hybrid and adjust reach and stiffness.
  - `Support` · `Type` · `tree(auto)` · `tree(manual)` · `Style` · `Tree Slim`
- **[Support painting and angle-limited fill](./support-paint/SKILL.md)**
  - Paint enforcers and blockers on connected facets and isolate hidden faces.
  - `Supports Painting` · `Enforce supports` · `Block supports` · `Shift + left` · `Circle` · `Sphere`
- **[Support gaps and dense interface layers](./support-gap/SKILL.md)**
  - Tune separation vertically and laterally while supporting the first model lines.
  - `Support` · `Top Z distance` · `Bottom Z distance` · `Support/object xy distance` · `Top interface layers` · `Bottom interface layers`
- **[Dedicated support interface filament](./support-filament/SKILL.md)**
  - Assign a release material only to contact layers and control zero-gap support.
  - `Support` · `Support filament` · `Support/raft base` · `Support/raft interface` · `Support for PLA` · `Top Z distance`
- **[Outer, inner and mouse-ear brims](./brim-ears/SKILL.md)**
  - Extend adhesion around a perimeter or add removable pads to selected corners.
  - `Others` · `Brim type` · `Auto` · `No-brim` · `Outer brim only` · `Inner brim only`
- **[Skirt loops and raft separation](./skirt-raft/SKILL.md)**
  - Distinguish a detached priming outline from a foundation under the model.
  - `Others` · `Skirt loops` · `Skirt distance` · `Skirt height` · `Support` · `Raft`

## AMS

- **[Color brushes, facets and edge-aware fill](./color-paint/SKILL.md)**
  - Paint visible or hidden facets, fill connected faces and clean gaps.
  - `Color Painting` · `1–9` · `Circle` · `Sphere` · `Triangle` · `Fill`
- **[AMS synchronization and print mapping](./ams-mapping/SKILL.md)**
  - Bring physical spool data into a project and map sliced material IDs to loaded slots.
  - `Device` · `Select printer` · `AMS` · `Synchronize filament list from AMS` · `Sync AMS and nozzle information` · `Slice plate`
- **[Filament order by layer range](./filament-order/SKILL.md)**
  - Set first-layer priority and change color order within selected later intervals.
  - `plate gear` · `Plate Settings` · `First layer filament sequence` · `Auto` · `Customize` · `Other layers filament sequence`
- **[Directional flushing volumes and multiplier](./flush-matrix/SKILL.md)**
  - Read each source-to-destination transition and scale calculated purge volumes.
  - `Filament` · `Flushing volumes` · `from` · `to` · `Re-calculate` · `Auto calculate flush volumes`
- **[Flush into infill, supports or a selected object](./flush-options/SKILL.md)**
  - Redirect transition material to usable paths and estimate what remains as waste.
  - `Others` · `Flush options` · `Flush into objects' infill` · `Flush into objects' support` · `Objects` · `Flush into this object`
- **[Prime tower width, ribs and material volume](./prime-tower/SKILL.md)**
  - Reserve tower space and separate nozzle priming from color flushing.
  - `Others` · `Prime tower` · `Enable` · `Rib wall` · `Width` · `Extra rib length`
- **[Pause and change filament at a layer](./layer-events/SKILL.md)**
  - Place a manual intervention or an automatic material switch before the chosen layer.
  - `Slice plate` · `Preview` · `right Z slider` · `Add Pause` · `Change Filament` · `Delete Pause`

## Filament

- **[Custom printer and nozzle profiles](./custom-printer/SKILL.md)**
  - Define the printable envelope and generate matching material and process choices.
  - `Printer` · `Create printer` · `Create Printer` · `Create Nozzle for Existing Printer` · `Nozzle Diameter` · `Printable Space`
- **[User presets and project settings](./preset-library/SKILL.md)**
  - Keep printer, material and process copies distinct from settings embedded in a 3MF.
  - `Printer` · `Edit preset` · `User Preset` · `Save preset`
- **[Nozzle and bed temperatures by layer](./temperatures/SKILL.md)**
  - Edit the active surface row and distinguish recommendations from actual targets.
  - `Filament` · `Filament settings` · `Print temperature` · `Recommended nozzle temperature` · `Nozzle` · `Initial layer`
- **[Maximum volumetric speed and feed limits](./volumetric-speed/SKILL.md)**
  - Estimate achievable linear speed from bead size and the material flow ceiling.
  - `Filament` · `Filament settings` · `Volumetric speed limitation` · `Max volumetric speed` · `mm³/s` · `Preview`
- **[Cooling thresholds, overhangs and auxiliary air](./cooling/SKILL.md)**
  - Map layer duration to fan speed and separate bridge cooling from auxiliary airflow.
  - `Filament` · `Filament settings` · `Cooling` · `Part cooling fan` · `Initial layer fan` · `Full fan speed at layer`
- **[Retraction overrides and Z hop](./retraction/SKILL.md)**
  - Set filament pullback, travel threshold and nozzle lift independently.
  - `Filament` · `Filament settings` · `Setting Overrides` · `Retraction` · `Length` · `Retraction Speed`
- **[Flow Dynamics and pressure advance K](./flow-dynamics/SKILL.md)**
  - Select a K factor from line or corner transitions and bind it to the correct filament.
  - `Calibration` · `Flow Dynamics` · `Manual Calibration` · `Pattern` · `Line` · `From k Value`
- **[Flow Rate calibration and ratio refinement](./flow-rate/SKILL.md)**
  - Read coarse and fine top-surface samples and save a calibrated filament preset.
  - `Calibration` · `Flow Rate` · `Manual Calibration` · `Complete Calibration` · `Calibration1` · `Calibration2`

## Output

- **[Layer isolation and toolpath playback](./preview-sliders/SKILL.md)**
  - Use the vertical layer window and horizontal move slider to locate a specific extrusion.
  - `Slice plate` · `Preview` · `Slice all` · `Jump to Layer`
- **[Line types, floating regions and thin features](./path-inspection/SKILL.md)**
  - Separate travel moves from printed paths and trace missing support one layer down.
  - `Preview` · `Color Scheme` · `Line Type` · `Outer wall` · `Inner wall` · `Sparse infill`
- **[Speed, flow and thermal color schemes](./color-schemes/SKILL.md)**
  - Correlate material, extrusion dimensions and cooling at one location on a layer.
  - `Preview` · `Color Scheme` · `Filament` · `Speed` · `Flow` · `Line Width`
- **[Time and filament estimates by plate](./slice-estimates/SKILL.md)**
  - Compare path costs and separate model material, flushing and tower overhead.
  - `Slice plate` · `Preview` · `Slicing Result` · `Line Type` · `Flushed` · `Tower`
- **[Sliced 3MF, G-code, Send and Print plate](./export-job/SKILL.md)**
  - Choose an editable project, local machine instructions, queued transfer or immediate print.
  - `Preview` · `Print plate` · `Bed Leveling` · `Send` · `Send all` · `Export`
- **[LAN-only printer connection and storage](./lan-only/SKILL.md)**
  - Connect by local discovery or access code and distinguish local transfers from cloud jobs.
  - `LAN Only` · `Access Code` · `Device` · `Bind with Access Code` · `Connect` · `Storage`
- **[Device status, speed and temperature overrides](./device-controls/SKILL.md)**
  - Read live temperatures and AMS status and apply a runtime speed level.
  - `Device` · `Select printer` · `Status` · `Control` · `AMS` · `Silent`
- **[Live camera and timelapse modes](./camera-timelapse/SKILL.md)**
  - Start a live view and account for the extra travel and tower in smooth capture.
  - `Device` · `Status` · `camera pane` · `Others` · `Special mode` · `Timelapse`
- **[Skip a failed object during printing](./skip-objects/SKILL.md)**
  - Exclude selected footprints from the remaining job while continuing other objects.
  - `Device` · `Status` · `active print` · `Parts Skip` · `Skip Objects` · `Skip`
