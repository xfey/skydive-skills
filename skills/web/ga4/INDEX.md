# Google Analytics 4 — Skills Index

Configure Google Analytics 4 measurement, analyze acquisition and engagement, explore journeys and manage attribution, privacy and integrations.

配置 Google Analytics 4 衡量规则，解读流量获取与互动数据，探索用户路径，管理归因、隐私和产品关联。

- **Category**: `web`
- **Languages**: `en`, `zh-CN`
- **Skills**: 57

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### Collection

- **[Web and app streams and the measurement ID](./en/data-streams/SKILL.md)** — Match a Google tag to its web destination or register a mobile app with Firebase. `Collection`, `Data streams`, `Add stream`, `Measurement ID`
- **[Enhanced measurement switches and automatic events](./en/enhanced-measurement/SKILL.md)** — Map web interactions to collected events and spot duplicate page views. `Collection`, `Enhanced measurement`, `Settings`
- **[Site search parameters and form interactions](./en/search-and-forms/SKILL.md)** — Capture custom query keys and distinguish form starts, submits and accepted leads. `Collection`, `Enhanced measurement`, `Settings`, `view_search_results`, `form_submit`
- **[Cross-domain measurement and linker checks](./en/cross-domain/SKILL.md)** — Preserve the same visitor and session across tagged domains and trace lost linker parameters. `Collection`, `Configure tag settings`, `Configure your domains`, `_gl`
- **[Unwanted referrals from payment gateways](./en/unwanted-referrals/SKILL.md)** — Keep third-party return hops from replacing a campaign source. `Collection`, `Configure tag settings`, `List unwanted referrals`, `ignore_referrer`
- **[Internal IP rules and permanent data filters](./en/internal-traffic/SKILL.md)** — Test an office network label before excluding incoming events from the property. `Collection`, `Configure tag settings`, `Define internal traffic`, `traffic_type`
- **[Developer traffic and debug exclusions](./en/developer-traffic/SKILL.md)** — Keep DebugView usable while removing debug sessions from production reporting. `Collection`, `Create filter`, `Developer traffic`, `debug_mode`
- **[Session timeout and engaged session timer](./en/session-timers/SKILL.md)** — Separate idle gaps that start new sessions from the time threshold for engagement. `Collection`, `Configure tag settings`, `Adjust session timeout`, `session_start`, `engagement_time_msec`

### Events

- **[Create an event from matching interactions](./en/create-event/SKILL.md)** — Derive a second event from selected page views while retaining the original signal. `Events & Fields`, `Create event`, `Create without code`
- **[Modify event names, parameters and rule order](./en/modify-event/SKILL.md)** — Correct incoming events in place and control which changes later rules receive. `Events & Fields`, `Events`, `Modify event`
- **[Key events and counting methods](./en/key-events/SKILL.md)** — Mark an outcome and decide how repeated occurrences contribute within one session. `Events & Fields`, `Events`, `Recent events / Key events`, `Conversions`
- **[Event, user and item custom dimensions](./en/custom-dimensions/SKILL.md)** — Expose collected parameters and user properties as selectable report fields. `Events & Fields`, `Custom dimensions`, `Create custom dimension`, `form_id`, `items`
- **[Custom metrics and units of measurement](./en/custom-metrics/SKILL.md)** — Aggregate numeric event parameters with consistent units and access restrictions. `Events & Fields`, `Custom metrics`, `Create custom metric`
- **[Calculated metrics and formula fields](./en/calculated-metrics/SKILL.md)** — Build a reusable ratio from existing totals and choose its display unit. `Events & Fields`, `Calculated metrics`, `Create calculated metric`, `Formula`
- **[Custom channel groups and UTM rule order](./en/channel-groups/SKILL.md)** — Classify tagged campaigns with first-match rules and compare historical channel assignments. `Events & Fields`, `Channel groups`, `Create new channel group`, `utm_source`, `utm_medium`

### Reports

