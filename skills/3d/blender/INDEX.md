# Blender — Skills Index

Open-source 3D suite for modeling, sculpting, shading, rigging, animation, simulation, rendering and compositing.

开源三维创作套件，支持建模、雕刻、材质、绑定、动画、模拟、渲染与合成。

- **Category**: `3d`
- **Languages**: `en`, `zh-CN`
- **Skills**: 72

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Modeling

- **[Transform pivot points and custom orientations](./en/pivot-transform-orientation/SKILL.md)** — Set a rotation center independently from the axis and reuse a face normal as a transform orientation. `Pivot Point`, `Transform Orientation`, `3D Cursor`, `Local`
- **[Snap bases, geometry targets and grid increments](./en/transform-snapping/SKILL.md)** — Choose which point moves to the target and switch between absolute and relative grid placement. `Snapping`, `Snap Base`, `Grid`, `Vertex`
- **[Proportional Editing radius, falloff and connectivity](./en/proportional-editing/SKILL.md)** — Change how distance and mesh connectivity distribute a transform across unselected elements. `Proportional Editing`, `Connected Only`, `Falloff`, `Projected from View`
- **[Mirror, Array and Curve origins, spacing and deform axes](./en/mirror-array-curve/SKILL.md)** — Align local axes and use the mirrored bounds to space copies before deforming them along a spline. `Mirror`, `Array`, `Curve`, `Fit Curve`, `modifiers`
- **[Solidify offset, rim fill and thickness limits](./en/solidify-thickness/SKILL.md)** — Place a shell relative to its source and manage corners, boundaries and non-manifold intersections. `Solidify`, `Thickness`, `Offset`, `Normals`
- **[Boolean operands, solver selection and intersection cleanup](./en/boolean-panel-cutouts/SKILL.md)** — Choose Difference, Union or Intersect and control coincident boundaries before downstream beveling. `Boolean`, `Difference`, `Exact`, `cutter`, `cleanup`
- **[Subdivision Surface support loops, sliding and edge flow](./en/subdivision-holding-loops/SKILL.md)** — Control Catmull-Clark curvature with local loop spacing and route poles away from sharp transitions. `Subdivision Surface`, `hard surface`, `edge flow`, `Catmull-Clark`
- **[Bevel limits, face strength and Weighted Normal order](./en/bevel-weighted-normals/SKILL.md)** — Limit edge rounding by angle and bias smooth shading toward the original adjacent faces. `Bevel`, `Weighted Normal`, `face strength`, `hard surface`
- **[Data Transfer face corner normals and mapping distance](./en/data-transfer-normals/SKILL.md)** — Transfer split normals between surfaces using topology or spatial interpolation and a distance cutoff. `Data Transfer`, `Custom Normals`, `Face Corner Data`, `Mapping`

### Sculpting & Topology

- **[Multiresolution sculpt levels and Face Set isolation](./en/multires-face-sets/SKILL.md)** — Separate viewport, sculpt and render levels and constrain brush edits to visible face sets. `sculpting`, `Multiresolution`, `Face Sets`, `visibility`
- **[Dyntopo refinement and detail units](./en/dyntopo-detail/SKILL.md)** — Choose brush, pixel or object-space detail and control when edges split or collapse. `Dyntopo`, `Sculpt Mode`, `Constant Detail`, `Detail Flood Fill`
- **[Voxel Remesh and QuadriFlow resolution controls](./en/remesh-voxel-quadriflow/SKILL.md)** — Choose between uniform volume sampling and a target quad budget while preserving selected surface attributes. `Voxel Remesh`, `QuadriFlow`, `Sculpt Mode`, `Topology`
- **[Face Project snapping and Shrinkwrap projection limits](./en/shrinkwrap-retopology/SKILL.md)** — Select snap targets and constrain nearest-point or directional projection on closely spaced surfaces. `retopology`, `Shrinkwrap`, `Face Project`, `Mirror`
- **[Decimate ratios, reverse subdivision and planar delimiters](./en/decimate-modes/SKILL.md)** — Reduce triangle count, undo regular grid subdivision or dissolve coplanar boundaries selectively. `Decimate`, `Collapse`, `Un-Subdivide`, `Planar`
- **[Hair Curves attachment, grooming and interpolation](./en/hair-curves-groom/SKILL.md)** — Edit sparse guides in Sculpt Mode and generate denser clumps with surface-aware modifiers. `Hair Curves`, `Empty Hair`, `Interpolate Hair Curves`, `Clump Hair Curves`

### UV & Shading

