# Unity Editor Skills Index (English)

Unity 6 Editor reference for scene authoring, rendering, animation, UI, simulation, profiling and builds.

## Scene

- **[Scene focus, orbit and Flythrough](./scene-navigation/SKILL.md)**
  - Set the orbit center, follow a moving selection and change flight speed without moving a scene Camera.
  - `Scene View` · `Flythrough` · `Frame Selected`
- **[Tool Settings, pivot position and handle axes](./transform-overlays/SKILL.md)**
  - Separate the center of a group rotation from the orientation of its handles.
  - `Overlays` · `Pivot` · `Center` · `Local` · `Global`
- **[Vertex and collider surface snapping](./vertex-surface-snap/SKILL.md)**
  - Choose a temporary mesh vertex as the grab point or project the handle onto a collider.
  - `Move` · `Vertex Snapping` · `Surface Snapping`
- **[Absolute grid alignment and incremental transforms](./grid-increments/SKILL.md)**
  - Keep an initial offset during stepped moves or remove it on selected world axes.
  - `Grid and Snap` · `Global` · `Align Selected`
- **[Search providers, filters and saved queries](./search-providers/SKILL.md)**
  - Scope a query to loaded scenes, project assets or Editor menu commands and reuse the expression.
  - `Search All` · `Hierarchy` · `Project` · `Queries`
- **[Scene Visibility, isolation and picking locks](./visibility-picking/SKILL.md)**
  - Hide branches, protect visible geometry from clicks and select through overlapping meshes.
  - `Hierarchy` · `Scene Visibility` · `Scene Picking` · `Isolation`
- **[Selection recall, Inspector lock and Debug mode](./inspector-selection/SKILL.md)**
  - Retain earlier selections for comparison and inspect serialized fields hidden by the normal Inspector.
  - `Inspector` · `Selection History` · `Properties` · `Debug`
- **[Inspector expressions and multi-selection ramps](./inspector-expressions/SKILL.md)**
  - Offset mixed values, distribute coordinates evenly or generate per-object variation in numeric fields.
  - `Inspector` · `Numeric Fields` · `Multi-edit` · `Linear Ramp`
- **[Additive scenes, active scene and shared bakes](./multi-scene/SKILL.md)**
  - Choose the destination for new roots, save individual scenes and distinguish unloading from removal.
  - `Multi-Scene Editing` · `Set Active Scene` · `Lighting`
- **[Play Mode domain and scene reload settings](./play-mode-reload/SKILL.md)**
  - Compare startup latency with state isolation when entering Play Mode repeatedly.
  - `Enter Play Mode` · `Domain Reload` · `Scene Reload` · `Editor`

## Assets

- **[Prefab Mode in isolation and in context](./prefab-mode/SKILL.md)**
  - Compare the asset with its surroundings and preview instance differences while editing the source.
  - `Prefab Mode` · `Context` · `Auto Save`
- **[Apply and revert Prefab instance overrides](./prefab-overrides/SKILL.md)**
  - Trace a changed field to its target asset and choose property, component or whole-instance scope.
  - `Prefab` · `Overrides` · `Apply All` · `Revert`
- **[Prefab Variants and nested asset ownership](./variants-nesting/SKILL.md)**
  - Distinguish inherited properties from child asset links and route overrides to the correct level.
  - `Prefab Variant` · `Nested Prefab` · `Base`
- **[Unpack depth for nested Prefabs and Variants](./prefab-unpack/SKILL.md)**
  - Detach an outer instance, expose a variant's base link or remove every nested Prefab connection.
  - `Prefab` · `Unpack` · `Unpack Completely` · `Variant`
- **[Preset exclusions and filtered importer defaults](./import-presets/SKILL.md)**
  - Capture selected importer settings and layer general and path-specific defaults in application order.
  - `Presets` · `Preset Manager` · `Filter` · `Importer`
- **[FBX scale, rig type and Avatar source](./model-rig-import/SKILL.md)**
  - Resolve source units and root selection before sharing animation between imported models.
  - `Model Importer` · `Rig` · `Generic` · `Humanoid`
