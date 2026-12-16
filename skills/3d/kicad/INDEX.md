# KiCad — Skills Index

Electronic design suite for hierarchical schematics, circuit simulation, PCB layout, 3D inspection and fabrication outputs.

集层次原理图、电路仿真、PCB 布局布线、三维检查和制造输出于一体的电子设计套件。

- **Category**: `3d`
- **Languages**: `en`, `zh-CN`
- **Skills**: 83

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Schematic

- **[Project templates, archives and version upgrades](./en/project-templates/SKILL.md)** — Start with reusable settings and preserve a reopenable copy when moving from 8.0 to 9.0. `Project Manager`, `Project Templates`, `Archive Project`, `.kicad_pro`, `Standalone Mode`
- **[Command lookup and editor-specific hotkeys](./en/hotkey-editor/SKILL.md)** — Look up an action in the active editor, resolve conflicts and import earlier bindings. `Project Manager`, `List Hotkeys`, `Preferences`, `user.hotkeys`, `Import Hotkeys`
- **[Symbol placement, units and pin alignment](./en/symbol-placement/SKILL.md)** — Pick a library symbol and place its connection points on the schematic grid. `Schematic Editor`, `Place Symbols`, `Units`, `Pin Grid`, `A`
- **[Wire posture, branches and junctions](./en/wires-junctions/SKILL.md)** — Distinguish a connected branch from a crossing and reshape wires without losing their endpoints. `Schematic Editor`, `Draw Wires`, `Junction`, `Wire Posture`, `W`
- **[Vector buses, group buses and wire entries](./en/bus-entries/SKILL.md)** — Break named members out of a bus and reuse signal groups through aliases. `Schematic Editor`, `Bus Entry`, `Unfold from Bus`, `Vector Bus`, `Bus Alias`
- **[Local, global and hierarchical label scope](./en/net-labels/SKILL.md)** — Choose which copies of a net name connect across sheets and repeated instances. `Schematic Editor`, `Local Label`, `Global Label`, `Hierarchical Label`, `Net Name`
- **[Reusable sheets and sheet pin synchronization](./en/sheet-pins/SKILL.md)** — Connect child labels to parent pins while keeping file reuse distinct from instance identity. `Schematic Editor`, `Hierarchical Sheet`, `Sheet Pin`, `Sync Sheet Pins`, `Subsheet`
- **[Power net names and PWR_FLAG drivers](./en/power-flags/SKILL.md)** — Separate the global rail name from ERC’s requirement for a power output. `Schematic Editor`, `Power Symbols`, `PWR_FLAG`, `Power Input`, `ERC`
- **[Intentional open pins and no-connect flags](./en/no-connect/SKILL.md)** — Record an intentional open circuit at a specific pin and distinguish it from a forbidden connection. `Schematic Editor`, `No Connect`, `Unconnected Pin`, `ERC`, `Q`
- **[Pin helpers, label conversion and swapping](./en/pin-helpers/SKILL.md)** — Break out selected pins in parallel and rearrange labels without redrawing wires. `Schematic Editor`, `Pin Helpers`, `Change To`, `Swap`, `Net Label`
- **[Net class directives and schematic rule areas](./en/netclass-directives/SKILL.md)** — Apply routing policy to a net, bus or region while preserving signal names. `Schematic Editor`, `Directive Labels`, `Net Classes`, `Rule Areas`, `Class Priority`
- **[Schematic design block libraries and insertion](./en/design-blocks/SKILL.md)** — Save a reusable selection and choose between inline copies and sheet placement in KiCad 9. `Schematic Editor`, `Design Blocks`, `Block Libraries`, `Place as Sheet`, `Shift+B`

### Integration

- **[Project text variables and field substitution](./en/project-variables/SKILL.md)** — Reuse revision strings and live field values across schematic and board text. `Schematic Editor`, `Text Variables`, `Field Substitution`, `PROJECTNAME`, `Schematic Setup`
- **[Embedded fonts, documents and models](./en/embedded-files/SKILL.md)** — Choose which design file owns a portable copy of an external resource in KiCad 9. `Schematic Editor`, `Embedded Files`, `Embed Fonts`, `kicad-embed`, `3D Models`
- **[Reference annotation scope and numbering](./en/annotation/SKILL.md)** — Assign unique designators while retaining existing board references. `Schematic Editor`, `Annotate Schematic`, `Reference Designators`, `Auto-annotation`, `Numbering`
- **[Bulk symbol fields and grouped edits](./en/symbol-fields/SKILL.md)** — Edit attributes in a spreadsheet while controlling which symbols share each change. `Schematic Editor`, `Symbol Fields Table`, `Group By`, `Virtual Fields`, `DNP`
- **[Footprint assignment filters and equivalence files](./en/footprint-assignment/SKILL.md)** — Match symbols with library footprints by package, pad count and reusable value mappings. `Schematic Editor`, `Assign Footprints`, `Footprint Filters`, `Pin Count`, `.equ`
- **[ERC markers, pin conflicts and exclusions](./en/erc-exclusions/SKILL.md)** — Trace violations to connection points and choose between a local exception and a project rule change. `Schematic Editor`, `Electrical Rules Checker`, `ERC`, `Pin Conflicts Map`, `Exclusions`
- **[Cross-probing, net highlighting and navigation](./en/cross-probing/SKILL.md)** — Follow a signal between sheets, symbol pins and PCB copper in one project. `Schematic Editor`, `Cross-probing`, `Highlight Net`, `Net Navigator`, `Search`
- **[SPICE model selection and pin mapping](./en/spice-models/SKILL.md)** — Bind a built-in or external simulation model and map the symbol to its terminal order. `Schematic Editor`, `SPICE`, `Simulation Model`, `Pin Assignments`, `ngspice`
- **[SPICE analysis tabs, probes and tuning](./en/spice-analysis/SKILL.md)** — Run an analysis, plot node or branch signals and compare cursor readings while tuning values. `Schematic Editor`, `Simulator`, `SPICE`, `Probe Schematic`, `Transient Analysis`
- **[Forward annotation and footprint relinking](./en/update-pcb/SKILL.md)** — Transfer net and footprint changes while preserving the identity of placed components. `Schematic Editor`, `Update PCB from Schematic`, `Forward Annotation`, `Relink`, `F8`
- **[Board-based reannotation and schematic updates](./en/back-annotation/SKILL.md)** — Renumber footprints by physical location and transfer selected changes back to symbols. `PCB Editor`, `Geographical Reannotate`, `Update Schematic from PCB`, `Back Annotation`

