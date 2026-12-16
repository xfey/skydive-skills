# Cinema 4D — Skills Index

Maxon’s 3D application for procedural modeling, MoGraph animation, simulation, character rigging and Redshift rendering.

Maxon 三维创作软件，支持程序化建模、运动图形、动力学模拟、角色绑定与 Redshift 渲染。

- **Category**: `3d`
- **Languages**: `en`, `zh-CN`
- **Skills**: 82

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Scene & Viewport

- **[Commander and Object Manager insertion keys](./en/commander-hierarchy/SKILL.md)** — Create a generator above the selection or fit a deformer beneath it without dragging rows. `Commander`, `Object Manager`, `Generator`, `Deformer`
- **[Layer switches, viewport isolation and framing](./en/layers-viewport-solo/SKILL.md)** — Layer membership crosses hierarchies, while Viewport Solo can follow a selected branch. `Viewport Solo`, `Hierarchy`, `Layer Manager`, `Frame Selected`
- **[Axis mode, modeling pivots and Axis Center](./en/axis-center/SKILL.md)** — Choose whether to move the object origin, reposition geometry around it or temporarily change the modeling pivot. `Axis Center`, `Model`, `Axis to`, `Object to`
- **[Snapping, quantized transforms and workplanes](./en/snap-workplane/SKILL.md)** — Use a geometric target for contact, an interval for repeated moves or a custom construction plane for tilted surfaces. `Point Snap`, `Quantize`, `Workplane`
- **[Instance, Render Instance and Multi-Instance](./en/instance-modes/SKILL.md)** — Choose how much geometry and object bookkeeping repeated copies share. `Instance`, `Render Instance`, `Multi-Instance`

### Modeling & Volumes

- **[Loop, ring and Phong boundary selections](./en/selection-topology/SKILL.md)** — Pick a continuous edge chain, parallel edges across faces or a region bounded by shading breaks. `Loop Selection`, `Ring Selection`, `Phong Break`
- **[Selection tags and field thresholds](./en/selection-fields/SKILL.md)** — Convert a continuous field into binary component membership or retain fractional weights in a vertex map. `Linear Field`, `Vertex Map`, `Selection`
- **[Loop cuts, sliding edges and live bevels](./en/cuts-slide-bevel/SKILL.md)** — Control supporting edges by inserting loops, redistributing existing points or generating a chamfer. `Slide`, `Bevel Deformer`, `Loop Cut`, `Bevel`, `Subdivision`
- **[Stitch and Sew versus Bridge](./en/stitch-bridge/SKILL.md)** — Join border rows by collapsing pairs or keeping both rows and building connecting faces. `Stitch and Sew`, `Bridge`, `Border pairs`, `Midpoint`, `Bridge strip`
- **[Grid hole filling and Fit Circle](./en/hole-grid-circle/SKILL.md)** — Use neighboring edge flow to patch a hole or regularize its outline before filling. `Close Polygon Hole`, `Boundary`, `Grid`, `Fit Circle`
- **[SDS weighting and Phong edge breaks](./en/subdivision-phong/SKILL.md)** — Subdivision changes the silhouette. Phong interpolation controls how light crosses an existing edge. `Catmull-Clark`, `SDS Weight`, `Phong Angle`
- **[Modeling symmetry and generated copies](./en/symmetry-hub/SKILL.md)** — Choose between editing existing counterparts and generating geometry from a source side. `Symmetry Hub`, `Planar`, `Radial`, `Weld`
- **[Connect, Thicken and Remesh](./en/surface-topology/SKILL.md)** — Weld coincident seams, add a shell and rebuild edge flow as separate live stages. `Connect`, `Thicken`, `Remesh`
- **[Extrude, Lathe, Loft and Spline Mask](./en/spline-generators/SKILL.md)** — Choose a generator by whether the surface follows a direction, an axis or a sequence of sections. `Spline Mask`, `Extrude`, `Lathe`, `Loft`
- **[Sweep order, Spline Wrap and rail controls](./en/sweep-rails/SKILL.md)** — Build a section along a path or bend an existing segmented mesh along spline guides. `Sweep`, `Spline Wrap`, `Spline Rail`
- **[Deformer scope, cage alignment and order](./en/deformer-order/SKILL.md)** — Sibling deformers process the parent’s points in Object Manager order. `Object Manager`, `Bend`, `Twist`
- **[Displacer, surface binding and point correction](./en/deformer-correction/SKILL.md)** — Choose a texture, target surface, collider or hand-edited point offset to drive deformation. `Displacer`, `Surface`, `Correction`
- **[Volume Builder SDF operations and meshing](./en/volume-sdf/SKILL.md)** — Combine shapes as signed distances before extracting one surface with Volume Mesher. `Volume Builder`, `SDF`, `Union`, `Subtract`, `Intersect`
- **[SDF smoothing, dilation and surface extraction](./en/volume-filters/SKILL.md)** — Filter distance values to change corners and wall thickness before polygon conversion. `Volume Builder`, `SDF`, `Voxel Size`, `SDF Smooth`, `Dilate and Erode`

### MoGraph & Fields

