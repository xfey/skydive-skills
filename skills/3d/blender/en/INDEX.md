# Blender Skills Index (English)

Open-source 3D suite for modeling, sculpting, shading, rigging, animation, simulation, rendering and compositing.

## Modeling

- **[Transform pivot points and custom orientations](./pivot-transform-orientation/SKILL.md)**
  - Set a rotation center independently from the axis and reuse a face normal as a transform orientation.
  - `Pivot Point` · `Transform Orientation` · `3D Cursor` · `Local`
- **[Snap bases, geometry targets and grid increments](./transform-snapping/SKILL.md)**
  - Choose which point moves to the target and switch between absolute and relative grid placement.
  - `Snapping` · `Snap Base` · `Grid` · `Vertex`
- **[Proportional Editing radius, falloff and connectivity](./proportional-editing/SKILL.md)**
  - Change how distance and mesh connectivity distribute a transform across unselected elements.
  - `Proportional Editing` · `Connected Only` · `Falloff` · `Projected from View`
- **[Mirror, Array and Curve origins, spacing and deform axes](./mirror-array-curve/SKILL.md)**
  - Align local axes and use the mirrored bounds to space copies before deforming them along a spline.
  - `Mirror` · `Array` · `Curve` · `Fit Curve` · `modifiers`
- **[Solidify offset, rim fill and thickness limits](./solidify-thickness/SKILL.md)**
  - Place a shell relative to its source and manage corners, boundaries and non-manifold intersections.
  - `Solidify` · `Thickness` · `Offset` · `Normals`
- **[Boolean operands, solver selection and intersection cleanup](./boolean-panel-cutouts/SKILL.md)**
  - Choose Difference, Union or Intersect and control coincident boundaries before downstream beveling.
  - `Boolean` · `Difference` · `Exact` · `cutter` · `cleanup`
- **[Subdivision Surface support loops, sliding and edge flow](./subdivision-holding-loops/SKILL.md)**
  - Control Catmull-Clark curvature with local loop spacing and route poles away from sharp transitions.
  - `Subdivision Surface` · `hard surface` · `edge flow` · `Catmull-Clark`
- **[Bevel limits, face strength and Weighted Normal order](./bevel-weighted-normals/SKILL.md)**
  - Limit edge rounding by angle and bias smooth shading toward the original adjacent faces.
  - `Bevel` · `Weighted Normal` · `face strength` · `hard surface`
- **[Data Transfer face corner normals and mapping distance](./data-transfer-normals/SKILL.md)**
  - Transfer split normals between surfaces using topology or spatial interpolation and a distance cutoff.
  - `Data Transfer` · `Custom Normals` · `Face Corner Data` · `Mapping`

## Sculpting & Topology

- **[Multiresolution sculpt levels and Face Set isolation](./multires-face-sets/SKILL.md)**
  - Separate viewport, sculpt and render levels and constrain brush edits to visible face sets.
  - `sculpting` · `Multiresolution` · `Face Sets` · `visibility`
- **[Dyntopo refinement and detail units](./dyntopo-detail/SKILL.md)**
  - Choose brush, pixel or object-space detail and control when edges split or collapse.
  - `Dyntopo` · `Sculpt Mode` · `Constant Detail` · `Detail Flood Fill`
- **[Voxel Remesh and QuadriFlow resolution controls](./remesh-voxel-quadriflow/SKILL.md)**
  - Choose between uniform volume sampling and a target quad budget while preserving selected surface attributes.
  - `Voxel Remesh` · `QuadriFlow` · `Sculpt Mode` · `Topology`
- **[Face Project snapping and Shrinkwrap projection limits](./shrinkwrap-retopology/SKILL.md)**
  - Select snap targets and constrain nearest-point or directional projection on closely spaced surfaces.
  - `retopology` · `Shrinkwrap` · `Face Project` · `Mirror`
- **[Decimate ratios, reverse subdivision and planar delimiters](./decimate-modes/SKILL.md)**
  - Reduce triangle count, undo regular grid subdivision or dissolve coplanar boundaries selectively.
  - `Decimate` · `Collapse` · `Un-Subdivide` · `Planar`