### Libraries

- **[Global and project library tables](./en/library-tables/SKILL.md)** — Resolve library nicknames and keep project paths portable between workstations. `Schematic Editor`, `Global Libraries`, `Project Specific Libraries`, `sym-lib-table`, `fp-lib-table`
- **[Pin Table grouping and alternate functions](./en/pin-table/SKILL.md)** — Bulk-edit pin types and names while keeping package numbering stable. `Symbol Editor`, `Pin Table`, `Electrical Type`, `Alternate Pin Functions`, `Symbol Checker`
- **[Multi-unit symbols and synchronized pins](./en/multi-unit-symbols/SKILL.md)** — Separate package sections, shared graphics and alternate representations. `Symbol Editor`, `Multi-unit Symbol`, `Synchronized Pins Mode`, `De Morgan`, `Units`
- **[Derived symbols and footprint filters](./en/derived-symbols/SKILL.md)** — Share graphics and pins across variants while overriding part-specific fields. `Symbol Editor`, `Derived Symbol`, `Base Symbol`, `Footprint Filters`, `Symbol Fields`
- **[Comparing and refreshing placed library items](./en/library-updates/SKILL.md)** — Control which library changes overwrite local symbol and footprint edits. `Schematic Editor`, `Update Symbols from Library`, `Update Footprints from Library`, `Compare Footprint`
- **[Footprint creation, anchor and assembly attributes](./en/footprint-anchor/SKILL.md)** — Set a library origin and fabrication type that carry through to board placement and exports. `Footprint Editor`, `New Footprint`, `Footprint Wizard`, `Footprint Anchor`, `Mounting Type`
- **[SMD, plated and non-plated pad stacks](./en/pad-properties/SKILL.md)** — Match pad type, copper layers, drill geometry and electrical numbering. `Footprint Editor`, `Pad Properties`, `SMD`, `THT`, `NPTH`
- **[Mask expansion and stencil aperture offsets](./en/mask-paste/SKILL.md)** — Calculate opening sizes and distinguish inherited clearance from an explicit zero. `Footprint Editor`, `Solder Mask`, `Solder Paste`, `Clearance Overrides`, `Stencil`
- **[Custom pad primitives and anchor placement](./en/custom-pads/SKILL.md)** — Combine copper shapes into a single pad and control where tracks attach. `Footprint Editor`, `Custom Pad`, `Pad Edit Mode`, `Anchor`, `Graphic Shapes`
- **[Footprint arrays, pitch and pad numbering](./en/pad-arrays/SKILL.md)** — Generate regular pad patterns with sequential or coordinate-based numbering. `Footprint Editor`, `Create Array`, `Pad Numbering`, `Grid Array`, `Circular Array`
- **[Courtyard, fabrication and silkscreen graphics](./en/footprint-layers/SKILL.md)** — Separate placement clearance, body dimensions and printed markings in a footprint. `Footprint Editor`, `Courtyard`, `F.Fab`, `Silkscreen`, `Footprint Checker`
- **[STEP and WRL model alignment](./en/model-alignment/SKILL.md)** — Register a 3D model to the footprint anchor, board plane and pin-one direction. `Footprint Editor`, `3D Models`, `STEP`, `WRL`, `Offset`

### Layout

- **[Physical stackup and routing layer pairs](./en/physical-stackup/SKILL.md)** — Set copper order and dielectric thickness, then choose which routing layers alternate. `PCB Editor`, `Board Setup`, `Physical Stackup`, `Dielectric`, `Set Layer Pair`
- **[Board constraints, net classes and routing sizes](./en/net-classes/SKILL.md)** — Separate hard manufacturing limits from default routing dimensions and toolbar choices. `PCB Editor`, `Net Classes`, `Constraints`, `Pre-defined Sizes`, `Track Width`
- **[Custom rule syntax and evaluation order](./en/custom-rules/SKILL.md)** — Write scoped .kicad_dru constraints and test which rule wins. `PCB Editor`, `Custom Rules`, `.kicad_dru`, `track_width`, `Check Rule Syntax`
- **[Selection filters, layer visibility and presets](./en/selection-appearance/SKILL.md)** — Pick specific object types on dense boards and recall useful display combinations. `PCB Editor`, `Selection Filter`, `Appearance`, `Layer Presets`, `Viewports`
- **[Ratsnest visibility and net colors](./en/ratsnest/SKILL.md)** — Isolate unrouted connections by net, layer or footprint without losing their connectivity. `PCB Editor`, `Ratsnest`, `Net Colors`, `Local Ratsnest`, `Highlight Net`
- **[Grid snapping and coordinate origins](./en/grid-origins/SKILL.md)** — Set placement increments and distinguish grid, relative and manufacturing coordinates. `PCB Editor`, `Grid Origin`, `Snapping`, `Drill Origin`, `Relative Coordinates`
- **[Closed Edge.Cuts outlines and imported cutouts](./en/board-outline/SKILL.md)** — Build a valid board contour from native shapes or mechanical DXF and SVG data. `PCB Editor`, `Edge.Cuts`, `Board Outline`, `DXF`, `Cutouts`
- **[Footprint move, drag, rotate and flip](./en/footprint-placement/SKILL.md)** — Choose a placement pivot and reposition routed footprints with predictable track behavior. `PCB Editor`, `Move`, `Drag`, `Rotate`, `Flip`
- **[Bulk silkscreen and fabrication text edits](./en/layer-graphics/SKILL.md)** — Change footprint fields and line weights by layer, reference pattern or selection. `PCB Editor`, `Edit Text & Graphics Properties`, `Silkscreen`, `Layer Defaults`, `Reference`
- **[Placement alignment, grouping and locks](./en/align-lock-group/SKILL.md)** — Space objects relative to a fixed reference and preserve their arrangement. `PCB Editor`, `Align`, `Distribute`, `Grouping`, `Lock`
- **[Repeating multichannel placement and routing](./en/repeat-layout/SKILL.md)** — Map a routed reference channel to equivalent repeated circuits in KiCad 9. `PCB Editor`, `Multi-Channel`, `Placement Rule Areas`, `Repeat Layout`, `Component Classes`