- **[Cloner spacing, grids and radial arrays](./en/cloner-arrays/SKILL.md)** — Choose a fixed step to grow an array or a fixed span to redistribute clones. `Cloner`, `Linear`, `Grid`, `Radial`
- **[Object distribution, normals and clone density](./en/cloner-object/SKILL.md)** — Use the target’s topology for exact positions or sample its surface and interior independently. `Cloner`, `Vertex`, `Edge`, `Surface`
- **[Matrix positions, Fracture and Voronoi sources](./en/matrix-fracture/SKILL.md)** — Separate placement, control of existing parts and generation of new fragments. `Matrix`, `Fracture`, `Voronoi Fracture`
- **[MoSpline growth and Text effector levels](./en/mospline-text/SKILL.md)** — Animate spline intervals or assign transforms at the letter, word, line and whole-text levels. `MoText`, `MoSpline`, `Sweep`, `Text`
- **[Tracer paths, connection modes and trail length](./en/tracer-modes/SKILL.md)** — Tracer can accumulate positions over time or connect many current positions into a spline. `Trace Paths`, `Connect All Objects`, `Connect Elements`
- **[MoGraph selection, painted weights and cache playback](./en/mograph-selection-cache/SKILL.md)** — Restrict effectors per clone and bake the resulting transforms for deterministic playback. `MoGraph Selection`, `MoGraph Weightmap`, `MoGraph Cache`
- **[Plain, Random and Delay in the effector list](./en/effector-stack/SKILL.md)** — Apply a controlled offset, scatter the result and smooth the combined motion. `MoGraph`, `Effector`, `Plain`, `Random`, `Delay`
- **[Step, Formula and Time by clone index](./en/effector-index-time/SKILL.md)** — Drive the same transform by clone order, an expression or elapsed seconds. `MoGraph`, `Effector`, `Step`, `Formula`, `Time`
- **[Shader sampling and Sound probes](./en/effector-shader-sound/SKILL.md)** — Translate brightness or audio frequency bands into clone transforms and color. `MoGraph`, `Effector`, `Shader`, `Sound`, `Distribution`
- **[Inheritance, separation and target alignment](./en/effector-follow-separate/SKILL.md)** — Transfer motion, resolve crowded centers and orient clones from their final positions. `MoGraph`, `Effector`, `Inheritance`, `Push Apart`, `Target`
- **[Linear and shaped field falloffs](./en/field-shapes/SKILL.md)** — Choose a field by the spatial distance that should determine each sample’s strength. `Fields`, `Linear Field`, `Spherical Field`, `Torus Field`
- **[Random, Shader, spline, object and tag fields](./en/field-inputs/SKILL.md)** — Sample generated noise, a texture, nearby geometry or existing component data in the same Fields list. `Fields`, `Random Field`, `Spline`, `Variable Tag`
- **[Field blending, Group Field and Color Remap](./en/field-blend-color/SKILL.md)** — Combine scalar influence and color on separate channels, then share the result across effectors. `Fields`, `Multiply`, `Color Remap`
- **[Decay, Delay and Freeze modifier layers](./en/field-memory/SKILL.md)** — Control whether sampled weights fade, lag behind a change or spread to neighbors over successive frames. `Fields`, `Decay`, `Delay`, `Freeze`

### Simulation & Pyro

- **[Simulation Scene scale, substeps and caching](./en/simulation-scene/SKILL.md)** — Separate the solver’s length scale, time sampling and constraint convergence before baking interacting bodies. `Simulation Scene`, `XPBD`, `Frame`, `Substeps`, `Cache Scene`
- **[Rigid Body collision shapes and animation handoff](./en/rigid-body-trigger/SKILL.md)** — Choose a collision proxy and specify when keyframed motion hands control to dynamics. `Rigid Body`, `Bullet`, `XPBD`, `Immediately`, `At Velocity Peak`
- **[Rigid connectors, springs and point attachments](./en/simulation-connectors/SKILL.md)** — Constrain rigid motion at a joint, restore a rest length or join simulated points. `Hinge`, `Spring`, `Connector tag`
- **[Cloth response, Mix Animation and Balloon pressure](./en/cloth-animation/SKILL.md)** — Balance surface flexibility, animated targets and enclosed volume on a Cloth tag. `Cloth`, `Surface`, `Mix Animation`, `Balloon`
- **[Dress-O-matic, seam setup and cloth tearing](./en/cloth-dresser-tear/SKILL.md)** — Drape connected panels into a starting pose and restrict subsequent tearing with a map. `Cloth`, `Seam Polys`, `Dress-O-matic`, `Cloth Tearing`
- **[Soft Body poles, flexibility and rest lengths](./en/soft-body-poles/SKILL.md)** — Internal distance constraints hold a soft body’s shape while its surface bends and stretches. `Soft Body`, `Surface`, `Poles`, `Target Length`
- **[Rope constraints, anchors and belt tags](./en/rope-belt/SKILL.md)** — Hold spline points in place or attach them to a moving surface while the remaining spans simulate. `Rope`, `Fixed`, `Rope Belt`
- **[Basic Emitter, Particle Groups and cache scope](./en/particle-groups/SKILL.md)** — Control birth rate, lifetime and which particles receive each modifier in Cinema 4D 2024.4 and later. `Particles`, `Basic Emitter`, `Modifiers`, `Cache Object`
- **[Particle Data Mapper, Collide and Kill](./en/particle-modifiers/SKILL.md)** — Map one particle property onto another and route contacts to a new group for separate processing. `Particles`, `Data Mapper`, `Collide`, `Kill`
- **[Particle forces, Flock and Predator Prey](./en/particle-flock/SKILL.md)** — Combine external acceleration with neighbor steering and interactions between two groups. `Particles`, `Attractor`, `Flock`, `Predator Prey`
- **[Pyro emission, combustion and advection](./en/pyro-channels/SKILL.md)** — Separate the grids a source injects from the solver settings that transport them. `Pyro`, `Pyro Emitter`, `Pyro Scene`, `Pyro Output`
- **[Pyro Output VDB sequences and Upres](./en/pyro-vdb/SKILL.md)** — Cache a reproducible base simulation and add higher-frequency detail to a separate sequence. `Pyro`, `Pyro Output`, `Cache Paths`, `Upres`
- **[Liquid emission and mesh reconstruction](./en/liquid-mesh/SKILL.md)** — Choose an initial fill or a continuous stream, then reconstruct a surface independently of particle resolution in 2025.3+. `Liquid Fill`, `Liquid Mesh`, `Surface`