- **[UV seams, Average Islands Scale and packing margins](./en/uv-seams-texel-density/SKILL.md)** — Choose an unwrap method, equalize texel density and convert pixel margins into UV fractions. `UV unwrapping`, `seams`, `texel density`, `Pack Islands`
- **[UV pinning, live unwrap and stretch minimization](./en/uv-pin-relax/SKILL.md)** — Anchor UV coordinates during re-unwrapping and redistribute interior distortion without moving the boundary. `UV Editor`, `Pin`, `Live Unwrap`, `Minimize Stretch`
- **[UDIM tile numbering, UV offsets and file tokens](./en/uv-udim-tiles/SKILL.md)** — Move islands by whole tiles and map one image data-block to numbered texture files. `UDIM`, `UV Editor`, `Tiled`, `Image Texture`
- **[Texture Paint image slots, seam bleed and projection culling](./en/texture-paint-seam-repair/SKILL.md)** — Target one canvas and UV layer, extend paint past island borders and protect hidden surfaces. `Texture Paint`, `UV`, `bleed`, `occlusion`, `paint slots`
- **[Principled BSDF color spaces, ORM channels and tangent normals](./en/principled-pbr-maps/SKILL.md)** — Route color, packed ORM channels and tangent normals through the correct color spaces into Principled BSDF. `Principled BSDF`, `PBR`, `ORM`, `Normal Map`, `sRGB`
- **[Box projection, axis blending and shared texture coordinates](./en/triplanar-box-mapping/SKILL.md)** — Share object-space mapping across color and height maps and blend the three projection axes. `triplanar`, `Box projection`, `Image Texture`, `Mapping`, `Bump`
- **[Cycles Pointiness, ramp thresholds and noise masks](./en/procedural-edge-wear/SKILL.md)** — Use convexity and noise as independent factors for procedural shader mixing. `Cycles`, `Pointiness`, `edge wear`, `Color Ramp`, `Noise Texture`
- **[Cycles displacement midlevel, scale and bump detail](./en/shader-displacement/SKILL.md)** — Interpret height maps as signed offsets and choose which frequencies affect the silhouette. `Displacement`, `Bump`, `Cycles`, `Midlevel`
- **[Glass BSDF, transmission and refraction limits](./en/glass-transmission/SKILL.md)** — Set interface reflection, roughness and optical depth, then choose the tracing controls for Cycles or EEVEE. `Glass BSDF`, `Transmission`, `IOR`, `Raytracing`
- **[Subsurface scattering weight, RGB radius and scale](./en/subsurface-scattering/SKILL.md)** — Separate the diffuse blend from per-channel scattering distances and choose a Cycles scattering method. `Subsurface Scattering`, `Principled BSDF`, `Random Walk`, `Radius`
- **[Volume Scatter density, phase direction and absorption](./en/volume-scatter/SKILL.md)** — Bound a participating medium and tune optical thickness and forward scattering independently. `Volume Scatter`, `Volume Absorption`, `Anisotropy`, `Cycles`
- **[Cycles Selected to Active baking, cage projection and image targets](./en/high-low-normal-ao-bake/SKILL.md)** — Choose active image targets, fit a projection cage and save separate normal and occlusion textures in Cycles. `baking`, `Selected to Active`, `cage`, `normal map`, `ambient occlusion`

### Geometry Nodes

- **[Capture Attribute domains and field evaluation order](./en/geometry-nodes-capture-attribute/SKILL.md)** — Preserve values before deformation and distinguish anonymous attributes from named data. `Geometry Nodes`, `Capture Attribute`, `Store Named Attribute`, `Fields`
- **[Surface sampling, ray hits and indexed lookup](./en/geometry-nodes-surface-sampling/SKILL.md)** — Transfer fields between meshes using spatial proximity, directed rays or matching element indices. `Geometry Nodes`, `Sample Nearest Surface`, `Raycast`, `Sample Index`
- **[Collection instances, index selection and realization depth](./en/geometry-nodes-instance-realization/SKILL.md)** — Choose one collection member per point and realize only the hierarchy needed for geometry edits. `Geometry Nodes`, `Collection Info`, `Pick Instance`, `Realize Instances`
- **[Geometry Nodes Poisson density, vertex weights and proximity masks](./en/geometry-nodes-scatter/SKILL.md)** — Combine a painted weight field with distance to a target mesh to control instance density. `Geometry Nodes`, `scatter`, `Poisson Disk`, `Geometry Proximity`, `vertex group`
- **[Curve to Mesh profile scale and spline falloff](./en/geometry-nodes-tapered-cable/SKILL.md)** — Map spline length to the Scale socket and tune axial and radial resolution separately. `Geometry Nodes`, `Curve to Mesh`, `Spline Parameter`, `Float Curve`
- **[Geometry Nodes Repeat Zone iterations and accumulators](./en/geometry-nodes-repeat-zone/SKILL.md)** — Pass geometry and values through successive iterations and separate the current result from accumulated copies. `Geometry Nodes`, `Repeat Zone`, `Iterations`, `Join Geometry`
- **[Geometry Nodes Simulation Zone state, Delta Time and baking](./en/geometry-nodes-simulation-zone/SKILL.md)** — Initialize persistent geometry, update it with time-scaled motion and bake for nonsequential rendering. `Geometry Nodes`, `Simulation Zone`, `Delta Time`, `Bake`

### Physics

