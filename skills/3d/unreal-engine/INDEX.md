# Unreal Engine Editor — Skills Index

Unreal Engine 5 Editor reference for world building, mesh and material authoring, lighting, effects, cinematics, animation, visual scripting, profiling and packaging.

虚幻引擎5编辑器功能参考，涵盖世界构建、网格体与材质、光照特效、影视动画、蓝图界面、性能分析与打包。

- **Category**: `3d`
- **Languages**: `en`, `zh-CN`
- **Skills**: 85

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### World

- **[Viewport flight, orbit and camera bookmarks](./en/viewport-navigation/SKILL.md)** — Move between precise framing and long-distance navigation without moving scene actors. `Viewport`, `Camera Speed`, `Bookmarks`
- **[Pilot an actor through the viewport](./en/pilot-actor/SKILL.md)** — Frame through a camera or position a light while looking along its axis. `Pilot Actor`, `Camera View`, `Realtime`
- **[Grid increments, surface alignment and floor snapping](./en/transform-snapping/SKILL.md)** — Control translation, rotation and scale increments independently of surface placement. `Grid Snapping`, `Surface Snapping`, `End`
- **[Temporary pivots and vertex-to-vertex placement](./en/vertex-pivot/SKILL.md)** — Choose the source corner for translation and decide whether its pivot follows later selections. `Pivot Offset`, `Vertex Snapping`, `MMB`
- **[Isolate geometry, lighting and GBuffer channels](./en/viewport-buffers/SKILL.md)** — Locate a shading problem by comparing the same view with different inputs removed. `View Mode`, `Lighting Only`, `Buffer Visualization`
- **[Read optimization view modes](./en/optimization-views/SKILL.md)** — Distinguish overlapping lights, fragment shader work and inefficient triangle coverage. `Shader Complexity`, `Quad Overdraw`, `Light Complexity`
- **[Outliner folders, attachment and locked groups](./en/outliner-groups/SKILL.md)** — Separate organizational folders from parenting and shared editing pivots. `Outliner`, `Group`, `Allow Group Selection`
- **[Reusable Level Instances, packed actors and OFPA](./en/level-instances/SKILL.md)** — Choose the editing boundary for repeated assemblies and the storage boundary for collaborators. `Level Instance`, `Packed Level Actor`, `OFPA`
- **[World Partition regions and streaming sources](./en/partition-streaming/SKILL.md)** — Load cells for editing and configure which cells follow a runtime viewpoint. `World Partition`, `Loading Range`, `Streaming Source`
- **[Editor and Runtime Data Layer states](./en/data-layers/SKILL.md)** — Control membership, editor visibility and runtime activation separately. `Data Layers Outliner`, `Runtime`, `Activated`
- **[World Partition HLOD proxy layers](./en/partition-hlod/SKILL.md)** — Keep distant static geometry visible after its source cells unload. `HLOD Layer`, `Instancing`, `Build HLODs`

### Assets

- **[Filters, collections and dependency size](./en/asset-discovery/SKILL.md)** — Find related assets and trace which dependencies account for the selected asset's footprint. `Content Browser`, `Collections`, `Reference Viewer`, `Size Map`
- **[Repair redirectors and migrate dependencies](./en/redirectors-migrate/SKILL.md)** — Resave references after moves and transfer the selected asset tree between projects. `Redirectors`, `Fix Up Redirectors`, `Migrate`
- **[Interchange pipelines and FBX import options](./en/mesh-import/SKILL.md)** — Control mesh splitting, shading and skeleton reuse at import and reimport. `Interchange`, `FBX`, `Reimport`
- **[USD Stage composition and asset import](./en/usd-stage/SKILL.md)** — Inspect composed prims and choose when to create native Unreal assets. `USD Stage`, `Prim`, `Layers`
- **[Simple collision primitives and convex decomposition](./en/mesh-collision/SKILL.md)** — Fit inexpensive collision around concave static meshes without sealing important openings. `Auto Convex Collision`, `Simple Collision`, `Hull Count`
- **[Static mesh LOD reduction and switch thresholds](./en/mesh-lods/SKILL.md)** — Control how much geometry survives at each projected screen size. `LOD Group`, `Screen Size`, `Percent Triangles`
- **[Repack static lightmap UV charts](./en/lightmap-uv/SKILL.md)** — Set up a unique, padded UV channel for baked static lighting. `Lightmap UVs`, `Build Settings`, `Lightmap Coordinate Index`
- **[Static mesh, skeleton and mesh-specific sockets](./en/mesh-sockets/SKILL.md)** — Choose where attachment transforms are stored and preview their local offsets. `Socket Manager`, `Skeleton Tree`, `Mesh Socket`
- **[Nanite build settings and fallback geometry](./en/nanite-fallback/SKILL.md)** — Budget fallback triangles independently of Nanite's streamed detail. `Nanite`, `Fallback Triangle Percent`, `Preserve Area`
- **[Nanite cluster and overdraw diagnostics](./en/nanite-views/SKILL.md)** — Read Nanite coverage, adaptive detail and overlapping layers in the viewport. `Nanite Visualization`, `Clusters`, `Overdraw`
- **[PolyGroup editing and mesh Booleans](./en/modeling-polygroups/SKILL.md)** — Edit face regions and combine intersecting mesh volumes directly in the level. `Modeling Mode`, `PolyGroup Edit`, `Boolean`
- **[Remeshing, simplification and UV projection](./en/modeling-remesh/SKILL.md)** — Redistribute triangles, reduce a mesh budget and rebuild projected texture coordinates. `Remesh`, `Simplify`, `Project UVs`
- **[Bake pivots, convert meshes and merge actors](./en/mesh-transform/SKILL.md)** — Choose between changing mesh space, changing representation and combining draw geometry. `Edit Pivot`, `Bake Transform`, `Convert`, `Merge Actors`