### Animation & Rigging

- **[Dope Sheet timing and F-Curve tangents](./en/timeline-tangents/SKILL.md)** — Retime keys as a group, then shape the speed entering and leaving each key. `Dope Sheet`, `Auto Tangents`, `Break Tangents`
- **[Track extrapolation before and after keys](./en/track-cycles/SKILL.md)** — Choose whether a completed interval restarts, reverses or accumulates displacement. `Track Properties`, `Repeat`, `Oscillate`, `Offset Repeat`
- **[Align to Spline, Target and Vibrate tags](./en/path-animation/SKILL.md)** — Separate path position, aiming and secondary movement across a small hierarchy. `Align to Spline`, `Target`, `Vibrate`
- **[Camera Calibrator and Safe Frames](./en/camera-calibration/SKILL.md)** — Recover perspective from parallel edges in a still and compare the solution with the output gate. `Camera Calibrator`, `Grid`, `Pin`, `Safe Frames`
- **[Camera rigs and Camera Morph blending](./en/camera-morph/SKILL.md)** — Keep source cameras editable while a separate camera interpolates between their views. `Rig`, `Camera Morph`, `Output camera`
- **[Constraint channels and parent switching](./en/constraints-parent/SKILL.md)** — Follow selected transform channels or hand control between targets without reparenting the object. `Constraint`, `PSR`, `Transform`, `Aim`, `Parent`
- **[Joint chains, Bind and normalized skin weights](./en/joint-bind-weights/SKILL.md)** — Build a joint hierarchy, generate skinning weights and redistribute influence per point. `Weight Manager`, `Joint Tool`, `Bind`, `Auto Normalize`
- **[IK endpoints, goals and pole vectors](./en/ik-pole/SKILL.md)** — Locate the chain, define its target and stabilize the bending plane independently. `IK`, `End`, `Goal`, `Pole Vector`
- **[Pose Morph channels, targets and mixing](./en/pose-morph/SKILL.md)** — Store reusable point shapes or transforms as poses and animate their strengths independently. `Pose Morph`, `Base Pose`, `Edit`, `Animate`
- **[Motion Clips, transitions and Pivot objects](./en/motion-clips/SKILL.md)** — Reuse a recorded hierarchy as nonlinear clips and align their root motion at a blend. `NLA`, `Motion Source`, `Motion Clips`, `Pivot`
- **[XPresso drivers and Range Mapper ports](./en/xpresso-driver/SKILL.md)** — Connect an exposed control to another parameter and convert its range in the XPresso Editor. `XPresso`, `Set Driver`, `Range Mapper`, `Set Driven`

### UV & Materials

- **[UV seams, unwrap and constrained relaxation](./en/uv-seams-relax/SKILL.md)** — Choose cuts on the mesh, unfold islands and relax distortion while preserving pinned boundaries. `Mark as Seam`, `UV Unwrap`, `Relax UV`
- **[Texel density and UV packing scale](./en/uv-density-pack/SKILL.md)** — Set pixels per surface length before choosing whether packing can rescale the islands. `Get Texel Density`, `Set Texel Density`, `UV Packing`
- **[Material projections, UVW conversion and Pin Material](./en/material-projection/SKILL.md)** — Choose a projector, bake its coordinates or capture a reference pose to keep textures attached. `Stick Texture`, `UVW`, `Flat`, `Cylindrical`, `Pin Material`
- **[Redshift Standard Material layers and energy balance](./en/redshift-standard/SKILL.md)** — Separate the base surface, transmissive volume and outer coat when building a physically based material. `Standard Material`, `Metalness`, `Transmission`, `Redshift`, `Reflection`
- **[Tri Planar axes, blending and reference space](./en/redshift-triplanar/SKILL.md)** — Project textures without UV seams and choose whether the projection follows motion and deformation. `Tri Planar`, `Redshift`, `World`, `Object`, `Reference`
- **[Bump height, normal maps and Round Corners](./en/redshift-bump/SKILL.md)** — Perturb shading normals from scalar height, RGB vectors or proximity to sharp edges. `Redshift`, `Bump Map`, `Normal Map`, `Round Corners`
- **[Redshift displacement range and subdivision](./en/redshift-displacement/SKILL.md)** — Convert a height map into signed geometry offsets with enough render-time resolution. `Redshift`, `Texture`, `Displacement`, `RS Object`
- **[Curvature, AO and procedural mask remapping](./en/redshift-masks/SKILL.md)** — Generate an edge or cavity mask and control its range before mixing two surface responses. `Redshift`, `Curvature`, `Maxon Noise`, `Ramp`
- **[MoGraph color through Redshift User Data](./en/redshift-mograph-color/SKILL.md)** — Feed each clone’s color into one shared Standard Material using its MoGraph attribute. `RSMGColor`, `Redshift`, `Fields Color`, `Color User Data`, `Standard Material`
- **[Environment fog, light scattering and VDB channels](./en/redshift-fog-volume/SKILL.md)** — Use global distance attenuation for haze or shade a bounded density grid with Standard Volume. `Redshift`, `Environment Fog`, `Scattering`, `Standard Volume`