- **[Realtime overview and user snapshots](./en/realtime/SKILL.md)** — Check incoming traffic and distinguish a random user snapshot from a selected debug device. `Reports`, `Realtime overview`, `Realtime overview and user snapshots`
- **[User acquisition versus traffic acquisition](./en/acquisition-scope/SKILL.md)** — Choose First user or Session dimensions when a returning visitor changes channels. `Reports`, `Acquisition`, `User acquisition / Traffic acquisition`
- **[Event frequency and page or screen views](./en/engagement-events/SKILL.md)** — Trace repeat activity and isolate an interaction by page path. `Reports`, `Engagement`, `Events / Pages and screens`
- **[Landing pages and session sources](./en/landing-page/SKILL.md)** — Identify entry URLs and evaluate downstream outcomes by channel. `Reports`, `Engagement`, `Landing page`
- **[Content groups in Pages and screens](./en/content-groups/SKILL.md)** — Roll up URLs by section using the built-in content_group parameter. `Reports`, `Pages and screens`, `Content group`, `content_group`
- **[Ecommerce purchases and item quantities](./en/ecommerce-purchases/SKILL.md)** — Separate item views, cart additions, units purchased and transactions. `Reports`, `Monetization`, `Ecommerce purchases`
- **[Retention overview and return cohorts](./en/retention-overview/SKILL.md)** — Read day-based retention curves separately from engagement among returning users. `Reports`, `Retention`, `Retention overview`

### Report Tools

- **[Date ranges and weekday-matched comparisons](./en/report-dates/SKILL.md)** — Choose consecutive periods or match weekdays to avoid mistaking a weekend effect for a trend. `Report Tools`, `Date picker (top right)`, `Compare`
- **[Comparison conditions and saved subsets](./en/report-comparisons/SKILL.md)** — Combine multiple dimension values and compare slices side by side. `Report Tools`, `Add comparison`, `+ Create new`
- **[Detail report dimensions, metrics and charts](./en/customize-report/SKILL.md)** — Change the default dimension, sort order and charts and save a reusable copy. `Report Tools`, `Detail report`, `Customize report (pencil)`
- **[Summary cards and the Reports snapshot](./en/reports-snapshot/SKILL.md)** — Create a card in a detail report and place it on the property’s opening report. `Report Tools`, `Summary cards`, `+ Create new card`
- **[Report Library and published collections](./en/report-library/SKILL.md)** — Place saved reports into topics and restore missing navigation sections. `Report Tools`, `Collections`, `Create new collection`
- **[Report links, PDF, CSV and Google Sheets](./en/share-export/SKILL.md)** — Choose a live report link or a portable copy and account for tabular row limits. `Report Tools`, `Share this report`, `Report links, PDF, CSV and Google Sheets`
- **[Custom insights and anomaly alerts](./en/custom-insights/SKILL.md)** — Evaluate a fixed threshold or an unexpected change and notify property users. `Report Tools`, `Insights`, `View all insights`
- **[Sampling, privacy thresholds and data quality](./en/data-quality/SKILL.md)** — Read the quality indicator and choose a date adjustment that addresses the actual limitation. `Report Tools`, `Open exploration`, `Data quality indicator (upper right)`, `Sampling`, `Thresholding`

### Explore

- **[Free-form tables and tab settings](./en/free-form/SKILL.md)** — Import fields into Variables and arrange a cross-tab with local filters. `Explore`, `Free form`, `Variables / Tab settings`
- **[Free-form charts and breakdowns](./en/visualizations/SKILL.md)** — Switch chart types and remap dimensions, axis metrics and time intervals. `Explore`, `Tab settings`, `Visualization`
- **[Funnel entry rules and ordered steps](./en/funnel-steps/SKILL.md)** — Distinguish open entry, consecutive events and time-limited progression. `Explore`, `Steps`, `Edit`
- **[Trended funnels, elapsed time and next actions](./en/funnel-diagnostics/SKILL.md)** — Locate a drop-off by date and inspect what users did immediately after each step. `Explore`, `Tab settings`, `Visualization`
- **[Forward paths and reverse paths from an ending point](./en/path-exploration/SKILL.md)** — Expand subsequent actions or trace the steps immediately before an outcome. `Explore`, `Path exploration`, `Start over`, `Ending point`
- **[Cohort inclusion and return calculations](./en/cohort-exploration/SKILL.md)** — Compare standard, rolling and cumulative return criteria by acquisition week. `Explore`, `Template gallery`, `Cohort exploration`
- **[User lifetime, acquisition and percentiles](./en/user-lifetime/SKILL.md)** — Compare lifetime value distributions for users active in a selected window. `Explore`, `Template gallery`, `User lifetime`
- **[Data retention for longer explorations](./en/data-retention/SKILL.md)** — Extend eligible event history from two to fourteen months and separate user resets from event expiry. `Explore`, `Data retention`, `Data retention for longer explorations`

### Segments & Audiences