### Routing

- **[Interactive router modes and track posture](./en/interactive-router/SKILL.md)** — Choose how the router treats obstacles and steer the first leg of a bend. `PCB Editor`, `Interactive Router`, `Highlight Collisions`, `Shove`, `Walk Around`
- **[Track dragging and bulk width changes](./en/track-editing/SKILL.md)** — Reshape a connected route or edit a filtered set of track and via properties. `PCB Editor`, `Track & Via Properties`, `Drag Free Angle`, `Break Track`, `Track Width`
- **[Through, blind, buried and microvia spans](./en/via-spans/SKILL.md)** — Select a layer transition and control its drill and annular dimensions. `PCB Editor`, `Through Via`, `Blind Via`, `Buried Via`, `Microvia`
- **[Multi-track fanout and sequential routing](./en/route-selected/SKILL.md)** — Start successive tracks from a pad selection and control which end routes first. `PCB Editor`, `Route Selected`, `Fanout`, `Multi-track`, `Attempt Finish`
- **[Differential pair naming, gap and transitions](./en/differential-pairs/SKILL.md)** — Route paired signals from matched net suffixes and separate coupled gap from clearance. `PCB Editor`, `Route Differential Pair`, `Pair Gap`, `Via Gap`, `Uncoupled Length`
- **[Track length targets and meander handles](./en/length-tuning/SKILL.md)** — Add length to a point-to-point route and adjust the available tuning envelope. `PCB Editor`, `Length Tuning`, `Meander`, `Amplitude`, `Spacing`
- **[Differential pair skew compensation](./en/skew-tuning/SKILL.md)** — Correct the shorter member without extending both sides of a pair. `PCB Editor`, `Tune Skew`, `Differential Pair`, `Length Matching`, `Phase`
- **[Track cleanup and unused annular rings](./en/track-cleanup/SKILL.md)** — Remove dangling segments, redundant vias and unused copper rings under separate controls. `PCB Editor`, `Cleanup Tracks & Vias`, `Dangling Tracks`, `Remove Unused Pads`

### Copper

- **[Copper zone boundaries, filling and islands](./en/zone-fill/SKILL.md)** — Control how a zone outline becomes connected copper around pads and tracks. `PCB Editor`, `Copper Zone`, `Fill All Zones`, `Remove Islands`, `B`
- **[Zone priority, layer previews and hatch fills](./en/zone-manager/SKILL.md)** — Resolve intersecting pours and compare actual fill patterns across copper layers. `PCB Editor`, `Zone Manager`, `Priority`, `Hatched Fill`, `Zone Preview`
- **[Thermal relief gap, spoke width and overrides](./en/thermal-relief/SKILL.md)** — Choose how same-net pads join a copper fill and diagnose missing spokes. `PCB Editor`, `Thermal Relief`, `Spoke Width`, `Relief Gap`, `Pad Connection`
- **[Layer-specific keepouts and named rule areas](./en/rule-areas/SKILL.md)** — Block selected object types or scope a custom constraint to a polygon. `PCB Editor`, `Keepout`, `Rule Area`, `intersectsArea`, `Copper Pours`
- **[Net tie pad groups and copper bridges](./en/net-ties/SKILL.md)** — Define a deliberate short inside a footprint while retaining separate net names. `Footprint Editor`, `Net Ties`, `Pad Groups`, `Copper Bridge`, `Footprint Checker`
- **[Free vias, stitching arrays and net ownership](./en/via-stitching/SKILL.md)** — Connect copper fills on several layers and keep stitching vias on the intended net. `PCB Editor`, `Free Via`, `Via Stitching`, `Via Fence`, `Create Array`
- **[Teardrop sizing and connection filters](./en/teardrops/SKILL.md)** — Control tapered copper at pad, via and track-width transitions. `PCB Editor`, `Teardrops`, `Curved Edges`, `Pad Connections`, `Track Width`

### Inspection