### Materials

- **[Material graph inputs and packed PBR channels](./en/material-inputs/SKILL.md)** — Route color, linear masks and normals into the Default Lit surface model. `Material Editor`, `Base Color`, `ORM`, `Normal`
- **[Surface blend modes and shading models](./en/material-blending/SKILL.md)** — Choose pixel coverage and lighting response independently in material settings. `Blend Mode`, `Opacity Mask`, `Shading Model`
- **[Material Instance overrides and shader permutations](./en/material-instances/SKILL.md)** — Expose artist controls once and inherit defaults through a parent chain. `Material Instance`, `Scalar Parameter`, `Static Switch`
- **[Drive a Dynamic Material Instance from Blueprint](./en/dynamic-materials/SKILL.md)** — Change a parameter on one mesh slot at runtime while other instances keep their defaults. `Dynamic Material Instance`, `MID`, `Set Vector Parameter Value`
- **[Reusable Material Functions and global collections](./en/material-functions/SKILL.md)** — Share graph logic with function pins and synchronize values across separate materials. `Material Function`, `CollectionParameter`, `MPC`
- **[Layer stacks, blend assets and Substrate slabs](./en/material-layers/SKILL.md)** — Distinguish editable instance stacks from Substrate scattering operators. `Material Layers`, `Material Attributes`, `Substrate`
- **[Material preview, shader statistics and platform costs](./en/material-statistics/SKILL.md)** — Compare shader variants on a specific target and separate compile errors from scene overdraw. `Material Editor`, `Platform Stats`, `Shader Complexity`
- **[Texture color space, compression and mip generation](./en/texture-compression/SKILL.md)** — Preserve linear data and control distant detail through texture build settings. `sRGB`, `BC7`, `DXT5`, `Normalmap`, `Mip Gen Settings`
- **[Streaming Virtual Texture conversion and samplers](./en/virtual-textures/SKILL.md)** — Stream visible texture tiles and keep material sampler types consistent. `Virtual Texture Streaming`, `Virtual Color`, `Convert to Virtual Texture`

### Lighting

- **[Light mobility and baked contributions](./en/light-mobility/SKILL.md)** — Choose which light properties may change during play and which need a lighting build. `Mobility`, `Static`, `Stationary`, `Movable`
- **[Environment Light Mixer and sky capture](./en/environment-mixer/SKILL.md)** — Coordinate directional sunlight, atmosphere, cloud shading and ambient sky updates. `Environment Light Mixer`, `Sky Atmosphere`, `Real Time Capture`
- **[Lumen GI, reflections and tracing backends](./en/lumen-tracing/SKILL.md)** — Balance distance-field cost against triangle accuracy on supported hardware. `Lumen`, `Software Ray Tracing`, `Hardware Ray Tracing`
- **[Diagnose Lumen Scene and Surface Cache gaps](./en/lumen-cache/SKILL.md)** — Identify missing geometry, card coverage gaps and noisy indirect illumination. `Lumen Scene`, `Surface Cache`, `Final Gather Quality`
- **[Virtual Shadow Maps and directional cascades](./en/shadow-maps/SKILL.md)** — Tune cached page reuse or distribute conventional shadow resolution over distance. `Virtual Shadow Maps`, `CSM`, `Shadow Map Method`
- **[Rect Light shape, lighting channels and functions](./en/light-shaping/SKILL.md)** — Control emitter dimensions, receiver selection and projected intensity masks. `Rect Light`, `Lighting Channels`, `Light Function`
- **[Volume blending, rendering overrides and TSR](./en/post-process-volumes/SKILL.md)** — Layer local post effects over global defaults and locate temporal upscaling settings. `Post Process Volume`, `Infinite Extent`, `TSR`
- **[Manual EV100 and automatic exposure metering](./en/exposure/SKILL.md)** — Lock brightness or bound adaptation to measured scene luminance. `Auto Exposure`, `EV100`, `Metering Mode`
- **[Color wheels and the filmic tone curve](./en/color-grading/SKILL.md)** — Separate white balance, tonal corrections and output highlight compression. `Color Grading`, `Film`, `Tone Curve Amount`

### Terrain & FX

