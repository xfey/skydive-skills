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
