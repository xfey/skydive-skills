# Blender — Skills Index

Open-source 3D suite for modeling, sculpting, shading, rigging, animation, simulation, rendering and compositing.

开源三维创作套件，支持建模、雕刻、材质、绑定、动画、模拟、渲染与合成。

- **Category**: `3d`
- **Languages**: `en`, `zh-CN`
- **Skills**: 30

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

- **[Package a portable Asset Browser library](./en/asset-library-packaging/SKILL.md)** — Bundle textures, assign asset catalogs and choose how linked or appended instances reuse data. `Asset Browser`, `catalogs`, `Pack Resources`, `Link`, `Append`
- **[Flat panels with Bevel and Weighted Normal](./en/bevel-weighted-normals/SKILL.md)** — Build a small three-segment bevel and bias the shading toward broad faces on a hard-surface enclosure. `Bevel`, `Weighted Normal`, `face strength`, `hard surface`
- **[Editable Boolean recesses without sliver faces](./en/boolean-panel-cutouts/SKILL.md)** — Keep a live cutter, repair the operands and bevel the cut rim without collapsing the modifier stack. `Boolean`, `Difference`, `Exact`, `cutter`, `cleanup`
- **[Solve a moving camera and align the floor](./en/camera-motion-solve/SKILL.md)** — Track parallax across depths, refine the camera solution and define a measured ground plane for CG inserts. `motion tracking`, `Movie Clip Editor`, `camera solve`, `parallax`
- **[Separate camera aim and depth of field](./en/camera-track-focus/SKILL.md)** — Use two empties to track a subject and pull focus between foreground and background without reframing. `camera`, `Track To`, `depth of field`, `focus pull`, `Empty`
- **[Drape pinned cloth over a collider and bake the folds](./en/cloth-pinned-drape/SKILL.md)** — Use a graded pin group and collision distances appropriate to the grid, then cache a stable drape. `cloth`, `Pin Group`, `collision`, `cache`, `bake`
- **[Isolate a product for grading with Cryptomatte](./en/cryptomatte-selective-grade/SKILL.md)** — Pick multiple object IDs in the Compositor and use their matte to localize a saturation change. `Cryptomatte`, `Compositor`, `render passes`, `mask`, `grading`
- **[Balance Cycles sampling, OpenImageDenoise and AgX](./en/cycles-agx-denoise/SKILL.md)** — Compare a fixed render region at two noise thresholds, preserve fine detail and deliver a display-ready image or linear EXR. `Cycles`, `AgX`, `OpenImageDenoise`, `sampling`, `EXR`
- **[Generate a moving wake with Dynamic Paint](./en/dynamic-paint-waves/SKILL.md)** — Use a moving brush to excite vertex waves, open the boundary and cache a reusable water surface. `Dynamic Paint`, `Waves`, `Canvas`, `Brush`, `wake`
- **[Stabilize EEVEE reflections and soft shadows](./en/eevee-reflections-shadows/SKILL.md)** — Separate screen-trace misses from shadow noise and tune probes, thickness and shadow rays for a moving camera. `EEVEE Next`, `raytracing`, `screen trace`, `shadows`, `light probe`
- **[Scatter instances with a painted mask and path clearance](./en/geometry-nodes-scatter/SKILL.md)** — Multiply vertex weights by a proximity falloff to keep Poisson-distributed rocks clear of a path. `Geometry Nodes`, `scatter`, `Poisson Disk`, `Geometry Proximity`, `vertex group`
- **[Sweep a tapered cable with Geometry Nodes](./en/geometry-nodes-tapered-cable/SKILL.md)** — Drive a circular profile with spline position to taper a cable while keeping its path editable. `Geometry Nodes`, `Curve to Mesh`, `Spline Parameter`, `cable`
- **[Loop a mechanical lift in the Graph Editor](./en/graph-editor-cycles/SKILL.md)** — Control overshoot with Bézier handles and repeat an F-curve without duplicating the turnaround frame. `Graph Editor`, `F-curve`, `Cycles`, `Auto Clamped`, `animation`
- **[Ink a 3D object with Grease Pencil Line Art](./en/grease-pencil-line-art/SKILL.md)** — Extract camera-visible contours and creases, control occlusion levels and bake editable strokes. `Grease Pencil`, `Line Art`, `contours`, `occlusion`, `NPR`
- **[Rotate HDRI reflections in the World shader](./en/hdri-world-rotation/SKILL.md)** — Aim a panoramic light source with a Mapping node and tune illumination independently of its angle. `HDRI`, `World`, `Environment Texture`, `Mapping`, `reflections`
- **[Bake tangent normals and AO from high to low poly](./en/high-low-normal-ao-bake/SKILL.md)** — Choose active image targets, fit a projection cage and save separate normal and occlusion textures in Cycles. `baking`, `Selected to Active`, `cage`, `normal map`, `ambient occlusion`
- **[Bend a mirrored tread array along a curve](./en/mirror-array-curve/SKILL.md)** — Align origins and deformation axes so a single half-tread drives a complete curved walkway. `Mirror`, `Array`, `Curve`, `Fit Curve`, `modifiers`
- **[Sculpt panel seams with Multiresolution and Face Sets](./en/multires-face-sets/SKILL.md)** — Split armor by material, isolate a panel and separate broad silhouette edits from fine seam detail. `sculpting`, `Multiresolution`, `Face Sets`, `armor`
- **[Blend a gesture over a repeating NLA walk](./en/nla-action-blending/SKILL.md)** — Repeat an in-place action and fade a second action in and out without freezing the base pose. `NLA`, `Action`, `Push Down`, `strip blending`, `animation`
- **[Wire a metal–roughness PBR material](./en/principled-pbr-maps/SKILL.md)** — Route color, packed ORM channels and tangent normals through the correct color spaces into Principled BSDF. `Principled BSDF`, `PBR`, `ORM`, `Normal Map`, `sRGB`
- **[Break up painted edges with Cycles Pointiness](./en/procedural-edge-wear/SKILL.md)** — Combine a convex-edge mask and noise to reveal bare metal through paint on a beveled part. `Cycles`, `Pointiness`, `edge wear`, `Color Ramp`, `Noise Texture`
- **[Settle and bake a rigid-body stack](./en/rigid-body-stack/SKILL.md)** — Choose collision shapes, separate time resolution from solver iterations and cache a falling stack. `rigid body`, `collision`, `solver`, `cache`, `simulation`
- **[Bind a Rigify character and clean elbow weights](./en/rigify-weight-cleanup/SKILL.md)** — Fit a metarig, bind to the generated rig and normalize painted deform groups at a bent joint. `Rigify`, `armature`, `automatic weights`, `Weight Paint`, `skinning`
- **[Edit with proxies and retime a silent insert](./en/sequencer-proxy-retime/SKILL.md)** — Generate smaller previews and stretch a video insert to twice its duration with a Speed Control strip. `Video Sequencer`, `proxy`, `Speed Control`, `slow motion`, `VSE`
- **[Retopologize a sculpt with snapping and Shrinkwrap](./en/shrinkwrap-retopology/SKILL.md)** — Lay quad rings over a sculpt and limit projection around lips, eyelids and thin surfaces. `retopology`, `Shrinkwrap`, `Face Project`, `Mirror`
- **[Three-point studio lighting with a linked rim](./en/studio-light-linking/SKILL.md)** — Balance three area lights around a product and restrict the rim to the subject without lighting the backdrop. `three-point lighting`, `Area`, `Light Linking`, `rim light`
- **[Hold a machined corner with subdivision support loops](./en/subdivision-holding-loops/SKILL.md)** — Space quad loops around a rim to control the highlight radius without sharpening the whole shell. `Subdivision Surface`, `hard surface`, `edge flow`, `Catmull-Clark`
- **[Paint across UV seams without back-face bleed](./en/texture-paint-seam-repair/SKILL.md)** — Target one canvas and UV layer, extend paint past island borders and protect hidden surfaces. `Texture Paint`, `UV`, `bleed`, `occlusion`, `paint slots`
- **[Triplanar stone with Box projection](./en/triplanar-box-mapping/SKILL.md)** — Share object-space mapping across color and height maps and blend the three projection axes. `triplanar`, `Box projection`, `Image Texture`, `Mapping`, `Bump`
- **[Unwrap a canister at consistent texel density](./en/uv-seams-texel-density/SKILL.md)** — Cut a cylinder into a side strip and caps, average island scale and pack with a resolution-based margin. `UV unwrapping`, `seams`, `texel density`, `Pack Islands`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