- **[Hair Curves attachment, grooming and interpolation](./hair-curves-groom/SKILL.md)**
  - Edit sparse guides in Sculpt Mode and generate denser clumps with surface-aware modifiers.
  - `Hair Curves` · `Empty Hair` · `Interpolate Hair Curves` · `Clump Hair Curves`

## UV & Shading

- **[UV seams, Average Islands Scale and packing margins](./uv-seams-texel-density/SKILL.md)**
  - Choose an unwrap method, equalize texel density and convert pixel margins into UV fractions.
  - `UV unwrapping` · `seams` · `texel density` · `Pack Islands`
- **[UV pinning, live unwrap and stretch minimization](./uv-pin-relax/SKILL.md)**
  - Anchor UV coordinates during re-unwrapping and redistribute interior distortion without moving the boundary.
  - `UV Editor` · `Pin` · `Live Unwrap` · `Minimize Stretch`
- **[UDIM tile numbering, UV offsets and file tokens](./uv-udim-tiles/SKILL.md)**
  - Move islands by whole tiles and map one image data-block to numbered texture files.
  - `UDIM` · `UV Editor` · `Tiled` · `Image Texture`
- **[Texture Paint image slots, seam bleed and projection culling](./texture-paint-seam-repair/SKILL.md)**
  - Target one canvas and UV layer, extend paint past island borders and protect hidden surfaces.
  - `Texture Paint` · `UV` · `bleed` · `occlusion` · `paint slots`
- **[Principled BSDF color spaces, ORM channels and tangent normals](./principled-pbr-maps/SKILL.md)**
  - Route color, packed ORM channels and tangent normals through the correct color spaces into Principled BSDF.
  - `Principled BSDF` · `PBR` · `ORM` · `Normal Map` · `sRGB`
- **[Box projection, axis blending and shared texture coordinates](./triplanar-box-mapping/SKILL.md)**
  - Share object-space mapping across color and height maps and blend the three projection axes.
  - `triplanar` · `Box projection` · `Image Texture` · `Mapping` · `Bump`
- **[Cycles Pointiness, ramp thresholds and noise masks](./procedural-edge-wear/SKILL.md)**
  - Use convexity and noise as independent factors for procedural shader mixing.
  - `Cycles` · `Pointiness` · `edge wear` · `Color Ramp` · `Noise Texture`
- **[Cycles displacement midlevel, scale and bump detail](./shader-displacement/SKILL.md)**
  - Interpret height maps as signed offsets and choose which frequencies affect the silhouette.
  - `Displacement` · `Bump` · `Cycles` · `Midlevel`
- **[Glass BSDF, transmission and refraction limits](./glass-transmission/SKILL.md)**
  - Set interface reflection, roughness and optical depth, then choose the tracing controls for Cycles or EEVEE.
  - `Glass BSDF` · `Transmission` · `IOR` · `Raytracing`
- **[Subsurface scattering weight, RGB radius and scale](./subsurface-scattering/SKILL.md)**
  - Separate the diffuse blend from per-channel scattering distances and choose a Cycles scattering method.
  - `Subsurface Scattering` · `Principled BSDF` · `Random Walk` · `Radius`
- **[Volume Scatter density, phase direction and absorption](./volume-scatter/SKILL.md)**
  - Bound a participating medium and tune optical thickness and forward scattering independently.
  - `Volume Scatter` · `Volume Absorption` · `Anisotropy` · `Cycles`
- **[Cycles Selected to Active baking, cage projection and image targets](./high-low-normal-ao-bake/SKILL.md)**
  - Choose active image targets, fit a projection cage and save separate normal and occlusion textures in Cycles.
  - `baking` · `Selected to Active` · `cage` · `normal map` · `ambient occlusion`

## Geometry Nodes

- **[Capture Attribute domains and field evaluation order](./geometry-nodes-capture-attribute/SKILL.md)**
  - Preserve values before deformation and distinguish anonymous attributes from named data.
  - `Geometry Nodes` · `Capture Attribute` · `Store Named Attribute` · `Fields`
