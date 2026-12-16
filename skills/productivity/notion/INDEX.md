# Notion — Skills Index

Organize pages and blocks, connect databases, build formulas and automations, and publish shared knowledge.

用页面与区块组织内容，关联数据库，编写公式，配置自动化并发布共享知识库。

- **Category**: `productivity`
- **Languages**: `en`, `zh-CN`
- **Skills**: 54

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Pages & Blocks

- **[Slash commands and the block action menu](./en/block-actions/SKILL.md)** — Insert a block, convert existing content or apply one action to a selection. `Slash commands`, `Turn into`, `Block selection`, `Color`
- **[Markdown triggers and keyboard block editing](./en/markdown-shortcuts/SKILL.md)** — The start of a block accepts structural prefixes. Paired markers format text within it. `Markdown`, `Toggle list`, `Indentation`, `Keyboard shortcuts`
- **[Toggle headings, callouts and table of contents](./en/headings-and-callouts/SKILL.md)** — Heading level controls outline depth. Block indentation controls which content folds. `Toggle heading 2`, `Callout`, `Table of contents`
- **[Column drop guides and nested layouts](./en/column-layouts/SKILL.md)** — The length and orientation of the blue guide determine where a dragged block lands. `Columns`, `Nested columns`, `Drag and drop`
- **[Page appearance, page lock and database lock](./en/page-style-lock/SKILL.md)** — Page styling affects the current document. The two lock switches protect different kinds of edits. `Appearance & layout`, `Lock page`, `Lock database`
- **[Simple table sizing, merges and database conversion](./en/simple-tables/SKILL.md)** — Use a table block for a fixed grid and convert it when rows need their own pages. `Table`, `Merge cells`, `Turn into database`
- **[Inline and block equations with KaTeX](./en/equations/SKILL.md)** — Use inline math inside prose or a separate block for a display equation. `KaTeX`, `Inline equation`, `Block equation`
- **[Mermaid diagrams in code blocks](./en/mermaid-diagrams/SKILL.md)** — The code block’s language determines whether Mermaid source can render as a diagram. `Mermaid`, `Code block`, `Flowchart`
- **[Page and person mentions, backlinks and reminders](./en/mentions-backlinks/SKILL.md)** — An @ mention can link to a page, notify a person or carry a scheduled reminder. `@ Page`, `Backlinks`, `@remind`
- **[Synced blocks, originals and detached copies](./en/synced-blocks/SKILL.md)** — Every linked instance edits the same content. Access follows the page holding the original. `Synced block`, `Original`, `Unsync all`

### Databases

- **[Full-page databases, inline blocks and record opening](./en/database-placement/SKILL.md)** — Database placement and the way individual records open are separate settings. `Full page`, `Inline`, `Open pages in`
- **[Table visibility, frozen columns and calculations](./en/table-columns/SKILL.md)** — A database column corresponds to a property. Each table view controls how it is shown and summarized. `Table`, `Freeze up to column`, `Calculate`
- **[Database page layouts, pinned properties and tabs](./en/database-layouts/SKILL.md)** — One layout controls every existing and future page in a database across all views. `Customize layout`, `Pinned properties`, `Tabbed`, `Property group`
- **[Automatic IDs, prefixes and direct links](./en/unique-id/SKILL.md)** — IDs identify pages independently of the current sort order and visible row number. `ID`, `Prefix`, `Auto-numbering`
- **[Status groups and conditional colors](./en/status-and-color/SKILL.md)** — Status labels belong to three fixed groups. Conditional colors add a separate display rule per view. `Status`, `Conditional color`, `Page background`
- **[Sub-item nesting, filtering and parent operations](./en/sub-items/SKILL.md)** — Sub-items are database pages with their own properties and a parent link. `Nested in toggle`, `Flattened list`, `Card property`
- **[Database defaults and repeating templates](./en/database-templates/SKILL.md)** — Defaults choose the content of a new page. Repetition creates pages on a schedule. `Database templates`, `Repeat`, `Default template`
- **[Self-referential filters in database templates](./en/template-linked-filters/SKILL.md)** — Bind an embedded view to each newly created parent through a relation filter. `Database template`, `Linked view`, `Relation`, `Self-referential filter`
- **[CSV import, column mapping and merge behavior](./en/csv-merge/SKILL.md)** — CSV rows become pages and columns become properties. Both import paths append records. `UTF-8 CSV`, `New database`, `Merge with CSV`

