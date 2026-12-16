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

### [Adobe Illustrator](./skills/design/illustrator/zh-CN/INDEX.md)

- **[用外观面板给徽章叠双边框和立体投影](./skills/design/illustrator/zh-CN/appearance-depth/SKILL.md)** — 在外观面板排列多重填充与描边，只给底层填充添加变换副本。
- **[用艺术画笔拉长藤蔓并保护两端](./skills/design/illustrator/zh-CN/art-brush/SKILL.md)** — 让拉伸只发生在藤茎中段，用描边颜色为黑色笔刷原稿着色。
- **[用替换混合轴制作渐变节奏带](./skills/design/illustrator/zh-CN/blend-spine/SKILL.md)** — 让十根色条沿曲线改变长短和颜色，再切换朝向和排列方向。
- **[用重新着色图稿和全局色色板管理品牌色](./skills/design/illustrator/zh-CN/brand-recolor/SKILL.md)** — 联动旋转色相，从参考图提取配色，再把定稿颜色绑定到全局色色板。
- **[用半砖错位图案制作无缝包装纸](./skills/design/illustrator/zh-CN/brick-pattern/SKILL.md)** — 固定图块周期，控制交叠顺序，单独缩放包装上的图案。
- **[让圆形徽章的上下弧文字都正向可读](./skills/design/illustrator/zh-CN/circular-type/SKILL.md)** — 用两条同心文字路径、中间括号和基线偏移平衡徽章上下两行字。
- **[用可更新的柱线组合图对比实绩与目标](./skills/design/illustrator/zh-CN/combo-graph/SKILL.md)** — 通过图例单独选中一个数据系列，把目标值改成折线并保留数据编辑能力。
- **[用形状生成器拼云朵，给标志留一个可调的孔](./skills/design/illustrator/zh-CN/compound-logo/SKILL.md)** — 用形状生成器合并云瓣，再用路径查找器保留可以移动的镂空形状。
- **[给产品图标注边长、角度与孔径](./skills/design/illustrator/zh-CN/dimension-sheet/SKILL.md)** — 区分斜边实长和水平投影，按比例标出转角与圆孔直径。
- **[用动态符号管理一组不同配色的图标](./skills/design/illustrator/zh-CN/dynamic-symbols/SKILL.md)** — 给每个实例单独换色，修改符号时同步更新整组图标的结构。
- **[用封套扭曲把标题贴合旗面](./skills/design/illustrator/zh-CN/envelope-lettering/SKILL.md)** — 用顶层轮廓建立封套，分别调整文字和旗面，再用网格控制局部弯曲。
- **[用自由形状渐变绘制流动色带](./skills/design/illustrator/zh-CN/freeform-gradient/SKILL.md)** — 混合独立色标和弧线色标，分别控制色块的扩展范围和色带走向。
- **[用渐变网格表现珠子的高光和反光](./skills/design/illustrator/zh-CN/gradient-mesh/SKILL.md)** — 用网格手柄塑造高光，把背光面的反光带和暗部分开控制。
- **[用资源导出批量生成 SVG 和多倍图标](./skills/design/illustrator/zh-CN/icon-export/SKILL.md)** — 按图标收集独立资源，保留指定留白，批量导出带后缀的单倍、双倍和矢量文件。
- **[给膨胀式 3D 图标布光并渲染](./skills/design/illustrator/zh-CN/inflated-icon/SKILL.md)** — 对比膨胀与凸出的轮廓，调节高光和环境光，再用光线追踪输出。
- **[用交织制作双环穿插标志](./skills/design/illustrator/zh-CN/intertwine-rings/SKILL.md)** — 只在一个交点交换前后关系，保留两条完整环形路径，方便调整穿插效果。
- **[用 SSR 缩放、倾斜和旋转制作等距三视面](./skills/design/illustrator/zh-CN/isometric-ssr/SKILL.md)** — 用精确的纵向比例和三组正负角度，把平面图稿投到 30° 等距网格上。
- **[用实时上色封住线稿缺口](./skills/design/illustrator/zh-CN/live-paint-gaps/SKILL.md)** — 识别微小断口，分区上色，并把临时封口转成实际路径。
- **[将成组标签映射到 3D 纸盒表面](./skills/design/illustrator/zh-CN/map-packaging/SKILL.md)** — 从正面轮廓凸出盒体，把整套标贴作为单个图形添加并定位到指定表面。
- **[用剪贴蒙版裁圆，再用不透明度蒙版淡出](./skills/design/illustrator/zh-CN/mask-fade/SKILL.md)** — 把矢量硬边裁切嵌入灰度渐隐蒙版，分别移动照片、圆框与渐变。
- **[用图案画笔制作能转角的装饰边框](./skills/design/illustrator/zh-CN/pattern-brush/SKILL.md)** — 分别定义边线和转角图形，让装饰单元沿画框完整重复。
- **[按成品尺寸和出血导出 PDF/X-4 名片](./skills/design/illustrator/zh-CN/pdfx-bleed/SKILL.md)** — 区分成品线与出血线，设置裁切标记偏移并指定印厂认可的 PDF/X 输出意图。
- **[用钢笔和曲率工具画出圆肩尖叶](./skills/design/illustrator/zh-CN/pen-curvature/SKILL.md)** — 在最宽处控制贝塞尔曲线的切线，在叶尖拆分手柄，让两段弧线转折分明。
- **[在双点透视的两面墙上放置招牌](./skills/design/illustrator/zh-CN/perspective-signage/SKILL.md)** — 把平面招牌分别贴合左右透视平面，移动时保持边缘指向消失点。
- **[用模型面板把品牌标识贴到产品照片上](./skills/design/illustrator/zh-CN/photo-mockup/SKILL.md)** — 让矢量标识顺着照片中的曲面贴合，分别修改位置和符号内容。
- **[用径向重复构造十二瓣花标](./skills/design/illustrator/zh-CN/radial-repeat/SKILL.md)** — 用实例数确定分度，再用半径和拆分手柄控制花瓣交叠与开口。
- **[用散点画笔沿曲线铺颗粒](./skills/design/illustrator/zh-CN/scatter-texture/SKILL.md)** — 随机改变大小、间距与横向散布，让颗粒顺着可编辑路径排列。
- **[给模切线设专色并用分色预览查版](./skills/design/illustrator/zh-CN/spot-dieline/SKILL.md)** — 让闭合刀线独占一块专色版，按印厂要求设叠印，检查刀线下方的印刷色。
- **[让包装文案跨栏、跨面自动续排](./skills/design/illustrator/zh-CN/threaded-panels/SKILL.md)** — 扣除内间距和栏间距算出栏宽，再将溢出文案串接到包装侧面。
- **[用可变字体和修饰文字工具精调字标](./skills/design/illustrator/zh-CN/touch-type/SKILL.md)** — 用宽度轴适配版面，单独旋转一个字符，再修正两侧字距。
- **[把扫描墨稿描摹成干净的矢量标志](./skills/design/illustrator/zh-CN/trace-cleanup/SKILL.md)** — 扩展前平衡阈值与杂色，扩展后只简化抖动轮廓，保住字腔和细小留白。
- **[用 CSV 变量批量生成活动胸牌](./skills/design/illustrator/zh-CN/variable-badges/SKILL.md)** — 把姓名和链接照片绑定到变量，再用动作将各行数据导出为独立编号文件。
- **[用纵中横和割注排好竖排标签](./skills/design/illustrator/zh-CN/vertical-cjk/SKILL.md)** — 将两位数日期横排在竖行内，再插入随正文流动的双行小注。
- **[用宽度工具制作可复用的书法收笔](./skills/design/illustrator/zh-CN/width-profile/SKILL.md)** — 给下行笔画分配不对称宽度，两端收尖，再把粗细节奏套到另一条曲线。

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