- **[User, session and event segments](./en/segment-scopes/SKILL.md)** — Control which surrounding interactions survive the same condition. `Segments & Audiences`, `Segments`, `Create a new segment`
- **[Sequence segments and audience creation](./en/sequence-audience/SKILL.md)** — Require ordered steps within a time limit and reuse the user rule for ongoing membership. `Segments & Audiences`, `User segment`, `Add sequence`
- **[Segment overlap and exclusive intersections](./en/segment-overlap/SKILL.md)** — Read a Venn diagram and turn an intersecting group into a reusable user segment. `Segments & Audiences`, `Template gallery`, `Segment overlap`
- **[Audience membership and exclusion groups](./en/audiences/SKILL.md)** — Set the condition scope, exclusion policy and duration for a rolling audience. `Segments & Audiences`, `New audience`, `Create a custom audience`
- **[Audience entry and refresh triggers](./en/audience-triggers/SKILL.md)** — Generate an event when a user qualifies and control repeat triggers for existing members. `Segments & Audiences`, `Audience trigger`, `+ Create new`
- **[Predictive audiences and model eligibility](./en/predictive-audiences/SKILL.md)** — Choose an eligible prediction template and diagnose unavailable purchase or churn estimates. `Segments & Audiences`, `Suggested audiences`, `Predictive`

### Ads & Links

- **[Key event attribution paths and touchpoints](./en/attribution-paths/SKILL.md)** — Separate channels that initiate, assist and close paths to a key event. `Advertising & Links`, `Key events`, `Key event attribution paths`
- **[Attribution models and last-click comparison](./en/attribution-models/SKILL.md)** — Compare fractional channel credit with paid and organic last click for one outcome. `Advertising & Links`, `Attribution`, `Attribution models`, `Model comparison`
- **[Reporting attribution and lookback windows](./en/attribution-settings/SKILL.md)** — Control eligible touchpoints and distinguish retroactive model changes from future windows. `Advertising & Links`, `Events`, `Attribution settings`
- **[Google Ads linking and auto-tagging](./en/google-ads/SKILL.md)** — Connect the intended Ads customer and keep campaign identifiers through redirects. `Advertising & Links`, `Google Ads links`, `Google Ads linking and auto-tagging`
- **[Search Console links and report publication](./en/search-console/SKILL.md)** — Match a verified site to one web stream and reveal query and landing-page reports. `Advertising & Links`, `Search Console links`, `Search Console links and report publication`
- **[BigQuery daily and streaming exports](./en/bigquery-export/SKILL.md)** — Choose a dataset location, stream coverage and delivery cadence for raw events. `Advertising & Links`, `BigQuery links`, `events_intraday`, `Streaming`

### Admin

- **[DebugView timeline and parameter inspection](./en/debugview/SKILL.md)** — Isolate one debug device and inspect events, key events and current user properties. `Diagnostics & Admin`, `DebugView`, `debug_mode`
- **[Google signals and regional collection](./en/google-signals/SKILL.md)** — Control regional signals collection and diagnose missing demographics. `Diagnostics & Admin`, `Data collection`, `Google signals data collection`
- **[Blended, observed and device-based reporting](./en/reporting-identity/SKILL.md)** — Compare identity methods and determine whether a privacy threshold still applies. `Diagnostics & Admin`, `Reporting identity`, `User-ID`
- **[Consent mode signals by data stream](./en/consent-settings/SKILL.md)** — Trace missing analytics storage, advertising and personalization signals to their source. `Diagnostics & Admin`, `Consent settings`, `Consent Mode`, `ad_storage`
- **[Data deletion requests and cancellation window](./en/data-deletion/SKILL.md)** — Limit a deletion to specific fields and preview its effect before the grace period closes. `Diagnostics & Admin`, `Data deletion requests`, `Schedule data deletion request`
- **[Account and property roles and data restrictions](./en/access-management/SKILL.md)** — Grant access at the intended level and trace inherited roles or missing financial metrics. `Diagnostics & Admin`, `Account access management / Property access management`, `Account and property roles and data restrictions`
- **[Account and property change history](./en/change-history/SKILL.md)** — Find who changed a setting and inspect its previous and current values. `Diagnostics & Admin`, `Account change history / Property change history`, `Account and property change history`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 数据收集