### Views & Charts

- **[Linked database views and source switching](./en/linked-views/SKILL.md)** — Views keep their own filters, sorts and groups. Linked pages and property definitions still belong to the source. `Linked view`, `Data sources`, `Filter`, `Sort`
- **[Advanced filter groups and sort precedence](./en/filters-sorts/SKILL.md)** — Filters decide membership. Sort precedence resolves ties among matching rows. `Advanced filter`, `AND`, `OR`, `Sort`
- **[List rows, gallery previews and feed cards](./en/list-gallery-feed/SKILL.md)** — Choose among compact metadata, visual previews and a scrollable discussion surface for the same pages. `List`, `Gallery`, `Feed`
- **[Board groups, sub-groups and empty columns](./en/board-groups/SKILL.md)** — A board uses one property for columns and another for horizontal lanes. `Group`, `Sub-groups`, `Hide empty groups`
- **[Calendar dates and timeline ranges](./en/calendar-timeline/SKILL.md)** — Calendar cards occupy days. Timeline bars encode the start and end of an interval. `Calendar`, `Timeline`, `Edge handle`
- **[Timeline dependencies and automatic date shifts](./en/timeline-dependencies/SKILL.md)** — A dependency orders two pages in time. The shift policy determines whether moving the predecessor also moves the successor. `Timeline`, `Dependencies`, `Date shifting`, `Avoid weekends`
- **[Map pins and place property selection](./en/map-view/SKILL.md)** — A map plots one place property per view and displays up to 100 items at once. `Place`, `Map by`, `Filter`
- **[Bar and line charts, grouping and cumulative totals](./en/chart-axes/SKILL.md)** — The X axis defines buckets and their order. The Y axis measures each bucket or its running total. `Bar chart`, `Line chart`, `Cumulative`
- **[Donut slices, legends and chart drill-down](./en/donut-charts/SKILL.md)** — Donuts partition a measure by category and let you inspect the records behind a segment. `Donut chart`, `Legend`, `Segment`
- **[Dashboard widgets and filters across sources](./en/dashboard-views/SKILL.md)** — Business and Enterprise dashboards combine views from multiple databases in one layout. `Dashboard`, `Widgets`, `Global filters`

### Relations & Formulas

- **[Relation direction, page limits and display modes](./en/relations/SKILL.md)** — A relation stores page references. Direction determines where those links can be edited. `Relation`, `Two-way relation`, `Property visibility`
- **[Rollup inputs, counts, percentages and ranges](./en/rollups/SKILL.md)** — Each rollup follows one relation, reads one property and applies a calculation per source page. `Rollup`, `Relation`, `Calculate`, `Sum`
- **[Formula editor, property tokens and local variables](./en/formula-editor/SKILL.md)** — Formulas 2.0 evaluates one expression per row and preserves numbers, dates, lists and page references. `Formulas 2.0`, `let()`, `lets()`
- **[Date arithmetic, range endpoints and formatted output](./en/formula-dates/SKILL.md)** — Date functions return different types. Choose a date for scheduling, a number for elapsed time or text for a label. `Formulas 2.0`, `dateAdd()`, `dateBetween()`, `formatDate()`
- **[Clamped progress bars and styled status badges](./en/formula-progress/SKILL.md)** — Keep a numeric ratio for sorting and derive text for display in a second formula. `Formulas 2.0`, `progress`, `style()`
- **[Formula lists across relations with filter, map and sum](./en/formula-relation-lists/SKILL.md)** — A relation returns a list of pages even when limited to one page. Formulas 2.0 can read each page’s properties directly. `Formulas 2.0`, `map()`, `filter()`, `sum()`

### Forms & Automations

