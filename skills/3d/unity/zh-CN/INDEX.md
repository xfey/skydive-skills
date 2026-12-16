# Unity Editor 技能索引（简体中文）

Unity 6 编辑器功能参考，涵盖场景搭建、渲染、动画、界面、物理模拟、性能分析与构建。

## 场景

- **[Scene 视图聚焦、环绕与飞越](./scene-navigation/SKILL.md)**
  - 指定环绕中心、跟随移动对象并调节飞越速度，保持场景摄像机的变换不变。
  - `场景编辑` · `Scene View` · `Flythrough` · `Frame Selected`
- **[工具覆盖层、轴心位置与控制柄坐标系](./transform-overlays/SKILL.md)**
  - 分别控制多选旋转中心和操纵轴方向。
  - `场景编辑` · `Overlays` · `Pivot` · `Center` · `Local` · `Global`
- **[顶点对齐与碰撞体表面对齐](./vertex-surface-snap/SKILL.md)**
  - 使用网格顶点作为临时拖动点，或将控制柄投到碰撞体表面。
  - `场景编辑` · `Move` · `Vertex Snapping` · `Surface Snapping`
- **[绝对网格对齐与增量变换](./grid-increments/SKILL.md)**
  - 按步长保留初始偏移，或沿指定世界轴消除偏移。
  - `场景编辑` · `Grid and Snap` · `Global` · `Align Selected`
- **[Search 搜索提供程序、筛选与保存查询](./search-providers/SKILL.md)**
  - 限定场景、项目资源或菜单命令的搜索范围，并复用查询表达式。
  - `场景编辑` · `Search All` · `Hierarchy` · `Project` · `Queries`
- **[场景可见性、隔离与拾取锁定](./visibility-picking/SKILL.md)**
  - 隐藏层级分支、防止误选可见几何体，并穿透重叠网格选择对象。
  - `场景编辑` · `Hierarchy` · `Scene Visibility` · `Scene Picking` · `Isolation`
- **[选择回看、检视面板锁定与调试模式](./inspector-selection/SKILL.md)**
  - 保留先前选项并排比较，查看普通检视面板隐藏的序列化字段。
  - `场景编辑` · `Inspector` · `Selection History` · `Properties` · `Debug`
- **[检视面板数值表达式与多选线性分布](./inspector-expressions/SKILL.md)**
  - 在数值字段中为不同值批量加偏移，等距分配坐标或逐对象随机取值。
  - `场景编辑` · `Inspector` · `Numeric Fields` · `Multi-edit` · `Linear Ramp`
- **[叠加加载、活动场景与联合烘焙](./multi-scene/SKILL.md)**
  - 指定新根对象的归属，单独保存场景，区分卸载与移除。
  - `场景编辑` · `Multi-Scene Editing` · `Set Active Scene` · `Lighting`
- **[播放模式的域与场景重新加载](./play-mode-reload/SKILL.md)**
  - 比较反复进入播放模式时的启动耗时与状态重置范围。
  - `场景编辑` · `Enter Play Mode` · `Domain Reload` · `Scene Reload` · `Editor`

## 资源

- **[预制件模式的单独编辑与上下文编辑](./prefab-mode/SKILL.md)**
  - 对照周围环境编辑预制件资源，预览实例差异。
  - `资源管理` · `Prefab Mode` · `Context` · `Auto Save`
- **[应用与还原预制件实例覆盖](./prefab-overrides/SKILL.md)**
  - 追踪改动字段对应的资源，选择属性、组件或整个实例作为操作范围。
  - `资源管理` · `Prefab` · `Overrides` · `Apply All` · `Revert`
- **[预制件变体与嵌套资源归属](./variants-nesting/SKILL.md)**
  - 区分继承属性与子资源链接，将覆盖写入正确层级。
  - `资源管理` · `Prefab Variant` · `Nested Prefab` · `Base`
- **[嵌套预制件与变体的解压缩层级](./prefab-unpack/SKILL.md)**
  - 解除外层实例关联、保留变体基础链接，或一次移除所有嵌套预制件连接。
  - `资源管理` · `Prefab` · `Unpack` · `Unpack Completely` · `Variant`
- **[预设排除项与导入器默认筛选](./import-presets/SKILL.md)**
  - 保存部分导入设置，依次叠加通用默认值与路径专用预设。
  - `资源管理` · `Presets` · `Preset Manager` · `Filter` · `Importer`