- **[Heightmap dimensions and Landscape Z scale](./en/landscape-import/SKILL.md)** — Match terrain samples to component boundaries and physical elevation range. `Landscape`, `Heightmap`, `Section Size`, `Z Scale`
- **[Landscape Edit Layers and sculpt brushes](./en/landscape-sculpt/SKILL.md)** — Keep large relief, erosion and local corrections independently adjustable. `Landscape Sculpt`, `Edit Layers`, `Erosion`
- **[Slope-driven materials and painted Layer Info](./en/landscape-material/SKILL.md)** — Combine procedural slope masks with normalized or independent paint weights. `LandscapeLayerBlend`, `Layer Info`, `WorldAlignedBlend`
- **[Landscape splines and continuous road meshes](./en/landscape-splines/SKILL.md)** — Fit terrain and repeated mesh segments to editable spline control points. `Landscape Splines`, `Reserve for Splines`, `Spline Meshes`
- **[Foliage density, placement filters and distance fade](./en/foliage-placement/SKILL.md)** — Distribute instanced meshes by surface and control their visible distance. `Foliage Mode`, `Align to Normal`, `Cull Distance`
- **[Water Body splines and Landscape carving](./en/water-bodies/SKILL.md)** — Control shore shape, river depth and surface coverage independently. `Water Body`, `Water Zone`, `Affects Landscape`
- **[PCG surface sampling, point transforms and spawning](./en/pcg-graph/SKILL.md)** — Trace how PCG Graph nodes convert bounded landscape data into mesh instances. `PCG Graph`, `Surface Sampler`, `Static Mesh Spawner`
- **[Niagara emitter stacks and particle lifetime](./en/niagara-stack/SKILL.md)** — Place modules in the execution group that owns their timing and attributes. `Niagara System`, `Emitter Update`, `Particle Spawn`, `Renderer`
- **[Niagara user bindings, GPU simulation and bounds](./en/niagara-gpu/SKILL.md)** — Expose instance controls and prevent off-screen culling of visible GPU particles. `Niagara`, `User Parameters`, `GPUCompute Sim`, `Fixed Bounds`

### Animation

- **[IK Rig chains, roots and solver goals](./en/ik-rig/SKILL.md)** — Define functional bone ranges and end-effector targets for reusable motion. `IK Rig`, `Retarget Root`, `IK Goals`
- **[IK Retargeter mapping, pose alignment and export](./en/ik-retarget/SKILL.md)** — Transfer animation between skeletons with different joint counts and reference poses. `IK Retargeter`, `Chain Mapping`, `Retarget Pose`
- **[Control Rig keys, baking and layered tracks](./en/control-rig/SKILL.md)** — Edit controls directly in Sequencer or add corrections over animation playback. `Control Rig`, `Sequencer`, `Backwards Solve`
- **[Animation Blueprint states and transition rules](./en/anim-state-machines/SKILL.md)** — Route animation poses through states and control when they blend. `Animation Blueprint`, `AnimGraph`, `State Machine`
- **[Blend Space sampling and input smoothing](./en/blend-spaces/SKILL.md)** — Interpolate compatible animation clips over one or two measured inputs. `Blend Space`, `Axis Settings`, `Smoothing Time`
- **[Layered Blend per Bone and montage slots](./en/bone-blending/SKILL.md)** — Limit a slot animation to a bone branch while preserving the base pose elsewhere. `Layered Blend per Bone`, `Slot`, `Branch Filter`
- **[Montage sections, playback slots and Notifies](./en/montage-notifies/SKILL.md)** — Arrange reusable animation sections and distinguish instantaneous from timed events. `Anim Montage`, `Sections`, `Anim Notify`, `Notify State`
- **[Level Sequence bindings and actor lifetime](./en/sequence-bindings/SKILL.md)** — Animate existing level actors or let Sequencer manage temporary ones. `Level Sequence`, `Possessable`, `Spawnable`
- **[Master sequences, shots and layered subsequences](./en/sequence-shots/SKILL.md)** — Separate editorial cuts from simultaneous animation or effects timelines. `Shots Track`, `Master Sequence`, `Subsequences`, `Takes`
- **[Camera Cut sections, blends and viewport lock](./en/camera-cuts/SKILL.md)** — Define the active camera over time and preview the cut used by the renderer. `Camera Cuts`, `Can Blend`, `Lock Viewport`
- **[Transform keying, interpolation and tangent handles](./en/sequence-curves/SKILL.md)** — Key selected transform channels and shape acceleration between frames. `Auto Key`, `Curve Editor`, `Tangents`
- **[Filmback, focal length and tracking focus](./en/cine-camera/SKILL.md)** — Match lens framing and focus distance while keeping sensor dimensions explicit. `Cine Camera Actor`, `Filmback`, `Tracking Focus`

### Blueprints

