# Bambu Studio — Skills Index

Prepare multi-plate 3D prints, tune FDM toolpaths, map AMS filaments and control Bambu Lab printers.

拓竹多盘模型准备、FDM 切片调优、AMS 耗材匹配与打印机控制。

- **Category**: `3d`
- **Languages**: `en`, `zh-CN`
- **Skills**: 68

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Prepare

- **[3MF projects and geometry import](./en/project-files/SKILL.md)** — Choose what survives a transfer between projects and save a reusable plate layout. `.3mf`, `Open as project`, `Import geometry only`, `Save Project`, `⌘S`
- **[STEP tessellation and assembly positions](./en/step-import/SKILL.md)** — Balance chord error and triangle count when converting CAD surfaces for slicing. `.step`, `.stp`, `Linear Deflection`, `Angle Deflection`, `Preferences`
- **[Plate selection, locking and slicing](./en/plates/SKILL.md)** — Move objects across plates and control which layout participates in global operations. `Add plate`, `Lock current plate`, `Slice plate`, `Slice all`, `Preview`
- **[Auto-arrange scope, spacing and rotation](./en/arrange/SKILL.md)** — Pack one plate or redistribute unlocked objects while controlling separation. `Arrange all objects`, `Shift+A`, `Arrange objects on selected plates`, `Arrange options`, `Spacing`
- **[Build plate type and temperature lookup](./en/bed-type/SKILL.md)** — Match the working surface to the filament temperature row and per-plate override. `Printer`, `Bed type`, `Cool Plate`, `Engineering Plate`, `Bambu Cool Plate SuperTack`
- **[Auto orientation and Lay on face](./en/orient-face/SKILL.md)** — Compare automatic orientation with placing a specific planar face on the bed. `Auto orient`, `Lay on face`, `Rotate`
- **[Move and rotate in local or world axes](./en/move-rotate/SKILL.md)** — Position a part relative to its parent and distinguish translation from rotation. `Move`, `Position`, `World coordinates`, `Object coordinates`, `Objects`
- **[Uniform scale, axis ratios and exact size](./en/scale-size/SKILL.md)** — Set a bounding dimension in millimetres or rescale independent axes by percentage. `Scale`, `Size`, `uniform scale`
- **[Measure edges, diameters and offsets](./en/measure/SKILL.md)** — Read geometric features and separate true distance from its XYZ components. `Measure`, `Shift + left-click`, `Esc`, `Distance XYZ`

### Geometry

- **[Split shells and merge objects](./en/split-merge/SKILL.md)** — Keep multipart registration for coloring or separate shells for independent placement. `Split to objects`, `Split to parts`, `Objects`, `Cut`, `Merge`
- **[Assemble by points or faces](./en/assemble/SKILL.md)** — Constrain relative distance, face alignment and center coincidence between parts. `Assemble`, `Merge`, `Point and point assembly`, `Shift`, `Face and face assembly`
- **[Planar cut and output orientation](./en/planar-cut/SKILL.md)** — Position the plane, retain selected sides and choose separate objects or registered parts. `Cut`, `Mode`, `Planar`, `Height`, `Movement`
- **[Plug, dowel and snap connectors](./en/cut-connectors/SKILL.md)** — Lay out connector holes and tune lateral clearance separately from seating depth. `Cut`, `Planar`, `Add connectors`, `Cut to parts`, `Plug`
- **[Dovetail groove and sliding clearance](./en/dovetail/SKILL.md)** — Shape an interlocking cut and reserve enough material around the socket. `Cut`, `Mode`, `Dovetail`, `Groove`, `Width`
- **[Mesh Boolean operands and results](./en/mesh-boolean/SKILL.md)** — Control operand order for difference and distinguish union from intersection. `Mesh Boolean`, `Union`, `Merge`, `Difference`, `Intersection`
- **[Editable cavities with negative parts](./en/negative-parts/SKILL.md)** — Subtract a primitive or imported mesh only from its parent at slice time. `Add negative part`, `Cylinder`, `Load...`, `Objects`, `Slice plate`
- **[Local infill, wall and speed modifiers](./en/modifiers/SKILL.md)** — Override process values inside an overlap or across a band of heights. `Add modifier`, `Cube`, `Objects`, `Strength`, `Sparse infill density`
- **[Raised, engraved and flush text](./en/text-shape/SKILL.md)** — Control font, surface wrap and how glyphs intersect a model. `Text shape`, `Input text`, `Font size`, `Text Gap`, `Angle`
- **[SVG relief, cutouts and surface projection](./en/svg-shapes/SKILL.md)** — Scale vector outlines, place them on curved faces and switch volume roles. `Add part`, `SVG`, `Add SVG part`, `Edit SVG`, `Depth`
- **[Non-manifold repair and mesh simplification](./en/mesh-repair/SKILL.md)** — Resolve open boundaries and reduce triangle count without losing critical edges. `Objects`, `Fix model`, `Simplify Model`, `Detail level`, `Decimate ratio`