- **[Form questions, property mapping and conditional logic](./en/form-builder/SKILL.md)** — Each form question writes to a database property. Each submission creates one page. `Form`, `Question type`, `Conditional logic`
- **[Form access, anonymity and response permissions](./en/form-access/SKILL.md)** — Who can fill out a form, whose name is recorded and who can reopen a response are separate controls. `Share form`, `Workspace link`, `Web link`
- **[Page buttons, block placement and action order](./en/button-blocks/SKILL.md)** — A page button runs a reusable sequence at its location. A database button runs in the context of a row. `Button`, `Show confirmation`, `Insert blocks`
- **[Database button properties and current-page variables](./en/database-buttons/SKILL.md)** — One button definition is shared by all rows. Each click supplies its own page context. `Button`, `This page`, `Edit automation`, `Define variables`
- **[Database automation triggers and action scope](./en/database-automations/SKILL.md)** — An automation evaluates database events and applies one or more actions to the trigger page or other records. `Page added`, `Edit property`, `Send notification to`
- **[Webhook actions, property selection and headers](./en/webhook-actions/SKILL.md)** — Paid plans can send an HTTP POST from a button or database automation to a receiving URL. `Trigger`, `Send webhook`, `URL`

### Teamspaces

- **[Teamspace membership and inherited permissions](./en/teamspaces/SKILL.md)** — Teamspace type controls discovery and joining. Page permissions determine what members can do inside. `Teamspace`, `Membership`, `Inherited permissions`
- **[Guest invitations, general access and permission levels](./en/sharing-guests/SKILL.md)** — A guest receives access to specific pages. General access can extend the same content to a larger audience. `Share`, `Invite`, `General access`
- **[Database page rules and property access](./en/database-access/SKILL.md)** — On Business and Enterprise, page rules grant access to records and property rules control individual columns. `Page-level access`, `Property access`, `Preview`
- **[Inline comments, page threads and reopening discussions](./en/comment-threads/SKILL.md)** — An inline thread follows selected content. Page discussions remain attached to the whole document. `Comments`, `Resolved`, `Reopen`
- **[Wiki ownership, verification badges and expiry](./en/wiki-verification/SKILL.md)** — Verification marks reviewed pages in search and mentions and assigns responsibility for renewal. `Wiki`, `Owner`, `Verification`
- **[Version history and database restore scope](./en/version-history/SKILL.md)** — Restore an entire snapshot or copy selected content from an earlier revision. `Version history`, `Preview`, `Restore`

### Workspace & Sites

- **[Desktop tabs, windows and Command Search](./en/desktop-navigation/SKILL.md)** — A Notion desktop window holds one workspace. In the web app the browser manages tabs and windows. `Desktop app`, `Tabs`, `Windows`, `Command Search`
- **[Quick Find, search filters and keyboard focus](./en/quick-find/SKILL.md)** — Choose a search scope according to where the matching text lives. `Search`, `Title only`, `Database search`, `Keyboard shortcuts`
- **[Desktop offline pages, database limits and sync](./en/offline-pages/SKILL.md)** — Offline downloads belong to a device. The desktop and mobile apps support them, while the web browser requires a connection. `Available offline`, `First view`, `Reconnect`
- **[Markdown, HTML and folder imports](./en/document-import/SKILL.md)** — Document import converts markup to editable blocks. A ZIP can preserve a directory hierarchy and local assets. `Text & Markdown`, `HTML`, `ZIP`
- **[Markdown and CSV, HTML and scaled PDF exports](./en/page-export/SKILL.md)** — Choose structured files for reuse, HTML for browsing or a paginated PDF for fixed output. `Markdown & CSV`, `HTML`, `PDF`
- **[Site publishing, indexing and template duplication](./en/site-publishing/SKILL.md)** — Publishing creates a public site with separate controls for discovery and duplication. `Publish`, `Indexing`, `Duplicate as template`
- **[Site headers, navigation and custom domains](./en/site-customization/SKILL.md)** — Site customization controls the public header. Domain mapping connects a hostname you already own. `Header`, `Navigation`, `Custom domain`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 页面与区块