- **[Blueprint component hierarchy and graph execution](./en/blueprint-components/SKILL.md)** — Separate component defaults, construction-time updates and runtime events. `Blueprint Editor`, `Components`, `Construction Script`, `Event Graph`
- **[Blueprint defaults, instance edits and spawn pins](./en/blueprint-variables/SKILL.md)** — Choose where a variable receives its initial value and how it is overridden. `Instance Editable`, `Expose on Spawn`, `Class Defaults`
- **[Blueprint functions, macros and collapsed graphs](./en/blueprint-functions/SKILL.md)** — Choose a callable function, an expanded macro or a local nested graph. `Blueprint Function`, `Macro`, `Pure`, `Collapse Nodes`
- **[Blueprint Interface signatures and message targets](./en/blueprint-interfaces/SKILL.md)** — Send a typed request to different Blueprint classes through a shared interface. `Blueprint Interface`, `Implemented Interfaces`, `Message`
- **[Event Dispatcher binding and listener lifetime](./en/event-dispatchers/SKILL.md)** — Broadcast state changes from one object to its currently subscribed listeners. `Event Dispatcher`, `Bind Event`, `Unbind Event`
- **[Blueprint breakpoints, watches and execution traces](./en/blueprint-debug/SKILL.md)** — Pause on an executable node and inspect values for the correct live instance. `Breakpoint`, `Blueprint Debugger`, `Watch Values`
- **[Enhanced Input actions, contexts and trigger states](./en/enhanced-input/SKILL.md)** — Map device controls to typed Blueprint events and switch active mappings per local player. `Enhanced Input`, `Input Action`, `Mapping Context`
- **[Canvas anchors, alignment and Z order](./en/umg-anchors/SKILL.md)** — Position widgets relative to their parent and control how slots stretch. `Widget Blueprint`, `Canvas Panel`, `Anchors`, `Alignment`
- **[UMG flow panels, grids and size constraints](./en/umg-layout/SKILL.md)** — Allocate available space through parent slots and single-child wrappers. `Horizontal Box`, `Vertical Box`, `Overlay`, `Grid Panel`, `Size Box`
- **[Widget creation, input modes and focus return](./en/widget-input/SKILL.md)** — Display a Widget Blueprint, route keyboard input and restore gameplay control on close. `Create Widget`, `Add to Viewport`, `Set Input Mode`, `Remove from Parent`
- **[Widget animation tracks and playback](./en/widget-animation/SKILL.md)** — Animate visual properties without changing the underlying panel layout. `UMG`, `Widget Animation`, `Play Animation`
- **[DPI scaling curves and Common UI styles](./en/ui-scaling/SKILL.md)** — Scale the viewport layout globally and share style definitions across controls. `DPI Scaling`, `Common UI`, `CommonButtonStyle`

### Output

- **[Movie Render Queue jobs, presets and output paths](./en/render-queue/SKILL.md)** — Queue Level Sequences with repeatable settings and distinct frame filenames. `Movie Render Queue`, `Output`, `Console Variables`
- **[MRQ spatial samples, temporal slices and warm-up](./en/render-sampling/SKILL.md)** — Balance antialiasing, motion blur and the simulation history required by the first frame. `MRQ`, `Temporal Sample Count`, `Engine Warm Up Count`
- **[MRQ linear EXR, OCIO and Cryptomatte passes](./en/render-passes/SKILL.md)** — Export scene-linear color and separable object IDs for compositing. `EXR`, `OCIO`, `ACEScg`, `Cryptomatte`
- **[Frame budgets, thread times and rendering counters](./en/frame-stats/SKILL.md)** — Identify the limiting thread or GPU before drilling into individual passes. `stat unit`, `stat fps`, `stat gpu`, `stat rhi`, `stat scenerendering`
- **[GPU Visualizer and UE 5.6 GPU profiling](./en/gpu-profile/SKILL.md)** — Capture a single GPU frame and interpret hierarchical or asynchronous pass timing. `GPU Visualizer`, `ProfileGPU`, `GPU Profiler 2.0`
- **[Capture an Unreal Insights trace and inspect timers](./en/insights-trace/SKILL.md)** — Record a short play interval and attribute a frame spike to nested events. `Unreal Insights`, `Trace Store`, `Timing Insights`
- **[Scene statistics and cooked asset audits](./en/scene-statistics/SKILL.md)** — Distinguish loaded scene resources, lighting build cost and packaged asset size. `Statistics`, `Texture Stats`, `Primitive Stats`, `Lighting Build Info`, `Asset Audit`
- **[Startup maps, GameMode defaults and level overrides](./en/project-maps/SKILL.md)** — Resolve differences between editor startup, Play In Editor and packaged startup. `Maps & Modes`, `Game Default Map`, `GameMode Override`
- **[Rendering defaults and scalability groups](./en/render-scalability/SKILL.md)** — Separate project rendering features from preview quality and runtime resolution. `Engine Scalability Settings`, `Screen Percentage`, `Rendering Defaults`
- **[Cook content, package builds and choose containers](./en/platform-packaging/SKILL.md)** — Prepare platform-specific content and assemble Development or Shipping output. `Platforms`, `Cook Content`, `Shipping`, `Pak`, `IoStore`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 世界