- **[打包可迁移的资产浏览器资源库](./zh-CN/asset-library-packaging/SKILL.md)** — 打包纹理，整理资产目录，按更新与复用需求选择关联或追加方式。 `资产浏览器`, `资产目录`, `打包资源`, `关联`, `追加`
- **[倒角配合加权法向，消除面板鼓包](./zh-CN/bevel-weighted-normals/SKILL.md)** — 用三段倒角做出窄高光，再提高大面的法向权重，保持机壳平整。 `倒角`, `加权法向`, `面强度`, `硬表面`
- **[用非破坏性布尔开槽并清理碎面](./zh-CN/boolean-panel-cutouts/SKILL.md)** — 保留可移动的切割体，从源网格消除重面与窄边，再对切口倒角。 `布尔`, `差集`, `切割体`, `硬表面`, `拓扑清理`
- **[摄像机运动解算与地面对齐](./zh-CN/camera-motion-solve/SKILL.md)** — 跨景深追踪视差，优化摄像机解算，用实测尺寸确定地面与比例。 `运动追踪`, `影片剪辑编辑器`, `摄像机运动解算`, `视差`
- **[分离摄像机标准追踪与景深焦点](./zh-CN/camera-track-focus/SKILL.md)** — 用两个空物体分别控制取景和焦点，保持构图完成前后景移焦。 `摄像机`, `标准追踪`, `景深`, `移焦`, `空物体`
- **[钉固布料、碰撞垂坠与褶皱烘焙](./zh-CN/cloth-pinned-drape/SKILL.md)** — 用渐变钉固权重与合适的碰撞距离控制网格，烘焙稳定垂坠形态。 `布料`, `钉固顶点组`, `碰撞`, `缓存`, `烘焙`
- **[用 Cryptomatte 单独调整产品颜色](./zh-CN/cryptomatte-selective-grade/SKILL.md)** — 在合成器拾取多个物体 ID，用合并的蒙版只调整产品饱和度。 `Cryptomatte`, `合成器`, `渲染通道`, `蒙版`, `局部调色`
- **[平衡 Cycles 采样、降噪和 AgX 色彩管理](./zh-CN/cycles-agx-denoise/SKILL.md)** — 在同一区域对比两档噪波阈值，保留细节并输出显示图或线性 EXR。 `Cycles`, `AgX`, `OpenImageDenoise`, `采样`, `色彩管理`
- **[动态绘画制作移动尾波](./zh-CN/dynamic-paint-waves/SKILL.md)** — 用移动笔刷激发顶点波浪，开放边界，缓存可重复播放的水面。 `动态绘画`, `波浪`, `画布`, `笔刷`, `尾波`
- **[稳定 EEVEE 的屏幕反射与软阴影](./zh-CN/eevee-reflections-shadows/SKILL.md)** — 区分屏幕追踪缺失和阴影噪波，调整光照探头、厚度与阴影射线数。 `EEVEE Next`, `光线追踪`, `屏幕追踪`, `阴影`, `光照探头`
- **[几何节点散布与道路避让](./zh-CN/geometry-nodes-scatter/SKILL.md)** — 顶点权重乘距离衰减，让泊松盘散布的石块避开道路。 `几何节点`, `实例化于点上`, `泊松盘`, `几何接近`, `顶点组`
- **[几何节点生成变径线缆](./zh-CN/geometry-nodes-tapered-cable/SKILL.md)** — 用样条线位置控制圆形截面，让线缆逐渐变细并保留可编辑路径。 `几何节点`, `曲线转换为网格`, `样条线参数`, `线缆`
- **[曲线编辑器制作循环升降动画](./zh-CN/graph-editor-cycles/SKILL.md)** — 用贝塞尔控制柄消除过冲，通过函数曲线循环避免重复播放首尾帧。 `曲线编辑器`, `函数曲线`, `循环`, `自动钳制`, `动画`
- **[用蜡笔线条画为三维物体描边](./zh-CN/grease-pencil-line-art/SKILL.md)** — 按摄像机提取轮廓与折痕，控制遮挡层级，烘焙为可编辑笔画。 `蜡笔`, `线条画`, `轮廓`, `遮挡`, `非真实感渲染`
- **[在世界着色器中旋转 HDRI 反射](./zh-CN/hdri-world-rotation/SKILL.md)** — 用映射节点旋转全景环境光，分别控制反射方位与光照强度。 `HDRI`, `世界环境`, `环境纹理`, `映射`, `反射`
- **[高模向低模烘焙切线法线与 AO](./zh-CN/high-low-normal-ao-bake/SKILL.md)** — 指定活动图像，调整投射罩体，在 Cycles 中分别输出法线和环境光遮蔽贴图。 `烘焙`, `所选物体到活动物体`, `罩体`, `法线贴图`, `环境光遮蔽`
- **[用镜像、阵列和曲线铺设弯道踏板](./zh-CN/mirror-array-curve/SKILL.md)** — 统一原点与形变轴，用半块踏板驱动整条弯曲栈道。 `镜像`, `阵列`, `曲线`, `适配曲线`, `修改器`
- **[多级精度雕刻与面组隔离](./zh-CN/multires-face-sets/SKILL.md)** — 按材质划分护甲面组，隔离单块面板，分级处理轮廓与接缝细节。 `雕刻`, `多级精度`, `面组`, `护甲`
- **[在 NLA 循环行走上叠加挥手动作](./zh-CN/nla-action-blending/SKILL.md)** — 让原地行走循环播放，在上层淡入淡出挥手动作，避免基础姿势被锁住。 `非线性动画`, `NLA`, `动作`, `片段混合`, `下推`
- **[用原理化 BSDF 连接金属度与糙度贴图](./zh-CN/principled-pbr-maps/SKILL.md)** — 分离 ORM 通道，为颜色、数据和切线法线选择正确色彩空间，再接入原理化 BSDF。 `原理化 BSDF`, `PBR`, `ORM`, `法线贴图`, `非色彩`
- **[用 Cycles 尖锐度制作程序化掉漆](./zh-CN/procedural-edge-wear/SKILL.md)** — 用凸边遮罩乘噪波，在倒角部件的漆面下露出不规则金属。 `Cycles`, `尖锐度`, `边缘磨损`, `颜色渐变`, `噪波纹理`
- **[刚体堆叠稳定性与缓存烘焙](./zh-CN/rigid-body-stack/SKILL.md)** — 选择碰撞形状，分别调整时间子步与解算迭代，烘焙堆叠落体。 `刚体`, `碰撞`, `解算器`, `缓存`, `模拟`
- **[Rigify 角色绑定与肘部权重修整](./zh-CN/rigify-weight-cleanup/SKILL.md)** — 对齐元骨骼，绑定生成的控制骨架，在屈肘姿势下修整并规格化形变组权重。 `Rigify`, `骨架`, `自动权重`, `权重绘制`, `蒙皮`
- **[用代理剪辑并制作半速空镜](./zh-CN/sequencer-proxy-retime/SKILL.md)** — 用低分辨率代理预览，再通过速度控制片段把空镜时长延长一倍。 `视频序列编辑器`, `代理`, `速度控制`, `慢动作`, `VSE`
- **[面吸附配合缩裹重拓扑](./zh-CN/shrinkwrap-retopology/SKILL.md)** — 在雕刻模型表面铺四边面环线，限制嘴唇、眼睑等薄层区域的投射范围。 `重拓扑`, `缩裹`, `面投射`, `镜像`
- **[三点布光与轮廓光的灯光链接](./zh-CN/studio-light-linking/SKILL.md)** — 用三盏面光塑造产品体积，通过灯光链接让轮廓光只照主体。 `三点布光`, `面光`, `灯光链接`, `灯光排除`, `轮廓光`
- **[用支撑线控制表面细分后的硬边](./zh-CN/subdivision-holding-loops/SKILL.md)** — 围绕外壳边缘布置四边面循环边，用间距控制圆角与高光宽度。 `表面细分`, `细分表面`, `硬表面`, `卡线`, `布线`
- **[跨 UV 缝绘制并避免背面穿色](./zh-CN/texture-paint-seam-repair/SKILL.md)** — 锁定画布和 UV 层，让笔触越过孤岛边界，同时保护被遮挡的表面。 `纹理绘制`, `UV`, `出血`, `遮挡`, `纹理槽`
- **[用方框投影做三平面石材贴图](./zh-CN/triplanar-box-mapping/SKILL.md)** — 颜色与高度贴图共用物体空间坐标，混合三个投影方向，弱化转角接缝。 `三平面映射`, `方框投影`, `图像纹理`, `映射`, `凹凸`
- **[罐体 UV 展开与纹素密度统一](./zh-CN/uv-seams-texel-density/SKILL.md)** — 把圆柱切成侧壁和端盖，统一孤岛比例，按贴图分辨率设置间隔。 `UV 展开`, `缝合边`, `纹素密度`, `拼排孤岛`