- **[斜杠命令与区块操作菜单](./zh-CN/block-actions/SKILL.md)** — 用斜杠插入或转换区块，批量修改选中内容。 `斜杠命令`, `转换成`, `区块多选`, `颜色`
- **[Markdown 自动格式与区块编辑快捷键](./zh-CN/markdown-shortcuts/SKILL.md)** — 行首标记决定区块类型，成对标记只改变其中的文字格式。 `Markdown`, `折叠列表`, `缩进`, `键盘快捷键`
- **[折叠标题、标注与目录层级](./zh-CN/headings-and-callouts/SKILL.md)** — 标题级别决定目录层次，区块缩进决定折叠范围。 `折叠标题 2`, `标注`, `目录`
- **[分栏拖放指示线与嵌套分栏](./zh-CN/column-layouts/SKILL.md)** — 蓝色指示线的方向和跨度决定区块落在哪一层、哪一栏。 `分栏`, `嵌套分栏`, `拖放`
- **[页面外观、锁定页面与锁定数据库](./zh-CN/page-style-lock/SKILL.md)** — 页面样式作用于当前文档，两种锁定开关限制的编辑范围不同。 `外观与布局`, `锁定页面`, `锁定数据库`
- **[简单表格尺寸、合并与数据库转换](./zh-CN/simple-tables/SKILL.md)** — 表格区块适合固定网格，需要逐行打开页面时可转为数据库。 `表格`, `合并单元格`, `转换为数据库`
- **[KaTeX 行内公式与独立公式区块](./zh-CN/equations/SKILL.md)** — 短公式随段落排版，独立公式区块可单独移动和编辑。 `KaTeX`, `行内公式`, `公式区块`
- **[代码区块中的 Mermaid 图表](./zh-CN/mermaid-diagrams/SKILL.md)** — 代码区块的语言设置决定 Mermaid 源码能否渲染为图表。 `Mermaid`, `代码区块`, `流程图`
- **[页面与人员提及、反向链接和提醒](./zh-CN/mentions-backlinks/SKILL.md)** — 输入 @ 可链接页面、通知成员或设置定时提醒。 `@ 页面`, `反向链接`, `@remind`
- **[同步区块、原始位置与取消同步](./zh-CN/synced-blocks/SKILL.md)** — 各同步位置共用一份内容，访问权限取决于原始区块所在页面。 `同步区块`, `原始`, `取消全部同步`

### 数据库

- **[整页数据库、行内区块与记录打开方式](./zh-CN/database-placement/SKILL.md)** — 数据库所在位置与单条记录的打开方式可分别设置。 `整页`, `行内`, `在以下位置打开页面`
- **[表格属性可见性、冻结列与列计算](./zh-CN/table-columns/SKILL.md)** — 数据库一列对应一个属性，各表格视图分别决定显示方式和统计口径。 `表格`, `冻结到该列`, `计算`
- **[数据库页面布局、固定属性与选项卡](./zh-CN/database-layouts/SKILL.md)** — 同一数据库的所有视图共用页面布局，已有和新建页面都适用。 `自定义布局`, `固定属性`, `选项卡`, `属性组`
- **[自动编号、ID 前缀与直达链接](./zh-CN/unique-id/SKILL.md)** — ID 标识页面，不受当前排序和可见行号影响。 `ID`, `前缀`, `自动编号`
- **[状态分类与条件颜色](./zh-CN/status-and-color/SKILL.md)** — 状态标签归属三个固定类别，各视图还可独立设置条件颜色。 `状态`, `条件颜色`, `页面背景`
- **[子项嵌套、筛选范围与父项操作](./zh-CN/sub-items/SKILL.md)** — 子项是拥有独立属性并关联父项的数据库页面。 `嵌套在切换中`, `扁平列表`, `卡片属性`
- **[数据库默认模板与重复模板](./zh-CN/database-templates/SKILL.md)** — 默认模板决定新建页面的内容，重复模板按时间表直接生成页面。 `数据库模板`, `重复`, `默认模板`
- **[数据库模板内链接视图的自引用筛选](./zh-CN/template-linked-filters/SKILL.md)** — 通过关联筛选让嵌入视图随新建父页面自动绑定。 `数据库模板`, `关联数据源视图`, `关联`, `自引用筛选`
- **[导入 CSV、列映射与合并行为](./zh-CN/csv-merge/SKILL.md)** — CSV 每行生成一个页面，每列对应一个属性。两种导入路径都会新增记录。 `UTF-8 CSV`, `新数据库`, `合并 CSV`

### 视图与图表