- **[视口飞行、环绕与摄像机书签](./zh-CN/viewport-navigation/SKILL.md)** — 在精确构图与远距离导航之间切换，保持场景Actor的位置不变。 `世界`, `Viewport`, `Camera Speed`, `Bookmarks`
- **[通过视口操控Actor](./zh-CN/pilot-actor/SKILL.md)** — 透过摄像机构图，或沿光源朝向调整其位置。 `世界`, `Pilot Actor`, `Camera View`, `Realtime`
- **[网格步长、表面对齐与落地](./zh-CN/transform-snapping/SKILL.md)** — 分别设置平移、旋转、缩放步长，并控制沿表面的摆放方式。 `世界`, `Grid Snapping`, `Surface Snapping`, `End`
- **[临时枢轴点与顶点对顶点摆放](./zh-CN/vertex-pivot/SKILL.md)** — 指定平移的起始角点，决定重新选择后是否保留该枢轴点。 `世界`, `Pivot Offset`, `Vertex Snapping`, `MMB`
- **[分离几何体、光照与GBuffer通道](./zh-CN/viewport-buffers/SKILL.md)** — 在同一视角下逐项排除输入，定位着色问题。 `世界`, `View Mode`, `Lighting Only`, `Buffer Visualization`
- **[解读优化视图模式](./zh-CN/optimization-views/SKILL.md)** — 区分光源重叠、像素着色开销与三角形覆盖效率。 `世界`, `Shader Complexity`, `Quad Overdraw`, `Light Complexity`
- **[大纲视图文件夹、附加与组锁定](./zh-CN/outliner-groups/SKILL.md)** — 区分目录整理、父子变换关系与共用编辑枢轴点。 `世界`, `Outliner`, `Group`, `Allow Group Selection`
- **[关卡实例、打包型关卡Actor与OFPA](./zh-CN/level-instances/SKILL.md)** — 为重复组合选择编辑范围，并控制多人协作时的文件粒度。 `世界`, `Level Instance`, `Packed Level Actor`, `OFPA`
- **[World Partition 区域与流送源](./zh-CN/partition-streaming/SKILL.md)** — 加载待编辑单元，并设置运行时随视点流送的范围。 `世界`, `World Partition`, `Loading Range`, `Streaming Source`
- **[编辑器与运行时数据层状态](./zh-CN/data-layers/SKILL.md)** — 分别控制成员归属、编辑器可见性和运行时激活状态。 `世界`, `Data Layers Outliner`, `Runtime`, `Activated`
- **[世界分区HLOD代理层](./zh-CN/partition-hlod/SKILL.md)** — 源单元卸载后，继续显示远处静态几何体的代理。 `世界`, `HLOD Layer`, `Instancing`, `Build HLODs`

### 资产

- **[筛选器、集合与依赖大小](./zh-CN/asset-discovery/SKILL.md)** — 聚合同类资产，追踪选定资产的空间占用来自哪些依赖。 `资产`, `Content Browser`, `Collections`, `Reference Viewer`, `Size Map`
- **[修复重定向器与迁移依赖](./zh-CN/redirectors-migrate/SKILL.md)** — 移动资产后更新引用，并将选定的资产及其依赖转入另一项目。 `资产`, `Redirectors`, `Fix Up Redirectors`, `Migrate`
- **[Interchange管线与FBX导入选项](./zh-CN/mesh-import/SKILL.md)** — 导入和重新导入时控制网格拆分、着色与骨架复用。 `资产`, `Interchange`, `FBX`, `Reimport`
- **[USD舞台合成与资产导入](./zh-CN/usd-stage/SKILL.md)** — 检查合成后的图元，决定何时生成虚幻资产。 `资产`, `USD Stage`, `Prim`, `Layers`
- **[简单碰撞体与自动凸包分解](./zh-CN/mesh-collision/SKILL.md)** — 用低开销碰撞体贴合凹形静态网格体，同时保留重要开口。 `资产`, `Auto Convex Collision`, `Simple Collision`, `Hull Count`
- **[静态网格体LOD减面与切换阈值](./zh-CN/mesh-lods/SKILL.md)** — 根据屏幕投影尺寸控制每一级保留的几何量。 `资产`, `LOD Group`, `Screen Size`, `Percent Triangles`
- **[重新打包静态光照贴图UV](./zh-CN/lightmap-uv/SKILL.md)** — 为烘焙静态光照建立独占且留有间距的UV通道。 `资产`, `Lightmap UVs`, `Build Settings`, `Lightmap Coordinate Index`
- **[静态网格体、骨架与网格体专属插槽](./zh-CN/mesh-sockets/SKILL.md)** — 选择附加变换的保存位置，并预览局部偏移。 `资产`, `Socket Manager`, `Skeleton Tree`, `Mesh Socket`
- **[Nanite构建设置与回退几何体](./zh-CN/nanite-fallback/SKILL.md)** — 单独设置回退三角形预算，保留Nanite流送细节。 `资产`, `Nanite`, `Fallback Triangle Percent`, `Preserve Area`
- **[Nanite簇与过度绘制诊断](./zh-CN/nanite-views/SKILL.md)** — 在视口中识别Nanite覆盖范围、自适应细节与重叠层。 `资产`, `Nanite Visualization`, `Clusters`, `Overdraw`
- **[多边形组编辑与网格体布尔运算](./zh-CN/modeling-polygroups/SKILL.md)** — 在关卡中编辑面区域并组合相交网格体。 `资产`, `Modeling Mode`, `PolyGroup Edit`, `Boolean`
- **[重新网格化、简化与UV投射](./zh-CN/modeling-remesh/SKILL.md)** — 重新分布三角面、控制面数预算并重建投射纹理坐标。 `资产`, `Remesh`, `Simplify`, `Project UVs`
- **[烘焙枢轴点、转换网格体与合并Actor](./zh-CN/mesh-transform/SKILL.md)** — 区分网格体空间调整、表示形式转换与绘制几何体合并。 `资产`, `Edit Pivot`, `Bake Transform`, `Convert`, `Merge Actors`

### 材质