- **[Rigid body collision shapes, substeps and solver iterations](./en/rigid-body-stack/SKILL.md)** — Separate missed collisions from unstable contacts and cache the rigid body world. `rigid body`, `collision`, `solver`, `cache`, `simulation`
- **[Cloth pin weights, collision distances and cache order](./en/cloth-pinned-drape/SKILL.md)** — Control attachment strength per vertex and separate collision resolution from render thickness. `cloth`, `Pin Group`, `collision`, `cache`, `bake`
- **[Dynamic Paint wave sources, damping and open borders](./en/dynamic-paint-waves/SKILL.md)** — Couple brush intersection depth to vertex displacement and control wave propagation at the canvas edge. `Dynamic Paint`, `Waves`, `Canvas`, `Brush`, `Damping`
- **[Fluid domains, flow behavior and adaptive time steps](./en/fluid-domain-flow/SKILL.md)** — Match domain resolution to source thickness and adjust solver steps for fast flows and obstacles. `Fluid`, `Domain`, `Flow`, `Effector`, `CFL`
- **[Fluid Replay, Modular caches and secondary bakes](./en/fluid-modular-cache/SKILL.md)** — Order the data, liquid mesh and gas noise stages and release only the caches affected by edits. `Fluid`, `Modular`, `Resumable`, `Bake Mesh`, `Bake Noise`

### Rigging & Animation

- **[Rigify metarigs, automatic weights and deform group normalization](./en/rigify-weight-cleanup/SKILL.md)** — Fit rest bones, parent to the generated armature and normalize only the groups that deform the mesh. `Rigify`, `armature`, `automatic weights`, `Weight Paint`, `skinning`
- **[Inverse Kinematics chain length, pole targets and bend planes](./en/ik-pole-target/SKILL.md)** — Place an IK constraint on the end bone and stabilize its bend direction with a separate pole. `Inverse Kinematics`, `IK`, `Pole Target`, `Chain Length`
- **[Copy Transforms spaces, mix order and shear](./en/copy-transforms-spaces/SKILL.md)** — Read a target in one space and apply it before, after or instead of the owner transform. `Copy Transforms`, `World Space`, `Local Space`, `Constraints`
- **[Child Of inverse offsets and animated space switching](./en/child-of-space-switch/SKILL.md)** — Switch parents with keyed influence and compensate the owner pose to prevent a jump. `Child Of`, `Set Inverse`, `Influence`, `Space Switching`
- **[Follow Path timing, fixed position and axis alignment](./en/follow-path-timing/SKILL.md)** — Drive travel with curve evaluation time or an independent offset factor and align the forward axis. `Follow Path`, `Offset Factor`, `Path Animation`, `Follow Curve`
- **[Custom property drivers and expression variables](./en/drivers-custom-properties/SKILL.md)** — Connect one numeric control to multiple properties, remap units and resolve data paths. `Drivers`, `Custom Properties`, `Scripted Expression`, `Single Property`
- **[Relative shape keys, morph masks and rotation drivers](./en/shape-keys-drivers/SKILL.md)** — Blend vertex offsets relative to a reference shape and drive a corrective key over a joint angle range. `Shape Keys`, `Morph Targets`, `Relative`, `Drivers`
- **[Graph Editor interpolation, handle types and F-curve cycles](./en/graph-editor-cycles/SKILL.md)** — Control overshoot with Bézier handles and repeat an F-curve without duplicating the turnaround frame. `Graph Editor`, `F-curve`, `Cycles`, `Auto Clamped`, `animation`
- **[NLA action slots, strip repetition and blend ranges](./en/nla-action-blending/SKILL.md)** — Combine repeating and partial actions by controlling channel coverage, strip influence and extrapolation. `NLA`, `Action`, `Push Down`, `strip blending`, `animation`
- **[Bake Action visual keying, frame step and constraint removal](./en/bake-action-visual-keying/SKILL.md)** — Sample evaluated object or pose transforms into an action and prevent constraints from applying twice. `Bake Action`, `Visual Keying`, `Constraints`, `Pose`

### Rendering