### Lighting & Render

- **[Area light spread, gobos and light linking](./en/redshift-area-link/SKILL.md)** — Control emitter size, beam direction and which objects receive illumination or cast shadows. `Redshift`, `Area Shape`, `Spread`, `Project`
- **[Dome HDRI orientation and Portal Light direction](./en/redshift-dome-portal/SKILL.md)** — Place environment highlights by rotation and sample an exterior environment through a defined opening. `Redshift`, `Dome Light`, `Heading`, `Portal Light`
- **[Redshift exposure, focus, Bloom and LUTs](./en/redshift-camera/SKILL.md)** — Decouple optical blur from brightness or use physical camera exposure, then apply lens and color effects. `Exposure`, `LUT`, `Redshift`, `Optical`, `Bokeh`
- **[OCIO, ACEScg and linear EXR handoff](./en/redshift-ocio/SKILL.md)** — Separate texture interpretation, linear shading and the transform used to view the render. `OCIO`, `ACEScg`, `Redshift`, `Input`, `Render Space`
- **[Progressive IPR, bucket thresholds and denoising](./en/redshift-sampling/SKILL.md)** — Tune progressive feedback and final unified sampling against the same Render View region. `OIDN`, `OptiX`, `Redshift`, `Progressive`, `Bucket`
- **[Motion blur steps, shutter angle and frame position](./en/redshift-motion-blur/SKILL.md)** — Set the exposure interval separately from the number of samples describing a curved path or deforming mesh. `Motion Blur`, `Redshift`, `Frame`, `Movie shutter`, `Transformation Steps`
- **[Matte overrides, shadow catching and alpha](./en/redshift-shadow-catcher/SKILL.md)** — Keep contact shadows from a receiver while controlling its camera visibility and reflection behavior. `Shadow Catcher`, `Redshift`, `Receiver`, `Matte`, `Shadow`
- **[AOV Manager, Multi-Pass EXR and Direct Output](./en/redshift-aov-output/SKILL.md)** — Choose Cinema 4D’s layered image pipeline or Redshift’s native per-AOV output and file options. `Redshift`, `AOV Manager`, `Multi-Pass`, `Direct Output`
- **[Cryptomatte names, Puzzle Matte IDs and Z-depth](./en/redshift-cryptomatte/SKILL.md)** — Choose name-based selection, explicit RGB coverage or numerical distance for compositing. `AOV`, `Redshift`, `Cryptomatte`, `Puzzle Matte`, `Depth`

### Takes & Pipeline

- **[Main Take inheritance and child overrides](./en/take-overrides/SKILL.md)** — Store local parameter changes in a child while shared values continue to follow its ancestors. `Take Manager`, `Take Tree`, `Override Tree`, `Camera`
- **[Marked Takes, render tokens and queue jobs](./en/take-batch/SKILL.md)** — Route variants to distinct output paths and choose between immediate rendering and queued scene jobs. `Take Manager`, `Marked Takes`, `Save`, `Render Queue`
- **[Asset Browser, missing paths and project packaging](./en/asset-dependencies/SKILL.md)** — Find reusable assets in databases and collect the external files referenced by a scene. `Project Asset Inspector`, `Asset Browser`, `Relink Assets`, `Project folder`
- **[Alembic baking, coordinate space and cache exchange](./en/alembic-export/SKILL.md)** — Bake evaluated animation to .abc with an explicit frame range, unit scale and transform space. `Source`, `Frame range`, `Alembic`
- **[USD layers, USDZ packaging and glTF animation](./en/usd-gltf-export/SKILL.md)** — Select exchange settings for scene structure, baked textures or compact animated delivery. `glTF`, `USD`, `USDZ`, `GLB`
- **[Cineware tags, After Effects extraction and AEC files](./en/cineware-after-effects/SKILL.md)** — Use a linked scene for editable 3D controls or export a composition that references rendered passes. `Cineware`, `External Compositing Tag`, `Render Tags`, `Cinema 4D`, `After Effects`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 场景与视窗

