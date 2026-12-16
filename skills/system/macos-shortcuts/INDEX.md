# Apple Shortcuts — Skills Index

Build Mac workflows with actions, variables and scripts, then run them from Finder, Spotlight or an automation.

在 Mac 上用操作、变量和脚本构建工作流程，通过访达、聚焦或自动化运行快捷指令。

- **Category**: `system`
- **Languages**: `en`, `zh-CN`
- **Skills**: 60

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Editor & Launch

- **[Action library, inspector and run controls](./en/action-editor/SKILL.md)** — Arrange actions, switch sidebars and stop a test run from the keyboard. `Action Library`, `Shortcut Details`, `Pin`, `⌘R`
- **[Action connections and intermediate previews](./en/action-connections/SKILL.md)** — Trace implicit input and inspect a value before another action converts it. `Show Info`, `Quick Look`, `Input`, `Output`
- **[Custom folders and smart collections](./en/folders-collections/SKILL.md)** — Reorganize shortcuts while preserving their menu bar and Quick Action assignments. `New Folder`, `All Shortcuts`, `Menu Bar`
- **[Finder Quick Actions and the Services menu](./en/quick-actions/SKILL.md)** — Expose a shortcut to selected files, folders or text in other apps. `Use as Quick Action`, `Finder`, `Services Menu`, `Shortcut Input`
- **[Share Sheet and Receive What’s On Screen](./en/share-screen/SKILL.md)** — Choose explicit sharing or retrieve the current item from a supported app. `Show in Share Sheet`, `Receive What’s On Screen`, `Input types`
- **[Shortcut Input and the no-input fallback](./en/input-fallback/SKILL.md)** — Configure the receive action for both selection-based and standalone runs. `Shortcut Input`, `Stop and Respond`, `Ask For`, `Get Clipboard`
- **[Global keyboard shortcuts and Spotlight actions](./en/keyboard-spotlight/SKILL.md)** — Assign or remove a system-wide key combination and launch by name. `Add Keyboard Shortcut`, `Run with`, `Spotlight`
- **[Menu bar, Dock wrappers and widgets](./en/menu-bar-dock/SKILL.md)** — Choose a persistent launcher for a shortcut or an ordered collection. `Pin in Menu Bar`, `Add to Dock`, `Edit Shortcuts`
- **[Time, app and device triggers in macOS Tahoe](./en/automation-triggers/SKILL.md)** — Pair an event with an existing shortcut and choose when it needs confirmation. `Automation`, `Time of Day`, `App`, `Run Immediately`

### Variables & Collections

- **[Magic Variables and their source actions](./en/magic-variables/SKILL.md)** — Bind a field to an earlier result, trace the token and clear a binding. `Magic Variable`, `Insert Variable`, `Select Variable`, `Reveal`
- **[Type conversion and property extraction](./en/type-properties/SKILL.md)** — Use the variable editor to extract different properties from one content object. `Type`, `Content Graph`, `File`, `Image`, `Date`
- **[Set Variable and Add to Variable across loops](./en/manual-variables/SKILL.md)** — Decide when to overwrite one value, accumulate items or reuse a Magic Variable. `Set Variable`, `Add to Variable`, `Magic Variable`
- **[Clipboard input, Local Only and expiration](./en/clipboard/SKILL.md)** — Read the current clipboard once and control the lifetime of a new copy. `Get Clipboard`, `Copy to Clipboard`, `Local Only`, `Expiration`
- **[List construction, one-based indices and ranges](./en/list-index/SKILL.md)** — Preserve mixed objects and extract one item or an inclusive slice automatically. `List`, `Get Item from List`, `Item at Index`, `Items in Range`
- **[Build typed dictionaries and parse JSON](./en/dictionary-json/SKILL.md)** — Preserve numbers, booleans, arrays and nested objects through JSON conversion. `Dictionary`, `JSON`, `Get Dictionary from Input`, `Array`
- **[Nested keys and Set Dictionary Value](./en/dictionary-paths/SKILL.md)** — Read a dotted key path and propagate a modified child dictionary back to its parent. `Get Dictionary Value`, `Set Dictionary Value`, `Dot notation`