- **[材质图表输入与PBR通道打包](./zh-CN/material-inputs/SKILL.md)** — 将颜色、线性遮罩与法线接入默认光照表面。 `材质`, `Material Editor`, `Base Color`, `ORM`, `Normal`
- **[表面混合模式与着色模型](./zh-CN/material-blending/SKILL.md)** — 在材质设置中分别选择像素覆盖方式与光照响应。 `材质`, `Blend Mode`, `Opacity Mask`, `Shading Model`
- **[材质实例覆盖与着色器排列](./zh-CN/material-instances/SKILL.md)** — 在母材质中开放控件，让多级实例继承默认值。 `材质`, `Material Instance`, `Scalar Parameter`, `Static Switch`
- **[用蓝图驱动动态材质实例](./zh-CN/dynamic-materials/SKILL.md)** — 运行时改变一个网格体插槽的参数，让其他实例保留默认值。 `材质`, `Dynamic Material Instance`, `MID`, `Set Vector Parameter Value`
- **[复用材质函数与全局参数集合](./zh-CN/material-functions/SKILL.md)** — 通过函数引脚复用图表逻辑，用集合跨材质同步数值。 `材质`, `Material Function`, `CollectionParameter`, `MPC`
- **[材质图层堆栈、混合资产与Substrate板层](./zh-CN/material-layers/SKILL.md)** — 区分可在实例中编辑的图层堆栈与Substrate散射运算。 `材质`, `Material Layers`, `Material Attributes`, `Substrate`
- **[材质预览、着色器统计与平台开销](./zh-CN/material-statistics/SKILL.md)** — 在指定目标上比较着色器变体，区分编译错误与场景过度绘制。 `材质`, `Material Editor`, `Platform Stats`, `Shader Complexity`
- **[纹理色彩空间、压缩与Mip生成](./zh-CN/texture-compression/SKILL.md)** — 保留线性数据，通过纹理构建设置控制远处细节。 `材质`, `sRGB`, `BC7`, `DXT5`, `Normalmap`
- **[流送虚拟纹理转换与采样器](./zh-CN/virtual-textures/SKILL.md)** — 按可见区域流送纹理图块，保持材质采样器类型一致。 `材质`, `Virtual Texture Streaming`, `Virtual Color`, `Convert to Virtual Texture`

### 光照

- **[光源移动性与烘焙贡献](./zh-CN/light-mobility/SKILL.md)** — 确定运行时可变的光源属性及需要重新构建的光照。 `光照`, `Mobility`, `Static`, `Stationary`, `Movable`
- **[环境光源混合器与天空捕获](./zh-CN/environment-mixer/SKILL.md)** — 统一调节定向日光、大气、云层着色与天空环境光更新。 `光照`, `Environment Light Mixer`, `Sky Atmosphere`, `Real Time Capture`
- **[Lumen全局光照、反射与追踪后端](./zh-CN/lumen-tracing/SKILL.md)** — 在支持的平台上权衡距离场开销与三角形追踪精度。 `光照`, `Lumen`, `Software Ray Tracing`, `Hardware Ray Tracing`
- **[诊断Lumen场景与表面缓存缺口](./zh-CN/lumen-cache/SKILL.md)** — 区分几何体缺失、卡片覆盖不足和间接光噪点。 `光照`, `Lumen Scene`, `Surface Cache`, `Final Gather Quality`
- **[虚拟阴影贴图与定向光级联](./zh-CN/shadow-maps/SKILL.md)** — 调节缓存页复用，或按距离分配传统阴影分辨率。 `光照`, `Virtual Shadow Maps`, `CSM`, `Shadow Map Method`
- **[矩形光源形状、光照通道与光源函数](./zh-CN/light-shaping/SKILL.md)** — 控制发光面尺寸、受光对象与投射强度遮罩。 `光照`, `Rect Light`, `Lighting Channels`, `Light Function`
- **[后期处理体积混合、渲染覆盖与TSR](./zh-CN/post-process-volumes/SKILL.md)** — 在全局默认值上叠加局部后期效果，并定位时间上采样设置。 `光照`, `Post Process Volume`, `Infinite Extent`, `TSR`
- **[手动EV100与自动曝光测光](./zh-CN/exposure/SKILL.md)** — 锁定亮度或限制场景亮度驱动的自动适应范围。 `光照`, `Auto Exposure`, `EV100`, `Metering Mode`
- **[颜色分级色轮与胶片色调曲线](./zh-CN/color-grading/SKILL.md)** — 分别控制白平衡、分区调色与输出高光压缩。 `光照`, `Color Grading`, `Film`, `Tone Curve Amount`

### 地形特效