- **[Camera projection, sensor fit and lens shift](./en/camera-projection-shift/SKILL.md)** — Calculate field of view, frame an orthographic image and shift composition without tilting the camera. `Camera`, `Sensor Fit`, `Lens Shift`, `Orthographic Scale`
- **[Camera Track To axes, focus distance and aperture](./en/camera-track-focus/SKILL.md)** — Separate camera rotation from the focus plane and animate either target independently. `camera`, `Track To`, `depth of field`, `focus pull`, `Empty`
- **[World HDRI mapping, Z rotation and background strength](./en/hdri-world-rotation/SKILL.md)** — Aim a panoramic light source with a Mapping node and tune illumination independently of its angle. `HDRI`, `World`, `Environment Texture`, `Mapping`, `reflections`
- **[Area light size, receiver lists and shadow linking](./en/studio-light-linking/SKILL.md)** — Control penumbra size and restrict direct lighting and shadow casting independently. `three-point lighting`, `Area`, `Light Linking`, `rim light`
- **[EEVEE volume probe resolution, bias and light baking](./en/eevee-volume-probes/SKILL.md)** — Distribute diffuse lighting samples in space and distinguish grid leaks from bake noise. `EEVEE`, `Light Probe Volume`, `Irradiance`, `Bake`
- **[EEVEE screen tracing, reflection probes and shadow sampling](./en/eevee-reflections-shadows/SKILL.md)** — Separate screen-trace misses from shadow noise and tune probes, thickness and shadow rays for a moving camera. `EEVEE Next`, `raytracing`, `screen trace`, `shadows`, `light probe`
- **[Cycles adaptive sampling, OpenImageDenoise and AgX output](./en/cycles-agx-denoise/SKILL.md)** — Set the adaptive noise target and sample cap, then choose denoising inputs and a display or scene-linear output. `Cycles`, `AgX`, `OpenImageDenoise`, `sampling`, `EXR`
- **[View Layer exclusion, holdouts and indirect visibility](./en/view-layer-holdout/SKILL.md)** — Separate collection visibility per layer and choose between removal, alpha cutouts and indirect contributions. `View Layer`, `Holdout`, `Indirect Only`, `Collections`
- **[Shader AOV names, data types and custom passes](./en/shader-aov-passes/SKILL.md)** — Expose intermediate shader colors or scalar masks as named compositor inputs. `Shader AOV`, `AOV Output`, `Render Layers`, `Passes`
- **[Cycles Shadow Catcher pass and alpha compositing](./en/cycles-shadow-catcher/SKILL.md)** — Keep contact shadows on an invisible receiver and combine the separate pass with a background image. `Cycles`, `Shadow Catcher`, `Alpha Over`, `Multiply`
- **[Mist pass range, falloff and depth compositing](./en/mist-pass-depth/SKILL.md)** — Map camera distance to a bounded mask and blend a color using a render pass. `Mist Pass`, `Depth`, `Render Layers`, `Compositor`
- **[Grease Pencil Line Art edge types, occlusion and baking](./en/grease-pencil-line-art/SKILL.md)** — Extract camera-visible contours and creases, control occlusion levels and bake editable strokes. `Grease Pencil`, `Line Art`, `contours`, `occlusion`, `NPR`

### Compositing & Pipeline

- **[Camera motion solving, reprojection error and scene orientation](./en/camera-motion-solve/SKILL.md)** — Track parallax across depths, refine the camera solution and define a measured ground plane for CG inserts. `motion tracking`, `Movie Clip Editor`, `camera solve`, `parallax`
- **[Color Balance tonal wheels, ASC-CDL and white point](./en/compositor-color-balance/SKILL.md)** — Choose a correction model and limit its influence with a grayscale factor. `Color Balance`, `Lift Gamma Gain`, `ASC-CDL`, `White Point`
- **[Cryptomatte passes, ID picking and masked grading](./en/cryptomatte-selective-grade/SKILL.md)** — Select multiple object or material IDs and route fractional coverage to a compositor factor. `Cryptomatte`, `Compositor`, `render passes`, `mask`, `grading`
- **[Compositor Glare threshold, spread and isolated outputs](./en/compositor-glare/SKILL.md)** — Separate highlight extraction from glare intensity and choose between Bloom, Fog Glow and Streaks. `Glare`, `Bloom`, `Fog Glow`, `Streaks`
- **[File Output slots, multilayer EXR and compositor outputs](./en/compositor-file-output/SKILL.md)** — Write intermediate passes independently of the main render and map 4.5 output slots to 5.0 image inputs. `File Output`, `OpenEXR MultiLayer`, `Composite`, `Group Output`
- **[Video Sequencer proxies, Speed Control and strip duration](./en/sequencer-proxy-retime/SKILL.md)** — Set preview resolution and calculate source coverage for a speed multiplier. `Video Sequencer`, `proxy`, `Speed Control`, `slow motion`, `VSE`
- **[Asset Browser catalogs, packed resources and import methods](./en/asset-library-packaging/SKILL.md)** — Map catalog IDs to paths and choose how linked, appended and reused data respond to source edits. `Asset Browser`, `catalogs`, `Pack Resources`, `Link`, `Append`
- **[Library Overrides, local edits and hierarchy resync](./en/library-overrides/SKILL.md)** — Override linked properties selectively and distinguish resetting local changes from resyncing source relationships. `Link`, `Library Override`, `Resync`, `Collections`
- **[glTF axis conversion, PBR textures and morph export](./en/gltf-export-pbr/SKILL.md)** — Choose GLB or separate files, preserve metallic-roughness channels and export compatible animation data. `glTF 2.0`, `GLB`, `Shape Keys`, `PBR`, `+Y Up`
- **[FBX unit scaling, axis conversion and armature baking](./en/fbx-scale-animation/SKILL.md)** — Coordinate scene units with receiver axes, deform-bone filtering and animation sampling. `FBX`, `Apply Unit`, `Forward`, `Armature`, `Baked Animation`
- **[USD stage units, up axis and asset references](./en/usd-stage-units/SKILL.md)** — Map metersPerUnit and upAxis to scene transforms while preserving the root hierarchy and texture references. `USD`, `metersPerUnit`, `upAxis`, `Root Prim`, `USDZ`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 建模