### Quality

- **[Global process and object overrides](./en/process-scope/SKILL.md)** — Apply shared defaults, edit several objects and trace an unexpected local value. `Objects`, `Strength`, `Wall loops`, `Sparse infill density`, `Plate Settings`
- **[Layer height and extrusion width](./en/layer-profile/SKILL.md)** — Separate vertical sampling from the width of each type of extrusion. `Quality`, `Layer height`, `Initial layer height`, `Line width`, `Default`
- **[Adaptive layer height and Z curve editing](./en/variable-layers/SKILL.md)** — Concentrate thin layers on slopes, brush a height band and smooth transitions. `Variable layer height`, `Quality / Speed`, `Adaptive`, `Shift + left`, `Shift + right`
- **[Classic and Arachne thin walls](./en/wall-generator/SKILL.md)** — Compare fixed extrusion widths and variable-width paths at tapered edges. `Quality`, `Wall generator`, `Classic`, `Strength`, `Detect thin wall`
- **[Wall order and overhang anchoring](./en/wall-order/SKILL.md)** — Choose which perimeter prints first and where the outside line finds support. `Quality`, `Order of walls`, `Strength`, `Wall loops`, `inner/outer`
- **[Seam position and painted constraints](./en/seam-placement/SKILL.md)** — Steer layer starts with automatic placement, enforced regions and blockers. `Quality`, `Seam`, `Seam position`, `Aligned`, `Nearest`
- **[Scarf seam ramps and corner selection](./en/scarf-seams/SKILL.md)** — Set the material ramp and let the process decide where to use it. `Filament`, `Filament settings`, `Filament scarf seam settings`, `Scarf seam type`, `Contour`
- **[Ironing scope, flow and pass spacing](./en/ironing/SKILL.md)** — Smooth exposed horizontal faces while controlling material buildup and extra time. `Quality`, `Ironing`, `Ironing Type`, `Top surfaces`, `Topmost surface`
- **[Hole, contour and elephant foot compensation](./en/xy-compensation/SKILL.md)** — Correct measured radial errors separately from first-layer spread. `Quality`, `Precision`, `X-Y hole compensation`, `X-Y contour compensation`, `Elephant foot compensation`

### Strength

- **[Wall loops and solid shell thickness](./en/shells/SKILL.md)** — Size perimeter bands and maintain a minimum roof or floor thickness. `Strength`, `Walls`, `Wall loops`, `Top/bottom shells`, `Top shell layers`
- **[Sparse infill density and pattern geometry](./en/infill-patterns/SKILL.md)** — Compare continuous, crossing and branching paths under a solid roof. `Strength`, `Sparse infill`, `Sparse infill density`, `Sparse infill pattern`, `Rectilinear`
- **[Infill combination and wall contact](./en/combine-infill/SKILL.md)** — Print thicker sparse layers while preserving fine perimeter steps. `Strength`, `Infill combination`, `Preview`, `Flow`, `Infill/Wall overlap`
- **[Feature speeds and acceleration limits](./en/speed-acceleration/SKILL.md)** — Set wall and travel targets and understand speed loss on short segments. `Speed`, `Other layers speed`, `Initial layer speed`, `Outer wall`, `Inner wall`
- **[Overhang speed bands and bridges](./en/overhang-speed/SKILL.md)** — Read unsupported line percentages and tune complete spans separately. `Speed`, `Slow down for overhang`, `Overhang speed`, `0 mm/s`, `Bridge`
- **[Spiral vase and continuous Z motion](./en/spiral-vase/SKILL.md)** — Convert a single outline into a continuous wall while retaining a solid base. `Others`, `Special mode`, `Spiral vase`, `Wall loops`, `Top shell layers`
- **[By layer or by object and head clearance](./en/sequence/SKILL.md)** — Order complete objects and interpret the XY and height limits of sequential printing. `Others`, `Special mode`, `Print sequence`, `By layer`, `By object`
- **[Fuzzy skin texture and dimensional limits](./en/fuzzy-skin/SKILL.md)** — Restrict surface noise to selected outlines and control the scale of texture. `Others`, `Special mode`, `Fuzzy Skin`, `Contour`, `Contour and hole`