- **[DRC violations, unconnected items and parity](./en/drc-unconnected/SKILL.md)** — Distinguish layout violations from missing routes and schematic mismatches. `PCB Editor`, `Design Rules Checker`, `DRC`, `Unconnected Items`, `Schematic Parity`
- **[Clearance and constraint resolution reports](./en/rule-inspector/SKILL.md)** — Trace an effective clearance or width back to its design rule. `PCB Editor`, `Clearance Resolution`, `Constraints Resolution`, `DRC`, `Hole Clearance`
- **[Net Inspector totals and route lengths](./en/net-inspector/SKILL.md)** — Compare track, via and branch contributions to reported length. `PCB Editor`, `Net Inspector`, `Track Length`, `Via Length`, `Net Groups`
- **[Temporary measurements and persistent dimensions](./en/measure-dimensions/SKILL.md)** — Read an angle or distance and place a dimension on a documentation layer. `PCB Editor`, `Measure Tool`, `Aligned Dimensions`, `Orthogonal Dimensions`, `⌘⇧M (Ctrl+Shift+M)`
- **[Board dimensions, component counts and drill statistics](./en/board-statistics/SKILL.md)** — Reconcile footprint totals, usable area and drill groups before export. `PCB Editor`, `Board Statistics`, `Drill Holes`, `Board Area`, `Footprint Count`
- **[3D navigation, layer toggles and flipped views](./en/viewer-navigation/SKILL.md)** — Inspect both sides of a board while preserving component placement. `3D Viewer`, `Flip Board View`, `Orbit`, `Appearance`, `Layer Visibility`
- **[Raytracing, model visibility and image export](./en/viewer-raytracing/SKILL.md)** — Render a saved view with physical shading and control which components appear. `3D Viewer`, `Raytracing`, `3D Models`, `DNP`, `PNG`
- **[Track width, temperature rise and voltage drop](./en/track-width-calculator/SKILL.md)** — Estimate copper width for a current and compare internal and external conductors. `Calculator Tools`, `Track Width`, `IPC-2221`, `Temperature Rise`, `Voltage Drop`
- **[Via barrel resistance and parasitics](./en/via-calculator/SKILL.md)** — Relate finished hole diameter, plating and layer span to electrical and thermal estimates. `Calculator Tools`, `Via Size`, `Plating`, `Resistance`, `Inductance`
- **[Transmission line analysis and impedance synthesis](./en/impedance-calculator/SKILL.md)** — Solve impedance from a stackup or derive trace geometry from a target impedance. `Calculator Tools`, `Transmission Lines`, `Impedance`, `Microstrip`, `Synthesize`
- **[Regulator feedback resistors and output voltage](./en/regulator-calculator/SKILL.md)** — Solve for a divider resistor or recompute output after choosing preferred values. `Calculator Tools`, `Regulators`, `Feedback Divider`, `Vref`, `Iadj`

### Outputs

- **[Interactive hierarchical PDF plots](./en/schematic-pdf/SKILL.md)** — Publish navigable schematic pages with symbol field popups and sheet links. `Schematic Editor`, `Plot`, `Interactive PDF`, `Sheet Links`, `Property Popups`
- **[Grouped BOM export and format presets](./en/bom-export/SKILL.md)** — Export assembly quantities and purchasing fields from the schematic in CSV or TSV. `Schematic Editor`, `Bill of Materials`, `BOM`, `CSV`, `Format Presets`
- **[Interactive HTML BOM and footprint highlighting](./en/interactive-bom/SKILL.md)** — Generate a browser-based assembly map with the optional InteractiveHtmlBom plugin. `Project Manager`, `InteractiveHtmlBom`, `Plugin and Content Manager`, `HTML`, `Assembly`
- **[Gerber layer plots, X2 attributes and job files](./en/gerber-plot/SKILL.md)** — Generate registered copper, mask, legend and profile artwork for fabrication. `PCB Editor`, `Gerber X2`, `Plot`, `.gbrjob`, `Fabrication Outputs`
- **[Excellon drill pairs, slots and maps](./en/excellon-drills/SKILL.md)** — Align plated and non-plated drill data to the plot datum and preserve slot geometry. `PCB Editor`, `Excellon`, `.drl`, `Drill Map`, `NPTH`
- **[GerbView layer registration and aperture inspection](./en/gerbview/SKILL.md)** — Overlay plotted artwork with drill data and isolate aperture or polarity issues. `GerbView`, `Gerber Viewer`, `D Codes`, `Excellon`, `Compare Mode`
- **[Pick-and-place positions, sides and rotation](./en/placement-files/SKILL.md)** — Export placement data relative to an agreed datum with explicit assembly exclusions. `PCB Editor`, `Component Placement`, `.pos`, `Pick-and-Place`, `Gerber X3`
- **[STEP body, components and conductor export](./en/step-export/SKILL.md)** — Control model content and mechanical origin when handing off a board assembly. `PCB Editor`, `STEP`, `3D Export`, `Conductor Layers`, `Model Substitution`
- **[VRML scale and portable model references](./en/vrml-export/SKILL.md)** — Export board appearance and collect referenced WRL files into a movable folder. `PCB Editor`, `VRML`, `.wrl`, `Relative Paths`, `3D Export`
- **[IPC-2581 and ODB++ manufacturing data](./en/manufacturing-data/SKILL.md)** — Package fabrication and assembly information using structured exchange formats. `PCB Editor`, `IPC-2581`, `ODB++`, `BOM Mapping`, `Fabrication Outputs`
- **[Jobsets, destinations and repeatable output](./en/jobsets/SKILL.md)** — Save manufacturing jobs once and select different subsets for folders or archives. `Project Manager`, `Jobsets`, `.kicad_jobset`, `Destinations`, `Generate All`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 原理图