### Prompts & Flow

- **[Ask Each Time and typed input prompts](./en/runtime-input/SKILL.md)** — Prompt for one action parameter or capture one answer for repeated use. `Ask Each Time`, `Ask for Input`, `Magic Variable`
- **[Choose from List with multiple selection](./en/choose-list/SKILL.md)** — Start with everything checked and return the selected objects or dictionary values. `Choose from List`, `Select Multiple`, `Select All Initially`
- **[Choose from Menu and branch results](./en/menu-branches/SKILL.md)** — Route one choice to its own actions and merge results at End Menu. `Choose from Menu`, `End Menu`, `Menu Result`
- **[If, Otherwise and multiple conditions](./en/if-conditions/SKILL.md)** — Combine typed comparisons with Any or All and retrieve the executed branch’s output. `If`, `Otherwise`, `Any`, `All`, `If Result`
- **[Repeat counts, Repeat Item and collected results](./en/repeat-results/SKILL.md)** — Track an item and its index independently and return one result per iteration. `Repeat`, `Repeat with Each`, `Repeat Item`, `Repeat Index`, `Repeat Results`
- **[Run Shortcut with structured input and output](./en/run-shortcut/SKILL.md)** — Call a reusable shortcut with named arguments and return a dictionary to its caller. `Dictionary`, `Run Shortcut`, `Stop and Output`
- **[Stop and Output, Stop Shortcut and Nothing](./en/stop-nothing/SKILL.md)** — Return early or break an implicit connection while keeping the next action runnable. `Stop Shortcut`, `Stop and Output`, `Nothing`
- **[Wait, Wait to Return and nonblocking feedback](./en/wait-comment/SKILL.md)** — Choose a timed delay, a return to Shortcuts or a confirmation dialog. `Wait`, `Wait to Return`, `Comment`, `Show Alert`, `Show Notification`

### Text & Dates

- **[Split Text and Combine Text separators](./en/split-combine/SKILL.md)** — Turn a string into list items and join them with a different delimiter. `Text`, `Split Text`, `Combine Text`
- **[Match Text and numbered capture groups](./en/regex-groups/SKILL.md)** — Keep match objects intact until Get Group from Matched Text extracts a capture. `Match Text`, `Get Group from Matched Text`, `Regex`
- **[Replace Text with regular expressions](./en/regex-replace/SKILL.md)** — Reorder captures, constrain matches to line boundaries and preserve unmatched text. `Replace Text`, `Regular Expression`, `Capture groups`
- **[Make Rich Text from Markdown or HTML](./en/rich-text/SKILL.md)** — Render markup and keep formatting when passing the result to another app. `Markdown`, `HTML`, `Rich Text`
- **[Format Date with custom ICU patterns](./en/date-format/SKILL.md)** — Distinguish month and minute fields, calendar years and literal separators. `Format Date`, `Custom`, `Format String`, `ICU`
- **[Adjust Date and Get Time Between Dates](./en/date-arithmetic/SKILL.md)** — Apply calendar offsets, measure intervals and convert Unix timestamps before formatting. `Adjust Date`, `Get Time Between Dates`, `Unix time`
- **[Use Model input, Follow Up and typed output](./en/use-model/SKILL.md)** — Feed an earlier result to Apple Intelligence and choose how its response enters the workflow. `Use Model`, `Follow Up`, `Output`

### Files & PDF

- **[File references and recursive folder contents](./en/folder-contents/SKILL.md)** — Select a fixed file or enumerate the contents of a supplied folder at runtime. `File`, `Get Contents of Folder`, `Recursive`
- **[Filter Files by metadata, sort order and limit](./en/filter-files/SKILL.md)** — Narrow an existing file list and keep the newest or largest matches. `Filter Files`, `Add Filter`, `Sort by`, `Limit`
- **[Save File destinations, overwrites and Rename File](./en/save-rename/SKILL.md)** — Name a generated result or rename an existing file in place. `Save File`, `Subpath`, `Overwrite If File Exists`, `Rename File`
- **[Make Archive and Extract Archive](./en/archives/SKILL.md)** — Control archive membership and choose where expanded items are saved. `File list`, `Make Archive`, `Extract Archive`
- **[Make PDF, split pages and reassemble selections](./en/pdf-pages/SKILL.md)** — Control page order by manipulating a list of single-page PDFs. `Split PDF into Pages`, `Get Item from List`, `Make PDF`
- **[PDF text extraction and image compression](./en/pdf-text-size/SKILL.md)** — Read the document’s text layer separately from reducing the size of embedded images. `Get Text from PDF`, `Extract Text from Image`, `Optimize File Size of PDF`