### Supports

- **[Normal or tree supports and automatic detection](./en/support-types/SKILL.md)** — Choose support geometry, overhang threshold and allowed contact origins. `Support`, `Enable support`, `Type`, `normal(auto)`, `tree(auto)`
- **[Tree styles and branch geometry](./en/tree-styles/SKILL.md)** — Choose Slim, Strong, Organic or Hybrid and adjust reach and stiffness. `Support`, `Type`, `tree(auto)`, `tree(manual)`, `Style`
- **[Support painting and angle-limited fill](./en/support-paint/SKILL.md)** — Paint enforcers and blockers on connected facets and isolate hidden faces. `Supports Painting`, `Enforce supports`, `Block supports`, `Shift + left`, `Circle`
- **[Support gaps and dense interface layers](./en/support-gap/SKILL.md)** — Tune separation vertically and laterally while supporting the first model lines. `Support`, `Top Z distance`, `Bottom Z distance`, `Support/object xy distance`, `Top interface layers`
- **[Dedicated support interface filament](./en/support-filament/SKILL.md)** — Assign a release material only to contact layers and control zero-gap support. `Support`, `Support filament`, `Support/raft base`, `Support/raft interface`, `Support for PLA`
- **[Outer, inner and mouse-ear brims](./en/brim-ears/SKILL.md)** — Extend adhesion around a perimeter or add removable pads to selected corners. `Others`, `Brim type`, `Auto`, `No-brim`, `Outer brim only`
- **[Skirt loops and raft separation](./en/skirt-raft/SKILL.md)** — Distinguish a detached priming outline from a foundation under the model. `Others`, `Skirt loops`, `Skirt distance`, `Skirt height`, `Support`

### AMS

- **[Color brushes, facets and edge-aware fill](./en/color-paint/SKILL.md)** — Paint visible or hidden facets, fill connected faces and clean gaps. `Color Painting`, `1–9`, `Circle`, `Sphere`, `Triangle`
- **[AMS synchronization and print mapping](./en/ams-mapping/SKILL.md)** — Bring physical spool data into a project and map sliced material IDs to loaded slots. `Device`, `Select printer`, `AMS`, `Synchronize filament list from AMS`, `Sync AMS and nozzle information`
- **[Filament order by layer range](./en/filament-order/SKILL.md)** — Set first-layer priority and change color order within selected later intervals. `plate gear`, `Plate Settings`, `First layer filament sequence`, `Auto`, `Customize`
- **[Directional flushing volumes and multiplier](./en/flush-matrix/SKILL.md)** — Read each source-to-destination transition and scale calculated purge volumes. `Filament`, `Flushing volumes`, `from`, `to`, `Re-calculate`
- **[Flush into infill, supports or a selected object](./en/flush-options/SKILL.md)** — Redirect transition material to usable paths and estimate what remains as waste. `Others`, `Flush options`, `Flush into objects' infill`, `Flush into objects' support`, `Objects`
- **[Prime tower width, ribs and material volume](./en/prime-tower/SKILL.md)** — Reserve tower space and separate nozzle priming from color flushing. `Others`, `Prime tower`, `Enable`, `Rib wall`, `Width`
- **[Pause and change filament at a layer](./en/layer-events/SKILL.md)** — Place a manual intervention or an automatic material switch before the chosen layer. `Slice plate`, `Preview`, `right Z slider`, `Add Pause`, `Change Filament`

### Filament