- **[变换轴心点与自定义坐标系](./zh-CN/pivot-transform-orientation/SKILL.md)** — 分别指定旋转中心与轴向，将面法向保存为可复用的变换坐标系。 `变换轴心点`, `变换坐标系`, `3D 游标`, `局部`
- **[吸附基准、几何目标与栅格增量](./zh-CN/transform-snapping/SKILL.md)** — 指定与目标对齐的源点，区分绝对栅格位置与相对步距。 `吸附`, `吸附基准`, `栅格`, `顶点`
- **[衰减编辑的半径、衰减曲线与连通限制](./zh-CN/proportional-editing/SKILL.md)** — 用距离函数与网格连通性控制变换对未选元素的影响。 `衰减编辑`, `仅相连项`, `衰减`, `从视角投影`
- **[镜像、阵列与曲线修改器的原点和形变轴配合](./zh-CN/mirror-array-curve/SKILL.md)** — 对齐局部轴，以镜像后的包围盒计算阵列间距，再沿样条线形变。 `镜像`, `阵列`, `曲线`, `适配曲线`, `修改器`
- **[实体化的偏移、边缘填充与厚度限制](./zh-CN/solidify-thickness/SKILL.md)** — 按原始表面定位厚度，处理转角、开口边界与非流形交汇处。 `实体化`, `厚度`, `偏移`, `法向`
- **[布尔运算的操作对象、解算器与交线清理](./zh-CN/boolean-panel-cutouts/SKILL.md)** — 按保留区域选择差集、并集或交集，在后续倒角前处理重合边界。 `布尔`, `差集`, `切割体`, `硬表面`, `拓扑清理`
- **[表面细分的支撑线间距、滑移与布线](./zh-CN/subdivision-holding-loops/SKILL.md)** — 用局部环线间距控制 Catmull-Clark 曲率，将极点移出急转区域。 `表面细分`, `细分表面`, `硬表面`, `卡线`, `布线`
- **[倒角限定方式、面强度与加权法向顺序](./zh-CN/bevel-weighted-normals/SKILL.md)** — 按夹角限定倒角边，用面强度控制平滑着色时相邻原面的法向权重。 `倒角`, `加权法向`, `面强度`, `硬表面`
- **[数据传递的面拐法向与映射距离](./zh-CN/data-transfer-normals/SKILL.md)** — 按拓扑或空间插值传递分离法向，限制跨层采样距离。 `数据传递`, `自定义法向`, `面拐数据`, `映射`

### 雕刻与拓扑

- **[多级精度雕刻与面组隔离控制](./zh-CN/multires-face-sets/SKILL.md)** — 分别指定视图、雕刻与渲染层级，用面组可见性限定笔刷范围。 `雕刻`, `多级精度`, `面组`, `可见性`
- **[动态拓扑的细化方式与细节单位](./zh-CN/dyntopo-detail/SKILL.md)** — 按笔刷、像素或物体空间指定细节，控制边线细分与塌陷时机。 `动态拓扑`, `雕刻模式`, `恒定细节`, `细节批量填充`
- **[体素重构与 QuadriFlow 网格重构的精度控制](./zh-CN/remesh-voxel-quadriflow/SKILL.md)** — 在均匀体素采样与目标四边面数量之间选择，并按需保留表面属性。 `体素重构`, `QuadriFlow`, `雕刻模式`, `拓扑`
- **[面投射吸附与缩裹修改器的投射限制](./zh-CN/shrinkwrap-retopology/SKILL.md)** — 筛选吸附目标，按表面间距选择最近点或单向投影，限制跨层吸附。 `重拓扑`, `缩裹`, `面投射`, `镜像`
- **[精简修改器的折叠比率、反细分与平面划界](./zh-CN/decimate-modes/SKILL.md)** — 按三角面预算简化网格、逆转规则细分，或选择性融并共面边界。 `精简`, `折叠`, `反细分`, `平面`
- **[毛发曲线的表面附着、梳理与插值](./zh-CN/hair-curves-groom/SKILL.md)** — 在雕刻模式梳理稀疏引导曲线，再按表面 UV 插值加密并聚束。 `毛发曲线`, `空白毛发`, `插值毛发曲线`, `束发曲线`

### UV与着色