- **[工程模板、归档与版本升级](./zh-CN/project-templates/SKILL.md)** — 使用可复用配置新建工程，从 8.0 迁移到 9.0 时保留可重新打开的副本。 `工程管理器`, `工程模板`, `打包工程`, `.kicad_pro`, `独立模式`
- **[命令查找与编辑器快捷键配置](./zh-CN/hotkey-editor/SKILL.md)** — 在当前编辑器查找操作、解决按键冲突并导入旧版绑定。 `工程管理器`, `快捷键列表`, `偏好设置`, `user.hotkeys`, `导入快捷键`
- **[符号放置、单元选择与引脚对齐](./zh-CN/symbol-placement/SKILL.md)** — 选择库符号，让引脚连接点落在原理图栅格上。 `原理图编辑器`, `放置符号`, `单元`, `引脚栅格`, `A`
- **[连线走向、分支与结点](./zh-CN/wires-junctions/SKILL.md)** — 区分已连接的分支与交叉线，调整走向并保留端点连接。 `原理图编辑器`, `连线`, `结点`, `连线走向`, `W`
- **[向量总线、组总线与连线入口](./zh-CN/bus-entries/SKILL.md)** — 从总线引出指定成员，通过别名复用信号组。 `原理图编辑器`, `总线入口`, `从总线上展开`, `向量总线`, `总线别名`
- **[局部、全局与层次标签的作用域](./zh-CN/net-labels/SKILL.md)** — 控制同名网络在图纸和重复实例之间的连接范围。 `原理图编辑器`, `局部标签`, `全局标签`, `层次标签`, `网络名`
- **[复用层次图纸与同步图纸引脚](./zh-CN/sheet-pins/SKILL.md)** — 将子图纸标签接到父图纸引脚，区分共享文件与独立实例。 `原理图编辑器`, `层次图纸`, `图纸引脚`, `同步图纸引脚`, `子图纸`
- **[电源网络命名与 PWR_FLAG 驱动标记](./zh-CN/power-flags/SKILL.md)** — 区分电源网络的全局名称与 ERC 对电源输出的要求。 `原理图编辑器`, `电源符号`, `PWR_FLAG`, `电源输入`, `ERC`
- **[悬空引脚与无连接标志](./zh-CN/no-connect/SKILL.md)** — 标记特定引脚有意悬空，区分可留空与禁止连接。 `原理图编辑器`, `无连接标志`, `未连接引脚`, `电气规则检查`, `Q`
- **[引脚助手、标签转换与位置交换](./zh-CN/pin-helpers/SKILL.md)** — 同时引出多个引脚并调整标签位置，无需重画连线。 `原理图编辑器`, `引脚助手`, `更改为`, `交换`, `网络标签`
- **[网络类指令标签与原理图规则域](./zh-CN/netclass-directives/SKILL.md)** — 为网络、总线或局部区域指定布线规则并保留信号名称。 `原理图编辑器`, `指令标签`, `网络类`, `规则域`, `网络类优先级`
- **[原理图设计图块库与插入方式](./zh-CN/design-blocks/SKILL.md)** — 在 KiCad 9 保存可复用选区，选择直接插入或作为图纸放置。 `原理图编辑器`, `设计图块`, `设计图块库`, `作为图纸放置`, `Shift+B`

### 设计联动

- **[工程文本变量与字段替换](./zh-CN/project-variables/SKILL.md)** — 在原理图与电路板文本中复用版本信息和实时字段值。 `原理图编辑器`, `文本变量`, `字段替换`, `PROJECTNAME`, `原理图配置`
- **[嵌入字体、文档与模型](./zh-CN/embedded-files/SKILL.md)** — 在 KiCad 9 中选择存放外部资源副本的设计文件。 `原理图编辑器`, `嵌入文件`, `嵌入字体`, `kicad-embed`, `3D 模型`
- **[位号批注范围与编号顺序](./zh-CN/annotation/SKILL.md)** — 为符号分配唯一位号并保留已有电路板位号。 `原理图编辑器`, `批注原理图`, `位号`, `自动批注`, `编号`
- **[符号字段表与分组批量编辑](./zh-CN/symbol-fields/SKILL.md)** — 在表格中修改属性，控制每次编辑影响的符号范围。 `原理图编辑器`, `符号字段表`, `分组`, `虚拟字段`, `DNP`
- **[封装分配工具的筛选与等效文件](./zh-CN/footprint-assignment/SKILL.md)** — 按封装规格、焊盘数及可复用的值映射匹配符号与库封装。 `原理图编辑器`, `分配封装`, `封装分配工具`, `封装筛选规则`, `.equ`
- **[电气规则检查、引脚冲突与排除](./zh-CN/erc-exclusions/SKILL.md)** — 从违规跳到连接点，区分单项排除和工程规则修改。 `原理图编辑器`, `电气规则检查`, `ERC`, `引脚冲突图`, `排除此违规`
- **[交叉探测、网络高亮与导航](./zh-CN/cross-probing/SKILL.md)** — 在同一工程的图纸、符号引脚和 PCB 铜箔间追踪信号。 `原理图编辑器`, `交叉探测`, `高亮网络`, `网络导航`, `搜索`
- **[SPICE 模型选择与引脚映射](./zh-CN/spice-models/SKILL.md)** — 绑定内置或外部仿真模型，将符号引脚映射到模型端口顺序。 `原理图编辑器`, `SPICE`, `仿真模型`, `引脚分配`, `ngspice`
- **[SPICE 分析选项卡、探针与调参](./zh-CN/spice-analysis/SKILL.md)** — 运行仿真，绘制节点或支路信号，调参时比较游标读数。 `原理图编辑器`, `仿真工具`, `SPICE`, `探针`, `瞬态分析`
- **[从原理图更新 PCB 与重建封装关联](./zh-CN/update-pcb/SKILL.md)** — 传递网络和封装变化，保留已布局器件的关联关系。 `原理图编辑器`, `从原理图更新 PCB`, `正向批注`, `重新关联`, `F8`
- **[按位置重新批注与反向更新原理图](./zh-CN/back-annotation/SKILL.md)** — 按物理位置重排封装位号，将选定修改回写到符号。 `PCB 编辑器`, `按位置重新批注`, `从 PCB 更新原理图`, `反向批注`