- **[Custom printer and nozzle profiles](./en/custom-printer/SKILL.md)** — Define the printable envelope and generate matching material and process choices. `Printer`, `Create printer`, `Create Printer`, `Create Nozzle for Existing Printer`, `Nozzle Diameter`
- **[User presets and project settings](./en/preset-library/SKILL.md)** — Keep printer, material and process copies distinct from settings embedded in a 3MF. `Printer`, `Edit preset`, `User Preset`, `Save preset`
- **[Nozzle and bed temperatures by layer](./en/temperatures/SKILL.md)** — Edit the active surface row and distinguish recommendations from actual targets. `Filament`, `Filament settings`, `Print temperature`, `Recommended nozzle temperature`, `Nozzle`
- **[Maximum volumetric speed and feed limits](./en/volumetric-speed/SKILL.md)** — Estimate achievable linear speed from bead size and the material flow ceiling. `Filament`, `Filament settings`, `Volumetric speed limitation`, `Max volumetric speed`, `mm³/s`
- **[Cooling thresholds, overhangs and auxiliary air](./en/cooling/SKILL.md)** — Map layer duration to fan speed and separate bridge cooling from auxiliary airflow. `Filament`, `Filament settings`, `Cooling`, `Part cooling fan`, `Initial layer fan`
- **[Retraction overrides and Z hop](./en/retraction/SKILL.md)** — Set filament pullback, travel threshold and nozzle lift independently. `Filament`, `Filament settings`, `Setting Overrides`, `Retraction`, `Length`
- **[Flow Dynamics and pressure advance K](./en/flow-dynamics/SKILL.md)** — Select a K factor from line or corner transitions and bind it to the correct filament. `Calibration`, `Flow Dynamics`, `Manual Calibration`, `Pattern`, `Line`
- **[Flow Rate calibration and ratio refinement](./en/flow-rate/SKILL.md)** — Read coarse and fine top-surface samples and save a calibrated filament preset. `Calibration`, `Flow Rate`, `Manual Calibration`, `Complete Calibration`, `Calibration1`

### Output

- **[Layer isolation and toolpath playback](./en/preview-sliders/SKILL.md)** — Use the vertical layer window and horizontal move slider to locate a specific extrusion. `Slice plate`, `Preview`, `Slice all`, `Jump to Layer`
- **[Line types, floating regions and thin features](./en/path-inspection/SKILL.md)** — Separate travel moves from printed paths and trace missing support one layer down. `Preview`, `Color Scheme`, `Line Type`, `Outer wall`, `Inner wall`
- **[Speed, flow and thermal color schemes](./en/color-schemes/SKILL.md)** — Correlate material, extrusion dimensions and cooling at one location on a layer. `Preview`, `Color Scheme`, `Filament`, `Speed`, `Flow`
- **[Time and filament estimates by plate](./en/slice-estimates/SKILL.md)** — Compare path costs and separate model material, flushing and tower overhead. `Slice plate`, `Preview`, `Slicing Result`, `Line Type`, `Flushed`
- **[Sliced 3MF, G-code, Send and Print plate](./en/export-job/SKILL.md)** — Choose an editable project, local machine instructions, queued transfer or immediate print. `Preview`, `Print plate`, `Bed Leveling`, `Send`, `Send all`
- **[LAN-only printer connection and storage](./en/lan-only/SKILL.md)** — Connect by local discovery or access code and distinguish local transfers from cloud jobs. `LAN Only`, `Access Code`, `Device`, `Bind with Access Code`, `Connect`
- **[Device status, speed and temperature overrides](./en/device-controls/SKILL.md)** — Read live temperatures and AMS status and apply a runtime speed level. `Device`, `Select printer`, `Status`, `Control`, `AMS`
- **[Live camera and timelapse modes](./en/camera-timelapse/SKILL.md)** — Start a live view and account for the extra travel and tower in smooth capture. `Device`, `Status`, `camera pane`, `Others`, `Special mode`
- **[Skip a failed object during printing](./en/skip-objects/SKILL.md)** — Exclude selected footprints from the remaining job while continuing other objects. `Device`, `Status`, `active print`, `Parts Skip`, `Skip Objects`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 准备

