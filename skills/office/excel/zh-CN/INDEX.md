# Microsoft Excel 技能索引（简体中文）

用表格、动态数组公式和 Power Query 整理数据，用数据透视表和图表制作分析报表。

## 数据准备

- **[Excel 表格：结构化引用、计算列与筛选汇总](./structured-table-totals/SKILL.md)**
  - 用当前行引用自动填充计算列，对比 SUBTOTAL 参数 9 和 109 对隐藏行的处理。
  - `Excel 表格` · `结构化引用` · `计算列` · `汇总行` · `SUBTOTAL` · `筛选占比`
- **[UTF-8 CSV 导入：字符编码与文本列类型](./utf8-csv-identifiers/SKILL.md)**
  - 指定文件编码并控制类型检测，保留中文、前导零和超过 15 位的编号。
  - `UTF-8` · `CSV` · `Power Query` · `前导零` · `中文乱码`
- **[分列与快速填充：分隔符、列类型和示例模式](./text-columns-flash-fill/SKILL.md)**
  - 用分列向导控制分隔符和列类型，再通过相邻示例提取或重排字段。
  - `分列` · `快速填充` · `分隔符号` · `前导零`
- **[定位条件：批量填充空值与选择性粘贴数值](./fill-blank-labels/SKILL.md)**
  - 定位不连续的空单元格，批量引用上一行，在排序前将公式转换为数值。
  - `定位条件` · `空值` · `批量填充` · `选择性粘贴` · `数据清洗`
- **[高级筛选：与或条件区域及不重复记录提取](./advanced-filter-extract/SKILL.md)**
  - 用重复表头限定区间，按行组合与或条件，将不重复结果复制到其他区域。
  - `高级筛选` · `不重复记录` · `与或条件` · `条件区域`
- **[定位可见单元格：复制折叠或筛选后的数值](./copy-visible-summary/SKILL.md)**
  - 排除隐藏行列，将可见结果紧凑粘贴为不带公式的数值。
  - `可见单元格` · `定位条件` · `粘贴数值` · `分级显示`
- **[分类汇总：嵌套分组与分级显示](./outline-nested-subtotals/SKILL.md)**
  - 按外层和内层键排序，保留已有分类汇总，按级别展开或移除汇总。
  - `分类汇总` · `分级显示` · `分组` · `多级汇总`
- **[合并计算：按首行与最左列跨表汇总](./consolidate-by-label/SKILL.md)**
  - 按标签匹配顺序不同的区域，区分静态汇总、源数据链接和同位置求和。
  - `合并计算` · `多工作表汇总` · `分类汇总` · `源数据链接` · `三维引用`
- **[双表核对：合并唯一键与比较出现次数](./reconcile-list-counts/SKILL.md)**
  - 合并两列键并去重，按出现次数筛出缺项和重复次数不一致的记录。
  - `UNIQUE` · `VSTACK` · `COUNTIF` · `对账` · `重复次数`
- **[数据验证：用溢出引用建立联动下拉列表](./dependent-dropdowns/SKILL.md)**
  - 用 SORT、UNIQUE、FILTER 生成两级序列来源，借助 XMATCH 检出已失效的选择。
  - `动态数组` · `FILTER` · `UNIQUE` · `SORT` · `数据验证` · `二级联动下拉菜单`
- **[自定义数据验证：限定位数、字符类型与唯一性](./validate-unique-codes/SKILL.md)**
  - 组合文本、长度和重复检查，设置停止警告，并复核可能绕过验证的粘贴数据。
  - `数据验证` · `COUNTIF` · `唯一编号` · `停止`

## 公式与数组

- **[SUMIFS 与 COUNTIFS：多条件汇总与日期区间](./monthly-criteria-report/SKILL.md)**
  - 分别锁定行列标题，以含起点、不含终点的时间区间统计金额和笔数。
  - `SUMIFS` · `COUNTIFS` · `EDATE` · `混合引用`
- **[SUMPRODUCT 与 SUMIF：按条件计算加权平均值](./weighted-unit-cost/SKILL.md)**
  - 为加权和与权重合计指定相同条件，处理权重合计为零的情形。
  - `SUMPRODUCT` · `加权平均` · `加权和` · `条件汇总`
- **[多条件查找与区间近似匹配（XLOOKUP / INDEX+MATCH）](./multi-criteria-lookup/SKILL.md)**
  - 将多个条件相乘定位匹配行，按区间下限或上限设置 XLOOKUP 的匹配模式。
  - `XLOOKUP` · `INDEX` · `MATCH` · `多条件查找` · `近似匹配` · `区间匹配`
- **[跨日时间差：MOD 与累计时长格式 [h]:mm](./overnight-timesheet/SKILL.md)**
  - 处理跨零点时间差，显示超过 24 小时的合计，并将日期小数换算成小时数。
  - `时间差` · `MOD` · `跨日` · `累计时长`
