# Skydive Skills 索引（简体中文）

面向 OpenAI Skydive 与 GUI Agent 的专业软件操作教程参考索引。按软件分类与软件名称组织。

## 图像处理 (`image`)

### [Adobe Photoshop](./skills/image/photoshop/zh-CN/INDEX.md)

- **[混合颜色带分离滑块合成纹理](./skills/image/photoshop/zh-CN/blend-if-compositing/SKILL.md)** — 拆分黑白滑块，让印花避开深色褶皱，并透出底材上的反光。
- **[胶片电影感与红色光晕](./skills/image/photoshop/zh-CN/cinematic-film-look/SKILL.md)** — 用曲线抬黑压白，从亮部提取红色光晕，再叠加细颗粒。
- **[合成光色匹配与三层接触阴影](./skills/image/photoshop/zh-CN/composite-lighting-and-shadows/SKILL.md)** — 用剪贴曲线统一主体和环境的明暗与色温，再分层绘制接触阴影、环境暗部和投影。
- **[双曲线磨皮与黑白观察层](./skills/image/photoshop/zh-CN/dodge-and-burn-curves/SKILL.md)** — 用两条曲线和黑色蒙版分开提亮、压暗，借助黑白观察层修匀皮肤明暗过渡。
- **[高低频磨皮的 8 位与 16 位算法](./skills/image/photoshop/zh-CN/frequency-separation/SKILL.md)** — 用应用图像与线性光重建人像，分开处理肤色斑块和毛孔纹理。
- **[日系小清新人像调色](./skills/image/photoshop/zh-CN/japanese-airy-tone/SKILL.md)** — 用 Camera Raw 提亮暗部和橙色肤色，配合曲线把黄绿色背景调成清透的薄荷绿。
- **[用通道建立亮部、暗部和中间调亮度蒙版](./skills/image/photoshop/zh-CN/luminosity-masks/SKILL.md)** — 交叉载入选区收窄亮部与暗部，再从全选范围减去两端得到中间调。
- **[奥顿效果与风光柔光](./skills/image/photoshop/zh-CN/orton-effect-glow/SKILL.md)** — 用高斯模糊和剪贴色阶制作柔焦副本，以低不透明度叠回清晰原片并局部保留细节。
- **[选择并遮住与通道抠发丝](./skills/image/photoshop/zh-CN/select-and-mask-hair/SKILL.md)** — 先细化主体轮廓，再用单色通道的灰度局部补回发丝和半透明边缘。
- **[Camera Raw 青橙电影调色](./skills/image/photoshop/zh-CN/teal-orange-grading/SKILL.md)** — 用三个色轮分开青色暗部与暖色肤色，再用平衡控制冷暖交界。

## 矢量与 UI 设计 (`design`)

### [Figma](./skills/design/figma/zh-CN/INDEX.md)

- **[批量重命名与多重编辑组件变体](./skills/design/figma/zh-CN/batch-edit-variants/SKILL.md)** — 统一嵌套图层名称，用多重编辑同步各状态的图标尺寸，再单独给导出画框编号。
- **[用布尔运算制作像素对齐的搜索图标](./skills/design/figma/zh-CN/boolean-search-icon/SKILL.md)** — 用同心圆减去顶层，轮廓化圆头手柄，再把副本拼合为可导出的矢量路径。
- **[按钮变体与文本、布尔、实例交换属性](./skills/design/figma/zh-CN/button-properties/SKILL.md)** — 用四个变体管理按钮尺寸和状态，在实例上直接改文案、显隐图标和切换首选图标。
- **[用原型变量和条件判断制作购物车步进器](./skills/design/figma/zh-CN/cart-conditionals/SKILL.md)** — 用同一数值驱动数量与角标，限制最小值为零，并按实时件数分流结算页面。
- **[可交互开关组件与跨屏状态保留](./skills/design/figma/zh-CN/interactive-switch/SKILL.md)** — 用 Change to 串联开关变体，在页面跳转时选择沿用当前状态或恢复画布初始值。
- **[发布文字样式更新并用开发模式交付](./skills/design/figma/zh-CN/library-handoff/SKILL.md)** — 在团队库发布排版调整，在业务文件中单独接受该样式更新，再标记页面可供开发。
- **[嵌套自动布局制作自适应卡片](./skills/design/figma/zh-CN/responsive-card/SKILL.md)** — 用固定头像、填充容器的文案列和脱离排版的状态角标，让卡片随文字换行增高。
- **[用布局网格和约束适配桌面与手机断点](./skills/design/figma/zh-CN/responsive-columns/SKILL.md)** — 让内容区随十二栏栅格伸缩，再把桌面双栏改排为手机四栏通栏布局。
- **[用智能动画实现列表左滑露出操作按钮](./skills/design/figma/zh-CN/swipe-reveal/SKILL.md)** — 利用同名图层、裁剪内容和拖拽触发器，让消息行滑开并露出固定的归档按钮。
- **[用变量别名切换浅色与深色主题](./skills/design/figma/zh-CN/variable-themes/SKILL.md)** — 把语义化设计令牌映射到基础色板，让卡片内的文字和链接继承画框的明暗模式。

