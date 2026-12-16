# Microsoft Power BI Desktop 技能索引（简体中文）

用 Power Query 整理数据，建立模型关系、编写 DAX 计算并制作可发布到 Power BI 服务的交互式报表。

## Power Query 清洗

- **[应用的步骤与查询折叠边界](./applied-steps-folding/SKILL.md)**
  - 逐步定位 Power Query 能交给数据源执行的转换。
  - `Power Query` · `应用的步骤` · `查询折叠` · `查看本机查询`
- **[列类型与区域设置转换](./types-locale/SKILL.md)**
  - 按源数据的日期和小数写法解析文本，保留标识符的前导零。
  - `Power Query` · `数据类型` · `使用区域设置`
- **[拆分列、提取文本与从示例添加列](./split-extract-examples/SKILL.md)**
  - 按分隔符生成多列、多行或一个派生值。
  - `Power Query` · `拆分列` · `提取` · `从示例添加列`
- **[透视、逆透视与动态列集](./pivot-unpivot/SKILL.md)**
  - 把列标题转成属性行，转回宽表时处理重复单元格。
  - `Power Query` · `逆透视列` · `取消透视其他列` · `透视列`
- **[分组依据与嵌套表输出](./group-by/SKILL.md)**
  - 按指定键组合计数、总和与明细子表。
  - `Power Query` · `分组依据` · `所有行` · `Table.Max`
- **[合并查询的联接类型、模糊键与追加查询](./merge-append/SKILL.md)**
  - 按键匹配行，或按列名纵向堆叠表。
  - `Power Query` · `合并查询` · `模糊匹配` · `追加查询`
- **[文件夹合并与自动生成的函数](./folder-combine/SKILL.md)**
  - 先筛选文件列表，再编辑逐个处理二进制文件的示例转换。
  - `Power Query` · `文件夹` · `合并文件` · `自定义函数`
- **[引用、复制与查询加载设置](./query-dependencies/SKILL.md)**
  - 建立查询分支，控制哪些结果进入语义模型。
  - `Power Query` · `引用` · `复制` · `启用加载`
- **[数据源参数与连接设置](./source-parameters/SKILL.md)**
  - 切换服务器或文件夹，复用后续转换步骤。
  - `Power Query` · `管理参数` · `数据源设置`

## 数据建模

- **[Desktop 各视图的操作范围](./desktop-views/SKILL.md)**
  - 按任务选择视图，区分已加载的行、模型定义与查询结果。
  - `报表视图` · `表视图` · `模型视图` · `DAX` · `TMDL`
- **[复合模型中的导入、DirectQuery 与双重存储](./storage-modes/SKILL.md)**
  - 根据查询涉及的表和关系，判断数据来自缓存还是源端。
  - `获取数据` · `导入` · `DirectQuery` · `双模式` · `复合模型`
- **[星型架构、基数与交叉筛选方向](./relationship-direction/SKILL.md)**
  - 确定唯一键并控制维度筛选向事实表的传播。
  - `星型架构` · `关系` · `基数` · `交叉筛选方向`
- **[活动路径、角色扮演日期维度与 USERELATIONSHIP](./date-roles/SKILL.md)**
  - 为一个度量值切换日期键，或提供两个独立的日期切片器。
  - `角色扮演维度` · `非活动关系` · `USERELATIONSHIP`
- **[标记为日期表与自动日期/时间](./mark-date-table/SKILL.md)**
  - 为经典时间智能指定统一日历，替换隐藏的日期层次结构。
  - `标记为日期表` · `自动日期/时间` · `时间智能`
- **[模型关系图、布局与批量属性](./model-layouts/SKILL.md)**
  - 单独查看一组相关表，并批量修改共同属性。
  - `模型视图` · `布局` · `模型资源管理器`
- **[显示文件夹、汇总与数据类别](./field-properties/SKILL.md)**
  - 组织模型字段，设置默认汇总方式、显示格式与呈现方式。
  - `显示文件夹` · `汇总` · `数据类别` · `图像 URL`
- **[层次结构与按列排序](./hierarchy-sort/SKILL.md)**
  - 按月份编号排列月份名称，控制下钻时是否保留父级分组。
  - `层次结构` · `按列排序` · `向下钻取` · `月份排序`