- **[WORKDAY.INTL 与 NETWORKDAYS.INTL：自定义工作日历](./workday-custom-calendar/SKILL.md)**
  - 用七位掩码自定义周末，排除节假日，用实际工作日清单处理调休补班。
  - `WORKDAY.INTL` · `NETWORKDAYS.INTL` · `调休` · `工作日`
- **[SEQUENCE 与 WEEKDAY：动态月历与日期标记](./monthly-calendar-grid/SKILL.md)**
  - 按指定星期计算月历起点，用条件格式标记六周溢出区域中的跨月日期和指定日期。
  - `SEQUENCE` · `WEEKDAY` · `动态日历` · `条件格式`
- **[FILTER、SORTBY 与 TAKE：多条件筛选和前 N 项](./filter-ranked-orders/SKILL.md)**
  - 组合布尔条件，设置同值时的次级排序键，限制返回行数并处理空结果。
  - `FILTER` · `SORTBY` · `TAKE` · `前十名` · `溢出区域`
- **[VSTACK 与 HSTACK：列重排、数组拼接与来源标记](./stack-branch-tables/SKILL.md)**
  - 用 CHOOSECOLS 统一列序，逐行生成来源标签，避免数组高度不一致产生填充值。
  - `VSTACK` · `HSTACK` · `CHOOSECOLS` · `动态数组`
- **[GROUPBY 与 PIVOTBY：动态分组汇总与交叉表](./groupby-pivotby-sales/SKILL.md)**
  - 控制标题、排序方向、筛选数组和总计层级，生成自动重算的汇总区域。
  - `GROUPBY` · `PIVOTBY` · `动态数组` · `交叉汇总`
- **[TEXTSPLIT 与 TEXTJOIN：混合分隔符拆分、去重和合并](./split-clean-rejoin-tags/SKILL.md)**
  - 统一中英文分隔符，纵向拆分并清除空格，再按首次出现顺序合并不重复项。
  - `TEXTSPLIT` · `TEXTJOIN` · `SUBSTITUTE` · `UNIQUE` · `标签清洗`
- **[正则文本处理：提取、替换与整串验证](./regex-order-codes/SKILL.md)**
  - 设置匹配边界、大小写和返回模式，清理分隔符后验证完整字符串。
  - `REGEXEXTRACT` · `REGEXREPLACE` · `REGEXTEST` · `正则表达式`
- **[LET 与 LAMBDA：局部变量与工作簿自定义函数](./let-lambda-tier-fee/SKILL.md)**
  - 用 LET 保存中间结果，就地测试 LAMBDA 参数顺序，再通过定义名称注册函数。
  - `LET` · `LAMBDA` · `定义名称` · `参数绑定`
- **[SCAN 与 LAMBDA：逐行累计与首次越界定位](./scan-running-balance/SKILL.md)**
  - 指定初值并逐行传递累计结果，用 XLOOKUP 查找首次越界的位置。
  - `SCAN` · `LAMBDA` · `累计值` · `阈值`
- **[公式审核：追踪引用、追踪从属与公式求值](./trace-evaluate-formula/SKILL.md)**
  - 沿箭头追踪多级依赖，分步查看嵌套表达式和逻辑测试的求值过程。
  - `公式审核` · `追踪引用单元格` · `公式求值`

## 获取和转换

- **[Power Query：从文件夹合并文件与转换示例文件](./power-query-folder-combine/SKILL.md)**
  - 先筛选文件清单，再编辑共用的示例转换，刷新时保留每行来源文件名。
  - `Power Query` · `从文件夹` · `合并文件` · `示例文件` · `刷新`
- **[Power Query：按区域设置转换类型与保留错误](./power-query-locale-errors/SKILL.md)**
  - 分别设置日期和数字的源地区，引用转换结果，单独保留出错行。
  - `Power Query` · `使用区域设置` · `保留错误` · `日期转换`
- **[Power Query：逆透视其他列与追加查询](./power-query-unpivot-append/SKILL.md)**
  - 保留标识列，将其余列的标题转为行值，再按列名对齐并追加查询。
  - `Power Query` · `逆透视其他列` · `追加查询` · `数据清洗` · `全部刷新`
- **[Power Query：左外部联接与左反联接](./power-query-merge-audit/SKILL.md)**
  - 按单键或复合键匹配，展开嵌套表，区分未匹配记录与已匹配的空字段。
  - `Power Query` · `合并查询` · `左外部` · `左反` · `对账`
- **[Power Query：分组依据与组内排序取首行](./power-query-latest-record/SKILL.md)**
  - 用所有行保留组内明细，通过 Table.Sort 多列排序，为每个键取出完整记录。
  - `Power Query` · `分组依据` · `所有行` · `Table.Sort` · `去重`