- **[FBX 比例、骨架类型与 Avatar 来源](./model-rig-import/SKILL.md)**
  - 先处理源单位和根节点，再决定模型间如何共用动画。
  - `资源管理` · `Model Importer` · `Rig` · `Generic` · `Humanoid`
- **[FBX 材质重映射与光照贴图 UV 图表](./model-materials-uv/SKILL.md)**
  - 分离内嵌资源，为烘焙生成有间距且互不重叠的 UV。
  - `资源管理` · `FBX` · `Extract Materials` · `Lightmap UVs` · `Pack Margin`
- **[纹理色彩空间、透明通道与多级渐远纹理](./texture-color-mips/SKILL.md)**
  - 保留线性遮罩数值，减少透明边缘杂色并控制远处采样。
  - `资源管理` · `Texture Importer` · `sRGB` · `Mipmaps` · `Alpha`
- **[平台纹理覆盖、ASTC 块、BC7 与 Crunch](./texture-platforms/SKILL.md)**
  - 区分显存块预算与下载压缩，按平台选择纹理尺寸。
  - `资源管理` · `Texture Importer` · `Compression` · `ASTC` · `BC7` · `Crunch`
- **[精灵编辑器边框与九宫格缩放](./sprite-nine-slice/SKILL.md)**
  - 固定四角，分别拉伸或平铺边缘与中心区域。
  - `资源管理` · `Sprite Editor` · `9-slice` · `Sprite Renderer` · `Sliced`
- **[Addressables 分组、资源包打包与配置文件](./addressables-groups/SKILL.md)**
  - 控制资源如何合包，按配置解析本地或远程构建与加载路径。
  - `资源管理` · `Addressables` · `Groups` · `Profiles` · `Bundle Mode`
- **[包管理器注册表、Git 与本地来源](./package-sources/SKILL.md)**
  - 按命名空间解析包、固定 Git 修订版本或引用本地包清单。
  - `资源管理` · `Package Manager` · `Unity Registry` · `Git` · `Scoped Registries`

## 渲染特效

- **[URP 资源、渲染器列表与摄像机覆盖](./urp-renderer-assets/SKILL.md)**
  - 从项目默认渲染管线追踪到单台摄像机使用的渲染器。
  - `渲染特效` · `URP Asset` · `Universal Renderer` · `Graphics` · `Quality`
- **[Render Objects 通道筛选与深度覆盖](./render-objects/SKILL.md)**
  - 安排额外绘制，按需保留原材质属性并利用现有深度筛选像素。
  - `渲染特效` · `URP` · `Render Objects` · `Renderer Feature` · `Depth Test`
- **[贴花渲染器功能与投影器边界](./decal-projection/SKILL.md)**
  - 确定贴花投射范围，区分投影器尺寸与纹理裁剪。
  - `渲染特效` · `URP` · `Decal Projector` · `DBuffer` · `UV`
- **[屏幕空间环境光遮蔽的输入、半径与采样成本](./ssao/SKILL.md)**
  - 选择法线来源，平衡接触细节、分辨率、采样与模糊成本。
  - `渲染特效` · `URP` · `SSAO` · `Depth Normals` · `Downsample`
- **[URP 全局与局部体积混合](./volume-blending/SKILL.md)**
  - 按摄像机遮罩、距离、权重和优先级解析后期处理覆盖。
  - `渲染特效` · `Volume Profile` · `Blend Distance` · `Weight` · `Priority`
- **[基础与叠加摄像机堆叠及深度](./camera-stacking/SKILL.md)**
  - 排列摄像机输出、划分可见层，决定叠加摄像机是否继承深度。
  - `渲染特效` · `URP` · `Camera Stack` · `Culling Mask` · `Clear Depth`
- **[Shader Graph 黑板属性与子图](./shader-properties/SKILL.md)**
  - 公开材质输入，将重复节点链转换成带类型端口的可复用子图。
  - `渲染特效` · `Shader Graph` · `Blackboard` · `Sub Graph` · `Exposed`
- **[Shader Graph 透明混合、透明裁剪与深度写入](./shader-surface/SKILL.md)**
  - 区分片元丢弃与透明混合，控制保留像素对后续绘制的影响。
  - `渲染特效` · `URP` · `Alpha Clipping` · `Transparent` · `Depth Write`
- **[材质变体继承与属性锁定](./material-variants/SKILL.md)**
  - 传播共享材质值，同时限制后代变体对特定属性的修改。
  - `渲染特效` · `Material Variant` · `Parent` · `Lock in children`