- **[FBX material remaps and lightmap UV charts](./model-materials-uv/SKILL.md)**
  - Separate embedded resources from the model and generate padded, non-overlapping bake coordinates.
  - `FBX` · `Extract Materials` · `Lightmap UVs` · `Pack Margin`
- **[Texture color space, alpha and mip filtering](./texture-color-mips/SKILL.md)**
  - Preserve linear mask values, reduce edge fringes and control sampling at a distance.
  - `Texture Importer` · `sRGB` · `Mipmaps` · `Alpha`
- **[Texture overrides, ASTC blocks, BC7 and Crunch](./texture-platforms/SKILL.md)**
  - Compare GPU block budgets against download compression and select platform-specific sizes.
  - `Texture Importer` · `Compression` · `ASTC` · `BC7` · `Crunch`
- **[Sprite Editor borders and nine-slice resizing](./sprite-nine-slice/SKILL.md)**
  - Preserve corners while stretching or tiling edge and center regions.
  - `Sprite Editor` · `9-slice` · `Sprite Renderer` · `Sliced`
- **[Addressables groups, bundle packing and profiles](./addressables-groups/SKILL.md)**
  - Control which assets travel together and resolve local or remote build and load paths.
  - `Addressables` · `Groups` · `Profiles` · `Bundle Mode`
- **[Package Manager registries, Git and local sources](./package-sources/SKILL.md)**
  - Resolve packages by namespace, pin a Git revision or reference a local package manifest.
  - `Package Manager` · `Unity Registry` · `Git` · `Scoped Registries`

## URP & FX

- **[URP Asset, Renderer List and camera overrides](./urp-renderer-assets/SKILL.md)**
  - Trace the active pipeline from project defaults to the renderer used by one camera.
  - `URP Asset` · `Universal Renderer` · `Graphics` · `Quality`
- **[Render Objects pass filters and depth overrides](./render-objects/SKILL.md)**
  - Schedule a filtered draw, retain source properties selectively and test pixels against existing depth.
  - `URP` · `Render Objects` · `Renderer Feature` · `Depth Test`
- **[Decal Renderer Feature and projector bounds](./decal-projection/SKILL.md)**
  - Control where a decal lands and separate projector dimensions from texture cropping.
  - `URP` · `Decal Projector` · `DBuffer` · `UV`
- **[SSAO inputs, radius and sample cost](./ssao/SKILL.md)**
  - Choose normal inputs and trade contact detail against resolution, samples and blur cost.
  - `URP` · `SSAO` · `Depth Normals` · `Downsample`
- **[Global and Local Volume blending in URP](./volume-blending/SKILL.md)**
  - Resolve post-processing overrides by camera mask, distance, weight and priority.
  - `Volume Profile` · `Blend Distance` · `Weight` · `Priority`
- **[Base and Overlay camera stacks and depth](./camera-stacking/SKILL.md)**
  - Order camera output, partition visible layers and decide whether overlays inherit depth.
  - `URP` · `Camera Stack` · `Culling Mask` · `Clear Depth`
- **[Shader Graph Blackboard properties and Sub Graphs](./shader-properties/SKILL.md)**
  - Expose material inputs and turn repeating node chains into typed, reusable ports.
  - `Shader Graph` · `Blackboard` · `Sub Graph` · `Exposed`
- **[Shader Graph transparency, clipping and depth writes](./shader-surface/SKILL.md)**
  - Separate fragment rejection from blending and control how surviving pixels affect later draws.
  - `URP` · `Alpha Clipping` · `Transparent` · `Depth Write`
- **[Material Variant inheritance and property locks](./material-variants/SKILL.md)**
  - Propagate shared material values while protecting selected properties throughout a variant hierarchy.
  - `Material Variant` · `Parent` · `Lock in children`