- **[UV 展开：缝合边、孤岛比例平均化与拼排间距](./zh-CN/uv-seams-texel-density/SKILL.md)** — 选择展开算法，统一纹素密度，把像素边距换算为 UV 比例。 `UV 展开`, `缝合边`, `纹素密度`, `拼排孤岛`
- **[UV 钉固、实时展开与最小化拉伸](./zh-CN/uv-pin-relax/SKILL.md)** — 重新展开时固定 UV 坐标，保持边界并重新分配内部拉伸。 `UV 编辑器`, `钉固`, `实时展开`, `最小化拉伸`
- **[UDIM 分块编号、UV 偏移与文件名标记](./zh-CN/uv-udim-tiles/SKILL.md)** — 整格移动孤岛，用同一图像数据块管理多张编号纹理。 `UDIM`, `UV 编辑器`, `拼贴`, `图像纹理`
- **[纹理绘制的图像槽、接缝出血与投射剔除](./zh-CN/texture-paint-seam-repair/SKILL.md)** — 锁定画布和 UV 层，让笔触越过孤岛边界，同时保护被遮挡的表面。 `纹理绘制`, `UV`, `出血`, `遮挡`, `纹理槽`
- **[原理化 BSDF 的色彩空间、ORM 通道与切线法线](./zh-CN/principled-pbr-maps/SKILL.md)** — 分离 ORM 通道，为颜色、数据和切线法线选择正确色彩空间，再接入原理化 BSDF。 `原理化 BSDF`, `PBR`, `ORM`, `法线贴图`, `非色彩`
- **[方框投影的轴向混合与纹理坐标共享](./zh-CN/triplanar-box-mapping/SKILL.md)** — 颜色与高度贴图共用物体空间坐标，混合三个投影方向，弱化转角接缝。 `三平面映射`, `方框投影`, `图像纹理`, `映射`, `凹凸`
- **[Cycles 尖锐度、颜色渐变阈值与噪波遮罩](./zh-CN/procedural-edge-wear/SKILL.md)** — 分别控制凸度与噪波的阈值，将两路遮罩相乘驱动着色器混合。 `Cycles`, `尖锐度`, `边缘磨损`, `颜色渐变`, `噪波纹理`
- **[Cycles 置换的中间值、缩放与凹凸细节](./zh-CN/shader-displacement/SKILL.md)** — 把高度图换算成带符号偏移，决定哪些细节改变轮廓。 `置换`, `凹凸`, `Cycles`, `中间值`
- **[玻璃 BSDF、透射权重与折射限制](./zh-CN/glass-transmission/SKILL.md)** — 控制界面反射、糙度与光学厚度，分别设置 Cycles 和 EEVEE 的追踪参数。 `玻璃 BSDF`, `透射`, `折射率`, `光线追踪`
- **[次表面散射的权重、RGB 半径与缩放](./zh-CN/subsurface-scattering/SKILL.md)** — 分开控制漫反射混合量与各通道散射距离，选择 Cycles 散射算法。 `次表面散射`, `原理化 BSDF`, `随机游走`, `半径`
- **[体积散射的密度、散射方向与吸收](./zh-CN/volume-scatter/SKILL.md)** — 限定介质范围，分别控制光学厚度与前向散射。 `体积散射`, `体积吸收`, `各向异性`, `Cycles`
- **[Cycles 所选物体到活动物体烘焙、罩体投射与图像目标](./zh-CN/high-low-normal-ao-bake/SKILL.md)** — 指定活动图像，调整投射罩体，在 Cycles 中分别输出法线和环境光遮蔽贴图。 `烘焙`, `所选物体到活动物体`, `罩体`, `法线贴图`, `环境光遮蔽`

### 几何节点

- **[捕捉属性的域与场求值顺序](./zh-CN/geometry-nodes-capture-attribute/SKILL.md)** — 在形变前保存场值，区分匿名属性与按名称访问的数据。 `几何节点`, `捕捉属性`, `存储已命名属性`, `场`
- **[表面采样、射线命中与编号查找](./zh-CN/geometry-nodes-surface-sampling/SKILL.md)** — 按最近表面、指定射线或对应元素编号在网格间传递场值。 `几何节点`, `采样最近的表面`, `光线投射`, `采样编号`
- **[集合实例的编号选择与实现深度](./zh-CN/geometry-nodes-instance-realization/SKILL.md)** — 按点选择集合成员，只将需要编辑的实例层级转为真实几何。 `几何节点`, `集合信息`, `选择实例`, `实现实例`
- **[几何节点的泊松盘密度、顶点权重与距离遮罩](./zh-CN/geometry-nodes-scatter/SKILL.md)** — 将绘制的顶点权重乘以到目标网格的距离衰减，控制实例密度。 `几何节点`, `实例化于点上`, `泊松盘`, `几何接近`, `顶点组`
- **[曲线转换为网格的轮廓缩放与样条线衰减](./zh-CN/geometry-nodes-tapered-cable/SKILL.md)** — 将沿样条线的长度比例映射到缩放输入，分别控制轴向与径向分辨率。 `几何节点`, `曲线转换为网格`, `样条线参数`, `浮点曲线`
- **[几何节点重复区的迭代与累积](./zh-CN/geometry-nodes-repeat-zone/SKILL.md)** — 在迭代间传递几何与数值，分别保存当前结果和累积副本。 `几何节点`, `重复区`, `迭代`, `合并几何`
- **[几何节点模拟区的状态、增量时间与烘焙](./zh-CN/geometry-nodes-simulation-zone/SKILL.md)** — 初始化跨帧几何状态，按时间步更新位置，烘焙后支持非顺序渲染。 `几何节点`, `模拟区`, `增量时间`, `烘焙`

### 物理模拟

- **[刚体碰撞形状、每帧子步与解算器迭代](./zh-CN/rigid-body-stack/SKILL.md)** — 按碰撞遗漏与接触抖动分别调节时间精度和解算精度，烘焙刚体世界环境缓存。 `刚体`, `碰撞`, `解算器`, `缓存`, `模拟`
- **[布料钉固权重、碰撞距离与缓存顺序](./zh-CN/cloth-pinned-drape/SKILL.md)** — 按顶点控制固定程度，将碰撞精度与渲染厚度分开调整。 `布料`, `钉固顶点组`, `碰撞`, `缓存`, `烘焙`
- **[动态绘画的波浪源、阻尼与开放边界](./zh-CN/dynamic-paint-waves/SKILL.md)** — 用笔刷相交深度驱动画布顶点位移，控制波浪衰减与边界反射。 `动态绘画`, `波浪`, `画布`, `笔刷`, `阻尼`
- **[流体域、流动行为与自适应时间步长](./zh-CN/fluid-domain-flow/SKILL.md)** — 按源厚度设域分辨率，用时间步长处理高速流动和障碍碰撞。 `流体`, `域`, `流`, `效果器`, `CFL`
- **[流体重播、模块化缓存与二次烘焙](./zh-CN/fluid-modular-cache/SKILL.md)** — 区分数据、液体网格与气体噪波阶段，按依赖关系释放需要重算的缓存。 `流体`, `模块化`, `可恢复`, `烘焙网格`, `烘焙噪波`