- **[数据库链接视图与数据源切换](./zh-CN/linked-views/SKILL.md)** — 每个链接视图独立筛选、排序和分组，页面与属性定义仍归源数据库所有。 `关联数据源视图`, `数据源`, `筛选`, `排序`
- **[高级筛选分组与多级排序优先级](./zh-CN/filters-sorts/SKILL.md)** — 筛选决定哪些行入选，排序优先级决定同值行的先后。 `高级筛选`, `AND`, `OR`, `排序`
- **[列表行、画廊预览与动态卡片](./zh-CN/list-gallery-feed/SKILL.md)** — 同一组页面可紧凑显示属性、平铺预览，或纵向浏览并评论。 `列表`, `画廊`, `动态视图`
- **[看板分组、子分组与空列](./zh-CN/board-groups/SKILL.md)** — 看板用一个属性划分列，再用另一个属性划分横向分区。 `分组`, `子分组`, `隐藏空白分组`
- **[日历日期与时间轴区间](./zh-CN/calendar-timeline/SKILL.md)** — 日历卡片落在具体日期上，时间轴条形两端表示区间起止。 `日历`, `时间轴`, `边缘手柄`
- **[时间轴依赖项与日期自动偏移](./zh-CN/timeline-dependencies/SKILL.md)** — 依赖项规定页面之间的先后关系。偏移策略决定前项改期时后项是否跟随。 `时间轴`, `依赖项`, `日期偏移`, `避开周末`
- **[地图标记与地点属性选择](./zh-CN/map-view/SKILL.md)** — 每个地图视图依据一个地点属性定位，同时最多显示 100 条记录。 `地点`, `地图依据`, `筛选`
- **[条形图与折线图的坐标轴、分组和累积值](./zh-CN/chart-axes/SKILL.md)** — X 轴确定分桶及顺序，Y 轴表示各桶数值或累计值。 `条形图`, `折线图`, `累积`
- **[环状图切片、图例与明细下钻](./zh-CN/donut-charts/SKILL.md)** — 环状图按类别拆分指标，点击切片可查看对应记录。 `环状图`, `图例`, `切片`
- **[管理面板小组件与跨信息源筛选](./zh-CN/dashboard-views/SKILL.md)** — 商业版与企业版可在管理面板中组合多个数据库的视图。 `管理面板`, `小组件`, `全局筛选`

### 关联与公式

- **[关联方向、页面数量限制与显示方式](./zh-CN/relations/SKILL.md)** — 关联存储页面引用，方向决定在哪些位置可以编辑连接。 `关联`, `双向关联`, `属性可见性`
- **[汇总输入、计数、百分比与范围](./zh-CN/rollups/SKILL.md)** — 每个汇总沿一个关联读取一个属性，再为每个源页面独立计算。 `汇总`, `关联`, `计算`, `求和`
- **[公式编辑器、属性引用与局部变量](./zh-CN/formula-editor/SKILL.md)** — Formulas 2.0 逐行计算表达式，保留数字、日期、列表和页面引用等类型。 `Formulas 2.0`, `let()`, `lets()`
- **[日期运算、区间端点与文本格式](./zh-CN/formula-dates/SKILL.md)** — 日期函数返回不同类型。排期用日期，计算间隔用数字，标签用文本。 `Formulas 2.0`, `dateAdd()`, `dateBetween()`, `formatDate()`
- **[限制进度范围与生成彩色状态标签](./zh-CN/formula-progress/SKILL.md)** — 保留数字比例用于排序，另用公式生成展示文本。 `Formulas 2.0`, `进度`, `style()`
- **[用 filter、map、sum 直接计算关联列表](./zh-CN/formula-relation-lists/SKILL.md)** — 即使限制为一页，关联返回的仍是页面列表。Formulas 2.0 可直接读取各页属性。 `Formulas 2.0`, `map()`, `filter()`, `sum()`

### 表单与自动化

