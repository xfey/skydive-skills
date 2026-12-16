# Autodesk AutoCAD 技能索引（简体中文）

支持精确二维制图、DWG 块复用、三维实体建模与按比例出图。

## 精确绘图

- **[工作空间、选项板与 PGP 命令别名](./command-aliases/SKILL.md)**
  - 区分两平台的命令输入与选项板快捷键，加载自定义别名。
  - `命令别名` · `WORKSPACE` · `ALIASEDIT` · `WBLOCK` · `REINIT` · `CUI`
- **[图形单位与插入比例](./units-insertion/SKILL.md)**
  - 区分数值精度、角度约定与自动单位换算。
  - `插入比例` · `UNITS` · `UN` · `INSUNITS` · `INSUNITSDEFSOURCE` · `INSUNITSDEFTARGET`
- **[动态输入与坐标前缀](./dynamic-input/SKILL.md)**
  - 在光标旁或命令行输入绝对点、位移和极坐标。
  - `动态输入` · `DYNMODE` · `DS` · `DYNPICOORDS` · `DSETTINGS` · `F12`
- **[执行对象捕捉与单点替代](./object-snaps/SKILL.md)**
  - 控制捕捉候选点，循环切换标记，暂停并保留捕捉组合。
  - `对象捕捉` · `OSNAP` · `F3` · `OS` · `OSMODE` · `END`
- **[两点的中点、基点偏移与临时追踪](./temporary-points/SKILL.md)**
  - 由独立捕捉点、局部偏移或连续正交距离确定一点。
  - `两点的中点` · `MTP` · `TRACKING` · `FROM` · `M2P` · `MID`
- **[正交、极轴角与对象捕捉追踪](./tracking-guides/SKILL.md)**
  - 约束方向或从现有几何对象获取对齐路径并取交点。
  - `极轴追踪` · `POLARMODE` · `对象捕捉追踪` · `DS` · `DSETTINGS` · `F8`
- **[窗口、窗交、多边形与套索选择](./selection-windows/SKILL.md)**
  - 按完整包含或相交规则确定选择集。
  - `圈交` · `SELECT` · `PICKAUTO` · `WP` · `CP` · `W`
- **[快速选择与选择类似对象](./property-selection/SKILL.md)**
  - 按特性条件过滤，或按样本的图层、样式与名称匹配。
  - `快速选择` · `QSELECT` · `SELECTSIMILAR` · `SELECTSIMILARMODE`
- **[热夹点、编辑模式与复制](./grip-editing/SKILL.md)**
  - 围绕夹点切换变换，或通过菜单编辑单个多段线线段。
  - `多功能夹点` · `GRIPS` · `GRIPMULTIFUNCTIONAL`
- **[UCS 轴向、命名坐标系与平面视图](./ucs-plan/SKILL.md)**
  - 分别控制绘图平面与观察方向，并按视口保存坐标系。
  - `用户坐标系` · `UCS` · `PLAN` · `UCSFOLLOW` · `UCSVP`

## 绘制修改

- **[多段线线段、宽度与合并](./polyline-edit/SKILL.md)**
  - 创建连续路径，控制端点间隙、变宽与平滑方式。
  - `合并` · `PLINE` · `PL` · `PE` · `PEDIT`
- **[样条曲线拟合点与控制点](./spline-methods/SKILL.md)**
  - 选择插值或控制多边形，调整相切方向与次数。
  - `控制点` · `SPLINE` · `SPL` · `SPE` · `SPLINEDIT`
- **[偏移距离、通过点与转角连接](./offset-options/SKILL.md)**
  - 生成平行曲线，控制目标图层与转角处理。
  - `通过` · `OFFSET` · `O` · `OFFSETGAPTYPE`
- **[修剪与延伸的快速和标准模式](./trim-extend/SKILL.md)**
  - 限定剪切边，扫过多个目标，使用假想交点。
  - `剪切边` · `TRIM` · `TR` · `EX` · `EXTEND` · `TRIMEXTENDMODE`
- **[圆角半径与倒角距离](./corner-treatments/SKILL.md)**
  - 用尖角、相切圆弧或斜边连接转角。
  - `半径` · `FILLET` · `F` · `CHA` · `CHAMFER`