## DAX 与计算

- **[度量值、计算列与计算表](./model-calculations/SKILL.md)**
  - 按求值上下文和存储需求选择导入模型的计算方式。
  - `DAX` · `度量值` · `计算列` · `计算表` · `行上下文`
- **[CALCULATE、上下文转换与视觉对象总计](./calculate-context/SKILL.md)**
  - 指定分母移除哪些筛选，以及保留哪些外部选择。
  - `CALCULATE` · `筛选上下文` · `ALLSELECTED` · `ALLEXCEPT` · `REMOVEFILTERS`
- **[SUMX、AVERAGEX、RANKX 与 VAR 调试](./iterators-variables/SKILL.md)**
  - 选择迭代粒度和并列排名规则，检查 DAX 中间结果。
  - `DAX` · `SUMX` · `AVERAGEX` · `RANKX` · `VAR`
- **[年初至今、同期与滚动窗口](./time-intelligence/SKILL.md)**
  - 使用经典日期列写法构建累计、平移与滚动期间度量值。
  - `时间智能` · `TOTALYTD` · `SAMEPERIODLASTYEAR` · `DATEADD` · `DATESINPERIOD`
- **[计算组与动态格式字符串](./calculation-groups/SKILL.md)**
  - 对多个显式度量值复用时间计算，并单独指定各计算项的格式。
  - `计算组` · `计算项` · `SELECTEDMEASURE` · `动态格式字符串`
- **[基于视觉对象矩阵的视觉计算](./visual-calculations/SKILL.md)**
  - 沿视觉对象的轴计算累计、移动平均和父级占比。
  - `视觉计算` · `RUNNINGSUM` · `MOVINGAVERAGE` · `PREVIOUS` · `COLLAPSE`
- **[DAX 查询视图与查询范围度量值](./dax-query-view/SKILL.md)**
  - 运行表表达式，将选定的度量值定义写入可编辑模型。
  - `DAX 查询视图` · `EVALUATE` · `DEFINE MEASURE` · `快速查询`
- **[用 TMDL 视图批量编辑元数据](./tmdl-scripts/SKILL.md)**
  - 生成所选对象的脚本，对比模型差异后应用格式更改。
  - `TMDL 视图` · `createOrReplace` · `元数据` · `formatString`
- **[数值范围参数与假设分析度量值](./numeric-range/SKILL.md)**
  - 生成可选数列，将当前选值传给度量值。
  - `假设分析` · `数值范围` · `SELECTEDVALUE`

## 视觉对象与分析

- **[对象内交互与字段分配](./on-object-building/SKILL.md)**
  - 在自动建议图表与手动指定轴、图例和值之间切换。
  - `对象内交互` · `可视化效果` · `字段区域`
- **[条件格式中的颜色、数据条、图标与链接](./conditional-formatting/SKILL.md)**
  - 用聚合值或 DAX 表达式控制表格及矩阵单元格的外观。
  - `条件格式` · `数据条` · `图标` · `字段值` · `Web URL`
- **[多重小图与同步坐标轴](./small-multiples/SKILL.md)**
  - 按类别拆分图表，用统一坐标轴比较各面板并调整网格密度。
  - `多重小图` · `网格` · `坐标轴`
- **[参考线、趋势线与误差线](./analytics-lines/SKILL.md)**
  - 用固定目标、动态统计量或逐点上下界比较序列。
  - `分析` · `常量线` · `趋势线` · `误差线`
- **[折线图预测与异常检测](./forecast-anomalies/SKILL.md)**
  - 区分未来预测的置信区间与历史观测中的异常点。
  - `预测` · `异常检测` · `折线图`
- **[动态标题与智能叙述中的值](./dynamic-text/SKILL.md)**
  - 将视觉对象标题与可编辑叙述绑定到响应筛选的度量值。
  - `动态标题` · `智能叙述` · `SELECTEDVALUE`
- **[JSON 报表主题与视觉对象局部格式](./report-themes/SKILL.md)**
  - 迁移调色板和样式默认值，让单独修改的属性重新继承主题。
  - `报表主题` · `JSON` · `dataColors` · `visualStyles`