- **[粒子发射、生命周期曲线与子发射器](./particle-modules/SKILL.md)**
  - 估算存活粒子数，按归一化年龄控制大小并串联事件爆发。
  - `渲染特效` · `Particle System` · `Emission` · `Curves` · `Sub Emitters`
- **[视觉效果图上下文、容量与边界](./vfx-contexts/SKILL.md)**
  - 沿 GPU 上下文追踪粒子数据，排查边界过小导致的剔除。
  - `渲染特效` · `VFX Graph` · `Spawn` · `Initialize` · `Update` · `Output`

## 光照

- **[光照浏览器与混合光照模式](./light-modes/SKILL.md)**
  - 比较各烘焙模式下的直接光、间接反弹与静态阴影。
  - `光照烘焙` · `Light Explorer` · `Mixed` · `Baked Indirect` · `Shadowmask` · `Subtractive`
- **[渐进 GPU 烘焙与纹素密度](./progressive-lightmaps/SKILL.md)**
  - 按渲染器分配光照贴图面积，区分图集容量问题与采样噪点。
  - `光照烘焙` · `Lighting Settings` · `Progressive GPU` · `Lightmap Resolution` · `Texels`
- **[光照贴图采样、过滤与曝光预览](./lightmap-filtering/SKILL.md)**
  - 先判断直接光、间接光与环境光遮蔽的噪点来源，再平滑烘焙结果。
  - `光照烘焙` · `Lightmaps` · `Filtering` · `Denoiser` · `Exposure`
- **[自适应探针体积、间距与烘焙集](./adaptive-probe-volumes/SKILL.md)**
  - 布置自适应辐照度采样，调整疏密区域并联合烘焙多场景。
  - `光照烘焙` · `URP` · `APV` · `Probe Spacing` · `Baking Set`
- **[光照探针组布置与插值](./light-probe-groups/SKILL.md)**
  - 用三维探针包围移动接收物，并稳定采样位置。
  - `光照烘焙` · `Light Probe Group` · `Blend Probes` · `Anchor Override`
- **[反射探针捕捉、影响范围与盒投影](./reflection-probes/SKILL.md)**
  - 分开控制立方体贴图视点与影响盒，并分摊实时更新成本。
  - `光照烘焙` · `Reflection Probe` · `Cubemap` · `Box Projection` · `Time Slicing`
- **[URP 渲染层与自定义投影层](./rendering-layers/SKILL.md)**
  - 独立于摄像机可见性分配光照与贴花，分别指定受光物和投影物。
  - `光照烘焙` · `Rendering Layers` · `Light Layers` · `Custom Shadow Layers`
- **[遮挡剔除烘焙单元与可视化](./occlusion-bake/SKILL.md)**
  - 区分遮挡物与被遮挡物，保留小开口并从摄像机单元检查可见性。
  - `光照烘焙` · `Occlusion Culling` · `Occluder Static` · `Occludee Static` · `Visualization`

## 动画

- **[动画窗口关键帧表（Dopesheet）录制与关键帧时序](./animation-dopesheet/SKILL.md)**
  - 录制属性变化、同步移动多轨关键帧或拉伸时间范围，保留数值。
  - `动画` · `Animation Window` · `Dopesheet` · `Record` · `Preview`
- **[动画曲线、断开切线与过冲](./animation-curves/SKILL.md)**
  - 从斜率读取速度，分别控制关键帧的入射与离开速率。
  - `动画` · `Animation` · `Curves` · `Clamped Auto` · `Tangents`
- **[导入剪辑区间、循环与根运动](./clip-root-motion/SKILL.md)**
  - 切分导入动作，决定哪些位移保持在姿势中、哪些驱动场景变换。
  - `动画` · `FBX` · `Loop Pose` · `Root Transform` · `Apply Root Motion`
- **[人形 Avatar 映射与动画重定向](./humanoid-retarget/SKILL.md)**
  - 用统一姿势校验不同骨架，在不同比例的模型间复用动画控制器。
  - `动画` · `Humanoid` · `Avatar` · `Mapping` · `Retargeting`
- **[动画器过渡条件、退出时间与中断](./animator-transitions/SKILL.md)**
  - 以归一化时间限制过渡，决定哪些竞争过渡可以打断混合。
  - `动画` · `Animator` · `Exit Time` · `Interruption Source` · `Conditions`