- **[窗交顶点拉伸](./stretch-selection/SKILL.md)**
  - 仅移动选中的端点并保持相邻段连接。
  - `窗交选择` · `STRETCH` · `S` · `SELECT` · `CP`
- **[参照缩放与参照旋转](./reference-transforms/SKILL.md)**
  - 将实测跨度或方向映射到目标长度或方位。
  - `参照` · `SCALE` · `SC` · `RO` · `ROTATE`
- **[ALIGN 点对与可选缩放](./align-pairs/SKILL.md)**
  - 用锚点、有向跨度或第三个平面参照对齐几何对象。
  - `点对` · `ALIGN` · `AL`
- **[矩形、环形与路径阵列](./associative-arrays/SKILL.md)**
  - 控制间距、总跨度与朝向，保留可编辑阵列。
  - `关联阵列` · `ARRAYRECT` · `ARRAYPOLAR` · `ARRAYPATH` · `ARRAYASSOCIATIVITY`
- **[阵列源编辑与项目替代](./array-items/SKILL.md)**
  - 传播源修改，替换指定项目并重置例外。
  - `项目替代` · `ARRAYEDIT` · `ARRAYASSOCIATIVITY` · `ARRAYCLOSE` · `EXPLODE`
- **[图案填充边界、孤岛与间隙](./hatch-boundaries/SKILL.md)**
  - 处理嵌套环、微小间隙并重建关联边界。
  - `孤岛检测` · `HATCH` · `H` · `HE` · `HPGAPTOL` · `HATCHEDIT`
- **[图案比例、填充原点与渐变色](./hatch-origin/SKILL.md)**
  - 使相邻边界内的重复图案对齐，设定渐变方向与颜色。
  - `设定原点` · `GRADIENT` · `H` · `HE` · `GD` · `HATCHEDIT`
- **[边界检测与二维面域](./boundary-regions/SKILL.md)**
  - 从现有围合线提取轮廓，用面域差集扣孔。
  - `面域` · `BOUNDARY` · `BO` · `REG` · `REGION` · `SUBTRACT`
- **[快速测量与净面积](./area-measure/SKILL.md)**
  - 动态读取距离，累加封闭面积并扣除开口。
  - `净面积` · `AREA` · `MEA` · `AA` · `MEASUREGEOM`

## 图层特性

- **[图层可见性、锁定与打印](./layer-controls/SKILL.md)**
  - 分别控制显示、重生成、编辑和输出。
  - `图层特性管理器` · `LAYER` · `LA` · `LAYLOCKFADECTL`
- **[视口图层替代与视口冻结](./viewport-layers/SKILL.md)**
  - 在各布局视口内独立控制同一模型的图层显示与特性。
  - `视口冻结` · `VPLAYER` · `LA` · `LAYER` · `VP Freeze` · `视口颜色`
- **[图层过滤器与图层状态](./layer-filters-states/SKILL.md)**
  - 动态限制图层列表，或恢复一组命名设置。
  - `图层状态管理器` · `LAYERSTATE` · `LAS` · `LA` · `Layer Filter` · `图层过滤器`
- **[图层漫游、隔离与点选冻结](./layer-isolation/SKILL.md)**
  - 临时查看图层内容，或只显示点选对象所在的层。
  - `图层漫游` · `LAYWALK` · `LAYISO` · `LAYUNISO` · `LAYFRZ`
- **[置为当前与合并图层](./layer-merge/SKILL.md)**
  - 区分切换新对象目标层与合并现有图形。
  - `合并图层` · `LAYMCUR` · `LAYMRG`
- **[随层、随块与特性匹配](./property-inheritance/SKILL.md)**
  - 去除显式替代，或有选择地复制对象特性。
  - `特性匹配` · `SETBYLAYER` · `MA` · `MATCHPROP` · `ByLayer` · `ByBlock`
- **[模型与图纸空间的线型比例](./linetype-scales/SKILL.md)**
  - 判断虚线显示为实线的原因，统一不同视口的线型节距。
  - `线型比例` · `LTSCALE` · `LT` · `LTS` · `REA` · `CELTSCALE`

## 块与属性