- **[表单问题、属性映射与条件逻辑](./zh-CN/form-builder/SKILL.md)** — 每个问题对应数据库属性，每次提交生成一个页面。 `表单`, `问题类型`, `条件逻辑`
- **[表单填写权限、匿名回复与提交访问权限](./zh-CN/form-access/SKILL.md)** — 填写资格、是否记录身份以及能否重新打开回复由不同设置控制。 `共享表单`, `工作空间链接`, `网络链接`
- **[页面按钮、区块插入位置与执行顺序](./zh-CN/button-blocks/SKILL.md)** — 页面按钮在所在位置运行一组操作，数据库按钮则以当前记录为上下文。 `按钮`, `显示确认`, `插入块`
- **[数据库按钮属性与当前页面变量](./zh-CN/database-buttons/SKILL.md)** — 各行共用一套按钮定义，每次点击传入所在行的页面。 `按钮`, `当前页面`, `编辑自动化`, `定义变量`
- **[数据库自动化触发条件与操作范围](./zh-CN/database-automations/SKILL.md)** — 自动化根据数据库事件判断是否执行，对触发页或其他记录运行一组操作。 `页面已添加`, `编辑属性`, `发送通知给`
- **[Webhook 操作、属性选择与自定义标头](./zh-CN/webhook-actions/SKILL.md)** — 付费方案可用按钮或数据库自动化向接收网址发送 HTTP POST 请求。 `触发`, `发送 Webhook`, `接收网址`

### 团队协作区

- **[团队协作区成员资格与权限继承](./zh-CN/teamspaces/SKILL.md)** — 团队协作区类型决定能否发现和加入，页面权限决定成员能执行的操作。 `团队协作区`, `成员`, `继承权限`
- **[访客邀请、常规访问权限与权限级别](./zh-CN/sharing-guests/SKILL.md)** — 访客按页面获得权限，常规访问权限可进一步扩大可见范围。 `共享`, `邀请`, `常规访问权限`
- **[数据库页面规则与属性访问权限](./zh-CN/database-access/SKILL.md)** — 商业版与企业版可用页面规则授予记录访问权限，再用属性规则限制具体列。 `页面级访问权限`, `属性访问权限`, `预览`
- **[行内评论、页面会话与重新打开讨论](./zh-CN/comment-threads/SKILL.md)** — 行内会话定位到所选内容，页面讨论则附在整个文档上。 `评论`, `已解决`, `重新打开`
- **[Wikis 百科所有者、验证标记与到期提醒](./zh-CN/wiki-verification/SKILL.md)** — 验证标记出现在搜索与提及中，到期时由页面所有者负责续验。 `Wikis 百科`, `页面所有者`, `验证`
- **[版本历史记录与数据库恢复范围](./zh-CN/version-history/SKILL.md)** — 可以恢复整个快照，也可以仅从旧版复制部分内容。 `版本历史记录`, `预览`, `恢复`

### 工作区与网站

- **[桌面端选项卡、窗口与命令搜索](./zh-CN/desktop-navigation/SKILL.md)** — Notion 桌面端每个窗口对应一个工作空间，网页版由浏览器管理选项卡与窗口。 `桌面应用`, `选项卡`, `窗口`, `命令搜索`
- **[快速查找、搜索筛选与键盘焦点](./zh-CN/quick-find/SKILL.md)** — 根据文字所在位置选择搜索范围。 `搜索`, `仅标题`, `数据库搜索`, `快捷键`
- **[桌面端离线页面、数据库限制与同步](./zh-CN/offline-pages/SKILL.md)** — 离线下载按设备保存。桌面和移动应用支持离线，网页版需要网络连接。 `可离线使用`, `首个视图`, `重新联网`
- **[Markdown、HTML 与文件夹导入](./zh-CN/document-import/SKILL.md)** — 文档导入将标记转换为可编辑区块，ZIP 可保留目录层级和本地资源。 `文本和 Markdown`, `HTML`, `ZIP`
- **[Markdown 与 CSV、HTML 及 PDF 缩放导出](./zh-CN/page-export/SKILL.md)** — 按用途选择可复用的结构化文件、供浏览的 HTML 或固定分页的 PDF。 `Markdown & CSV`, `HTML`, `PDF`
- **[网站发布、搜索引擎索引与模板复制](./zh-CN/site-publishing/SKILL.md)** — 发布会创建公开网站，搜索发现与模板复制可分别控制。 `发布`, `搜索引擎索引`, `允许复制模板`
- **[网站页首、导航与自定义域名](./zh-CN/site-customization/SKILL.md)** — 网站自定义设置控制公开页首，域名映射负责连接已有主机名。 `页首`, `导航`, `自定义域名`