### 元件库

- **[全局库表与工程专用库表](./zh-CN/library-tables/SKILL.md)** — 解析库名称，通过相对路径在不同工作站之间迁移工程。 `原理图编辑器`, `全局库`, `工程专用库`, `sym-lib-table`, `fp-lib-table`
- **[引脚属性表分组与复用功能](./zh-CN/pin-table/SKILL.md)** — 批量编辑引脚类型和名称，同时保留封装编号。 `符号编辑器`, `引脚属性表`, `电气类型`, `引脚复用`, `符号检查器`
- **[多单元符号与同步引脚编辑](./zh-CN/multi-unit-symbols/SKILL.md)** — 区分封装单元、共用图形与替代表示形式。 `符号编辑器`, `多单元符号`, `同步引脚编辑模式`, `德摩根`, `单元`
- **[派生符号与封装筛选规则](./zh-CN/derived-symbols/SKILL.md)** — 让多个变体共用图形与引脚，分别设置器件字段。 `符号编辑器`, `派生符号`, `父符号`, `封装筛选规则`, `符号字段`
- **[比较与同步已放置的库项目](./zh-CN/library-updates/SKILL.md)** — 控制哪些库更新可以覆盖原理图符号和电路板封装的本地修改。 `原理图编辑器`, `与库符号同步`, `从库中更新封装`, `将封装与库比较`
- **[新建封装、定位锚点与装配属性](./zh-CN/footprint-anchor/SKILL.md)** — 设置库封装原点与制造类型，使其用于电路板定位和导出。 `封装编辑器`, `新建封装`, `封装向导`, `封装锚点`, `安装类型`
- **[贴片、镀通孔与非镀通孔焊盘](./zh-CN/pad-properties/SKILL.md)** — 匹配焊盘类型、铜层、钻孔形状和电气编号。 `封装编辑器`, `焊盘属性`, `贴片 SMD`, `通孔 THT`, `非电镀孔 NPTH`
- **[阻焊扩展与锡膏钢网开口](./zh-CN/mask-paste/SKILL.md)** — 计算开窗尺寸，区分继承间距与显式零值。 `封装编辑器`, `阻焊`, `锡膏`, `间距重写`, `钢网`
- **[自定义焊盘图元与锚点定位](./zh-CN/custom-pads/SKILL.md)** — 合并铜层图形构成单个焊盘，控制走线接入位置。 `封装编辑器`, `自定义焊盘`, `焊盘编辑模式`, `锚点`, `图形`
- **[封装阵列、间距与焊盘编号](./zh-CN/pad-arrays/SKILL.md)** — 生成规则焊盘阵列，设置连续编号或坐标编号。 `封装编辑器`, `创建阵列`, `焊盘编号`, `栅格阵列`, `圆形阵列`
- **[封装外框、制造层与丝印图形](./zh-CN/footprint-layers/SKILL.md)** — 区分封装的布局间距、器件本体尺寸和实际印刷标记。 `封装编辑器`, `元件外框`, `制造层`, `丝印层`, `封装检查器`
- **[STEP 与 WRL 模型对齐](./zh-CN/model-alignment/SKILL.md)** — 以封装锚点、板面和一脚方向为基准对齐三维模型。 `封装编辑器`, `3D 模型`, `STEP`, `WRL`, `偏移`

### 布局

- **[物理叠层与布线层对](./zh-CN/physical-stackup/SKILL.md)** — 设置铜层顺序和介电层厚度，再选择布线切换的层对。 `PCB 编辑器`, `电路板配置`, `物理叠层`, `介电层`, `设置层对`
- **[电路板约束、网络类与布线尺寸](./zh-CN/net-classes/SKILL.md)** — 区分制造硬性限制、布线默认尺寸与工具栏可选尺寸。 `PCB 编辑器`, `网络类`, `约束`, `预设尺寸`, `走线宽度`
- **[自定义规则语法与求值顺序](./zh-CN/custom-rules/SKILL.md)** — 编写限定作用范围的 .kicad_dru 约束，判断实际生效的规则。 `PCB 编辑器`, `自定义规则`, `.kicad_dru`, `track_width`, `检查规则语法`
- **[选择筛选器、层可见性与预设](./zh-CN/selection-appearance/SKILL.md)** — 在密集区域选择指定类型的对象，保存和恢复常用显示组合。 `PCB 编辑器`, `选择筛选器`, `外观`, `层预设`, `视角`
- **[飞线可见性与网络颜色](./zh-CN/ratsnest/SKILL.md)** — 按网络、层或封装单独显示未布线连接，保持连接关系不变。 `PCB 编辑器`, `飞线`, `网络颜色`, `局部飞线`, `高亮网络`
- **[栅格捕获与坐标原点](./zh-CN/grid-origins/SKILL.md)** — 设置放置步距，区分栅格、相对坐标与制造输出原点。 `PCB 编辑器`, `栅格原点`, `捕获`, `钻孔原点`, `相对坐标`
- **[闭合 Edge.Cuts 板框与导入铣槽](./zh-CN/board-outline/SKILL.md)** — 用原生图形或机械 DXF、SVG 数据构建有效板框。 `PCB 编辑器`, `Edge.Cuts`, `板框`, `DXF`, `挖空`
- **[封装移动、拖动、旋转与翻转](./zh-CN/footprint-placement/SKILL.md)** — 选择定位基准，掌握已布线封装移位时走线的变化。 `PCB 编辑器`, `移动`, `拖动`, `旋转`, `翻转`
- **[批量编辑丝印与制造层文本](./zh-CN/layer-graphics/SKILL.md)** — 按层、位号模式或选区修改封装字段与线宽。 `PCB 编辑器`, `编辑文本与图形属性`, `丝印`, `层默认值`, `位号`
- **[布局对齐、分组与锁定](./zh-CN/align-lock-group/SKILL.md)** — 相对固定基准排列对象并保持布局关系。 `PCB 编辑器`, `对齐`, `分布`, `分组`, `锁定`
- **[多通道布局与布线复刻](./zh-CN/repeat-layout/SKILL.md)** — 在 KiCad 9 将参考通道的布局布线映射到重复电路。 `PCB 编辑器`, `多通道`, `布置规则域`, `复刻布局`, `元件类`