- **[Particle emission, lifetime curves and Sub Emitters](./particle-modules/SKILL.md)**
  - Budget live particles, shape size over normalized age and chain event-driven bursts.
  - `Particle System` · `Emission` · `Curves` · `Sub Emitters`
- **[Visual Effect Graph contexts, capacity and bounds](./vfx-contexts/SKILL.md)**
  - Follow particle data through GPU contexts and diagnose clipping caused by undersized bounds.
  - `VFX Graph` · `Spawn` · `Initialize` · `Update` · `Output`

## Lighting

- **[Light Explorer and Mixed Lighting modes](./light-modes/SKILL.md)**
  - Compare direct light, indirect bounces and static shadows across bake modes.
  - `Light Explorer` · `Mixed` · `Baked Indirect` · `Shadowmask` · `Subtractive`
- **[Progressive GPU baking and texel density](./progressive-lightmaps/SKILL.md)**
  - Allocate lightmap area per renderer and distinguish atlas pressure from sampling noise.
  - `Lighting Settings` · `Progressive GPU` · `Lightmap Resolution` · `Texels`
- **[Lightmap samples, filtering and exposure preview](./lightmap-filtering/SKILL.md)**
  - Identify direct, indirect and ambient occlusion noise before smoothing baked detail.
  - `Lightmaps` · `Filtering` · `Denoiser` · `Exposure`
- **[Adaptive Probe Volumes, spacing and Baking Sets](./adaptive-probe-volumes/SKILL.md)**
  - Place adaptive irradiance samples, tune dense and sparse regions and bake multiple scenes together.
  - `URP` · `APV` · `Probe Spacing` · `Baking Set`
- **[Light Probe Group placement and interpolation](./light-probe-groups/SKILL.md)**
  - Enclose moving receivers in a three-dimensional probe hull and stabilize the sampling point.
  - `Light Probe Group` · `Blend Probes` · `Anchor Override`
- **[Reflection Probe capture, influence and box projection](./reflection-probes/SKILL.md)**
  - Separate the cubemap viewpoint from the influence box and distribute realtime updates.
  - `Reflection Probe` · `Cubemap` · `Box Projection` · `Time Slicing`
- **[URP Rendering Layers and custom shadow masks](./rendering-layers/SKILL.md)**
  - Route lights and decals independently of camera visibility and separate lighting from shadow casting.
  - `Rendering Layers` · `Light Layers` · `Custom Shadow Layers`
- **[Occlusion Culling bake cells and visualization](./occlusion-bake/SKILL.md)**
  - Classify blockers and hidden renderers, preserve small openings and test visibility from a camera cell.
  - `Occlusion Culling` · `Occluder Static` · `Occludee Static` · `Visualization`

## Animation

- **[Animation Dopesheet recording and key timing](./animation-dopesheet/SKILL.md)**
  - Record property changes, move synchronized keys and stretch a range without changing values.
  - `Animation Window` · `Dopesheet` · `Record` · `Preview`
- **[Animation curves, broken tangents and overshoot](./animation-curves/SKILL.md)**
  - Read slope as speed and set independent arrival and departure rates at a key.
  - `Animation` · `Curves` · `Clamped Auto` · `Tangents`
- **[Imported clip ranges, looping and root motion](./clip-root-motion/SKILL.md)**
  - Split imported takes and decide which motion stays in the pose or drives the scene Transform.
  - `FBX` · `Loop Pose` · `Root Transform` · `Apply Root Motion`
- **[Humanoid Avatar mapping and retargeting](./humanoid-retarget/SKILL.md)**
  - Validate each skeleton in a common pose and reuse an Animator Controller across proportions.
  - `Humanoid` · `Avatar` · `Mapping` · `Retargeting`
- **[Animator conditions, Exit Time and interruptions](./animator-transitions/SKILL.md)**
  - Gate transitions by normalized time and control which competing transition can interrupt a blend.
  - `Animator` · `Exit Time` · `Interruption Source` · `Conditions`