### Media & Desktop

- **[Resize Image and Convert Image settings](./en/resize-convert/SKILL.md)** — Control pixel dimensions separately from output format, quality and metadata. `Resize Image`, `Convert Image`, `Preserve Metadata`
- **[Crop Image anchors and Overlay Image placement](./en/crop-overlay/SKILL.md)** — Set the crop rectangle, then control the foreground and background independently. `Crop Image`, `Overlay Image`, `Position`
- **[Combine Images direction, grid and spacing](./en/combine-images/SKILL.md)** — Arrange an ordered image list on one canvas and predict the output dimensions. `Combine Images`, `Grid`, `Spacing`
- **[Take Screenshot and Live Text recognition](./en/screenshot-ocr/SKILL.md)** — Choose a full screen, region or window and extract text from the captured image. `Take Screenshot`, `Window`, `Extract Text from Image`
- **[Encode Media audio, video and speed settings](./en/encode-media/SKILL.md)** — Extract an audio track or choose video size and playback speed before saving. `Encode Media`, `Audio Only`, `HEVC`, `Speed`
- **[Find, move and resize windows across displays](./en/window-layout/SKILL.md)** — Target the intended window before applying display, position and size controls. `Find Windows`, `Move Window`, `Resize Window`
- **[Split Screen and app visibility controls](./en/app-layout/SKILL.md)** — Pair two apps and distinguish hiding a workspace from quitting its apps. `Split Screen`, `Hide App`, `Quit App`
- **[Set Focus, display, sound and Wi-Fi controls](./en/focus-display/SKILL.md)** — Specify a target state, a duration or a toggle and restore numeric levels. `Set Focus`, `Set Brightness`, `Set Appearance`, `Set Volume`, `Set Wi-Fi`

### Web & Scripting

- **[Get Contents of URL methods, headers and request bodies](./en/url-requests/SKILL.md)** — Configure GET queries or send typed JSON, form fields and binary files. `Get Contents of URL`, `Headers`, `Request Body`, `JSON`
- **[URL Encode, Expand URL and Open URLs](./en/url-encoding/SKILL.md)** — Escape individual query values, resolve redirects and choose the receiving app. `URL Encode`, `Expand URL`, `Open URLs`
- **[Shortcuts URL schemes and x-callback-url](./en/url-schemes/SKILL.md)** — Open an editor, run a named shortcut with input or return text to the calling app. `Open URLs`, `run-shortcut`, `x-callback-url`
- **[Base64 encoding, decoding and file hashes](./en/base64-hash/SKILL.md)** — Keep the original bytes distinct from their text representation when calculating a digest. `Base64 Encode`, `Decode`, `Hash`, `SHA-256`
- **[Run Shell Script through stdin or arguments](./en/shell-input/SKILL.md)** — Select a shell, preserve argument boundaries and capture standard output. `Run Shell Script`, `stdin`, `Arguments`, `Run as Administrator`
- **[Run AppleScript with input lists and records](./en/applescript/SKILL.md)** — Read the action’s input list and expose an AppleScript record as a dictionary. `Run AppleScript`, `Records`, `Dictionary`, `Automation`
- **[Run JavaScript for Mac Automation (JXA)](./en/jxa/SKILL.md)** — Use the run handler to transform a list or query a scriptable Mac app. `Run JavaScript for Mac Automation`, `JXA`, `Automation`
- **[Run JavaScript on an active Safari webpage](./en/safari-javascript/SKILL.md)** — Pass a live page through Services and return a value with completion(). `Run JavaScript on Webpage`, `Safari`, `completion()`
- **[Run shortcuts from Terminal with typed input and output](./en/command-line/SKILL.md)** — List, inspect and invoke a shortcut while preserving file input and selecting an output format. `shortcuts run`, `shortcuts view`, `--input-path`, `--output-type`