- **[命令行与对象管理器的层级插入快捷键](./zh-CN/commander-hierarchy/SKILL.md)** — 创建对象时用修饰键直接确定父子关系，省去拖动层级的步骤。 `命令行`, `对象管理器`, `生成器`, `变形器`
- **[层开关、视窗独显与取景](./zh-CN/layers-viewport-solo/SKILL.md)** — 层可以跨层级组织对象，视窗独显则可跟随当前分支。 `视窗独显`, `视窗层级独显`, `层管理器`, `框显所选`
- **[轴心模式、建模枢轴与轴对齐](./zh-CN/axis-center/SKILL.md)** — 区分修改对象原点、相对原点移动几何体和临时调整建模轴心。 `轴对齐`, `模型`, `轴对齐到对象`, `对象对齐到轴`
- **[捕捉、量化变换与工作平面](./zh-CN/snap-workplane/SKILL.md)** — 捕捉决定落点，量化决定变换步长，工作平面决定倾斜表面上的建模基准。 `顶点捕捉`, `量化`, `工作平面`
- **[实例、渲染实例与多重实例](./zh-CN/instance-modes/SKILL.md)** — 根据副本是否需要独立变形、多少对象数据可以共享来选择实例模式。 `实例`, `渲染实例`, `多重实例`

### 建模与体素

- **[循环选择、环状选择与平滑着色断开边界](./zh-CN/selection-topology/SKILL.md)** — 根据拓扑选取相接的边链、跨面的对边，或由平滑着色断边包围的区域。 `循环选择`, `环状选择`, `平滑着色断开`
- **[选集标签与域的阈值](./zh-CN/selection-fields/SKILL.md)** — 用域把连续数值转为二值选集，或用顶点贴图保留连续权重。 `线性域`, `顶点贴图`, `选集`
- **[循环切割、滑动边与实时倒角](./zh-CN/cuts-slide-bevel/SKILL.md)** — 通过插入循环边、重新分布已有点或生成倒角来控制支撑边。 `滑动`, `倒角变形器`, `循环切割`, `倒角`, `细分`
- **[缝合与桥接的点对匹配](./zh-CN/stitch-bridge/SKILL.md)** — 边界可按点对焊接，也可保留两排点并生成连接面。 `缝合`, `桥接`, `配对边界`, `焊至中点`, `桥接面带`
- **[网格补洞与适合圆](./zh-CN/hole-grid-circle/SKILL.md)** — 可按周围布线补洞，也可先把边界整圆再填充。 `封闭多边形孔洞`, `边界`, `网格`, `适合圆`
- **[细分曲面权重与平滑着色断边](./zh-CN/subdivision-phong/SKILL.md)** — 细分曲面改变轮廓，平滑着色控制光照如何跨越已有的边。 `Catmull-Clark`, `细分曲面权重`, `平滑着色角度`
- **[建模对称中心与对称生成器](./zh-CN/symmetry-hub/SKILL.md)** — 对称中心联动已有组件，对称生成器则由源侧生成副本。 `对称中心`, `平面`, `放射`, `焊接`
- **[连接、加厚与重构网格](./zh-CN/surface-topology/SKILL.md)** — 分别用生成器焊接重合接缝、添加壳厚、重建布线，保留各阶段参数。 `连接`, `加厚`, `重构网格`
- **[挤压、旋转、放样与样条遮罩](./zh-CN/spline-generators/SKILL.md)** — 根据曲面由方向、旋转轴还是一系列截面决定来选择生成器。 `样条遮罩`, `挤压`, `旋转`, `放样`
- **[扫描顺序、样条约束与导轨控制](./zh-CN/sweep-rails/SKILL.md)** — 沿路径生成截面，或让已有分段的网格随样条导向变形。 `扫描`, `样条约束`, `样条导轨`
- **[变形器作用范围、控制框与计算顺序](./zh-CN/deformer-order/SKILL.md)** — 同级变形器按对象管理器中的先后顺序处理父级的点。 `对象管理器`, `弯曲`, `螺旋`
- **[置换、表面绑定与点位修正](./zh-CN/deformer-correction/SKILL.md)** — 可用纹理、目标表面、碰撞体或手动点偏移驱动变形。 `置换`, `表面`, `修正`
- **[体素生成的 SDF 布尔运算与网格化](./zh-CN/volume-sdf/SKILL.md)** — 先对有符号距离场做布尔运算，再用体积网格提取表面。 `体素生成`, `SDF`, `加`, `减`, `相交`
- **[SDF 平滑、扩张与表面提取](./zh-CN/volume-filters/SKILL.md)** — 转成多边形前先过滤距离值，控制圆角与壁厚。 `体素生成`, `SDF`, `体素尺寸`, `SDF 平滑`, `SDF 扩张和腐蚀`

### 运动图形与域