- **[高度图尺寸与地形Z缩放](./zh-CN/landscape-import/SKILL.md)** — 让地形采样匹配组件边界和实际高程范围。 `地形`, `Landscape`, `Heightmap`, `Section Size`, `Z Scale`
- **[地形编辑层与雕刻笔刷](./zh-CN/landscape-sculpt/SKILL.md)** — 分开调节整体起伏、侵蚀与局部修整。 `地形`, `Landscape Sculpt`, `Edit Layers`, `Erosion`
- **[坡度自动混合与绘制图层信息](./zh-CN/landscape-material/SKILL.md)** — 把程序化坡度遮罩与归一化或独立绘制权重结合。 `地形`, `LandscapeLayerBlend`, `Layer Info`, `WorldAlignedBlend`
- **[地形样条与连续道路网格体](./zh-CN/landscape-splines/SKILL.md)** — 让地形与重复网格段跟随可编辑样条控制点。 `地形`, `Landscape Splines`, `Reserve for Splines`, `Spline Meshes`
- **[植被密度、放置筛选与距离淡出](./zh-CN/foliage-placement/SKILL.md)** — 按表面分布实例化网格体并控制显示距离。 `地形`, `Foliage Mode`, `Align to Normal`, `Cull Distance`
- **[水体样条与地形切割](./zh-CN/water-bodies/SKILL.md)** — 分别控制岸线形状、河流深度与水面覆盖范围。 `地形`, `Water Body`, `Water Zone`, `Affects Landscape`
- **[PCG表面采样、点变换与生成](./zh-CN/pcg-graph/SKILL.md)** — 追踪PCG图表如何把限定范围的地形数据转为网格体实例。 `地形`, `PCG Graph`, `Surface Sampler`, `Static Mesh Spawner`
- **[Niagara发射器堆栈与粒子生命周期](./zh-CN/niagara-stack/SKILL.md)** — 按运行时机和属性归属选择模块所在的执行组。 `地形`, `Niagara System`, `Emitter Update`, `Particle Spawn`, `Renderer`
- **[Niagara用户参数、GPU模拟与固定边界](./zh-CN/niagara-gpu/SKILL.md)** — 开放实例参数，避免GPU粒子仍可见时系统被剔除。 `地形`, `Niagara`, `User Parameters`, `GPUCompute Sim`, `Fixed Bounds`

### 影视动画

- **[IK Rig链、重定向根骨骼与目标](./zh-CN/ik-rig/SKILL.md)** — 划分功能骨骼链并设置末端目标以复用动作。 `动画`, `IK Rig`, `Retarget Root`, `IK Goals`
- **[IK重定向器映射、姿势对齐与导出](./zh-CN/ik-retarget/SKILL.md)** — 在关节数量与参考姿势不同的骨架间传递动画。 `动画`, `IK Retargeter`, `Chain Mapping`, `Retarget Pose`
- **[Control Rig打帧、烘焙与分层轨道](./zh-CN/control-rig/SKILL.md)** — 在Sequencer直接编辑控制点，或在已有动画上叠加修正。 `动画`, `Control Rig`, `Sequencer`, `Backwards Solve`
- **[动画蓝图状态与转换规则](./zh-CN/anim-state-machines/SKILL.md)** — 按状态切换动画姿势，控制开始混合的条件。 `动画`, `Animation Blueprint`, `AnimGraph`, `State Machine`
- **[混合空间采样与输入平滑](./zh-CN/blend-spaces/SKILL.md)** — 根据一个或两个连续输入在兼容动画间插值。 `动画`, `Blend Space`, `Axis Settings`, `Smoothing Time`
- **[按骨骼分层混合与蒙太奇插槽](./zh-CN/bone-blending/SKILL.md)** — 将插槽动画限制在骨骼分支内，其他区域保留基础姿势。 `动画`, `Layered Blend per Bone`, `Slot`, `Branch Filter`
- **[蒙太奇分段、播放插槽与动画通知](./zh-CN/montage-notifies/SKILL.md)** — 组织可复用动画分段，区分瞬时事件与持续事件。 `动画`, `Anim Montage`, `Sections`, `Anim Notify`, `Notify State`
- **[关卡序列绑定与Actor生命周期](./zh-CN/sequence-bindings/SKILL.md)** — 为已有Actor制作动画，或让Sequencer管理临时Actor。 `影视`, `Level Sequence`, `Possessable`, `Spawnable`
- **[主序列、镜头与子序列分层](./zh-CN/sequence-shots/SKILL.md)** — 把镜头剪辑与同时播放的动画或特效时间轴分开。 `影视`, `Shots Track`, `Master Sequence`, `Subsequences`, `Takes`
- **[摄像机镜头切换、混合与视口锁定](./zh-CN/camera-cuts/SKILL.md)** — 按时间指定活动摄像机，预览渲染时使用的剪辑。 `影视`, `Camera Cuts`, `Can Blend`, `Lock Viewport`
- **[变换打帧、插值与切线手柄](./zh-CN/sequence-curves/SKILL.md)** — 为指定变换通道打帧并控制帧间加速度。 `影视`, `Auto Key`, `Curve Editor`, `Tangents`
- **[胶片背板、焦距与跟踪对焦](./zh-CN/cine-camera/SKILL.md)** — 明确传感器尺寸，匹配镜头构图与对焦距离。 `影视`, `Cine Camera Actor`, `Filmback`, `Tracking Focus`

### 蓝图界面