### Library & Sharing

- **[Duplicate a shortcut and control iCloud Sync](./en/sync-duplicates/SKILL.md)** — Keep an editable variant and understand which library changes reach other devices. `Duplicate`, `Rename`, `iCloud Sync`
- **[Import and inspect Automator workflows](./en/automator-import/SKILL.md)** — Convert a .workflow file and locate actions that need a native replacement. `Automator`, `Open With`, `Show Info`
- **[Per-shortcut privacy and advanced permissions](./en/privacy-permissions/SKILL.md)** — Revoke a saved grant and distinguish app-wide script and data-sharing controls. `Reset Privacy`, `Allow Running Scripts`, `Allow Sharing Large Amounts of Data`
- **[Setup and import questions for shared shortcuts](./en/import-questions/SKILL.md)** — Replace personal parameters with recipient-supplied values during setup. `Setup`, `Question Text`, `Default Answer`
- **[iCloud links and .shortcut export audiences](./en/share-export/SKILL.md)** — Choose a link or file, specify who can import it and locate private sharing settings. `Copy iCloud Link`, `Anyone`, `People Who Know Me`
- **[Sign exported .shortcut files in Terminal](./en/sign-shortcut/SKILL.md)** — Choose a signing mode and write a separate signed file for import. `File > Export`, `shortcuts sign`, `.shortcut`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 编辑与启动

- **[操作库、检查器与运行控制](./zh-CN/action-editor/SKILL.md)** — 用键盘切换边栏，排列操作并中止试运行。 `操作库`, `详细信息`, `置顶`, `⌘R`
- **[操作连接与中间结果预览](./zh-CN/action-connections/SKILL.md)** — 沿连接线追踪隐式输入，在下一操作转换内容前预览数据。 `显示简介`, `快速查看`, `输入`, `输出`
- **[自定义文件夹与智能精选集](./zh-CN/folders-collections/SKILL.md)** — 整理快捷指令，同时保留菜单栏和快速操作的分配。 `新建文件夹`, `所有快捷指令`, `菜单栏`
- **[访达快速操作与服务菜单](./zh-CN/quick-actions/SKILL.md)** — 让其他 App 对所选文件、文件夹或文本运行快捷指令。 `作为快速操作使用`, `访达`, `服务菜单`, `快捷指令输入`
- **[共享表单与接收屏幕内容](./zh-CN/share-screen/SKILL.md)** — 区分主动共享的选区和受支持 App 提供的当前屏幕项目。 `在共享表单中显示`, `接收屏幕内容`, `输入类型`
- **[快捷指令输入与无输入时的处理](./zh-CN/input-fallback/SKILL.md)** — 用同一接收操作兼容所选内容和独立启动。 `快捷指令输入`, `停止并回应`, `请求输入`, `获取剪贴板`
- **[全局键盘快捷键与聚焦操作](./zh-CN/keyboard-spotlight/SKILL.md)** — 分配或移除全局按键组合，也可通过名称启动。 `添加键盘快捷键`, `运行方式`, `聚焦`
- **[菜单栏、程序坞启动器与小组件](./zh-CN/menu-bar-dock/SKILL.md)** — 为单个快捷指令或有序精选集选择常驻入口。 `固定在菜单栏`, `添加到程序坞`, `编辑快捷指令`
- **[macOS Tahoe 的时间、App 与设备触发器](./zh-CN/automation-triggers/SKILL.md)** — 将事件关联到现有快捷指令，并选择何时需要确认。 `自动化`, `特定时间`, `App`, `立即运行`

### 变量与集合