- **[克隆间距、网格与放射排列](./zh-CN/cloner-arrays/SKILL.md)** — 固定步长可延长阵列，固定总长可在同一范围重新分布克隆。 `克隆`, `线性`, `网格`, `放射`
- **[对象分布、法线朝向与克隆密度](./zh-CN/cloner-object/SKILL.md)** — 可跟随目标拓扑精确布点，也可独立采样表面或内部。 `克隆`, `顶点`, `边`, `表面`
- **[矩阵布点、分裂与泰森分裂来源](./zh-CN/matrix-fracture/SKILL.md)** — 区分生成位置、控制已有部件和切出新碎片三种用途。 `矩阵`, `分裂`, `泰森分裂`
- **[运动样条生长与文本效果器层级](./zh-CN/mospline-text/SKILL.md)** — 可控制样条的生长区间，也可对字母、单词、行和整段文本分别施加变换。 `MoText`, `运动样条`, `扫描`, `文本`
- **[追踪路径、连接模式与拖尾长度](./zh-CN/tracer-modes/SKILL.md)** — 追踪对象既能累积历史位置，也能在当前帧将多个位置连成样条。 `追踪路径`, `连接所有对象`, `连接元素`
- **[MoGraph 选集、权重绘制与缓存回放](./zh-CN/mograph-selection-cache/SKILL.md)** — 按克隆限制效果器，再烘焙计算后的变换以便稳定回放。 `MoGraph 选集`, `MoGraph 权重图`, `MoGraph 缓存`
- **[简易、随机与延迟效果器的计算顺序](./zh-CN/effector-stack/SKILL.md)** — 先施加可控偏移，再打散排列，最后平滑合成后的运动。 `运动图形`, `效果器`, `简易`, `随机`, `延迟`
- **[按克隆索引使用步幅、公式与时间效果器](./zh-CN/effector-index-time/SKILL.md)** — 分别按克隆次序、表达式或经过的秒数驱动同一变换。 `运动图形`, `效果器`, `步幅`, `公式`, `时间`
- **[着色器采样与声音探针](./zh-CN/effector-shader-sound/SKILL.md)** — 将亮度或音频频段映射到克隆变换与颜色。 `运动图形`, `效果器`, `着色器`, `声音`, `分布`
- **[继承、推离与目标对齐](./zh-CN/effector-follow-separate/SKILL.md)** — 传递动作，分开过密的中心点，再按最终位置计算朝向。 `运动图形`, `效果器`, `继承`, `推离`, `目标`
- **[线性域与形状域的衰减范围](./zh-CN/field-shapes/SKILL.md)** — 按采样强度所依赖的空间距离选择域的形状。 `域`, `线性域`, `球体域`, `圆环域`
- **[随机域、着色器域、样条、对象与变量标签层](./zh-CN/field-inputs/SKILL.md)** — 在同一域列表采样噪波、纹理、邻近几何或已有组件数据。 `域`, `随机域`, `样条`, `变量标签`
- **[域混合、组域与颜色重映射](./zh-CN/field-blend-color/SKILL.md)** — 分别合成数值影响与颜色，再把结果共享给多个效果器。 `域`, `正片叠底`, `颜色重映射`
- **[衰退、延迟与冻结修改层](./zh-CN/field-memory/SKILL.md)** — 控制采样权重逐帧消退、滞后变化或向邻近点扩展。 `域`, `衰退`, `延迟`, `冻结`

### 模拟与粒子

- **[模拟场景的缩放、子步骤与缓存](./zh-CN/simulation-scene/SKILL.md)** — 区分解算器的尺寸基准、时间采样和约束收敛，再缓存相互作用的对象。 `模拟场景`, `XPBD`, `帧`, `子步骤`, `缓存场景`
- **[刚体碰撞外形与动画接管时机](./zh-CN/rigid-body-trigger/SKILL.md)** — 选择碰撞代理，指定关键帧运动何时交给动力学解算。 `刚体`, `Bullet`, `XPBD`, `立即`, `在速度峰值`
- **[刚体连接器、弹簧与点约束](./zh-CN/simulation-connectors/SKILL.md)** — 可用关节限制刚体运动、用弹簧恢复静止长度，或连接模拟点。 `铰链`, `弹簧`, `连接器标签`
- **[布料响应、混合动画与气球超压](./zh-CN/cloth-animation/SKILL.md)** — 在布料标签上平衡表面柔韧度、动画目标和封闭体积。 `布料`, `表面`, `混合动画`, `气球`
- **[布料修整、缝合面收缩与撕裂](./zh-CN/cloth-dresser-tear/SKILL.md)** — 将连接的裁片收缩至起始姿态，再用贴图限制撕裂区域。 `布料`, `缝合面`, `收缩`, `布料撕裂`
- **[柔体极点、柔软度与静止长度](./zh-CN/soft-body-poles/SKILL.md)** — 柔体以内部距离约束支撑形体，表面仍能弯曲拉伸。 `柔体`, `表面`, `极点`, `目标长度`
- **[绳索约束、固定点与绑带标签](./zh-CN/rope-belt/SKILL.md)** — 可固定样条点或把它们绑定到运动表面，让其余绳段自由模拟。 `绳索`, `固定`, `绳索绷带`
- **[基础发射器、粒子群组与缓存范围](./zh-CN/particle-groups/SKILL.md)** — Cinema 4D 2024.4 起可控制出生速率、寿命和修改器所影响的粒子范围。 `粒子`, `基础发射器`, `修改器`, `缓存对象`
- **[粒子数据映射器、碰撞与终止](./zh-CN/particle-modifiers/SKILL.md)** — 将一种粒子属性映射到另一种，并把接触后的粒子转入新群组单独处理。 `粒子`, `数据映射器`, `碰撞`, `终止`
- **[粒子力场、群集与捕食者和猎物](./zh-CN/particle-flock/SKILL.md)** — 将外部加速度、邻域转向和两个群组间的交互结合起来。 `粒子`, `吸引场`, `群集`, `捕食者与猎物`
- **[烟火发射、燃烧与平流](./zh-CN/pyro-channels/SKILL.md)** — 区分发射源注入的网格通道与解算器输运这些通道的参数。 `烟火`, `烟火发射器`, `烟火场景`, `烟火输出`
- **[烟火输出的 VDB 序列与 Upres](./zh-CN/pyro-vdb/SKILL.md)** — 先缓存可重复使用的基础模拟，再为另一套序列增加高频细节。 `烟火`, `烟火输出`, `缓存路径`, `Upres`
- **[液体发射与网格重建](./zh-CN/liquid-mesh/SKILL.md)** — 2025.3 起可选择初始填充或连续流动，并在粒子分辨率之外独立重建表面。 `液体填充`, `液体网格`, `表面`