- **[网站与应用数据流及衡量 ID](./zh-CN/data-streams/SKILL.md)** — 核对 Google 代码的网站目标，或通过 Firebase 注册移动应用。 `数据收集`, `数据流`, `添加数据流`, `衡量 ID`
- **[增强型衡量的开关与自动事件](./zh-CN/enhanced-measurement/SKILL.md)** — 核对网站互动对应的事件，排查网页浏览量重复问题。 `数据收集`, `增强型衡量功能`, `设置`
- **[网站搜索参数与表单互动](./zh-CN/search-and-forms/SKILL.md)** — 识别自定义查询键，区分开始填表、提交和成功受理。 `数据收集`, `增强型衡量功能`, `设置`, `view_search_results`, `form_submit`
- **[跨网域衡量与链接参数检查](./zh-CN/cross-domain/SKILL.md)** — 让多个已部署代码的网域沿用访客和会话标识，定位链接参数丢失的位置。 `数据收集`, `配置代码设置`, `配置您的网域`, `_gl`
- **[排除支付网关的多余引荐流量](./zh-CN/unwanted-referrals/SKILL.md)** — 避免第三方支付跳转回来时覆盖广告系列来源。 `数据收集`, `配置代码设置`, `列出多余的引荐流量`, `ignore_referrer`
- **[内部 IP 规则与永久性数据过滤](./zh-CN/internal-traffic/SKILL.md)** — 先验证办公网络标记，再从媒体资源排除传入事件。 `数据收集`, `配置代码设置`, `指定内部流量`, `traffic_type`
- **[开发者流量与调试排除](./zh-CN/developer-traffic/SKILL.md)** — 保留调试视图的排错能力，同时从正式报告中排除调试流量。 `数据收集`, `创建过滤器`, `开发者流量`, `debug_mode`
- **[会话超时与感兴趣的会话计时器](./zh-CN/session-timers/SKILL.md)** — 区分触发新会话的闲置间隔和判定互动的时间门槛。 `数据收集`, `配置代码设置`, `调整会话超时设置`, `session_start`, `engagement_time_msec`

### 事件与字段

- **[根据匹配条件创建事件](./zh-CN/create-event/SKILL.md)** — 筛选特定网页浏览生成新事件，同时保留来源事件。 `事件与字段`, `创建事件`, `无代码创建`
- **[修改事件名、参数与规则顺序](./zh-CN/modify-event/SKILL.md)** — 直接修正传入事件，控制后续规则接收的值。 `事件与字段`, `事件`, `修改事件`
- **[关键事件与统计方法](./zh-CN/key-events/SKILL.md)** — 标记重要结果，并设定会话中重复触发时的统计方法。 `事件与字段`, `事件`, `近期事件 / 关键事件`, `转化`
- **[事件、用户和商品级自定义维度](./zh-CN/custom-dimensions/SKILL.md)** — 将已收集的参数和用户属性注册为可选的报告字段。 `事件与字段`, `自定义维度`, `创建自定义维度`, `form_id`, `items`
- **[自定义指标与衡量单位](./zh-CN/custom-metrics/SKILL.md)** — 按统一单位汇总数值型事件参数，并设置数据访问限制。 `事件与字段`, `自定义指标`, `创建自定义指标`
- **[计算指标与公式字段](./zh-CN/calculated-metrics/SKILL.md)** — 用现有汇总指标构造可复用的比率并选择显示单位。 `事件与字段`, `计算指标`, `创建计算指标`, `公式`
- **[自定义渠道组与 UTM 规则顺序](./zh-CN/channel-groups/SKILL.md)** — 按首个命中规则归类带标记的广告系列，对比历史渠道归属。 `事件与字段`, `渠道组`, `创建新的渠道组`, `utm_source`, `utm_medium`

### 标准报告

- **[实时概览与用户概况](./zh-CN/realtime/SKILL.md)** — 检查传入流量，区分随机用户概况与指定调试设备。 `标准报告`, `实时概览`, `实时概览与用户概况`
- **[用户获取与会话流量获取](./zh-CN/acquisition-scope/SKILL.md)** — 访客回访时更换渠道，按问题选择首次互动或会话维度。 `标准报告`, `流量获取`, `用户获取情况 / 流量获取情况`
- **[事件频次与网页或屏幕浏览量](./zh-CN/engagement-events/SKILL.md)** — 区分重复活动与覆盖人数，按网页路径定位互动。 `标准报告`, `互动度`, `事件 / 网页和屏幕`
- **[着陆页与会话来源](./zh-CN/landing-page/SKILL.md)** — 定位入口网址，按渠道评估进入后发生的关键事件。 `标准报告`, `互动度`, `着陆页`
- **[网页和屏幕报告中的内容组](./zh-CN/content-groups/SKILL.md)** — 通过内置 content_group 参数按栏目汇总网址。 `标准报告`, `网页和屏幕`, `内容分组`, `content_group`
- **[电子商务购买与商品件数](./zh-CN/ecommerce-purchases/SKILL.md)** — 区分商品浏览、加购、购买件数和交易笔数。 `标准报告`, `创收`, `电子商务购买`
- **[留存率概览与回访同类群组](./zh-CN/retention-overview/SKILL.md)** — 分别解读按天计算的留存曲线与回访用户互动度。 `标准报告`, `留存率`, `留存率概览`