- **[Surface sampling, ray hits and indexed lookup](./geometry-nodes-surface-sampling/SKILL.md)**
  - Transfer fields between meshes using spatial proximity, directed rays or matching element indices.
  - `Geometry Nodes` · `Sample Nearest Surface` · `Raycast` · `Sample Index`
- **[Collection instances, index selection and realization depth](./geometry-nodes-instance-realization/SKILL.md)**
  - Choose one collection member per point and realize only the hierarchy needed for geometry edits.
  - `Geometry Nodes` · `Collection Info` · `Pick Instance` · `Realize Instances`
- **[Geometry Nodes Poisson density, vertex weights and proximity masks](./geometry-nodes-scatter/SKILL.md)**
  - Combine a painted weight field with distance to a target mesh to control instance density.
  - `Geometry Nodes` · `scatter` · `Poisson Disk` · `Geometry Proximity` · `vertex group`
- **[Curve to Mesh profile scale and spline falloff](./geometry-nodes-tapered-cable/SKILL.md)**
  - Map spline length to the Scale socket and tune axial and radial resolution separately.
  - `Geometry Nodes` · `Curve to Mesh` · `Spline Parameter` · `Float Curve`
- **[Geometry Nodes Repeat Zone iterations and accumulators](./geometry-nodes-repeat-zone/SKILL.md)**
  - Pass geometry and values through successive iterations and separate the current result from accumulated copies.
  - `Geometry Nodes` · `Repeat Zone` · `Iterations` · `Join Geometry`
- **[Geometry Nodes Simulation Zone state, Delta Time and baking](./geometry-nodes-simulation-zone/SKILL.md)**
  - Initialize persistent geometry, update it with time-scaled motion and bake for nonsequential rendering.
  - `Geometry Nodes` · `Simulation Zone` · `Delta Time` · `Bake`

## Physics

- **[Rigid body collision shapes, substeps and solver iterations](./rigid-body-stack/SKILL.md)**
  - Separate missed collisions from unstable contacts and cache the rigid body world.
  - `rigid body` · `collision` · `solver` · `cache` · `simulation`
- **[Cloth pin weights, collision distances and cache order](./cloth-pinned-drape/SKILL.md)**
  - Control attachment strength per vertex and separate collision resolution from render thickness.
  - `cloth` · `Pin Group` · `collision` · `cache` · `bake`
- **[Dynamic Paint wave sources, damping and open borders](./dynamic-paint-waves/SKILL.md)**
  - Couple brush intersection depth to vertex displacement and control wave propagation at the canvas edge.
  - `Dynamic Paint` · `Waves` · `Canvas` · `Brush` · `Damping`
- **[Fluid domains, flow behavior and adaptive time steps](./fluid-domain-flow/SKILL.md)**
  - Match domain resolution to source thickness and adjust solver steps for fast flows and obstacles.
  - `Fluid` · `Domain` · `Flow` · `Effector` · `CFL`
- **[Fluid Replay, Modular caches and secondary bakes](./fluid-modular-cache/SKILL.md)**
  - Order the data, liquid mesh and gas noise stages and release only the caches affected by edits.
  - `Fluid` · `Modular` · `Resumable` · `Bake Mesh` · `Bake Noise`

## Rigging & Animation

- **[Rigify metarigs, automatic weights and deform group normalization](./rigify-weight-cleanup/SKILL.md)**
  - Fit rest bones, parent to the generated armature and normalize only the groups that deform the mesh.
  - `Rigify` · `armature` · `automatic weights` · `Weight Paint` · `skinning`
- **[Inverse Kinematics chain length, pole targets and bend planes](./ik-pole-target/SKILL.md)**
  - Place an IK constraint on the end bone and stabilize its bend direction with a separate pole.
  - `Inverse Kinematics` · `IK` · `Pole Target` · `Chain Length`
- **[Copy Transforms spaces, mix order and shear](./copy-transforms-spaces/SKILL.md)**
  - Read a target in one space and apply it before, after or instead of the owner transform.
  - `Copy Transforms` · `World Space` · `Local Space` · `Constraints`
- **[Child Of inverse offsets and animated space switching](./child-of-space-switch/SKILL.md)**
  - Switch parents with keyed influence and compensate the owner pose to prevent a jump.
  - `Child Of` · `Set Inverse` · `Influence` · `Space Switching`