- **[移动布局与独立格式设置](./mobile-layout/SKILL.md)**
  - 在手机画布重新排布已有视觉对象，单独调整格式属性。
  - `移动布局` · `页面视觉对象` · `格式`

## 筛选与交互导航

- **[筛选范围、锁定与隐藏筛选卡](./filter-scopes/SKILL.md)**
  - 按报表、页和视觉对象施加限制，控制读者可修改的筛选卡。
  - `筛选器窗格` · `视觉对象筛选器` · `页面筛选器` · `锁定筛选器`
- **[切片器样式、层次结构与相对日期](./slicer-styles/SKILL.md)**
  - 按字段类型配置分类、数值区间或滚动日期选择。
  - `切片器` · `下拉列表` · `介于` · `相对日期` · `层次结构`
- **[同步切片器与页面可见性](./sync-slicers/SKILL.md)**
  - 独立设置哪些页共享选择、哪些页显示控件。
  - `同步切片器` · `可见性` · `页面筛选器`
- **[按来源和目标编辑交互](./edit-interactions/SKILL.md)**
  - 逐对指定视觉对象之间的筛选、突出显示或无交互行为。
  - `编辑交互` · `交叉筛选` · `交叉突出显示`
- **[字段参数切换动态轴与度量值](./field-parameters/SKILL.md)**
  - 用两个独立切片器切换同一视觉对象的分组与值字段。
  - `字段参数` · `动态轴` · `NAMEOF` · `度量值切换`
- **[书签与选择窗格的显隐切换](./bookmark-visibility/SKILL.md)**
  - 用按钮切换图层，同时保留读者的切片器选择。
  - `书签` · `选择窗格` · `所选视觉对象` · `按钮`
- **[页面导航器与动态按钮目标](./button-navigation/SKILL.md)**
  - 选择自动页面链接、书签组或由度量值决定的跳转目标。
  - `页面导航` · `书签导航器` · `按钮操作`
- **[钻取筛选器、附加上下文与返回按钮](./drillthrough-pages/SKILL.md)**
  - 将所选键传给明细页，控制一并传递的其他筛选条件。
  - `钻取` · `钻取筛选器` · `返回按钮`
- **[报表工具提示页与字段匹配](./report-page-tooltips/SKILL.md)**
  - 设计紧凑的悬停页面，设置自动匹配或手动指定。
  - `报表工具提示` · `工具提示字段` · `悬停`
- **[键盘焦点、视觉对象层级与叠放顺序](./keyboard-focus/SKILL.md)**
  - 用键盘在报表区域和数据点之间移动，并调整画布对象的位置。
  - `Windows` · `键盘快捷方式` · `选择窗格`

## 性能、安全与发布

- **[性能分析器计时与 DAX 查询重放](./performance-analyzer/SKILL.md)**
  - 区分模型耗时、渲染与等待，重放视觉对象生成的查询。
  - `性能分析器` · `复制查询` · `DAX 查询视图`
- **[静态与动态行级安全性](./row-level-security/SKILL.md)**
  - 定义模型角色，模拟用户主体名称并在服务中分配成员。
  - `行级安全性` · `RLS` · `管理角色` · `以角色身份查看` · `USERPRINCIPALNAME`
- **[增量刷新窗口与分区边界](./incremental-refresh/SKILL.md)**
  - 绑定 RangeStart 和 RangeEnd，区分历史保留期与刷新期。
  - `增量刷新` · `RangeStart` · `RangeEnd` · `分区`
- **[PBIX 文件、PBIT 模板与 PBIP 项目](./project-formats/SKILL.md)**
  - 选择工作文件、可复用定义或便于 Git 比较的项目目录。
  - `PBIX` · `PBIT` · `PBIP` · `Git` · `TMDL`
- **[导出 PDF 页面与静态 PowerPoint](./export-pdf-powerpoint/SKILL.md)**
  - 选择 Desktop 或服务端导出路径，控制要保留的报表状态。
  - `导出` · `PDF` · `PowerPoint` · `当前值`
- **[发布到工作区与替换语义模型](./publish-workspace/SKILL.md)**
  - 区分本地模型发布、连接已有模型的报表和服务端刷新。
  - `发布` · `工作区` · `语义模型` · `Power BI 服务`