## 视频剪辑与后期 (`video`)

### [Adobe After Effects](./skills/video/after-effects/zh-CN/INDEX.md)

- **[用 3D 摄像机跟踪器把文字贴到实拍墙面](./skills/video/after-effects/zh-CN/camera-tracked-title/SKILL.md)** — 解算摄像机运动，用墙面跟踪点确定平面，再把三维文字吸附到跟踪空对象。
- **[用表达式给徽标加循环摆动、可控抖动和惯性回弹](./skills/video/after-effects/zh-CN/expression-motion-rig/SKILL.md)** — 分别用 loopOut、滑块控制和入帧速度驱动旋转、位置与缩放。
- **[用图表编辑器做快速起转、缓慢停稳的指针](./skills/video/after-effects/zh-CN/graph-editor-easing/SKILL.md)** — 在速度图表中调整关键帧影响范围，再用值图表排查指针越过终点后回摆的问题。
- **[用 Keylight 抠绿幕并保留发丝](./skills/video/after-effects/zh-CN/keylight-green-screen/SKILL.md)** — 通过屏幕遮罩分离前景，用抠像清除器修复压缩边缘，再单独去除绿色反光。
- **[用 Mocha AE 做透视换屏](./skills/video/after-effects/zh-CN/mocha-screen-replacement/SKILL.md)** — 跟踪屏幕边框，把平面四角对准显示区域，再将边角定位数据导出到替换画面预合成。
- **[用预合成和空对象搭建可复用的人名条](./skills/video/after-effects/zh-CN/precomp-null-rig/SKILL.md)** — 用预合成保留错开的入场动画，围绕空对象整体变换，再复制出能单独改字的版本。
- **[用修剪路径和中继器制作放射线动效](./skills/video/after-effects/zh-CN/radial-trim-paths/SKILL.md)** — 错开开放路径两端的修剪动画，再绕同一中心旋转复制出十二道向外迸发的短线。
- **[用 Roto 笔刷 3 分离发丝和手部前景](./skills/video/after-effects/zh-CN/roto-brush-foreground/SKILL.md)** — 在传播首次出错的帧修补选区，优化细边并冻结前景，让字幕从人物身后穿过。
- **[用一张 Alpha 或亮度轨道遮罩衔接两段视频](./skills/video/after-effects/zh-CN/shared-track-mattes/SKILL.md)** — 让两层素材共用一个动态遮罩，反转其中一层，在文字或灰度纹理内外切换画面。
- **[用时间重映射做连续的快慢速转场](./skills/video/after-effects/zh-CN/time-remap-speed-ramp/SKILL.md)** — 将素材帧对齐新的节拍，用值图表平滑变速点，再用像素运动补帧。

### [CapCut Desktop / 剪映专业版](./skills/video/capcut/zh-CN/INDEX.md)