### 报告工具

- **[日期范围与星期匹配比较](./zh-CN/report-dates/SKILL.md)** — 选择连续时段或匹配星期，避免把周末效应误判为趋势。 `报告工具`, `右上角日期选择器`, `比较`
- **[比较项条件与保存复用](./zh-CN/report-comparisons/SKILL.md)** — 组合多个维度值，并排比较不同数据子集。 `报告工具`, `添加比较项`, `+ 新建`
- **[详细报告的维度、指标与图表](./zh-CN/customize-report/SKILL.md)** — 调整默认维度、排序和图表，另存可复用的报告。 `报告工具`, `详细报告`, `自定义报告（铅笔）`
- **[摘要卡与报告概况](./zh-CN/reports-snapshot/SKILL.md)** — 先在详细报告中定义卡片，再放入媒体资源的报告首页。 `报告工具`, `摘要卡`, `+ 创建新卡片`
- **[报告库与集合发布](./zh-CN/report-library/SKILL.md)** — 将已保存报告放入主题，恢复缺失的导航栏目。 `报告工具`, `集合`, `创建新集合`
- **[报告链接、PDF、CSV 与 Google 表格](./zh-CN/share-export/SKILL.md)** — 选择在线报告链接或静态副本，核对表格导出行数上限。 `报告工具`, `共享此报告`, `报告链接、PDF、CSV 与 Google 表格`
- **[自定义数据分析与异常提醒](./zh-CN/custom-insights/SKILL.md)** — 按固定阈值或异常变化触发提醒，通知媒体资源用户。 `报告工具`, `数据分析`, `查看所有数据分析`
- **[抽样、最低数据量与数据质量](./zh-CN/data-quality/SKILL.md)** — 查看质量提示，根据限制类型选择扩大或缩小日期范围。 `报告工具`, `打开探索`, `右上角数据质量指示器`, `抽样`, `最低数据量`

### 探索

- **[自由形式表格与标签设置](./zh-CN/free-form/SKILL.md)** — 在变量中导入字段，为交叉表设置行列与局部过滤条件。 `探索`, `自由形式`, `变量 / 标签设置`
- **[自由形式图表与细分维度](./zh-CN/visualizations/SKILL.md)** — 切换图表，重新分配细分维度、坐标轴指标与时间间隔。 `探索`, `标签设置`, `可视化`
- **[漏斗入口与步骤顺序](./zh-CN/funnel-steps/SKILL.md)** — 区分开放入口、相邻事件与限时推进。 `探索`, `步骤`, `修改`
- **[趋势漏斗、所用时间与后续操作](./zh-CN/funnel-diagnostics/SKILL.md)** — 按日期定位流失，查看用户完成每一步后的操作。 `探索`, `标签设置`, `可视化`
- **[从起点正向探索与从终点反向回溯](./zh-CN/path-exploration/SKILL.md)** — 展开后续操作，或从结果反查此前步骤。 `探索`, `路径探索`, `重新开始`, `终点`
- **[同类群组计入与返回计算](./zh-CN/cohort-exploration/SKILL.md)** — 按获取周比较标准、滚动和累计返回口径。 `探索`, `模板库`, `同类群组探索`
- **[用户生命周期、首次获取与百分位](./zh-CN/user-lifetime/SKILL.md)** — 比较指定期间内活跃用户的生命周期价值分布。 `探索`, `模板库`, `用户生命周期`
- **[延长探索所用的数据保留期](./zh-CN/data-retention/SKILL.md)** — 将符合条件的事件保留期从 2 个月改为 14 个月，区分用户重置与事件到期。 `探索`, `数据保留`, `延长探索所用的数据保留期`

### 细分与受众