### 布线

- **[交互布线模式与走线走向](./zh-CN/interactive-router/SKILL.md)** — 指定布线器如何处理障碍物并控制转角首段走向。 `PCB 编辑器`, `交互布线`, `高亮碰撞`, `推挤`, `绕走`
- **[走线拖动与批量修改线宽](./zh-CN/track-editing/SKILL.md)** — 调整相连走线的形状，或按筛选条件编辑走线与过孔属性。 `PCB 编辑器`, `走线与过孔属性`, `自由角度拖动`, `拆分走线`, `线宽`
- **[通孔、盲孔、埋孔与微孔跨层](./zh-CN/via-spans/SKILL.md)** — 选择换层方式并设置孔径和焊环尺寸。 `PCB 编辑器`, `通孔`, `盲孔`, `埋孔`, `微孔`
- **[多走线扇出与顺序布线](./zh-CN/route-selected/SKILL.md)** — 从选中焊盘连续引出走线，控制布线起点。 `PCB 编辑器`, `对选区布线`, `扇出`, `多走线`, `尝试完成布线`
- **[差分对命名、间距与换层](./zh-CN/differential-pairs/SKILL.md)** — 用匹配的网络后缀进行差分布线，区分耦合间距和常规间距。 `PCB 编辑器`, `差分布线`, `差分对间距`, `过孔间距`, `非耦合长度`
- **[走线目标长度与蛇形线控制点](./zh-CN/length-tuning/SKILL.md)** — 为点到点走线增加长度，调整蛇形线可用空间。 `PCB 编辑器`, `长度调整`, `蛇形线`, `振幅`, `间距`
- **[差分对走线长度差补偿](./zh-CN/skew-tuning/SKILL.md)** — 单独补偿较短成员，避免两根差分线同时加长。 `PCB 编辑器`, `调整差分对走线 skew`, `差分对`, `等长`, `相位`
- **[清理冗余走线与无用焊环](./zh-CN/track-cleanup/SKILL.md)** — 分别清理悬空线段、多余过孔与无用铜环。 `PCB 编辑器`, `清理走线和过孔`, `悬空走线`, `移除未使用的焊盘`

### 覆铜

- **[覆铜区边界、填充与死铜](./zh-CN/zone-fill/SKILL.md)** — 控制敷铜区边界如何生成绕开焊盘和走线的连通铜箔。 `PCB 编辑器`, `敷铜区`, `填充所有填充区`, `死铜移除`, `B`
- **[填充区优先级、分层预览与网格填充](./zh-CN/zone-manager/SKILL.md)** — 处理相交的覆铜区并逐层比较实际填充图案。 `PCB 编辑器`, `填充区管理器`, `优先级`, `网格填充`, `填充区预览`
- **[缓释热焊盘间隙、引线宽度与重写](./zh-CN/thermal-relief/SKILL.md)** — 决定同网络焊盘如何连接覆铜，定位花焊盘引线不足的原因。 `PCB 编辑器`, `缓释热焊盘`, `引线宽度`, `花焊盘间隙`, `焊盘连接`
- **[分层禁布与命名规则域](./zh-CN/rule-areas/SKILL.md)** — 按对象类型禁布，或将自定义约束限定在多边形内。 `PCB 编辑器`, `禁布区`, `规则域`, `intersectsArea`, `覆铜`
- **[网络结点焊盘组与跨网铜桥](./zh-CN/net-ties/SKILL.md)** — 在封装内部定义允许的短接，同时保留不同网络名称。 `封装编辑器`, `网络结点`, `焊盘组`, `铜桥`, `封装检查器`
- **[独立过孔、缝合阵列与网络归属](./zh-CN/via-stitching/SKILL.md)** — 连接多层覆铜，使缝合过孔保持预期网络。 `PCB 编辑器`, `独立过孔`, `过孔缝合`, `过孔围栏`, `创建阵列`
- **[泪滴尺寸与连接筛选](./zh-CN/teardrops/SKILL.md)** — 控制焊盘、过孔与变线宽处的渐变铜箔。 `PCB 编辑器`, `泪滴`, `曲化泪滴`, `焊盘连接`, `走线宽度`

### 检查计算