- **[用曲线变速把腾空瞬间卡在重拍上](./skills/video/capcut/zh-CN/beat-speed-ramp/SKILL.md)** — 用自定义曲线控制起跳和落地速度，变速后再把最高点对齐音乐鼓点。
- **[批量统一字幕样式，单独弹出关键词](./skills/video/capcut/zh-CN/caption-highlights/SKILL.md)** — 校正智能字幕的断句和时间，再用独立文本轨给重读词做回弹动画。
- **[复合片段整体推近与关键帧缓出](./skills/video/capcut/zh-CN/compound-clip-zoom/SKILL.md)** — 把产品、箭头和标注合成一层，再用相同的缓出曲线控制缩放和位置。
- **[统一口播响度，用关键帧压低配乐](./skills/video/capcut/zh-CN/dialogue-music-ducking/SKILL.md)** — 先分离人声、统一多段口播响度，再用四个音量关键帧给每句话让出空间。
- **[用前景立柱做无缝遮挡转场](./skills/video/capcut/zh-CN/foreground-mask-wipe/SKILL.md)** — 用线性蒙版跟随前景边缘，在立柱经过的位置逐帧露出下一镜。
- **[用下一镜首帧做人物定格入场](./skills/video/capcut/zh-CN/freeze-cutout-reveal/SKILL.md)** — 把下一镜首帧抠成人物定格，提前滑入上一镜，在切点接回真人动作。
- **[绿幕色度抠图与发丝修边](./skills/video/capcut/zh-CN/green-screen-key/SKILL.md)** — 先用矩形蒙版排除灯架和暗角，再取色抠掉绿幕，用深浅底色检查边缘。
- **[用 HSL 和曲线调出青蓝背景与暖肤色](./skills/video/capcut/zh-CN/hsl-curve-grade/SKILL.md)** — 把蓝色往青色偏移，单独提亮橙色，再用三点曲线拉开明暗。
- **[让横移大字从人物身后穿过](./skills/video/capcut/zh-CN/text-behind-subject/SKILL.md)** — 用复合片段收纳文字和底片，在上轨用智能抠像遮住经过人物的字。
- **[让文字跟踪骑手，遮挡后重新锁定](./skills/video/capcut/zh-CN/tracked-callout/SKILL.md)** — 用运动跟踪把文字标注绑到头盔贴纸上，分两段跟踪避免遮挡后跑偏。

## 办公与演示 (`office`)

### [Microsoft Excel](./skills/office/excel/zh-CN/INDEX.md)

- **[用条件格式整行标记逾期发票并突出重复编号](./skills/office/excel/zh-CN/conditional-formatting-rows/SKILL.md)** — 用混合引用区分逾期和临近到期的整行记录，再叠加重复编号的加粗规则。
- **[按行列标签合并多张顺序不同的预算表](./skills/office/excel/zh-CN/consolidate-by-label/SKILL.md)** — 用合并计算按部门和月份匹配各工作表，按需保留汇总快照或建立源数据链接。
- **[动态数组生成二级联动下拉菜单](./skills/office/excel/zh-CN/dependent-dropdowns/SKILL.md)** — 用 FILTER、UNIQUE 和 SORT 生成数据验证序列，切换类别后提示重选失效的商品。
- **[用定位条件批量补齐空白分组并转成固定值](./skills/office/excel/zh-CN/fill-blank-labels/SKILL.md)** — 选中空值，一次填入引用上一行的相对公式，再用选择性粘贴固定分组名称。
- **[双条件查单价，再按数量匹配阶梯折扣](./skills/office/excel/zh-CN/multi-criteria-lookup/SKILL.md)** — 用 XLOOKUP 或 INDEX/MATCH 同时匹配商品和尺码，再按数量下限近似匹配折扣。
- **[用一个切片器联动地区和产品利润表](./skills/office/excel/zh-CN/pivot-slicer-dashboard/SKILL.md)** — 在数据透视表中添加利润计算字段，用报表连接让两张透视表共用渠道切片器。
- **[用 Power Query 逆透视月份列并追加分店数据](./skills/office/excel/zh-CN/power-query-unpivot-append/SKILL.md)** — 将两家分店的月度宽表转为分店、货号、月份、金额四列明细，新增月份后可刷新。
- **[打印宽表时每页重复表头，横向只占一页](./skills/office/excel/zh-CN/print-repeating-headers/SKILL.md)** — 用打印区域排除备注列，设置顶端标题行并只限制页宽，让长表纵向自然分页。
- **[用次坐标轴组合图对照销售额与毛利率](./skills/office/excel/zh-CN/secondary-axis-combo/SKILL.md)** — 用簇状柱形图表示销售额，用折线表示毛利率，分别设置金额和百分比刻度。
- **[用结构化引用自动填充订单金额并计算筛选占比](./skills/office/excel/zh-CN/structured-table-totals/SKILL.md)** — 用表格计算列逐行算金额，再用汇总行和 SUBTOTAL 对照可见金额与全部订单总额。