### 绑定与动画

- **[Rigify 元骨骼、自动权重与形变组规格化](./zh-CN/rigify-weight-cleanup/SKILL.md)** — 对齐静置骨骼，绑定生成的骨架，只规格化参与网格形变的顶点组。 `Rigify`, `骨架`, `自动权重`, `权重绘制`, `蒙皮`
- **[反向运动学的链长、极向目标与弯曲平面](./zh-CN/ik-pole-target/SKILL.md)** — 在链末骨骼添加 IK 约束，用独立极向目标稳定弯曲方向。 `反向运动学`, `IK`, `极向目标`, `链长`
- **[复制变换的空间、混合顺序与切变](./zh-CN/copy-transforms-spaces/SKILL.md)** — 指定目标读取空间与主体应用空间，控制矩阵前乘、后乘或替换。 `复制变换`, `世界空间`, `局部空间`, `约束`
- **[子级约束的反向矩阵与动画空间切换](./zh-CN/child-of-space-switch/SKILL.md)** — 用影响关键帧切换父级，补偿主体变换以保持交接帧连续。 `子级`, `设置反向`, `影响`, `空间切换`
- **[跟随路径的时间、固定位置与轴向对齐](./zh-CN/follow-path-timing/SKILL.md)** — 用曲线估算时刻或独立偏移系数控制进度，指定前进轴与向上轴。 `跟随路径`, `偏移系数`, `路径动画`, `跟随曲线`
- **[自定义属性驱动器与表达式变量](./zh-CN/drivers-custom-properties/SKILL.md)** — 用一个数值控制多个属性，转换单位并定位数据路径。 `驱动器`, `自定义属性`, `脚本表达式`, `单个属性`
- **[相对形态键、形变遮罩与旋转驱动](./zh-CN/shape-keys-drivers/SKILL.md)** — 按参照形态混合顶点位移，在指定关节角度范围驱动校正形态键。 `形态键`, `形变目标`, `相对`, `驱动器`
- **[曲线编辑器插值、控制柄与函数曲线循环](./zh-CN/graph-editor-cycles/SKILL.md)** — 用贝塞尔控制柄消除过冲，通过函数曲线循环避免重复播放首尾帧。 `曲线编辑器`, `函数曲线`, `循环`, `自动钳制`, `动画`
- **[NLA 动作槽、片段重复与淡入淡出范围](./zh-CN/nla-action-blending/SKILL.md)** — 用通道范围、片段影响力与外插模式控制循环动作和局部动作的叠加。 `非线性动画`, `NLA`, `动作`, `片段混合`, `下推`
- **[烘焙动作的可视插帧、帧步长与约束清除](./zh-CN/bake-action-visual-keying/SKILL.md)** — 将物体或姿态的求值变换采样到动作，避免约束重复作用。 `烘焙动作`, `可视插帧`, `约束`, `姿态`

### 灯光与渲染