- **[动画器子状态机与进出路径](./sub-state-machines/SKILL.md)**
  - 将状态分组，保留条件入口与父级退出路径。
  - `动画` · `Animator` · `Sub-State Machine` · `Entry` · `Exit` · `Any State`
- **[混合树阈值与二维运动分布](./blend-trees/SKILL.md)**
  - 将运动分布在数轴或双参数平面，预览插值权重。
  - `动画` · `Blend Tree` · `1D` · `2D Freeform Directional` · `Cartesian`
- **[动画器层权重、Avatar 遮罩与 IK 通道](./animator-layers/SKILL.md)**
  - 将动作限制到指定骨骼，区分替换姿势和叠加增量。
  - `动画` · `Animator Layers` · `Override` · `Additive` · `Avatar Mask` · `IK Pass`

## 过场

- **[Timeline 绑定、激活轨道与控制轨道](./timeline-bindings/SKILL.md)**
  - 区分可复用的轨道时序和场景绑定，分别控制激活区间与嵌套播放。
  - `镜头序列` · `Timeline` · `Playable Director` · `Activation Track` · `Control Track`
- **[Timeline 轨道偏移、剪辑匹配与外推](./timeline-offsets/SKILL.md)**
  - 对齐剪辑切点的根节点轨迹，指定空隙中的动画来源。
  - `镜头序列` · `Animation Track` · `Track Offsets` · `Match Offsets` · `Extrapolation`
- **[信号轨道、发射标记与接收器响应](./timeline-signals/SKILL.md)**
  - 将时间标记连接到检视面板事件，控制跳播和循环时的发送。
  - `镜头序列` · `Timeline` · `Signal Track` · `Signal Emitter` · `Signal Receiver`
- **[Cinemachine 3 跟踪、构图与噪波](./cinemachine-tracking/SKILL.md)**
  - 将旧版虚拟摄像机控制对应到第三版的位置、旋转与噪波组件。
  - `镜头序列` · `Cinemachine Camera` · `Body` · `Aim` · `Noise` · `Tracking Target`
- **[Cinemachine Brain 优先级、混合与时间轴镜头](./cinemachine-blends/SKILL.md)**
  - 通过通道与优先级选择活动摄像机，或在 Timeline 中明确指定镜头时长。
  - `镜头序列` · `Cinemachine Brain` · `Priority` · `Custom Blends` · `Timeline`

## 界面物理

- **[画布渲染模式与屏幕尺寸匹配](./canvas-scaling/SKILL.md)**
  - 选择屏幕或世界空间渲染，预测参考像素在不同比例屏幕上的缩放。
  - `界面与物理` · `uGUI` · `Canvas` · `Canvas Scaler` · `Match Width Or Height`
- **[矩形变换锚点、拉伸与轴心预设](./rect-anchors/SKILL.md)**
  - 读懂归一化锚点跨度、像素偏移与预设组合键。
  - `界面与物理` · `uGUI` · `Rect Transform` · `Anchor Presets` · `Pivot`
- **[布局组、弹性尺寸与内容大小适配器](./layout-sizing/SKILL.md)**
  - 按顺序分配可用空间，解决矩形变换同轴多重驱动。
  - `界面与物理` · `uGUI` · `Layout Group` · `Layout Element` · `Content Size Fitter`
- **[UI Builder 层级、UXML 与可复用 USS 类](./ui-builder-styles/SKILL.md)**
  - 分离文档结构与共享样式，排查类选择器被内联值覆盖的问题。
  - `界面与物理` · `UI Toolkit` · `UI Builder` · `UXML` · `USS`
- **[UI Toolkit 弹性布局轴向、增长与绝对边距](./ui-flex-layout/SKILL.md)**
  - 沿行列分配剩余空间，让覆盖元素脱离常规布局。
  - `界面与物理` · `UI Builder` · `Flex Grow` · `Align Items` · `Justify Content`
- **[物理层碰撞矩阵与碰撞体覆盖](./collision-layers/SKILL.md)**
  - 全局筛选三维接触组合，再检查碰撞体特例与触发器行为。
  - `界面与物理` · `Physics` · `Layer Collision Matrix` · `Collider` · `Layer Overrides`
- **[刚体插值、碰撞检测模式与复合形状](./rigidbody-colliders/SKILL.md)**
  - 确定运动控制方式，用多个简单形状组成刚体并减少穿透。
  - `界面与物理` · `Rigidbody` · `Compound Collider` · `Interpolation` · `CCD`