### [DaVinci Resolve](./skills/video/davinci-resolve/zh-CN/INDEX.md)

- **[导出带透明通道的可复用标题母版](./skills/video/davinci-resolve/zh-CN/alpha-graphics-master/SKILL.md)** — 单个片段导出时保留半透明边缘，排查直接与预乘 Alpha 解读不一致造成的黑白边。
- **[交付双语外挂 SRT 和单语烧录审片版](./skills/video/davinci-resolve/zh-CN/bilingual-subtitle-delivery/SKILL.md)** — 无字母版配套导出两条独立字幕文件，审片版只烧录指定语言。
- **[用 Delta 键控器与双蒙版保留发丝](./skills/video/davinci-resolve/zh-CN/delta-keyer-hair/SKILL.md)** — 分别用垃圾蒙版和实色蒙版清理绿幕杂物与主体破洞，保留半透明发丝。
- **[用均衡器和去齿音修整对白](./skills/video/davinci-resolve/zh-CN/dialogue-eq-de-ess/SKILL.md)** — 用窄带扫频找到房间共振，再用 Fairlight FX 去齿音插件处理刺耳的嘶声。
- **[同步外录 WAV 并单独提取领夹麦](./skills/video/davinci-resolve/zh-CN/dual-system-sync/SKILL.md)** — 波形同步时保留机内参考声，再从链接的多通道录音中选出需要的单声道。
- **[用动态关键帧补偿镜头内的曝光变化](./skills/video/davinci-resolve/zh-CN/dynamic-exposure-trim/SKILL.md)** — 只给一个校正器打关键帧，参照波形图稳定光线变化过程中的曝光。
- **[制作带挤出厚度与灯光的三维标题](./skills/video/davinci-resolve/zh-CN/extruded-title-lighting/SKILL.md)** — 用 Text 3D、摄像机与平行光创建立体文字，渲染为二维图像后叠加到实拍画面。
- **[用 FlexBus 交付立体声全混与无对白 M&E](./skills/video/davinci-resolve/zh-CN/fairlight-mix-minus/SKILL.md)** — 让对白绕过音乐音效总线，将全混和无对白版本映射到同一母版的两条立体声音轨。
- **[用片段前群组和片段后群组统一场景调色](./skills/video/davinci-resolve/zh-CN/group-scene-grade/SKILL.md)** — 用三个处理阶段分别管理相机校正、单镜头微调和场景风格。
- **[批量导出带前后余量和独立文件名的调色片段](./skills/video/davinci-resolve/zh-CN/individual-clip-handles/SKILL.md)** — 把同一素材多次使用的区间分别输出，保留额外帧供后续修改切点。
- **[用柯达 2383 印片 LUT 和光晕做胶片质感](./skills/video/davinci-resolve/zh-CN/kodak-2383-halation/SKILL.md)** — 用 Cineon 信号驱动 D65 印片 LUT，再用 Studio 的光晕特效单独调整高光暖边。
- **[用双 CST 节点为索尼 S-Log3 素材调色](./skills/video/davinci-resolve/zh-CN/log-cst-node-tree/SKILL.md)** — 把相机 Log 转入 DaVinci 宽色域，在两个色彩空间转换节点之间调色，再映射到 Rec.709 Gamma 2.4。
- **[用神奇遮罩 2 制作人物遮挡文字](./skills/video/davinci-resolve/zh-CN/magic-mask-title/SKILL.md)** — 在 Studio 20 中把抠出的人物叠在 Text+ 上方，将蓝色键信号连接到 Alpha 输出。
- **[多机位按声音同步并保持主音轨连续](./skills/video/davinci-resolve/zh-CN/multicam-audio-lock/SKILL.md)** — 按声音同步各机位，保留最佳录音，在不切断混音的情况下更换角度。
- **[用平面跟踪器替换运动屏幕](./skills/video/davinci-resolve/zh-CN/planar-screen-replacement/SKILL.md)** — 用 Fusion 跟踪屏幕边框，四角定位新画面，并排除手指对运动分析的干扰。
- **[组合代理媒体与智能渲染缓存](./skills/video/davinci-resolve/zh-CN/proxy-smart-cache/SKILL.md)** — 剪辑时用轻量代理，调色时缓存高负载效果，精修交付前切回摄影机原片。
- **[用重定时曲线与光流制作平滑变速](./skills/video/davinci-resolve/zh-CN/retime-speed-ramp/SKILL.md)** — 用两个速度点框住慢动作，在 Resolve 20 关键帧面板中调整变速曲线和插帧。
- **[用 RGB 分量图和共享节点匹配正反打](./skills/video/davinci-resolve/zh-CN/shot-match-shared-nodes/SKILL.md)** — 用静帧划像比较正反打，独立校正各机位，再同步整场戏的风格。
- **[用 HSL 限定器和外部节点分离肤色与背景](./skills/video/davinci-resolve/zh-CN/skin-tone-outside-node/SKILL.md)** — 细化肤色蒙版，用矢量示波器判断偏色，再用反向键信号单独压冷背景。
- **[用卷动、滑移和滑动修剪 J 切与 L 切](./skills/video/davinci-resolve/zh-CN/split-slip-slide-trims/SKILL.md)** — 错开对白声画切点，调整反应镜头的内容和落点，同时保持场景总时长。
- **[稳定后克隆修掉移动平面上的跟踪标记](./skills/video/davinci-resolve/zh-CN/steady-clone-paint/SKILL.md)** — 先稳定纹理平面，克隆相邻像素，再反转稳定变换恢复运动。
- **[用时域和空域降噪清理低照度素材](./skills/video/davinci-resolve/zh-CN/temporal-spatial-denoise/SKILL.md)** — 在 Studio 中分开处理彩噪与亮度噪点，用突出显示差异检查误删的纹理。
- **[用跟踪窗口为移动的人脸局部补光](./skills/video/davinci-resolve/zh-CN/tracked-window-relight/SKILL.md)** — 用柔边椭圆跟随人脸，在帧模式下手动修正遮挡造成的漂移。
- **[对白降噪、背景音乐侧链闪避与 −14 LUFS 混音](./skills/video/davinci-resolve/zh-CN/voice-sidechain-ducking/SKILL.md)** — 采集底噪，用对白触发音乐压缩，再用 Fairlight 响度计测量整段节目。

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