- **[块定义、插入与写块](./block-definitions/SKILL.md)**
  - 选取可复用的基点，区分图内定义和独立 DWG 文件。
  - `写块` · `BLOCK` · `B` · `I` · `W` · `WBLOCK`
- **[块编辑器、0 层与参照特性](./block-inheritance/SKILL.md)**
  - 判断块内构件如何响应插入层与实例颜色。
  - `0 层` · `BEDIT` · `BE` · `BSAVE` · `BCLOSE` · `ByLayer`
- **[动态块的线性拉伸夹点](./dynamic-stretch/SKILL.md)**
  - 将距离参数绑定到拉伸框并约束夹点取值。
  - `线性参数` · `BPARAMETER` · `动态块` · `BACTION` · `BEDIT` · `BTESTBLOCK`
- **[翻转、对齐与极轴拉伸](./dynamic-orientation/SKILL.md)**
  - 用块参数控制镜像、自动定向或双自由度夹点。
  - `极轴拉伸` · `BPARAMETER` · `动态块` · `BACTION` · `BEDIT`
- **[动态块可见性状态](./dynamic-visibility/SKILL.md)**
  - 在同一定义中保存多组几何显示方案，逐实例切换。
  - `可见性状态` · `BVSTATE` · `动态块` · `BVS` · `BPARAMETER` · `BEDIT`
- **[查寻动作与反向查寻](./lookup-tables/SKILL.md)**
  - 将动态特性映射为命名行，或用夹点赋予整行参数。
  - `反向查寻` · `BLOOKUPTABLE` · `动态块` · `BTABLE` · `BPARAMETER` · `BEDIT`
- **[属性定义、实例值与同步](./block-attributes/SKILL.md)**
  - 分别管理标记、提示、默认值与单个参照的属性值。
  - `属性定义` · `ATTDEF` · `ATT` · `EATTEDIT` · `BATTMAN` · `ATTSYNC`
- **[带属性块的 BURST 与 EXPLODE](./burst-explode/SKILL.md)**
  - 将显示的属性值保留为文字，或还原为定义对象。
  - `属性转文字` · `BURST` · `X` · `EXPLODE` · `EATTEDIT` · `BEDIT`
- **[计数区域、实例复核与计数表](./count-palette/SKILL.md)**
  - 查看高亮实例并将选定计数插入图形。
  - `计数选项板` · `COUNT` · `COUNTLIST` · `REGEN`
- **[数据提取到表格与 CSV](./data-extraction/SKILL.md)**
  - 按属性分组，保留计数并跨图复用提取设置。
  - `数据提取` · `DATAEXTRACTION` · `DX` · `DXEX` · `CSV`

## 参照与修复

- **[外部参照附着、覆盖与路径](./xref-paths/SKILL.md)**
  - 控制嵌套 DWG 传递，修复目录迁移后的链接。
  - `相对路径` · `XREF` · `XR` · `XA` · `XATTACH` · `Overlay`
- **[外部参照绑定与插入的命名规则](./xref-bind/SKILL.md)**
  - 嵌入 DWG 并选择保留或合并依赖名称。
  - `绑定` · `XREF` · `XR` · `ZIP` · `ETRANSMIT`
- **[XCLIP 边界与反向剪裁](./xclip/SKILL.md)**
  - 控制参照边界内外的显示和边框打印。
  - `反向剪裁` · `XCLIP` · `XC` · `XCLIPFRAME` · `FRAME`
- **[在位编辑参照与工作集](./reference-edit/SKILL.md)**
  - 参照主图进行编辑，或单独打开源图并重载。
  - `工作集` · `REFEDIT` · `REFSET` · `REFCLOSE` · `XOPEN` · `XREF`
- **[PDF 参考底图、捕捉与校准](./pdf-underlay/SKILL.md)**
  - 参照页面，捕捉矢量特征并按已知跨度校准。
  - `PDF 参考底图` · `PDFATTACH` · `DI` · `PDFOSNAP` · `UOSNAP` · `PDFCLIP`
- **[PDF 几何输入与 SHX 文字识别](./pdf-import/SKILL.md)**
  - 转换页面矢量，将笔画文字识别为可编辑的多行文字。
  - `SHX 文字` · `PDFIMPORT` · `PDFSHXTEXT` · `TXT2MTXT`