- **[物理材质摩擦、弹性与合并规则](./physics-materials/SKILL.md)**
  - 根据两个接触碰撞体的物理材质推算摩擦与反弹系数。
  - `界面与物理` · `Physics Material` · `Friction` · `Bounciness` · `Combine`
- **[铰链锚点、角度限制与可配置关节](./joint-constraints/SKILL.md)**
  - 对齐两个刚体坐标系，限制旋转弧段并区分约束与驱动。
  - `界面与物理` · `Hinge Joint` · `Connected Body` · `Limits` · `Configurable Joint`
- **[导航网格表面收集范围与代理净空](./navmesh-surface/SKILL.md)**
  - 按代理类型烘焙通行净空，限定各表面收集的几何体。
  - `界面与物理` · `AI Navigation` · `NavMeshSurface` · `Agent Type` · `Voxel Size`
- **[导航区域成本、链接与障碍物雕刻](./navmesh-areas/SKILL.md)**
  - 区分路径偏好与禁行区域，以及局部避障与路径重算。
  - `界面与物理` · `NavMesh` · `Area Mask` · `NavMesh Link` · `Carve`

## 分析构建

- **[性能分析器目标、编辑器开销与深度分析](./profiler-capture/SKILL.md)**
  - 采集有代表性的播放器帧，分辨编辑器与分析工具自身的开销。
  - `分析与构建` · `Profiler` · `Play Mode` · `EditorLoop` · `Deep Profile` · `Development Build`
- **[CPU 时间轴、层级视图与分配调用栈](./cpu-profiler/SKILL.md)**
  - 按时间查看并行采样，再定位总耗时、自身耗时与内存分配。
  - `分析与构建` · `CPU Usage` · `Timeline` · `Hierarchy` · `Self ms` · `GC.Alloc`
- **[GPU 用时与渲染模块计数器](./gpu-rendering/SKILL.md)**
  - 结合图形 API 支持情况，对照 GPU 耗时、几何量与状态切换。
  - `分析与构建` · `GPU Usage` · `Rendering` · `SetPass Calls` · `Batches`
- **[帧调试器逐步绘制与 SRP 批次中断](./frame-debugger/SKILL.md)**
  - 查找改变渲染目标的绘制事件，读取相邻 SRP 批次断开的原因。
  - `分析与构建` · `Frame Debugger` · `SRP Batcher` · `Draw Calls` · `Shader Keywords`
- **[URP 渲染调试器视图与游戏统计](./rendering-debugger/SKILL.md)**
  - 单独检查过度绘制、材质通道和光照贡献，同时查看帧计数器。
  - `分析与构建` · `Rendering Debugger` · `Stats` · `Overdraw` · `Material Override`
- **[内存分析器快照对比与引用追踪](./memory-snapshots/SKILL.md)**
  - 对比同等播放器状态下的对象留存数量和大小，追踪引用归属。
  - `分析与构建` · `Memory Profiler` · `Snapshots` · `Unity Objects` · `References`
- **[输入动作资源、组合绑定与控制方案](./input-actions/SKILL.md)**
  - 按上下文组织输入，组合方向键并按设备方案筛选绑定。
  - `分析与构建` · `Input System` · `Action Maps` · `Bindings` · `Control Schemes`
- **[平台质量级别默认值与图形设置](./quality-levels/SKILL.md)**
  - 选择随包发布的质量级别，设置平台启动默认值并追踪继承的渲染设置。
  - `分析与构建` · `Project Settings` · `Quality Levels` · `Graphics` · `VSync`
- **[脚本执行顺序优先级与事件阶段](./execution-order/SKILL.md)**
  - 在各事件阶段排列已有组件类型，理解同优先级下的顺序限制。
  - `分析与构建` · `Project Settings` · `Script Execution Order` · `Default Time`
- **[Unity 6 构建配置文件、场景顺序与覆盖](./build-profiles/SKILL.md)**
  - 分离目标配置、覆盖共享场景列表并确认构建的启动场景。
  - `分析与构建` · `Build Profiles` · `Scene List` · `Switch Profile` · `Development Build`
- **[播放器设置、IL2CPP 与托管代码剥离](./player-backend/SKILL.md)**
  - 选择目标后端，分清链接器剥离强度与原生构建配置。
  - `分析与构建` · `Player Settings` · `IL2CPP` · `Mono` · `Managed Stripping Level`