- **[Follow Path timing, fixed position and axis alignment](./follow-path-timing/SKILL.md)**
  - Drive travel with curve evaluation time or an independent offset factor and align the forward axis.
  - `Follow Path` · `Offset Factor` · `Path Animation` · `Follow Curve`
- **[Custom property drivers and expression variables](./drivers-custom-properties/SKILL.md)**
  - Connect one numeric control to multiple properties, remap units and resolve data paths.
  - `Drivers` · `Custom Properties` · `Scripted Expression` · `Single Property`
- **[Relative shape keys, morph masks and rotation drivers](./shape-keys-drivers/SKILL.md)**
  - Blend vertex offsets relative to a reference shape and drive a corrective key over a joint angle range.
  - `Shape Keys` · `Morph Targets` · `Relative` · `Drivers`
- **[Graph Editor interpolation, handle types and F-curve cycles](./graph-editor-cycles/SKILL.md)**
  - Control overshoot with Bézier handles and repeat an F-curve without duplicating the turnaround frame.
  - `Graph Editor` · `F-curve` · `Cycles` · `Auto Clamped` · `animation`
- **[NLA action slots, strip repetition and blend ranges](./nla-action-blending/SKILL.md)**
  - Combine repeating and partial actions by controlling channel coverage, strip influence and extrapolation.
  - `NLA` · `Action` · `Push Down` · `strip blending` · `animation`
- **[Bake Action visual keying, frame step and constraint removal](./bake-action-visual-keying/SKILL.md)**
  - Sample evaluated object or pose transforms into an action and prevent constraints from applying twice.
  - `Bake Action` · `Visual Keying` · `Constraints` · `Pose`

## Rendering

- **[Camera projection, sensor fit and lens shift](./camera-projection-shift/SKILL.md)**
  - Calculate field of view, frame an orthographic image and shift composition without tilting the camera.
  - `Camera` · `Sensor Fit` · `Lens Shift` · `Orthographic Scale`
- **[Camera Track To axes, focus distance and aperture](./camera-track-focus/SKILL.md)**
  - Separate camera rotation from the focus plane and animate either target independently.
  - `camera` · `Track To` · `depth of field` · `focus pull` · `Empty`
- **[World HDRI mapping, Z rotation and background strength](./hdri-world-rotation/SKILL.md)**
  - Aim a panoramic light source with a Mapping node and tune illumination independently of its angle.
  - `HDRI` · `World` · `Environment Texture` · `Mapping` · `reflections`
- **[Area light size, receiver lists and shadow linking](./studio-light-linking/SKILL.md)**
  - Control penumbra size and restrict direct lighting and shadow casting independently.
  - `three-point lighting` · `Area` · `Light Linking` · `rim light`
- **[EEVEE volume probe resolution, bias and light baking](./eevee-volume-probes/SKILL.md)**
  - Distribute diffuse lighting samples in space and distinguish grid leaks from bake noise.
  - `EEVEE` · `Light Probe Volume` · `Irradiance` · `Bake`
- **[EEVEE screen tracing, reflection probes and shadow sampling](./eevee-reflections-shadows/SKILL.md)**
  - Separate screen-trace misses from shadow noise and tune probes, thickness and shadow rays for a moving camera.
  - `EEVEE Next` · `raytracing` · `screen trace` · `shadows` · `light probe`
- **[Cycles adaptive sampling, OpenImageDenoise and AgX output](./cycles-agx-denoise/SKILL.md)**
  - Set the adaptive noise target and sample cap, then choose denoising inputs and a display or scene-linear output.
  - `Cycles` · `AgX` · `OpenImageDenoise` · `sampling` · `EXR`
- **[View Layer exclusion, holdouts and indirect visibility](./view-layer-holdout/SKILL.md)**
  - Separate collection visibility per layer and choose between removal, alpha cutouts and indirect contributions.
  - `View Layer` · `Holdout` · `Indirect Only` · `Collections`