### 动画与绑定

- **[摄影表时序与函数曲线切线](./zh-CN/timeline-tangents/SKILL.md)** — 先成组调整关键帧时序，再控制各帧前后的速度变化。 `摄影表`, `自动相切`, `断开切线`
- **[关键帧前后的轨迹外推](./zh-CN/track-cycles/SKILL.md)** — 让已完成的动画区间从头重播、往返播放或逐次累加位移。 `轨迹属性`, `重复`, `振荡`, `偏移重复`
- **[对齐曲线、目标与振动标签](./zh-CN/path-animation/SKILL.md)** — 用层级分开控制路径位置、朝向与附加振动。 `对齐曲线`, `目标`, `振动`
- **[摄像机矫正与安全框](./zh-CN/camera-calibration/SKILL.md)** — 根据静帧中的平行边还原透视，在输出画框中核对构图。 `摄像机矫正`, `网格`, `定点`, `安全框`
- **[摄像机层级与摄像机变换混合](./zh-CN/camera-morph/SKILL.md)** — 由独立摄像机在多个视角间插值，源摄像机仍可编辑。 `层级控制`, `摄像机变换`, `输出摄像机`
- **[约束通道与父对象切换](./zh-CN/constraints-parent/SKILL.md)** — 按通道跟随变换，或在多个目标间交接控制权并保留对象层级。 `约束`, `PSR`, `变换`, `目标`, `父对象`
- **[关节链、绑定与蒙皮权重标准化](./zh-CN/joint-bind-weights/SKILL.md)** — 创建关节层级，生成蒙皮权重，再逐点重新分配影响。 `权重管理器`, `关节工具`, `绑定`, `自动标准化`
- **[IK 链末端、目标与极向量](./zh-CN/ik-pole/SKILL.md)** — 分别指定链的范围、追踪目标与稳定弯曲平面的方向。 `IK`, `结束`, `目标`, `极向量`
- **[姿态变形的通道、目标与混合](./zh-CN/pose-morph/SKILL.md)** — 把点形状或变换存为可复用姿态，并独立动画各姿态强度。 `姿态变形`, `基础姿态`, `编辑`, `动画`
- **[运动剪辑片段、过渡与枢轴对象](./zh-CN/motion-clips/SKILL.md)** — 把层级动画复用为非线性片段，并在混合处对齐根运动。 `非线性动画`, `运动源`, `运动剪辑片段`, `枢轴`
- **[XPresso 驱动与范围映射端口](./zh-CN/xpresso-driver/SKILL.md)** — 把自定义控制项连接到目标参数，在节点图中换算取值范围。 `XPresso`, `设置驱动`, `范围映射`, `设置被驱动`

### UV 与材质

- **[UV 接缝、拆解与约束松弛](./zh-CN/uv-seams-relax/SKILL.md)** — 在模型上指定切口，展开 UV 区块，再通过固定边界控制松弛。 `标记为接缝`, `UV 拆解`, `松弛 UV`
- **[纹素密度与 UV 打包缩放](./zh-CN/uv-density-pack/SKILL.md)** — 先指定单位表面长度使用的像素数，再决定打包时能否重新缩放区块。 `获取纹素密度`, `设置纹素密度`, `UV 打包`
- **[材质投射、UVW 转换与固定材质](./zh-CN/material-projection/SKILL.md)** — 选择投射方式、生成坐标，或记录参考姿态让纹理随形变贴合。 `固定材质标签`, `UVW`, `平直`, `柱状`, `固定材质`
- **[Redshift 标准材质的分层与能量分配](./zh-CN/redshift-standard/SKILL.md)** — 构建物理材质时分别控制基础表面、透射体积和外层涂层。 `标准材质`, `金属度`, `透射`, `Redshift`, `反射`
- **[三平面投射的轴向、混合与参考空间](./zh-CN/redshift-triplanar/SKILL.md)** — 无需 UV 接缝即可投射纹理，并可决定投射是否跟随对象运动与形变。 `三平面`, `Redshift`, `世界`, `对象`, `参考`
- **[凹凸高度、法线贴图与圆角节点](./zh-CN/redshift-bump/SKILL.md)** — 通过标量高度、RGB 向量或到锐边的距离改变着色法线。 `Redshift`, `凹凸贴图`, `法线贴图`, `圆角`
- **[Redshift 置换范围与细分](./zh-CN/redshift-displacement/SKILL.md)** — 将高度图转换成有正负方向的几何偏移，并分配足够的渲染细分。 `Redshift`, `纹理`, `置换`, `RS 对象`
- **[曲率、环境光遮蔽与程序蒙版重映射](./zh-CN/redshift-masks/SKILL.md)** — 生成边缘或凹槽蒙版，先整形取值范围，再用于混合两种表面响应。 `Redshift`, `曲率`, `Maxon 噪波`, `渐变`
- **[通过 Redshift 用户数据读取 MoGraph 颜色](./zh-CN/redshift-mograph-color/SKILL.md)** — 通过 MoGraph 属性把每个克隆的颜色传入同一标准材质。 `RSMGColor`, `Redshift`, `域颜色`, `颜色用户数据`, `标准材质`
- **[环境雾、灯光散射与 VDB 通道](./zh-CN/redshift-fog-volume/SKILL.md)** — 用全局距离衰减表现雾霭，或用标准体积为有限密度网格着色。 `Redshift`, `环境雾`, `体积散射`, `标准体积`