- **[3MF 项目与模型导入](./zh-CN/project-files/SKILL.md)** — 区分项目与模型数据，保留可复用的多盘布局。 `.3mf`, `按项目打开`, `仅导入模型数据`, `保存项目`, `⌘S`
- **[STEP 网格精度与装配位置](./zh-CN/step-import/SKILL.md)** — 将 CAD 曲面转为切片网格时平衡弦高误差与三角形数量。 `.step`, `.stp`, `线偏转值`, `角偏转值`, `偏好设置`
- **[多盘选择、锁定与切片](./zh-CN/plates/SKILL.md)** — 跨盘移动对象，指定参与全局整理的盘。 `添加新盘`, `锁定当前盘`, `切片单盘`, `切片所有盘`, `预览`
- **[自动摆放范围、间距与旋转](./zh-CN/arrange/SKILL.md)** — 整理单盘或重新分配未锁定的对象，控制间距。 `全局整理`, `Shift+A`, `单盘整理`, `自动摆放选项`, `间距`
- **[打印板类型与温度对应](./zh-CN/bed-type/SKILL.md)** — 按实际工作面选择耗材温度行与单盘覆盖值。 `打印机`, `打印板类型`, `低温打印板`, `工程材料打印板`, `增稳低温打印板`
- **[自动朝向与选择底面](./zh-CN/orient-face/SKILL.md)** — 比较自动朝向与手动指定贴板面。 `自动朝向`, `选择底面`, `旋转`
- **[世界坐标与物体坐标下的移动旋转](./zh-CN/move-rotate/SKILL.md)** — 相对父对象定位零件，区分平移与旋转。 `移动`, `位置`, `世界坐标`, `物体坐标`, `对象`
- **[等比例缩放、单轴比例与精确尺寸](./zh-CN/scale-size/SKILL.md)** — 用毫米指定包围尺寸，或按百分比分别缩放各轴。 `缩放`, `大小`, `等比例缩放`
- **[测量边长、直径与偏移](./zh-CN/measure/SKILL.md)** — 读取几何特征，区分直线距离与 XYZ 分量。 `测量`, `Shift + 左键`, `Esc`, `XYZ距离`

### 模型编辑

- **[拆分壳体与组合对象](./zh-CN/split-merge/SKILL.md)** — 保留多零件配准用于涂色，或拆开壳体独立摆放。 `拆分为对象`, `拆分为零件`, `对象`, `剪切`, `组合`
- **[点对点与面对面装配](./zh-CN/assemble/SKILL.md)** — 控制零件间距、面向与中心重合关系。 `装配`, `组合`, `点和点装配`, `Shift`, `面和面装配`
- **[平面剪切与切后朝向](./zh-CN/planar-cut/SKILL.md)** — 定位切割面、选择保留侧，决定独立落盘还是保留零件位置。 `剪切`, `模式`, `平面`, `高度`, `移动`
- **[插销、销钉与按扣配合](./zh-CN/cut-connectors/SKILL.md)** — 布置连接孔，分别调节侧向余量与插入深度。 `剪切`, `平面`, `添加连接件`, `切割为零件`, `插销`
- **[燕尾榫凹槽与滑入间隙](./zh-CN/dovetail/SKILL.md)** — 设置咬合切面，在榫槽周围保留足够的实体厚度。 `剪切`, `模式`, `燕尾榫`, `凹槽`, `宽度`
- **[布尔运算的运算体与结果](./zh-CN/mesh-boolean/SKILL.md)** — 安排差集的先后顺序，区分并集与交集。 `布尔运算`, `并集`, `组合`, `差集`, `交集`
- **[用负零件制作可调空腔](./zh-CN/negative-parts/SKILL.md)** — 切片时仅从父对象减去基础形状或导入的网格。 `添加负零件`, `圆柱体`, `加载...`, `对象`, `切片单盘`
- **[局部填充、墙与速度修改器](./zh-CN/modifiers/SKILL.md)** — 按重叠体积或高度区间覆盖工艺参数。 `添加修改器`, `立方体`, `对象`, `强度`, `稀疏填充密度`
- **[凸字、凹字与平面文字](./zh-CN/text-shape/SKILL.md)** — 控制字体、曲面环绕与字形相交方式。 `文本形状`, `输入文本`, `字体大小`, `文字间距`, `角度`
- **[SVG 浮雕、镂空与表面投影](./zh-CN/svg-shapes/SKILL.md)** — 缩放矢量轮廓，贴合曲面并切换零件用途。 `添加零件`, `SVG`, `添加svg零件`, `编辑SVG`, `深度`
- **[非流形修复与网格简化](./zh-CN/mesh-repair/SKILL.md)** — 修复开边，减少三角面并保留关键轮廓。 `对象`, `修复模型`, `简化模型`, `细节等级`, `简化率`