- **[Animator sub-state machines, Entry and Exit routes](./sub-state-machines/SKILL.md)**
  - Group state clusters while preserving conditional entry and parent-level exit routes.
  - `Animator` · `Sub-State Machine` · `Entry` · `Exit` · `Any State`
- **[Blend Tree thresholds and 2D motion fields](./blend-trees/SKILL.md)**
  - Place motions along a numeric axis or a two-parameter plane and preview interpolation weights.
  - `Blend Tree` · `1D` · `2D Freeform Directional` · `Cartesian`
- **[Animator layer weights, Avatar Masks and IK Pass](./animator-layers/SKILL.md)**
  - Restrict motion to selected bones and distinguish replacement poses from additive deltas.
  - `Animator Layers` · `Override` · `Additive` · `Avatar Mask` · `IK Pass`

## Cinematics

- **[Timeline bindings, Activation and Control tracks](./timeline-bindings/SKILL.md)**
  - Separate reusable track timing from scene bindings and distinguish activation from nested playback.
  - `Timeline` · `Playable Director` · `Activation Track` · `Control Track`
- **[Timeline track offsets, clip matching and extrapolation](./timeline-offsets/SKILL.md)**
  - Align root trajectories at a cut and determine which animation fills a gap.
  - `Animation Track` · `Track Offsets` · `Match Offsets` · `Extrapolation`
- **[Signal Tracks, emitters and receiver reactions](./timeline-signals/SKILL.md)**
  - Connect a marker to an Inspector event and control delivery across seeks and loops.
  - `Timeline` · `Signal Track` · `Signal Emitter` · `Signal Receiver`
- **[Cinemachine 3 tracking, composition and noise](./cinemachine-tracking/SKILL.md)**
  - Map older virtual camera controls to Cinemachine 3 position, rotation and noise components.
  - `Cinemachine Camera` · `Body` · `Aim` · `Noise` · `Tracking Target`
- **[Cinemachine Brain priority, blends and Timeline shots](./cinemachine-blends/SKILL.md)**
  - Select the live camera by channel and priority or control shot duration explicitly on Timeline.
  - `Cinemachine Brain` · `Priority` · `Custom Blends` · `Timeline`

## UI & Physics

- **[Canvas render modes and screen-size matching](./canvas-scaling/SKILL.md)**
  - Choose screen or world rendering and predict how reference pixels scale on another aspect ratio.
  - `uGUI` · `Canvas` · `Canvas Scaler` · `Match Width Or Height`
- **[Rect Transform anchors, stretch and pivot presets](./rect-anchors/SKILL.md)**
  - Read normalized anchor spans, pixel offsets and modifier-assisted preset changes.
  - `uGUI` · `Rect Transform` · `Anchor Presets` · `Pivot`
- **[Layout Groups, flexible size and Content Size Fitter](./layout-sizing/SKILL.md)**
  - Allocate available space in order and resolve competing drivers on a Rect Transform.
  - `uGUI` · `Layout Group` · `Layout Element` · `Content Size Fitter`
- **[UI Builder hierarchy, UXML and reusable USS classes](./ui-builder-styles/SKILL.md)**
  - Separate document structure from shared styling and diagnose why a selector loses to inline values.
  - `UI Toolkit` · `UI Builder` · `UXML` · `USS`
- **[UI Toolkit flex axes, growth and absolute insets](./ui-flex-layout/SKILL.md)**
  - Distribute spare space along a row or column and take overlays out of normal flow.
  - `UI Builder` · `Flex Grow` · `Align Items` · `Justify Content`
- **[Physics Layer Collision Matrix and collider overrides](./collision-layers/SKILL.md)**
  - Filter 3D contact pairs globally, then inspect per-collider exceptions and trigger behavior.
  - `Physics` · `Layer Collision Matrix` · `Collider` · `Layer Overrides`
- **[Rigidbody interpolation, collision modes and compound shapes](./rigidbody-colliders/SKILL.md)**
  - Choose a motion authority, assemble one rigid body from simple shapes and reduce tunneling.
  - `Rigidbody` · `Compound Collider` · `Interpolation` · `CCD`