### 灯光与渲染

- **[区域光扩散、图案投影与灯光链接](./zh-CN/redshift-area-link/SKILL.md)** — 区分发光面大小、出光方向、照明对象和投影对象。 `Redshift`, `区域形状`, `扩散`, `项目`
- **[穹顶光 HDRI 朝向与入口光方向](./zh-CN/redshift-dome-portal/SKILL.md)** — 通过旋转定位环境高光，并从指定开口采样外部环境。 `Redshift`, `穹顶光`, `水平旋转`, `入口光`
- **[Redshift 曝光、对焦、辉光与 LUT](./zh-CN/redshift-camera/SKILL.md)** — 可把光学模糊与亮度分开控制，也可按物理相机曝光，再叠加镜头和色彩效果。 `曝光`, `LUT`, `Redshift`, `光学`, `Bokeh`
- **[OCIO、ACEScg 与线性 EXR 交接](./zh-CN/redshift-ocio/SKILL.md)** — 区分纹理输入解释、线性着色和观看渲染结果时的显示变换。 `OCIO`, `ACEScg`, `Redshift`, `输入`, `渲染空间`
- **[渐进交互预览、区块阈值与降噪](./zh-CN/redshift-sampling/SKILL.md)** — 在同一渲染视图区域分别调整渐进预览与最终统一采样。 `OIDN`, `OptiX`, `Redshift`, `渐进`, `区块`
- **[运动模糊步数、快门角度与帧位置](./zh-CN/redshift-motion-blur/SKILL.md)** — 分别控制曝光区间，以及描述曲线轨迹或网格形变所需的步数。 `运动模糊`, `Redshift`, `帧`, `电影快门`, `变换步数`
- **[遮罩覆写、阴影捕捉与 Alpha](./zh-CN/redshift-shadow-catcher/SKILL.md)** — 保留接收面的接触阴影，分别控制其相机可见性与反射表现。 `阴影捕捉器`, `Redshift`, `接收面`, `遮罩`, `阴影`
- **[AOV 管理器、多通道 EXR 与直接输出](./zh-CN/redshift-aov-output/SKILL.md)** — 在 Cinema 4D 多层图像流程和 Redshift 独立 AOV 文件设置之间选择。 `Redshift`, `AOV 管理器`, `多通道`, `直接输出`
- **[Cryptomatte 名称、拼图遮罩 ID 与 Z 深度](./zh-CN/redshift-cryptomatte/SKILL.md)** — 按合成需要选择名称拾取、指定 RGB 覆盖率或数值距离。 `AOV`, `Redshift`, `Cryptomatte`, `拼图遮罩`, `深度`

### 场次与管线

- **[主场次继承与子场次覆写](./zh-CN/take-overrides/SKILL.md)** — 子场次只保存局部改动，共用参数继续继承上级。 `场次管理器`, `场次树`, `覆写树`, `摄像机`
- **[标记场次、渲染令牌与队列任务](./zh-CN/take-batch/SKILL.md)** — 将各版本分配到独立路径，按需立即渲染或加入场景队列。 `场次管理器`, `已标记场次`, `保存`, `渲染队列`
- **[资产浏览器、丢失路径与项目打包](./zh-CN/asset-dependencies/SKILL.md)** — 在数据库中查找可复用资产，并收集当前场景实际引用的外部文件。 `项目资产检查器`, `资产浏览器`, `重新链接资产`, `项目文件夹`
- **[Alembic 烘焙、坐标空间与缓存交换](./zh-CN/alembic-export/SKILL.md)** — 指定帧范围、单位比例与变换空间，将计算后的动画烘焙到 .abc。 `来源`, `帧范围`, `Alembic`
- **[USD 层、USDZ 打包与 glTF 动画](./zh-CN/usd-gltf-export/SKILL.md)** — 按场景结构、烘焙纹理或紧凑动画交付选择交换选项。 `glTF`, `USD`, `USDZ`, `GLB`
- **[Cineware 标签、After Effects 提取与 AEC 文件](./zh-CN/cineware-after-effects/SKILL.md)** — 可链接场景编辑三维控制项，也可导出引用已渲染通道的合成。 `Cineware`, `外部合成标签`, `渲染标签`, `Cinema 4D`, `After Effects`