### 质量

- **[全局工艺与对象覆盖](./zh-CN/process-scope/SKILL.md)** — 设置共享默认值，批量修改对象并追溯局部参数。 `对象`, `强度`, `墙层数`, `稀疏填充密度`, `盘参数设置`
- **[层高与挤出线宽](./zh-CN/layer-profile/SKILL.md)** — 区分垂直分层精度与各种走线的横向宽度。 `质量`, `层高`, `首层层高`, `线宽`, `默认`
- **[自适应层高与 Z 曲线编辑](./zh-CN/variable-layers/SKILL.md)** — 将薄层集中在斜面，按高度刷选并平滑过渡。 `可变层高`, `细节/速度`, `自适应`, `Shift + 左键`, `Shift + 右键`
- **[经典与 Arachne 薄壁生成](./zh-CN/wall-generator/SKILL.md)** — 比较固定线宽与变线宽在渐窄边缘的路径。 `质量`, `墙生成器`, `经典`, `强度`, `检查薄壁`
- **[墙顺序与悬垂搭接](./zh-CN/wall-order/SKILL.md)** — 指定墙的先后顺序，判断外侧料线的支撑来源。 `质量`, `墙顺序`, `强度`, `墙层数`, `内墙/外墙`
- **[接缝位置与 Z 缝绘制](./zh-CN/seam-placement/SKILL.md)** — 用自动选点、指定区域与屏蔽区控制各层起点。 `质量`, `接缝`, `接缝位置`, `对齐`, `最近`
- **[斜拼接缝的斜坡与角点选择](./zh-CN/scarf-seams/SKILL.md)** — 按材料设置斜坡形状，由工艺控制应用位置。 `耗材丝`, `耗材丝设置`, `材料斜拼接缝参数`, `斜拼接缝类型`, `轮廓`
- **[熨烫范围、流量与间距](./zh-CN/ironing/SKILL.md)** — 平整外露水平面，控制积料与额外耗时。 `质量`, `熨烫`, `熨烫类型`, `顶面`, `最顶面`
- **[内外轮廓尺寸与象脚补偿](./zh-CN/xy-compensation/SKILL.md)** — 分别校正测得的径向误差和首层外扩。 `质量`, `精度`, `X-Y 内轮廓尺寸补偿`, `X-Y 外轮廓尺寸补偿`, `象脚补偿`

### 强度速度

- **[墙层数与实心壳体厚度](./zh-CN/shells/SKILL.md)** — 控制侧壁圈数并保留顶底最小实心厚度。 `强度`, `墙层数`, `顶部/底部外壳`, `顶部壳体层数`, `底部壳体层数`
- **[稀疏填充密度与图案结构](./zh-CN/infill-patterns/SKILL.md)** — 对比实心顶层下方连续、交叉与分支路径。 `强度`, `稀疏填充`, `稀疏填充密度`, `稀疏填充图案`, `直线`
- **[合并填充与墙体搭接](./zh-CN/combine-infill/SKILL.md)** — 保持精细外墙层高，按多层厚度打印稀疏填充。 `强度`, `合并填充`, `预览`, `流量`, `填充/墙 重叠`
- **[分区速度与加速度限制](./zh-CN/speed-acceleration/SKILL.md)** — 设置墙与空驶目标速度，理解短线段的速度限制。 `速度`, `其他层速度`, `首层速度`, `外墙`, `内墙`
- **[悬垂分档降速与桥接速度](./zh-CN/overhang-speed/SKILL.md)** — 读懂料线悬空百分比并单独调节完整跨桥。 `速度`, `悬垂降速`, `悬垂速度`, `0 mm/s`, `桥接`
- **[旋转花瓶与连续抬升](./zh-CN/spiral-vase/SKILL.md)** — 把单一轮廓转为连续上升的单墙并保留实心底部。 `其他`, `特殊模式`, `旋转花瓶`, `墙层数`, `顶部壳体层数`
- **[逐层、逐件与机头避让](./zh-CN/sequence/SKILL.md)** — 调整整件打印顺序，判断逐件打印的平面与高度限制。 `其他`, `特殊模式`, `打印顺序`, `逐层`, `逐件`
- **[绒毛表面纹理与尺寸边界](./zh-CN/fuzzy-skin/SKILL.md)** — 限制扰动的轮廓范围，控制纹理尺度。 `其他`, `特殊模式`, `绒毛表面`, `轮廓`, `轮廓和孔`