- **[Shader AOV names, data types and custom passes](./shader-aov-passes/SKILL.md)**
  - Expose intermediate shader colors or scalar masks as named compositor inputs.
  - `Shader AOV` · `AOV Output` · `Render Layers` · `Passes`
- **[Cycles Shadow Catcher pass and alpha compositing](./cycles-shadow-catcher/SKILL.md)**
  - Keep contact shadows on an invisible receiver and combine the separate pass with a background image.
  - `Cycles` · `Shadow Catcher` · `Alpha Over` · `Multiply`
- **[Mist pass range, falloff and depth compositing](./mist-pass-depth/SKILL.md)**
  - Map camera distance to a bounded mask and blend a color using a render pass.
  - `Mist Pass` · `Depth` · `Render Layers` · `Compositor`
- **[Grease Pencil Line Art edge types, occlusion and baking](./grease-pencil-line-art/SKILL.md)**
  - Extract camera-visible contours and creases, control occlusion levels and bake editable strokes.
  - `Grease Pencil` · `Line Art` · `contours` · `occlusion` · `NPR`

## Compositing & Pipeline

- **[Camera motion solving, reprojection error and scene orientation](./camera-motion-solve/SKILL.md)**
  - Track parallax across depths, refine the camera solution and define a measured ground plane for CG inserts.
  - `motion tracking` · `Movie Clip Editor` · `camera solve` · `parallax`
- **[Color Balance tonal wheels, ASC-CDL and white point](./compositor-color-balance/SKILL.md)**
  - Choose a correction model and limit its influence with a grayscale factor.
  - `Color Balance` · `Lift Gamma Gain` · `ASC-CDL` · `White Point`
- **[Cryptomatte passes, ID picking and masked grading](./cryptomatte-selective-grade/SKILL.md)**
  - Select multiple object or material IDs and route fractional coverage to a compositor factor.
  - `Cryptomatte` · `Compositor` · `render passes` · `mask` · `grading`
- **[Compositor Glare threshold, spread and isolated outputs](./compositor-glare/SKILL.md)**
  - Separate highlight extraction from glare intensity and choose between Bloom, Fog Glow and Streaks.
  - `Glare` · `Bloom` · `Fog Glow` · `Streaks`
- **[File Output slots, multilayer EXR and compositor outputs](./compositor-file-output/SKILL.md)**
  - Write intermediate passes independently of the main render and map 4.5 output slots to 5.0 image inputs.
  - `File Output` · `OpenEXR MultiLayer` · `Composite` · `Group Output`
- **[Video Sequencer proxies, Speed Control and strip duration](./sequencer-proxy-retime/SKILL.md)**
  - Set preview resolution and calculate source coverage for a speed multiplier.
  - `Video Sequencer` · `proxy` · `Speed Control` · `slow motion` · `VSE`
- **[Asset Browser catalogs, packed resources and import methods](./asset-library-packaging/SKILL.md)**
  - Map catalog IDs to paths and choose how linked, appended and reused data respond to source edits.
  - `Asset Browser` · `catalogs` · `Pack Resources` · `Link` · `Append`
- **[Library Overrides, local edits and hierarchy resync](./library-overrides/SKILL.md)**
  - Override linked properties selectively and distinguish resetting local changes from resyncing source relationships.
  - `Link` · `Library Override` · `Resync` · `Collections`
- **[glTF axis conversion, PBR textures and morph export](./gltf-export-pbr/SKILL.md)**
  - Choose GLB or separate files, preserve metallic-roughness channels and export compatible animation data.
  - `glTF 2.0` · `GLB` · `Shape Keys` · `PBR` · `+Y Up`
- **[FBX unit scaling, axis conversion and armature baking](./fbx-scale-animation/SKILL.md)**
  - Coordinate scene units with receiver axes, deform-bone filtering and animation sampling.
  - `FBX` · `Apply Unit` · `Forward` · `Armature` · `Baked Animation`
- **[USD stage units, up axis and asset references](./usd-stage-units/SKILL.md)**
  - Map metersPerUnit and upAxis to scene transforms while preserving the root hierarchy and texture references.
  - `USD` · `metersPerUnit` · `upAxis` · `Root Prim` · `USDZ`