- **[魔法变量与来源操作](./zh-CN/magic-variables/SKILL.md)** — 将栏位关联到较早的输出，追溯记号来源或清除绑定。 `魔法变量`, `插入变量`, `选择变量`, `显示`
- **[类型转换与属性提取](./zh-CN/type-properties/SKILL.md)** — 在变量编辑器中用不同类型读取同一对象的属性。 `类型`, `内容图`, `文件`, `图像`, `日期`
- **[循环内外的设定变量与添加到变量](./zh-CN/manual-variables/SKILL.md)** — 区分覆盖单值、逐项累积和复用魔法变量。 `设定变量`, `添加到变量`, `魔法变量`
- **[剪贴板输入、仅限本地与到期时间](./zh-CN/clipboard/SKILL.md)** — 读取一次当前剪贴板，并限制新拷贝内容的有效期。 `获取剪贴板`, `拷贝至剪贴板`, `仅限本地`, `到期时间`
- **[列表构建、从 1 开始的索引与范围](./zh-CN/list-index/SKILL.md)** — 保留不同类型的对象，自动取出单项或包含两端的区间。 `列表`, `从列表中获取项目`, `索引`, `范围`
- **[构建带类型的词典并解析 JSON](./zh-CN/dictionary-json/SKILL.md)** — 在 JSON 转换中保留数字、布尔值、数组和嵌套对象。 `词典`, `JSON`, `从输入中获取词典`, `数组`
- **[嵌套键与设定词典值](./zh-CN/dictionary-paths/SKILL.md)** — 按点分隔的键路径读取数据，再把修改后的子词典写回父词典。 `获取词典值`, `设定词典值`, `点表示法`

### 交互与流程

- **[每次均询问与指定输入类型](./zh-CN/runtime-input/SKILL.md)** — 在单个参数处询问，或收集一次回答供多处复用。 `每次均询问`, `请求输入`, `魔法变量`
- **[从列表中选取多项](./zh-CN/choose-list/SKILL.md)** — 默认勾选全部项目，返回所选对象或对应的词典值。 `从列表中选取`, `选择多个`, `默认选择全部`
- **[从菜单中选取与分支结果](./zh-CN/menu-branches/SKILL.md)** — 让每个选项执行各自的操作，并在结束菜单处汇合。 `从菜单中选取`, `结束菜单`, `菜单结果`
- **[如果、否则与多重条件](./zh-CN/if-conditions/SKILL.md)** — 用任一或全部组合不同类型的条件，读取实际执行分支的输出。 `如果`, `否则`, `任一`, `全部`, `如果的结果`
- **[重复次数、重复项目与重复结果](./zh-CN/repeat-results/SKILL.md)** — 分别引用当前项目及其序号，汇集每轮的输出。 `重复`, `重复每一项`, `重复项目`, `重复索引`, `重复结果`
- **[运行快捷指令并传递结构化输入输出](./zh-CN/run-shortcut/SKILL.md)** — 将命名参数传入子快捷指令，并向调用方返回词典。 `词典`, `运行快捷指令`, `停止并输出`
- **[停止并输出、停止快捷指令与无](./zh-CN/stop-nothing/SKILL.md)** — 提前返回结果，或仅切断隐式连接并继续运行。 `停止快捷指令`, `停止并输出`, `无`
- **[等待、等待返回与不中断的反馈](./zh-CN/wait-comment/SKILL.md)** — 按固定时间、切回快捷指令或确认对话框控制暂停方式。 `等待`, `等待返回`, `注释`, `显示提醒`, `显示通知`

### 文本与日期