- **[光栅图像附着、剪裁与边框输出](./raster-images/SKILL.md)**
  - 定位链接图像，在不重采样的情况下裁切显示范围。
  - `光栅图像` · `IMAGEATTACH` · `IAT` · `ICL` · `IMAGECLIP` · `IMAGEFRAME`
- **[清理定义与删除重复对象](./purge-overkill/SKILL.md)**
  - 分开处理未使用的记录、重合线与重叠线段。
  - `重复对象` · `PURGE` · `PU` · `OVERKILL`
- **[图形核查与文件修复](./drawing-recovery/SKILL.md)**
  - 检查已打开的图形数据库，或修复损坏的图形及参照。
  - `图形修复` · `AUDIT` · `RECOVER` · `RECOVERALL` · `AUDITCTL`
- **[投影到世界 XY 平面与排查异常 Z 值](./flatten-elevation/SKILL.md)**
  - 处理俯视假交点，区分标高修改与视图投影。
  - `标高` · `FLATTEN` · `DI` · `PLAN` · `UCS` · `DIST`
- **[DWG 比较、输入与快照](./dwg-compare/SKILL.md)**
  - 查看差异集，将选定改动引入主图并输出比较快照。
  - `DWG 比较` · `COMPARE` · `COMPAREIMPORT` · `COMPAREEXPORT` · `COMPARECLOSE`
- **[跟踪标记与图形编辑模式](./trace-markup/SKILL.md)**
  - 在反馈覆盖层与主图之间切换编辑目标。
  - `跟踪` · `TRACE` · `TRACEFRONT` · `TRACEBACK`

## 注释标注

- **[注释性尺寸、比例列表与可见性](./annotation-scales/SKILL.md)**
  - 保持打印大小一致，定位视口中注释消失的原因。
  - `注释性` · `CANNOSCALE` · `OBJECTSCALE` · `ANNOAUTOSCALE` · `ANNOALLVISIBLE` · `Annotative`
- **[标注调整、单位与公差](./dimension-styles/SKILL.md)**
  - 区分标注图形比例、测量值换算与公差显示。
  - `公差` · `DIMSTYLE` · `D` · `DIMSCALE` · `DIMLFAC` · `DIMALT`
- **[智能 DIM 预览与关联测量](./smart-dimensions/SKILL.md)**
  - 按几何对象推断标注类型，重新关联脱离的尺寸界线原点。
  - `关联标注` · `DIM` · `DRE` · `DIMASSOC` · `DIMREASSOCIATE` · `DIMALIGNED`
- **[连续标注、基线标注与折断](./dimension-chains/SKILL.md)**
  - 共用原点或串联各段，整理尺寸线间距与交叉处。
  - `基线间距` · `DIMCONTINUE` · `DCO` · `DBA` · `DIMBASELINE` · `DIMSPACE`
- **[多重引线样式、基线与分支](./multileader-styles/SKILL.md)**
  - 控制箭头、基线间隙与共用注释的多个指向。
  - `多重引线样式` · `MLEADER` · `MLS` · `MLD` · `MLE` · `MLEADERSTYLE`
- **[多重引线对齐与合并](./multileader-layout/SKILL.md)**
  - 分布独立标签，或将多个块符号集中到一根引线。
  - `合并多重引线` · `MLEADERALIGN` · `MLA` · `MLC` · `MLEADERCOLLECT`
- **[多行文字分栏与堆叠分数](./mtext-columns/SKILL.md)**
  - 控制同一文字对象的段落流向、栏高与分数分隔符。
  - `堆叠特性` · `MTEXT` · `MT` · `MTEXTCOLUMN`
- **[对象字段与更新事件](./linked-fields/SKILL.md)**
  - 在文字中引用实测特性并控制重算时机。
  - `插入字段` · `FIELD` · `UPDATEFIELD` · `FIELDEVAL`
- **[表格样式、公式与单元引用](./table-formulas/SKILL.md)**
  - 计算区域汇总，控制复制公式时的地址变化。
  - `单元公式` · `TABLE` · `TB` · `TS` · `TABLESTYLE` · `B3`