- **[摄像机投影、传感器适配与镜头移位](./zh-CN/camera-projection-shift/SKILL.md)** — 计算视场角，设置正交取景范围，在不倾斜摄像机的情况下移动构图。 `摄像机`, `传感器适配`, `镜头移位`, `正交比例`
- **[摄像机标准追踪轴、对焦距离与光圈](./zh-CN/camera-track-focus/SKILL.md)** — 分别用约束目标和焦点物体控制镜头朝向与焦平面，可独立插帧。 `摄像机`, `标准追踪`, `景深`, `移焦`, `空物体`
- **[世界环境 HDRI 映射、Z 轴旋转与背景强度](./zh-CN/hdri-world-rotation/SKILL.md)** — 用映射节点旋转全景环境光，分别控制反射方位与光照强度。 `HDRI`, `世界环境`, `环境纹理`, `映射`, `反射`
- **[面光尺寸、灯光接收列表与阴影链接](./zh-CN/studio-light-linking/SKILL.md)** — 用面光尺寸控制半影，分别指定直接受光物体与投影遮挡物。 `三点布光`, `面光`, `灯光链接`, `灯光排除`, `轮廓光`
- **[EEVEE 体积光照探头的分辨率、偏差与烘焙](./zh-CN/eevee-volume-probes/SKILL.md)** — 在空间中布置漫射光采样，区分网格漏光与烘焙噪点。 `EEVEE`, `体积光照探头`, `辐照度`, `烘焙`
- **[EEVEE 屏幕追踪、反射探头与阴影采样](./zh-CN/eevee-reflections-shadows/SKILL.md)** — 区分屏幕追踪缺失和阴影噪波，调整光照探头、厚度与阴影射线数。 `EEVEE Next`, `光线追踪`, `屏幕追踪`, `阴影`, `光照探头`
- **[Cycles 自适应采样、OpenImageDenoise 降噪与 AgX 输出](./zh-CN/cycles-agx-denoise/SKILL.md)** — 设定自适应噪波阈值与采样上限，选择降噪输入及显示或场景线性输出。 `Cycles`, `AgX`, `OpenImageDenoise`, `采样`, `色彩管理`
- **[视图层的集合排除、阻隔与间接可见性](./zh-CN/view-layer-holdout/SKILL.md)** — 按视图层设置集合可见性，区分完全排除、透明挖空与仅间接贡献。 `视图层`, `阻隔`, `仅间接`, `集合`
- **[着色器 AOV 的名称、数据类型与自定义通道](./zh-CN/shader-aov-passes/SKILL.md)** — 将着色器中间颜色或标量遮罩输出为合成器可读取的命名通道。 `着色器 AOV`, `AOV 输出`, `渲染层`, `通道`
- **[Cycles 阴影捕捉通道与 Alpha 合成](./zh-CN/cycles-shadow-catcher/SKILL.md)** — 让接收面只保留接触阴影，将独立阴影通道与背景图合成。 `Cycles`, `阴影捕捉`, `Alpha上叠`, `相乘`
- **[雾场通道的起点、深度衰减与合成](./zh-CN/mist-pass-depth/SKILL.md)** — 将摄像机距离映射为有限范围的遮罩，用渲染通道混合远景颜色。 `雾场通道`, `深度`, `渲染层`, `合成器`
- **[蜡笔线条画的边类型、遮挡层级与烘焙](./zh-CN/grease-pencil-line-art/SKILL.md)** — 按摄像机提取轮廓与折痕，控制遮挡层级，烘焙为可编辑笔画。 `蜡笔`, `线条画`, `轮廓`, `遮挡`, `非真实感渲染`

### 合成与管线

- **[摄像机运动解算、重投影误差与场景定向](./zh-CN/camera-motion-solve/SKILL.md)** — 跨景深追踪视差，优化摄像机解算，用实测尺寸确定地面与比例。 `运动追踪`, `影片剪辑编辑器`, `摄像机运动解算`, `视差`
- **[色彩平衡的分区色轮、ASC-CDL 与白点](./zh-CN/compositor-color-balance/SKILL.md)** — 选择调色模型，用灰度系数控制校正范围。 `色彩平衡`, `提升`, `伽玛`, `增益`, `白点`
- **[Cryptomatte 通道、ID 拾取与蒙版调色](./zh-CN/cryptomatte-selective-grade/SKILL.md)** — 合并多个物体或材质 ID，将边缘覆盖率接入合成节点的系数。 `Cryptomatte`, `合成器`, `渲染通道`, `蒙版`, `局部调色`
- **[合成器眩光的阈值、范围与独立输出](./zh-CN/compositor-glare/SKILL.md)** — 分开控制高亮提取与眩光强度，区分辉光、雾晕和条斑。 `眩光`, `辉光`, `雾晕`, `条斑`
- **[文件输出插口、多层 EXR 与合成结果](./zh-CN/compositor-file-output/SKILL.md)** — 将中间通道与主渲染分开写入，对照 4.5 的输出槽与 5.0 的图像输入。 `文件输出`, `OpenEXR 多层`, `合成`, `组输出`
- **[视频序列编辑器的代理、速度控制与片段时长](./zh-CN/sequencer-proxy-retime/SKILL.md)** — 设置代理预览分辨率，按播放倍率计算源片段覆盖范围和时间线时长。 `视频序列编辑器`, `代理`, `速度控制`, `慢动作`, `VSE`
- **[资产浏览器的目录、资源打包与导入方式](./zh-CN/asset-library-packaging/SKILL.md)** — 用目录标识关联分类路径，按源文件更新与本地复用需求选择导入方式。 `资产浏览器`, `资产目录`, `打包资源`, `关联`, `追加`
- **[库重写、本地编辑与层级重新同步](./zh-CN/library-overrides/SKILL.md)** — 选择性重写关联属性，区分重置本地修改与重新同步源层级。 `关联`, `库重写`, `重新同步`, `集合`
- **[glTF 轴向转换、PBR 纹理与形态键导出](./zh-CN/gltf-export-pbr/SKILL.md)** — 选择 GLB 或分离文件，保留金属度与糙度通道并导出兼容的动画数据。 `glTF 2.0`, `GLB`, `形态键`, `PBR`, `+Y 向上`
- **[FBX 单位缩放、轴向转换与骨架烘焙](./zh-CN/fbx-scale-animation/SKILL.md)** — 按目标软件配置单位与朝向，筛选形变骨骼并设置动画采样。 `FBX`, `应用单位`, `前进轴`, `骨架`, `烘焙动画`
- **[USD 舞台单位、向上轴与资产引用](./zh-CN/usd-stage-units/SKILL.md)** — 按 metersPerUnit 与 upAxis 换算场景变换，保留根层级与纹理引用。 `USD`, `每单位米数`, `向上轴`, `根基图元`, `USDZ`