- **[用户、会话与事件细分](./zh-CN/segment-scopes/SKILL.md)** — 对同一条件选择不同范围，确定保留哪些相关互动。 `细分与受众`, `细分`, `创建新细分`
- **[序列细分与生成受众群体](./zh-CN/sequence-audience/SKILL.md)** — 按时限规定步骤顺序，将用户规则用于持续更新的受众群体。 `细分与受众`, `细分用户群`, `添加序列`
- **[细分重叠与独有交集](./zh-CN/segment-overlap/SKILL.md)** — 解读维恩图，并将交集转为可复用的用户细分。 `细分与受众`, `模板库`, `细分重叠`
- **[受众群体成员资格与排除组](./zh-CN/audiences/SKILL.md)** — 指定纳入范围、排除方式和成员资格有效期，持续更新受众群体。 `细分与受众`, `新建受众群体`, `创建自定义受众群体`
- **[加入与刷新受众群体时触发事件](./zh-CN/audience-triggers/SKILL.md)** — 用户满足条件时生成事件，并控制已有成员是否再次触发。 `细分与受众`, `受众群体触发器`, `+ 新建`
- **[预测性受众群体与模型资格](./zh-CN/predictive-audiences/SKILL.md)** — 选择可用的预测模板，排查购买或流失预测不可用的原因。 `细分与受众`, `建议的受众群体`, `预测`

### 广告与关联

- **[关键事件归因路径与接触点](./zh-CN/attribution-paths/SKILL.md)** — 区分发起、辅助和完成关键事件路径的渠道。 `广告与关联`, `关键事件`, `关键事件归因路径`
- **[归因模型与最终点击对比](./zh-CN/attribution-models/SKILL.md)** — 对同一结果比较按比例分配的功劳与付费和自然渠道最终点击归因。 `广告与关联`, `归因`, `模型对比`, `以数据为依据的归因`
- **[报告归因与关键事件回溯期](./zh-CN/attribution-settings/SKILL.md)** — 设定哪些接触点可获功劳，区分模型追溯与回溯期的生效时间。 `广告与关联`, `事件`, `归因设置`
- **[Google Ads 关联与自动标记](./zh-CN/google-ads/SKILL.md)** — 关联指定 Ads 客户账号，并在重定向时保留广告系列标识。 `广告与关联`, `Google Ads 关联`, `Google Ads 关联与自动标记`
- **[关联 Search Console 并发布报告](./zh-CN/search-console/SKILL.md)** — 将已验证网站与一个网站数据流配对，显示查询及着陆页报告。 `广告与关联`, `Search Console 关联`, `关联 Search Console 并发布报告`
- **[BigQuery 每天导出与流式导出](./zh-CN/bigquery-export/SKILL.md)** — 为原始事件选择数据集位置、导出数据流与交付频率。 `广告与关联`, `BigQuery 关联`, `events_intraday`, `流式`

### 诊断与管理

- **[调试视图时间轴与参数检查](./zh-CN/debugview/SKILL.md)** — 锁定一台调试设备，检查事件、关键事件与当前用户属性。 `诊断与管理`, `DebugView（调试视图）`, `debug_mode`
- **[Google 信号与分区域收集](./zh-CN/google-signals/SKILL.md)** — 按区域控制 Google 信号收集，排查受众特征数据缺失。 `诊断与管理`, `数据收集`, `Google 信号数据收集`
- **[混合、实测与基于设备的报告 ID](./zh-CN/reporting-identity/SKILL.md)** — 比较身份识别方式，确认是否仍受最低数据量限制。 `诊断与管理`, `在报告中使用的 ID`, `User-ID`
- **[逐个数据流核对意见征求模式信号](./zh-CN/consent-settings/SKILL.md)** — 定位分析存储、广告与个性化意见征求信号缺失的环节。 `诊断与管理`, `用户意见征求设置`, `Consent Mode`, `ad_storage`
- **[数据删除请求与取消期限](./zh-CN/data-deletion/SKILL.md)** — 将删除限定到指定字段，在宽限期结束前预览影响。 `诊断与管理`, `数据删除请求`, `安排数据删除请求`
- **[账号与媒体资源角色及数据限制](./zh-CN/access-management/SKILL.md)** — 按目标层级授权，排查继承角色与财务指标缺失。 `诊断与管理`, `账号访问权限管理 / 媒体资源访问权限管理`, `账号与媒体资源角色及数据限制`
- **[账号与媒体资源更改历史记录](./zh-CN/change-history/SKILL.md)** — 定位设置更改者，对照修改前后的值。 `诊断与管理`, `账号更改历史记录 / 媒体资源更改历史记录`, `账号与媒体资源更改历史记录`