## 数据透视表

- **[数据透视表：日期周期与数值区间组合](./pivot-group-dates-bands/SKILL.md)**
  - 组合年、季度等时间层级，在另一轴设置数值区间的起点、终点和步长。
  - `数据透视表` · `组合` · `季度` · `区间` · `频数`
- **[数据透视表值显示方式：父行汇总百分比与累计值](./pivot-parent-running-total/SKILL.md)**
  - 重复添加值字段，并排显示原值、父项占比和按基本字段计算的累计值。
  - `数据透视表` · `值显示方式` · `父行汇总百分比` · `累计`
- **[数据透视表：用差异与差异百分比计算同比](./pivot-year-over-year/SKILL.md)**
  - 设置基本字段和上一项，对齐同期数据并识别基期缺失或为零的情况。
  - `数据透视表` · `同比` · `差异百分比` · `上一个`
- **[数据透视表：按报表筛选项拆分工作表](./pivot-report-filter-pages/SKILL.md)**
  - 按筛选字段的项目批量生成同布局分表，区分刷新现有数据和新增工作表。
  - `数据透视表` · `显示报表筛选页` · `拆分工作表`
- **[数据透视图：前 N 项值筛选与动态排序](./pivotchart-top-products/SKILL.md)**
  - 按值字段的汇总结果筛选前 N 项，随报表筛选条件切换图表排名。
  - `数据透视图` · `前十项` · `值筛选` · `排名`
- **[数据透视表：计算字段与切片器报表连接](./pivot-slicer-dashboard/SKILL.md)**
  - 用源字段建立计算字段，通过报表连接让切片器控制共用缓存的多张数据透视表。
  - `数据透视表` · `切片器` · `计算字段` · `报表连接` · `仪表板`
- **[数据透视表：日程表筛选与 GETPIVOTDATA 取值](./pivot-timeline-kpi/SKILL.md)**
  - 用日程表筛选连续日期区间，按字段名和项目名提取可见汇总值。
  - `数据透视表` · `日程表` · `GETPIVOTDATA` · `看板`
- **[数据模型：一对多关系与多表数据透视表](./data-model-relationships/SKILL.md)**
  - 在 Windows 版中关联外键与唯一主键，跨表拖放字段并识别未匹配记录。
  - `数据模型` · `关系` · `数据透视表` · `外键`
- **[Power Pivot：用 DAX 度量值计算汇总比率](./power-pivot-margin-measure/SKILL.md)**
  - 用 SUM 和 DIVIDE 按当前筛选上下文重算小计、总计和比率，处理零分母。
  - `Power Pivot` · `DAX` · `度量值` · `DIVIDE` · `汇总比率`

## 图表与格式

- **[自定义数字格式：百万缩放、万亿单位与条件颜色](./custom-number-units/SKILL.md)**
  - 区分逗号显示缩放和万、亿数值换算，设置正负零分段及条件颜色代码。
  - `自定义数字格式` · `百万` · `万` · `亿` · `颜色代码`
- **[条件格式公式：混合引用整行高亮与多规则优先级](./conditional-formatting-rows/SKILL.md)**
  - 用混合引用按行判断，设置规则应用范围，控制填充色与字体规则的优先级和叠加方式。
  - `条件格式` · `混合引用` · `TODAY` · `COUNTIF` · `重复值` · `到期提醒`
- **[迷你图：组合、统一纵轴与数据点标记](./sparklines-shared-scale/SKILL.md)**
  - 为多行迷你图统一纵轴上下限，标记各系列最低点以比较波动幅度。
  - `迷你图` · `折线` · `统一坐标轴` · `低点`
- **[组合图：次坐标轴与双轴刻度设置](./secondary-axis-combo/SKILL.md)**
  - 将百分比系列绘制在次坐标轴上，分别设置两轴的边界、主要单位和数字格式。
  - `组合图` · `次坐标轴` · `簇状柱形图` · `折线图` · `百分比` · `坐标轴刻度`
- **[动态图表：用 INDEX 定义可扩展的系列与轴标签](./dynamic-named-chart/SKILL.md)**
  - 用同一行数计算两个名称的引用终点，使系列值和分类轴标签同步扩展。
  - `定义名称` · `INDEX` · `动态图表` · `COUNTA`
- **[甘特图：堆积条形图、隐藏起始系列与日期轴](./gantt-stacked-bars/SKILL.md)**
  - 用日期序列号控制偏移，反转类别顺序并设置时间轴下限。
  - `甘特图` · `堆积条形图` · `日期` · `坐标轴最小值`