- **[Physics Material friction, bounce and combine rules](./physics-materials/SKILL.md)**
  - Predict how two contacting collider materials determine friction and rebound.
  - `Physics Material` · `Friction` · `Bounciness` · `Combine`
- **[Hinge anchors, angular limits and configurable joints](./joint-constraints/SKILL.md)**
  - Align two body frames, limit an angular arc and separate passive constraints from drives.
  - `Hinge Joint` · `Connected Body` · `Limits` · `Configurable Joint`
- **[NavMesh Surface collection and agent clearance](./navmesh-surface/SKILL.md)**
  - Bake traversal clearance from an agent type and constrain the geometry included by each surface.
  - `AI Navigation` · `NavMeshSurface` · `Agent Type` · `Voxel Size`
- **[Navigation area costs, links and obstacle carving](./navmesh-areas/SKILL.md)**
  - Distinguish route preference from prohibition and local avoidance from path replanning.
  - `NavMesh` · `Area Mask` · `NavMesh Link` · `Carve`

## Profile & Build

- **[Profiler targets, Editor overhead and Deep Profile](./profiler-capture/SKILL.md)**
  - Capture representative Player frames and quantify the cost introduced by Editor instrumentation.
  - `Profiler` · `Play Mode` · `EditorLoop` · `Deep Profile` · `Development Build`
- **[CPU Timeline, Hierarchy and allocation call stacks](./cpu-profiler/SKILL.md)**
  - Read parallel samples in time order, then attribute total time, self time and allocations.
  - `CPU Usage` · `Timeline` · `Hierarchy` · `Self ms` · `GC.Alloc`
- **[GPU Usage timing and Rendering module counters](./gpu-rendering/SKILL.md)**
  - Correlate GPU time with geometry and state changes while accounting for graphics API support.
  - `GPU Usage` · `Rendering` · `SetPass Calls` · `Batches`
- **[Frame Debugger stepping and SRP batch breaks](./frame-debugger/SKILL.md)**
  - Find the draw that changes a target and read the reason successive SRP batches split.
  - `Frame Debugger` · `SRP Batcher` · `Draw Calls` · `Shader Keywords`
- **[URP Rendering Debugger views and Game Stats](./rendering-debugger/SKILL.md)**
  - Isolate overdraw, material channels and lighting contributions while tracking frame counters.
  - `Rendering Debugger` · `Stats` · `Overdraw` · `Material Override`
- **[Memory Profiler snapshot comparison and references](./memory-snapshots/SKILL.md)**
  - Compare retained object counts and sizes between equivalent Player states and trace ownership.
  - `Memory Profiler` · `Snapshots` · `Unity Objects` · `References`
- **[Input Action Assets, composite bindings and schemes](./input-actions/SKILL.md)**
  - Organize input by context, combine directional keys and filter bindings by device scheme.
  - `Input System` · `Action Maps` · `Bindings` · `Control Schemes`
- **[Platform quality defaults and Graphics settings](./quality-levels/SKILL.md)**
  - Choose included quality tiers, set platform startup defaults and trace inherited rendering settings.
  - `Project Settings` · `Quality Levels` · `Graphics` · `VSync`
- **[Script Execution Order priorities and event phases](./execution-order/SKILL.md)**
  - Order existing component types within each event phase and recognize the limits of tied priorities.
  - `Project Settings` · `Script Execution Order` · `Default Time`
- **[Unity 6 Build Profiles, scene order and overrides](./build-profiles/SKILL.md)**
  - Separate target configurations, override shared scenes and identify the startup scene for a build.
  - `Build Profiles` · `Scene List` · `Switch Profile` · `Development Build`
- **[Player Settings, IL2CPP and managed stripping](./player-backend/SKILL.md)**
  - Choose a target backend and distinguish linker aggressiveness from native build configuration.
  - `Player Settings` · `IL2CPP` · `Mono` · `Managed Stripping Level`