### 支撑粘接

- **[普通与树状支撑的自动识别](./zh-CN/support-types/SKILL.md)** — 选择支撑形态、悬空阈值与允许的起始位置。 `支撑`, `开启支撑`, `类型`, `普通(自动)`, `树状(自动)`
- **[树状支撑样式与分支几何](./zh-CN/tree-styles/SKILL.md)** — 比较苗条树、粗壮树、有机树和混合树，调整延伸与刚度。 `支撑`, `类型`, `树状(自动)`, `树状(手动)`, `样式`
- **[支撑绘制与角度限制填充](./zh-CN/support-paint/SKILL.md)** — 在相连面片上绘制强制与屏蔽区域，处理隐藏面。 `支撑绘制`, `强制支撑`, `屏蔽支撑`, `Shift + 左键`, `填充`
- **[支撑间隙与致密接触层](./zh-CN/support-gap/SKILL.md)** — 分别调节上下与侧向间隙，承托悬空首道线。 `支撑`, `顶部Z距离`, `底部Z距离`, `支撑/模型xy间距`, `顶部接触面层数`
- **[专用支撑界面耗材](./zh-CN/support-filament/SKILL.md)** — 仅为接触层分配易分离材料，设置零间隙支撑。 `支撑`, `支撑耗材`, `支撑/筏层主体`, `支撑/筏层界面`, `Support for PLA`
- **[内外 Brim 与耳状 Brim](./zh-CN/brim-ears/SKILL.md)** — 沿轮廓扩展附着面，或只在指定角落加防翘圆片。 `其他`, `Brim类型`, `自动`, `无brim`, `仅外侧`
- **[Skirt 圈数与筏层分离](./zh-CN/skirt-raft/SKILL.md)** — 区分外围独立引料线与模型下方的承托底座。 `其他`, `Skirt圈数`, `Skirt距离`, `Skirt高度`, `支撑`

### 多色换料

- **[涂色画笔、面片与边沿检测](./zh-CN/color-paint/SKILL.md)** — 绘制可见或隐藏面片，填充连通面并清理缝隙。 `涂色`, `1–9`, `三角形`, `填充`, `边沿检测`
- **[AMS 同步与发送匹配](./zh-CN/ams-mapping/SKILL.md)** — 将料槽数据同步至项目，把切片耗材编号映射到实际槽位。 `设备`, `选择打印机`, `AMS`, `从AMS同步材料列表`, `同步AMS和喷嘴信息`
- **[分层指定耗材打印顺序](./zh-CN/filament-order/SKILL.md)** — 指定首层耗材优先级，在后续层区间调整颜色顺序。 `盘边齿轮`, `盘参数设置`, `首层耗材打印顺序`, `自动`, `自定义`
- **[换色冲刷矩阵与乘数](./zh-CN/flush-matrix/SKILL.md)** — 按换出与换入方向读取每组数据，缩放计算出的冲刷量。 `耗材丝`, `冲刷体积`, `重新计算`, `自动计算冲刷体积`, `乘数`
- **[冲刷到填充、支撑或指定对象](./zh-CN/flush-options/SKILL.md)** — 让过渡料进入可用路径，判断剩余废料量。 `其他`, `换料冲刷选项`, `冲刷到对象的填充`, `冲刷到对象的支撑`, `对象`
- **[擦料塔宽度、斜肋与材料清理量](./zh-CN/prime-tower/SKILL.md)** — 预留擦料塔空间，区分恢复挤出和颜色冲刷。 `其他`, `擦料塔`, `开启`, `斜肋外墙`, `宽度`
- **[按层暂停与更换耗材丝](./zh-CN/layer-events/SKILL.md)** — 在指定层开始之前插入人工操作或自动换料。 `切片单盘`, `预览`, `右侧 Z 滑块`, `添加暂停打印`, `更换耗材丝`

### 材料校准