- **[蓝图组件层级与图表执行时机](./zh-CN/blueprint-components/SKILL.md)** — 区分组件默认值、构造时更新与运行时事件。 `蓝图界面`, `Blueprint Editor`, `Components`, `Construction Script`, `Event Graph`
- **[蓝图默认值、实例编辑与生成引脚](./zh-CN/blueprint-variables/SKILL.md)** — 选择变量的初值来源与覆盖方式。 `蓝图界面`, `Instance Editable`, `Expose on Spawn`, `Class Defaults`
- **[蓝图函数、宏与折叠图表](./zh-CN/blueprint-functions/SKILL.md)** — 选择可调用的函数、展开的宏或局部嵌套图表。 `蓝图界面`, `Blueprint Function`, `Macro`, `Pure`, `Collapse Nodes`
- **[蓝图接口签名与消息目标](./zh-CN/blueprint-interfaces/SKILL.md)** — 通过共享接口向不同蓝图类发送类型明确的请求。 `蓝图界面`, `Blueprint Interface`, `Implemented Interfaces`, `Message`
- **[事件分发器绑定与监听生命周期](./zh-CN/event-dispatchers/SKILL.md)** — 从单个对象向当前已绑定的监听者广播状态变化。 `蓝图界面`, `Event Dispatcher`, `Bind Event`, `Unbind Event`
- **[蓝图断点、观察值与执行追踪](./zh-CN/blueprint-debug/SKILL.md)** — 在可执行节点暂停，检查指定运行实例的值。 `蓝图界面`, `Breakpoint`, `Blueprint Debugger`, `Watch Values`
- **[增强输入动作、映射上下文与触发状态](./zh-CN/enhanced-input/SKILL.md)** — 将设备按键映射到带类型的蓝图事件，按本地玩家切换映射。 `蓝图界面`, `Enhanced Input`, `Input Action`, `Mapping Context`
- **[画布锚点、对齐与Z顺序](./zh-CN/umg-anchors/SKILL.md)** — 相对父控件定位子控件，控制插槽拉伸方式。 `蓝图界面`, `Widget Blueprint`, `Canvas Panel`, `Anchors`, `Alignment`
- **[UMG流式面板、网格与尺寸约束](./zh-CN/umg-layout/SKILL.md)** — 通过父级插槽与单子项容器分配可用空间。 `蓝图界面`, `Horizontal Box`, `Vertical Box`, `Overlay`, `Grid Panel`
- **[控件创建、输入模式与焦点恢复](./zh-CN/widget-input/SKILL.md)** — 显示控件蓝图，分配键盘输入，并在关闭时恢复游戏控制。 `蓝图界面`, `Create Widget`, `Add to Viewport`, `Set Input Mode`, `Remove from Parent`
- **[控件动画轨道与播放](./zh-CN/widget-animation/SKILL.md)** — 为视觉属性制作动画，同时保持面板布局。 `蓝图界面`, `UMG`, `Widget Animation`, `Play Animation`
- **[DPI缩放曲线与Common UI样式](./zh-CN/ui-scaling/SKILL.md)** — 全局缩放视口布局并在控件间复用样式定义。 `蓝图界面`, `DPI Scaling`, `Common UI`, `CommonButtonStyle`

### 输出分析

- **[影片渲染队列作业、预设与输出路径](./zh-CN/render-queue/SKILL.md)** — 用可复用设置排队渲染关卡序列，为各帧生成独立文件名。 `影视`, `Movie Render Queue`, `Output`, `Console Variables`
- **[MRQ空间采样、时间切片与预热](./zh-CN/render-sampling/SKILL.md)** — 权衡抗锯齿、运动模糊及首帧所需的模拟历史。 `影视`, `MRQ`, `Temporal Sample Count`, `Engine Warm Up Count`
- **[MRQ线性EXR、OCIO与Cryptomatte通道](./zh-CN/render-passes/SKILL.md)** — 输出场景线性颜色和可分离对象ID供合成使用。 `影视`, `EXR`, `OCIO`, `ACEScg`, `Cryptomatte`
- **[帧预算、线程耗时与渲染计数](./zh-CN/frame-stats/SKILL.md)** — 先识别限制帧率的线程或GPU，再深入各渲染通道。 `交付`, `stat unit`, `stat fps`, `stat gpu`, `stat rhi`
- **[GPU可视化工具与UE 5.6 GPU分析](./zh-CN/gpu-profile/SKILL.md)** — 捕获单帧GPU工作，解读分层通道与异步耗时。 `交付`, `GPU Visualizer`, `ProfileGPU`, `GPU Profiler 2.0`
- **[捕获Unreal Insights追踪并分析计时器](./zh-CN/insights-trace/SKILL.md)** — 录制短时间运行片段，将帧耗时峰值定位到嵌套事件。 `交付`, `Unreal Insights`, `Trace Store`, `Timing Insights`
- **[场景统计与烘焙资产审计](./zh-CN/scene-statistics/SKILL.md)** — 区分已加载场景资源、光照构建开销与打包资产大小。 `交付`, `Statistics`, `Texture Stats`, `Primitive Stats`, `Lighting Build Info`
- **[启动地图、游戏模式默认值与关卡覆盖](./zh-CN/project-maps/SKILL.md)** — 定位编辑器启动、编辑器内运行与打包启动之间的差异。 `交付`, `Maps & Modes`, `Game Default Map`, `GameMode Override`
- **[渲染默认值与可伸缩性组](./zh-CN/render-scalability/SKILL.md)** — 区分项目渲染功能、预览质量与运行时分辨率。 `交付`, `Engine Scalability Settings`, `Screen Percentage`, `Rendering Defaults`
- **[烘焙内容、打包构建与容器选择](./zh-CN/platform-packaging/SKILL.md)** — 准备平台专用内容并生成开发或发布版本。 `交付`, `Platforms`, `Cook Content`, `Shipping`, `Pak`