- **[设计规则检查、未连接项目与原理图一致性](./zh-CN/drc-unconnected/SKILL.md)** — 区分布局违规、缺失走线与原理图不一致。 `PCB 编辑器`, `设计规则检查`, `DRC`, `未连接项目`, `原理图一致性检验`
- **[间距解析与约束解析报告](./zh-CN/rule-inspector/SKILL.md)** — 从实际生效的间距或线宽反查设计规则。 `PCB 编辑器`, `间距解析`, `约束解析`, `DRC`, `孔间距`
- **[网络检查的统计与布线长度](./zh-CN/net-inspector/SKILL.md)** — 比较走线、过孔和分支对长度统计的影响。 `PCB 编辑器`, `网络检查`, `走线长度`, `过孔长度`, `网络分组`
- **[临时测量与永久尺寸标注](./zh-CN/measure-dimensions/SKILL.md)** — 读取角度或距离，在文档层放置尺寸标注。 `PCB 编辑器`, `测量工具`, `对齐标注`, `正交标注`, `⌘⇧M (Ctrl+Shift+M)`
- **[电路板尺寸、器件数量与钻孔统计](./zh-CN/board-statistics/SKILL.md)** — 在导出前核对封装总数、面积和钻孔分组。 `PCB 编辑器`, `电路板统计报告`, `钻孔`, `电路板面积`, `封装计数`
- **[三维导航、层显示与翻转视图](./zh-CN/viewer-navigation/SKILL.md)** — 在不改变器件布局的情况下查看电路板两面。 `3D 查看器`, `翻转电路板`, `旋转视角`, `外观`, `层可见性`
- **[光线追踪、模型可见性与图像导出](./zh-CN/viewer-raytracing/SKILL.md)** — 用真实感着色渲染视图并控制可见器件。 `3D 查看器`, `光线追踪`, `3D 模型`, `DNP`, `PNG`
- **[走线宽度、温升与压降计算](./zh-CN/track-width-calculator/SKILL.md)** — 按电流估算铜箔宽度，比较内层与外层导体。 `计算工具`, `走线宽度`, `IPC-2221`, `温升`, `压降`
- **[过孔孔壁电阻与寄生参数](./zh-CN/via-calculator/SKILL.md)** — 根据成品孔径、镀层和跨层长度估算电气与热参数。 `计算工具`, `过孔外径`, `镀层`, `电阻`, `电感`
- **[传输线阻抗分析与尺寸合成](./zh-CN/impedance-calculator/SKILL.md)** — 依据叠层求阻抗，或从目标阻抗反求走线尺寸。 `计算工具`, `传输线`, `阻抗`, `微带线`, `合成`
- **[稳压器反馈电阻与输出电压](./zh-CN/regulator-calculator/SKILL.md)** — 反求分压电阻，或在选定标准阻值后重新计算输出。 `计算工具`, `稳压器`, `反馈分压`, `Vref`, `Iadj`

### 制造输出

- **[层次原理图交互式 PDF 绘制](./zh-CN/schematic-pdf/SKILL.md)** — 输出带符号字段弹窗和图纸跳转链接的原理图文档。 `原理图编辑器`, `绘制`, `交互式 PDF`, `图纸链接`, `属性弹窗`
- **[物料清单分组导出与格式预设](./zh-CN/bom-export/SKILL.md)** — 从原理图导出含装配数量和采购字段的 CSV 或 TSV。 `原理图编辑器`, `物料清单`, `BOM`, `CSV`, `格式预设`
- **[交互式 HTML 物料清单与封装高亮](./zh-CN/interactive-bom/SKILL.md)** — 使用可选的 InteractiveHtmlBom 插件生成浏览器可用的交互式装配图。 `工程管理器`, `交互式 BOM`, `扩展内容管理器`, `InteractiveHtmlBom`, `装配`
- **[Gerber 光绘层、X2 属性与作业文件](./zh-CN/gerber-plot/SKILL.md)** — 生成坐标对齐的铜层、阻焊、丝印和板框光绘文件。 `PCB 编辑器`, `Gerber X2`, `光绘`, `.gbrjob`, `制造输出`
- **[Excellon 镀孔、非镀孔、槽孔与钻孔图](./zh-CN/excellon-drills/SKILL.md)** — 让镀孔和非镀孔数据与光绘原点一致并保留槽孔形状。 `PCB 编辑器`, `Excellon`, `.drl`, `钻孔图`, `NPTH`
- **[Gerber 查看器图层对位与光圈检查](./zh-CN/gerbview/SKILL.md)** — 叠加光绘与钻孔数据，辨别光圈或极性问题。 `Gerber 查看器`, `Gerber 查看器`, `D 码`, `Excellon`, `比较模式`
- **[贴片坐标、板面与旋转角度](./zh-CN/placement-files/SKILL.md)** — 按约定基准导出贴装数据，明确排除无需装配的器件。 `PCB 编辑器`, `元件定位文件`, `.pos`, `贴片坐标`, `Gerber X3`
- **[STEP 板体、器件与导体导出](./zh-CN/step-export/SKILL.md)** — 向机械设计交付电路板组件时控制模型内容和机械原点。 `PCB 编辑器`, `STEP`, `3D 导出`, `导体层`, `模型替换`
- **[VRML 比例与模型相对路径](./zh-CN/vrml-export/SKILL.md)** — 导出电路板外观并收集引用的 WRL 文件，方便整体迁移。 `PCB 编辑器`, `VRML`, `.wrl`, `相对路径`, `3D 导出`
- **[IPC-2581 与 ODB++ 制造数据](./zh-CN/manufacturing-data/SKILL.md)** — 用结构化交换格式打包制板与装配信息。 `PCB 编辑器`, `IPC-2581`, `ODB++`, `BOM 映射`, `制造输出`
- **[作业集、目标与重复生成输出](./zh-CN/jobsets/SKILL.md)** — 保存制造作业，为文件夹或归档分别选择输出子集。 `工程管理器`, `作业集`, `.kicad_jobset`, `目标`, `生成所有目标`