- **[自定义打印机与喷嘴预设](./zh-CN/custom-printer/SKILL.md)** — 定义可打印范围，生成匹配的材料及工艺选项。 `打印机`, `创建打印机`, `选择/移除打印机（系统预设）`, `为现有打印机创建喷嘴`, `喷嘴直径`
- **[用户预设与项目参数](./zh-CN/preset-library/SKILL.md)** — 区分机器、材料、工艺预设副本与 3MF 内嵌参数。 `打印机`, `编辑预设`, `用户预设`, `保存预设`
- **[按层设置喷嘴与热床温度](./zh-CN/temperatures/SKILL.md)** — 编辑当前板面温度行，区分建议范围与实际目标温度。 `耗材丝`, `耗材丝设置`, `打印温度`, `建议喷嘴温度`, `喷嘴`
- **[最大体积速度与走线限速](./zh-CN/volumetric-speed/SKILL.md)** — 按料线尺寸与材料流量上限估算可达线速度。 `耗材丝`, `耗材丝设置`, `体积速度限制`, `最大体积速度`, `mm³/s`
- **[冷却阈值、悬垂与辅助风扇](./zh-CN/cooling/SKILL.md)** — 按层时间调整风扇转速，区分桥接冷却与辅助送风。 `耗材丝`, `耗材丝设置`, `冷却模式`, `部件冷却风扇`, `起始层风扇`
- **[回抽覆盖与 Z 抬升](./zh-CN/retraction/SKILL.md)** — 分别设置耗材回抽量、空驶触发距离与喷嘴抬升量。 `耗材丝`, `耗材丝设置`, `参数覆盖`, `回抽`, `长度`
- **[动态流量与压力提前系数 K](./zh-CN/flow-dynamics/SKILL.md)** — 按线宽变化或转角选择 K 值，关联对应耗材。 `校准`, `动态流量`, `手动校准`, `图案`, `起始k值`
- **[流量比例校准与精调](./zh-CN/flow-rate/SKILL.md)** — 比较粗调和精调样片顶面，保存校准后的耗材预设。 `校准`, `流量比例`, `手动校准`, `完整校准`, `校准1`

### 预览设备

- **[单层隔离与路径回放](./zh-CN/preview-sliders/SKILL.md)** — 配合纵向层范围与横向移动滑块定位指定挤出路径。 `切片单盘`, `预览`, `切片所有盘`, `跳转到层`
- **[走线类型、浮空区域与薄壁](./zh-CN/path-inspection/SKILL.md)** — 区分空驶和挤出，向下追查一层判断承托是否缺失。 `预览`, `颜色方案`, `走线类型`, `外墙`, `内墙`
- **[速度、流量与温度颜色方案](./zh-CN/color-schemes/SKILL.md)** — 在同一层同一位置对照材料、挤出尺寸与冷却状态。 `预览`, `颜色方案`, `耗材丝`, `速度`, `流量`
- **[分盘时间与耗材估算](./zh-CN/slice-estimates/SKILL.md)** — 比较路径成本并分开核算模型、冲刷与擦料塔用料。 `切片单盘`, `预览`, `切片结果`, `走线类型`, `冲刷`
- **[切片文件、G-code、发送与打印单盘](./zh-CN/export-job/SKILL.md)** — 区分可编辑项目、本地机器指令、仅传文件与立即打印。 `预览`, `打印单盘`, `热床调平`, `发送`, `发送所有盘`
- **[仅局域网连接与存储介质](./zh-CN/lan-only/SKILL.md)** — 通过局域网发现或访问码连接，区分本地传输与云端任务。 `仅局域网模式`, `访问码`, `设备`, `通过访问码绑定`, `连接`
- **[设备状态、速度档位与温度调整](./zh-CN/device-controls/SKILL.md)** — 读取实时温度及 AMS 状态，切换当前任务速度档。 `设备`, `选择打印机`, `设备状态`, `控制`, `AMS`
- **[实时画面与延时摄影模式](./zh-CN/camera-timelapse/SKILL.md)** — 开启实时画面，判断平滑拍摄增加的空驶与擦料塔需求。 `设备`, `设备状态`, `摄像头区域`, `其他`, `特殊模式`
- **[打印中跳过失败对象](./zh-CN/skip-objects/SKILL.md)** — 按盘面位置跳过指定对象，让其余对象继续打印。 `设备`, `设备状态`, `当前任务`, `零件跳过`, `跳过`