- **[拆分文本与合并文本的分隔符](./zh-CN/split-combine/SKILL.md)** — 将字符串拆成列表，再用不同分隔符连接。 `文本`, `拆分文本`, `合并文本`
- **[匹配文本与编号捕获组](./zh-CN/regex-groups/SKILL.md)** — 保留匹配对象，供“从匹配的文本中获取组”读取捕获内容。 `匹配文本`, `从匹配的文本中获取组`, `正则表达式`
- **[用正则表达式替换文本](./zh-CN/regex-replace/SKILL.md)** — 重排捕获组，限定行首行尾并保留未匹配内容。 `替换文本`, `正则表达式`, `捕获组`
- **[从 Markdown 或 HTML 制作多信息文本](./zh-CN/rich-text/SKILL.md)** — 将标记转换为带格式的内容，传递给其他 App 时保留样式。 `Markdown`, `HTML`, `多信息文本`
- **[用 ICU 自定义模式格式化日期](./zh-CN/date-format/SKILL.md)** — 区分月份和分钟、日历年和周年，并插入固定分隔字符。 `格式化日期`, `自定义`, `格式化字符串`, `ICU`
- **[调整日期与获取日期之间的时间](./zh-CN/date-arithmetic/SKILL.md)** — 按日历偏移日期、计算间隔，并在格式化前转换 Unix 时间戳。 `调整日期`, `获取日期之间的时间`, `UNIX 时间`
- **[使用模型的输入、跟进与输出类型](./zh-CN/use-model/SKILL.md)** — 将先前的结果传给 Apple 智能，指定回答如何进入后续流程。 `使用模型`, `跟进`, `输出`

### 文件与文稿

- **[文件引用与递归获取文件夹内容](./zh-CN/folder-contents/SKILL.md)** — 引用固定文件，或运行时列出传入文件夹的内容。 `文件`, `获取文件夹内容`, `递归`
- **[按元数据过滤文件、排序并限制数量](./zh-CN/filter-files/SKILL.md)** — 缩小已有文件列表的范围，保留最新或最大的匹配项。 `过滤文件`, `添加过滤条件`, `排序方式`, `限制`
- **[存储位置、覆盖与重新命名文件](./zh-CN/save-rename/SKILL.md)** — 区分为输出命名与修改磁盘上已有文件的名称。 `存储文件`, `子路径`, `如果文件已存在则覆盖`, `重新命名文件`
- **[制作归档与解压缩归档](./zh-CN/archives/SKILL.md)** — 控制归档包含的项目，并指定解压后各项的存储位置。 `文件列表`, `制作归档`, `解压缩归档`
- **[制作 PDF、拆分页面与重组所选页](./zh-CN/pdf-pages/SKILL.md)** — 通过调整单页 PDF 列表控制页面顺序。 `将 PDF 拆分为页面`, `从列表中获取项目`, `制作 PDF`
- **[提取 PDF 文本与压缩图像](./zh-CN/pdf-text-size/SKILL.md)** — 分别处理文稿的文本层与内嵌图像大小。 `从 PDF 获取文本`, `从图像中提取文本`, `优化 PDF 文件大小`

### 媒体与桌面

- **[调整图像大小与转换图像设置](./zh-CN/resize-convert/SKILL.md)** — 分别设定像素尺寸、输出格式、质量与元数据。 `调整图像大小`, `转换图像`, `保留元数据`
- **[裁剪图像锚点与叠放图像的位置](./zh-CN/crop-overlay/SKILL.md)** — 设定裁剪矩形，分别指定前景图与背景图。 `裁剪图像`, `叠放图像`, `位置`
- **[拼接图像的方向、网格与间距](./zh-CN/combine-images/SKILL.md)** — 在同一画布排列有序图像列表并推算输出尺寸。 `拼接图像`, `合并图像`, `网格`, `间距`
- **[截屏与实况文本识别](./zh-CN/screenshot-ocr/SKILL.md)** — 截取全屏、区域或窗口，从截图中识别文本。 `截屏`, `窗口`, `从图像中提取文本`
- **[编码媒体的音频、视频与速度设置](./zh-CN/encode-media/SKILL.md)** — 提取音轨，或在存储前指定视频尺寸与播放速度。 `编码媒体`, `仅音频`, `HEVC`, `速度`
- **[跨显示器查找、移动和调整窗口大小](./zh-CN/window-layout/SKILL.md)** — 先定位目标窗口，再设定显示器、位置和大小。 `查找窗口`, `移动窗口`, `调整窗口大小`
- **[分屏与 App 显示控制](./zh-CN/app-layout/SKILL.md)** — 配对两个 App，区分隐藏窗口和退出应用的效果。 `分屏`, `隐藏 App`, `退出 App`
- **[专注模式、显示、音量与无线局域网控制](./zh-CN/focus-display/SKILL.md)** — 指定目标状态、持续时间或切换方式，并恢复原先的数值。 `设定专注模式`, `设定亮度`, `设定外观`, `设定音量`, `设定无线局域网`