- **[瀑布图：增减项、中间汇总与连接线](./waterfall-profit-bridge/SKILL.md)**
  - 将指定数据点设为汇总，使小计和总计从零轴起算，保留中间变动柱。
  - `瀑布图` · `设为汇总` · `连接线` · `累计变动`
- **[直方图：箱宽度、下溢箱与溢出箱](./histogram-bin-limits/SKILL.md)**
  - 设置固定区间和两端阈值，用边界值核对各箱的计数规则。
  - `直方图` · `箱宽度` · `异常值` · `频数`

## 模拟分析

- **[PMT、IPMT 与 PPMT：等额本息与逐期摊还](./loan-amortization/SKILL.md)**
  - 统一利率和期数单位，处理现金流方向，逐期拆分本息并计算剩余本金。
  - `PMT` · `IPMT` · `PPMT` · `等额本息`
- **[XIRR 与 XNPV：不定期现金流的年化收益与折现](./irregular-cash-flows/SKILL.md)**
  - 按日期匹配现金流，指定折现率，并用净现值为零的条件复核内部收益率。
  - `XIRR` · `XNPV` · `不定期现金流` · `年化收益率`
- **[单变量求解：目标单元格、目标值与可变单元格](./goal-seek-break-even/SKILL.md)**
  - 从公式目标值反推单个输入，选择保留或还原结果并检查整数边界。
  - `单变量求解` · `模拟分析` · `目标值`
- **[模拟运算表：单变量与双变量敏感性分析](./what-if-data-tables/SKILL.md)**
  - 区分行输入与列输入，指定模型变量和输出公式，生成敏感性矩阵。
  - `模拟分析` · `模拟运算表` · `敏感性分析` · `双变量`
- **[方案管理器：可变单元格与方案摘要](./scenario-comparison/SKILL.md)**
  - 保存多组输入值，切换活动方案并在静态摘要中比较结果单元格。
  - `方案管理器` · `模拟分析` · `方案摘要`
- **[规划求解：线性目标、约束条件与整数解](./solver-production-mix/SKILL.md)**
  - 用 SUMPRODUCT 关联目标与决策变量，设置线性约束、非负下限和整数条件。
  - `规划求解` · `单纯线性规划` · `SUMPRODUCT` · `整数约束`
- **[分析工具库：线性回归与残差图](./regression-analysis-toolpak/SKILL.md)**
  - 指定因变量与自变量区域，读取回归系数，检查预测值和残差分布。
  - `分析工具库` · `回归` · `系数` · `残差`
- **[预测工作表：季节性、回测与 FORECAST.ETS](./seasonal-forecast-sheet/SKILL.md)**
  - 指定预测起止日期、季节周期和置信区间，留出历史数据检验预测偏差。
  - `预测工作表` · `FORECAST.ETS` · `季节性` · `置信区间`

## 工作簿工具

- **[冻结窗格与自定义视图：行列锁定及筛选布局](./freeze-compare-views/SKILL.md)**
  - 按活动单元格同时冻结行列，在 Windows 版保存隐藏行列及筛选设置。
  - `冻结窗格` · `自定义视图` · `筛选` · `隐藏列`
- **[协作工作簿：工作表视图与显示更改](./shared-sheet-views/SKILL.md)**
  - 单独保存排序和筛选布局，按区域追踪共享单元格的修改记录。
  - `工作表视图` · `显示更改` · `共同创作` · `OneDrive`
- **[工作表组合：跨表同步填充公式与设置格式](./grouped-sheet-formulas/SKILL.md)**
  - 组合相邻或不相邻的工作表，同步编辑相同位置并保留各表的相对引用。
  - `工作表组合` · `取消组合工作表` · `批量公式` · `月报模板`
- **[工作簿链接：查找外部引用、更新与更改源](./repair-workbook-links/SKILL.md)**
  - 定位外部公式并刷新数值，区分更改源和断开链接对公式的影响。
  - `工作簿链接` · `更改源` · `外部引用`
- **[保护工作表：解锁输入区域与隐藏公式](./protect-input-cells/SKILL.md)**
  - 设置锁定和隐藏属性，限制可选区域，保留允许编辑的单元格。
  - `保护工作表` · `锁定` · `隐藏` · `录入区域`
- **[录制宏：相对引用与宏保存位置](./record-relative-macro/SKILL.md)**
  - 以活动单元格为起点录制相对操作，区分当前工作簿和个人宏工作簿。
  - `录制宏` · `相对引用` · `VBA` · `启用宏的工作簿`
- **[页面设置：打印区域、重复标题与单页宽度缩放](./print-repeating-headers/SKILL.md)**
  - 设置顶端标题行，限制横向页数并保留纵向分页，区分自动缩放与手动分页符。
  - `打印区域` · `打印标题` · `顶端标题行` · `页面设置` · `缩放` · `分页`