- **[Excel 数据链接与回写](./excel-links/SKILL.md)**
  - 链接工作表区域，选择表格的数据更新方向。
  - `Excel 数据链接` · `DATALINK` · `DL` · `TB` · `DLU` · `DATALINKUPDATE`

## 布局出图

- **[模型空间、图纸空间与布局视口](./layout-spaces/SKILL.md)**
  - 在图纸上布置原尺寸模型的多个独立实时视图。
  - `图纸空间` · `LAYOUT` · `LO` · `MV` · `MS` · `PS`
- **[矩形、多边形与剪裁视口](./viewport-boundaries/SKILL.md)**
  - 创建异形布局窗口或重定义已有视口边界。
  - `布局视口` · `MVIEW` · `MV` · `VPCLIP`
- **[视口比例与显示锁定](./viewport-scale/SKILL.md)**
  - 指定准确的图纸与模型比例，定位视图并锁定缩放。
  - `显示锁定` · `MVIEW` · `PS` · `CANNOSCALE` · `ZOOM` · `PSPACE`
- **[通过视口转换对象空间](./change-space/SKILL.md)**
  - 在两个空间之间迁移对象并保持其图纸位置与大小。
  - `转换空间` · `CHSPACE` · `PS` · `MSPACE` · `PSPACE`
- **[命名页面设置与打印参数](./page-setup/SKILL.md)**
  - 保存打印设备、图纸、区域与比例设置并跨布局复用。
  - `页面设置管理器` · `PAGESETUP` · `PLOT`
- **[CTB、STB、淡显与打印样式转换](./plot-styles/SKILL.md)**
  - 按索引色或名称映射打印线宽并转换图形模式。
  - `淡显` · `CTB` · `STB` · `PSTYLEMODE` · `CONVERTCTB` · `CONVERTPSTYLES`
- **[图纸集管理器与布局归属](./sheet-sets/SKILL.md)**
  - 将多个 DWG 的布局组织为有编号的图纸列表。
  - `图纸集管理器` · `SHEETSET` · `SSM` · `DST`
- **[批量发布多页 PDF 与复用图纸列表](./batch-publish/SKILL.md)**
  - 安排布局顺序、替代页面设置并合并输出，以便重复发布。
  - `多页 PDF` · `PUBLISH` · `PDF` · `DSD`
- **[电子传递依赖文件与路径](./transmittal/SKILL.md)**
  - 将链接图形、图像、打印样式表和所需字体一起打包。
  - `传递设置` · `ETRANSMIT` · `ZIP` · `XREF`

## 三维建模

- **[受约束动态观察、ViewCube 与视觉样式](./orbit-styles/SKILL.md)**
  - 调整三维观察方向与单个视口中的边线显示。
  - `ViewCube` · `3DORBIT` · `ORBIT` · `CUBE` · `VS` · `VSCURRENT`
- **[拉伸轮廓与按住并拖动的目标](./extrude-presspull/SKILL.md)**
  - 由选择对象判断生成曲面、实体还是偏移面。
  - `倾斜角` · `EXTRUDE` · `EXT` · `PRESSPULL` · `DELOBJ`
- **[旋转轴与旋转角度](./revolve-axis/SKILL.md)**
  - 围绕有向轴旋转轮廓，生成部分或完整回转体。
  - `旋转轴` · `REVOLVE` · `REV` · `DELOBJ`
- **[扫掠路径与放样导向](./sweep-loft/SKILL.md)**
  - 沿曲线移动轮廓，或在有序横截面之间插值。
  - `导向` · `SWEEP` · `LOFT`
- **[实体布尔运算与剖切](./solid-booleans/SKILL.md)**
  - 保留合并体、差集或公共体积，并用平面分割实体。
  - `布尔运算` · `UNION` · `UNI` · `SU` · `IN` · `SL`
- **[平面摄影块与工程投影视图](./orthographic-views/SKILL.md)**
  - 生成固定二维投影或由模型派生的一组布局视图。
  - `投影视图` · `FLATSHOT` · `FSHOT` · `VIEWBASE` · `VIEWPROJ` · `VIEWEDIT`