### 网页与脚本

- **[获取 URL 内容的方法、标头与请求体](./zh-CN/url-requests/SKILL.md)** — 配置 GET 查询，或发送带类型的 JSON、表单字段及二进制文件。 `获取 URL 内容`, `标头`, `请求体`, `JSON`
- **[URL 编码、展开 URL 与打开 URL](./zh-CN/url-encoding/SKILL.md)** — 转义单个查询值，解析重定向并交给对应 App 打开。 `URL 编码`, `展开 URL`, `打开 URL`
- **[快捷指令 URL 方案与 x-callback-url](./zh-CN/url-schemes/SKILL.md)** — 打开编辑器、带输入运行指定快捷指令，或将文本返回调用 App。 `打开 URL`, `run-shortcut`, `x-callback-url`
- **[Base64 编解码与文件哈希](./zh-CN/base64-hash/SKILL.md)** — 区分原始字节和编码后的文本，选择正确的摘要输入。 `Base64 编码`, `解码`, `哈希`, `SHA-256`
- **[运行 Shell 脚本的标准输入与参数](./zh-CN/shell-input/SKILL.md)** — 选取 Shell，保留各参数边界并获取标准输出。 `运行 Shell 脚本`, `标准输入`, `作为参数`, `以管理员身份运行`
- **[运行 AppleScript 并传入列表、返回记录](./zh-CN/applescript/SKILL.md)** — 读取操作输入列表，将 AppleScript 记录作为词典输出。 `运行 AppleScript`, `记录`, `词典`, `自动化`
- **[运行用于 Mac 自动化的 JavaScript（JXA）](./zh-CN/jxa/SKILL.md)** — 用 run 处理程序转换列表，或查询支持脚本的 Mac App。 `用于 Mac 自动化的 JavaScript`, `JXA`, `自动化`
- **[在活跃的 Safari 浏览器网页上运行 JavaScript](./zh-CN/safari-javascript/SKILL.md)** — 通过服务传入活动网页，用 completion() 返回结果。 `在网页上运行 JavaScript`, `Safari 浏览器`, `completion()`
- **[从终端调用快捷指令并指定输入输出类型](./zh-CN/command-line/SKILL.md)** — 列出、查看和运行快捷指令，保留文件输入并指定输出格式。 `shortcuts run`, `shortcuts view`, `输入路径`, `输出类型`

### 资料库与共享

- **[复制快捷指令与控制 iCloud 同步](./zh-CN/sync-duplicates/SKILL.md)** — 保留可独立编辑的副本，区分会同步到其他设备的资料库更改。 `复制`, `重新命名`, `iCloud 同步`
- **[导入并检查“自动操作”工作流程](./zh-CN/automator-import/SKILL.md)** — 转换 .workflow 文件，定位需用原生操作替换的步骤。 `自动操作`, `打开方式`, `显示简介`
- **[单条快捷指令的隐私与高级权限](./zh-CN/privacy-permissions/SKILL.md)** — 撤销已记住的授权，并区分 App 级的脚本与数据共享设置。 `还原隐私`, `允许运行脚本`, `允许共享大量数据`
- **[共享快捷指令的设置与导入问题](./zh-CN/import-questions/SKILL.md)** — 在设置时让接收者填写参数，避免共享个人信息。 `设置`, `问题文本`, `默认答案`
- **[iCloud 链接与 .shortcut 导出对象](./zh-CN/share-export/SKILL.md)** — 选择链接或文件，指定可导入的人并找到私人共享设置。 `拷贝 iCloud 链接`, `任何人`, `认识我的人`
- **[在终端中为导出的 .shortcut 文件签名](./zh-CN/sign-shortcut/SKILL.md)** — 选择签名模式，生成可供导入的独立签名文件。 `文件 > 导出`, `shortcuts sign`, `.shortcut`
