# GitHub Web 技能索引（简体中文）

在 GitHub 网页端搜索代码、审查拉取请求、规划项目、发布版本并管理存储库访问权限。

## 代码搜索

- **[存储库快捷键与文件查找器](./file-finder/SKILL.md)**
  - 切换存储库选项卡，在指定分支上按路径查找文件。
  - `代码搜索` · `Go to file` · `Keyboard shortcuts` · `File Finder`
- **[命令面板的范围与命令](./command-palette/SKILL.md)**
  - 用键盘切换存储库范围、查找资源并执行页面命令。
  - `代码搜索` · `Command Palette` · `Feature preview` · `Ctrl+K`
- **[在 github.dev 中跨文件编辑](./web-editor/SKILL.md)**
  - 在浏览器中暂存所选更改，一次提交到指定分支。
  - `代码搜索` · `github.dev` · `Source Control` · `Commit & Push`
- **[符号窗格、定义与引用](./symbols/SKILL.md)**
  - 从调用处跳到定义，并在存储库中追踪其他引用。
  - `代码搜索` · `Symbols` · `Definition` · `References`
- **[提交永久链接与行范围](./line-permalinks/SKILL.md)**
  - 固定文件版本，在议题或审查中引用准确的代码行。
  - `代码搜索` · `Copy permalink` · `Reference in new issue` · `Line range`
- **[逐行追溯与文件历史](./blame-history/SKILL.md)**
  - 定位一行代码的最后修改，越过无关更改继续回溯。
  - `代码搜索` · `Blame` · `History` · `Commits`
- **[比较分支、提交与分支存储库](./compare/SKILL.md)**
  - 选择基于共同祖先或两个端点的差异，确认接收更改的分支。
  - `代码搜索` · `Compare` · `base` · `head` · `Across forks`
- **[代码搜索范围与符号查询](./code-search/SKILL.md)**
  - 结合存储库、路径和语言限定符查找定义或文件内容。
  - `代码搜索` · `Code Search` · `repo:` · `path:` · `symbol:` · `language:`
- **[正则表达式与布尔代码搜索](./search-regex/SKILL.md)**
  - 组合备选条件、排除路径，用锚点匹配完整符号名。
  - `代码搜索` · `Code Search` · `regex` · `AND` · `OR` · `NOT`

## 拉取请求

- **[拉取请求草稿与审查时机](./draft-pr/SKILL.md)**
  - 控制何时请求审查，以及何时允许合并。
  - `拉取请求` · `Draft` · `Ready for review` · `Reviewers`
- **[差异布局、文件筛选与审查进度](./diff-controls/SKILL.md)**
  - 隐藏空白差异，检查单次提交并跟踪未读文件。
  - `拉取请求` · `Files changed` · `Split` · `Unified` · `Viewed` · `Hide whitespace`
- **[多行修改建议与批量提交](./suggestions/SKILL.md)**
  - 精确替换选定行，把兼容的修改建议合成一次提交。
  - `拉取请求` · `Suggestion` · `Add suggestion to batch` · `Commit suggestions`
- **[提交审查与忽略过时审查](./review-states/SKILL.md)**
  - 区分待发布评论、批准要求和审查撤销记录。
  - `拉取请求` · `Approve` · `Request changes` · `Dismiss review`
- **[解决与重开审查对话](./review-threads/SKILL.md)**
  - 判断评论是原定位已过时，还是反馈已处理。
  - `拉取请求` · `Conversations` · `Outdated` · `Resolve conversation`
- **[代码所有者匹配与自动审查请求](./codeowners/SKILL.md)**
  - 按路径分派审查，并区分自动请求和强制批准。
  - `拉取请求` · `CODEOWNERS` · `Reviewers` · `Branch protection`
- **[用网页编辑器解决行冲突](./merge-conflicts/SKILL.md)**
  - 处理同一行的冲突，判断解决结果写入哪个分支。
  - `拉取请求` · `Web editor` · `Resolve conflicts` · `Commit merge`
- **[合并提交、压缩与变基](./merge-methods/SKILL.md)**
  - 根据合并方式预判基础分支的提交历史。
  - `拉取请求` · `Merge commit` · `Squash and merge` · `Rebase and merge`
- **[等待审查或检查时启用自动合并](./auto-merge/SKILL.md)**
  - 设置满足分支要求后自动合并，识别自动取消的情形。
  - `拉取请求` · `Auto-merge` · `Required checks` · `Disable auto-merge`
- **[合并队列顺序与组合检查](./merge-queue/SKILL.md)**
  - 跟踪排队的拉取请求如何与最新基础分支及前序更改一起接受检查。
  - `拉取请求` · `Merge queue` · `Merge when ready` · `merge_group`

## 议题讨论

- **[议题搜索与分类筛选](./issue-filters/SKILL.md)**
  - 查找未排期议题，排除指定标签，并筛出已关联拉取请求的议题。
  - `议题讨论` · `Issues` · `assignee:` · `label:` · `linked:pr`
- **[关闭关键字与手动关联拉取请求](./closing-keywords/SKILL.md)**
  - 将议题关联到默认分支的合并操作，并按关联来源解除链接。
  - `议题讨论` · `Development` · `Fixes` · `Closes` · `Resolves`
- **[子议题与 Markdown 任务列表](./sub-issues/SKILL.md)**
  - 选择简单复选框或拥有独立状态的多层子议题。
  - `议题讨论` · `Sub-issues` · `Tasklist` · `Parent issue`
- **[已保存回复与键盘插入](./saved-replies/SKILL.md)**
  - 插入可复用的 Markdown 回复，单独调整本次评论。
  - `议题讨论` · `Saved replies` · `Markdown` · `Ctrl+.`
- **[议题模板选择器与表单字段](./issue-forms/SKILL.md)**
  - 在新建议题时提供可编辑的 Markdown 模板或结构化表单。
  - `议题讨论` · `Issue forms` · `ISSUE_TEMPLATE` · `Set up templates`
- **[问答讨论与标记答案](./discussion-answers/SKILL.md)**
  - 在允许回答的讨论中突出显示解决办法，必要时更换答案。
  - `议题讨论` · `Discussions` · `Q&A` · `Mark as answer`

## 项目管理

- **[项目条目与草稿转换](./project-items/SKILL.md)**
  - 批量添加存储库条目，或把项目内草稿转为议题。
  - `项目管理` · `Projects v2` · `Draft issue` · `Convert to issue`
- **[表格与看板布局控制](./project-layouts/SKILL.md)**
  - 以可编辑表格或按字段分列的卡片查看同一项目。
  - `项目管理` · `Projects v2` · `Board` · `Table` · `Column field`
- **[单选、日期与数字字段](./project-fields/SKILL.md)**
  - 配置选项、安排日期，并用数字字段计算合计值。
  - `项目管理` · `Projects v2` · `Single select` · `Number` · `Date`
- **[迭代时长、间隔与动态筛选](./iterations/SKILL.md)**
  - 设置周期与间隔，让视图始终显示当前迭代。
  - `项目管理` · `Projects v2` · `Iteration` · `Insert break` · `@current`
- **[路线图条形与日期标记](./roadmap/SKILL.md)**
  - 把日期或迭代映射到时间线，在图中调整排期。
  - `项目管理` · `Projects v2` · `Roadmap` · `Date fields` · `Markers`
- **[项目视图的分组、切片、排序与筛选](./project-views/SKILL.md)**
  - 保存项目子集，区分视图调整与实际条目修改。
  - `项目管理` · `Projects v2` · `Group by` · `Slice by` · `Sort`
- **[自动添加、状态更新与自动存档](./project-workflows/SKILL.md)**
  - 配置事件筛选条件，判断既有条目是否会受影响。
  - `项目管理` · `Projects v2` · `Auto-add` · `Auto-archive` · `Workflows`
- **[项目见解图表与数值汇总](./project-insights/SKILL.md)**
  - 对比当前合计值，或按时间追踪议题状态变化。
  - `项目管理` · `Projects v2` · `Insights` · `Charts` · `Time`

## 自动化

- **[筛选运行记录与手动触发工作流](./workflow-runs/SKILL.md)**
  - 按事件、分支和状态定位运行记录，或填写输入参数发起新运行。
  - `自动化` · `Actions` · `Run workflow` · `workflow_dispatch` · `Branch`
- **[重新运行失败作业与启用调试日志](./rerun-jobs/SKILL.md)**
  - 选择重试范围，沿用原提交并对比多次尝试。
  - `自动化` · `Re-run jobs` · `Debug logging` · `Latest`
- **[作业日志搜索、时间戳与行链接](./job-logs/SKILL.md)**
  - 搜索展开的步骤，分享准确日志行并获取原始输出。
  - `自动化` · `Actions` · `Search logs` · `Timestamps` · `Raw logs`
- **[下载工作流构件与管理缓存](./artifacts-caches/SKILL.md)**
  - 获取指定运行的输出，按分支和键定位缓存条目。
  - `自动化` · `Artifacts` · `Caches` · `Filter caches`
- **[部署审查者、等待计时器与分支规则](./environment-rules/SKILL.md)**
  - 限制可部署的分支与标记，设置审批和延迟条件。
  - `自动化` · `Environments` · `Wait timer` · `Deployment branches` · `Required reviewers`
- **[审查等待中的环境部署](./deployment-review/SKILL.md)**
  - 按环境批准运行中的部署，或拒绝等待中的作业。
  - `自动化` · `Review deployments` · `Approve and deploy` · `Reject`
- **[存储库与环境的机密和变量](./actions-secrets/SKILL.md)**
  - 按敏感程度选择存储方式，将访问范围限定到使用特定环境的作业。
  - `自动化` · `Actions` · `Secrets` · `Variables` · `Environments`

## 存储库

- **[Pages 发布源与部署记录](./pages-source/SKILL.md)**
  - 选择分支目录或自定义 Actions 构建，定位部署失败的环节。
  - `存储库` · `Pages` · `Deploy from a branch` · `GitHub Actions`
- **[自定义域、顶点域 DNS 与 HTTPS](./pages-domain/SKILL.md)**
  - 验证域所有权，配置 DNS 记录并启用 HTTPS 重定向。
  - `存储库` · `Pages` · `Custom domain` · `CNAME` · `Enforce HTTPS`
- **[发行版草稿、二进制文件与最新版](./release-drafts/SKILL.md)**
  - 绑定发行版标记，控制下载者看到的发布状态。
  - `存储库` · `Releases` · `Pre-release` · `Latest` · `Assets`
- **[在两个标记间自动生成发行说明](./release-notes/SKILL.md)**
  - 选择比较范围，按标签归类已合并的更改。
  - `存储库` · `Generate release notes` · `Previous tag` · `release.yml`
- **[不可变发行版与证明](./immutable-releases/SKILL.md)**
  - 区分锁定资产、可编辑元数据与发行版证明的覆盖范围。
  - `存储库` · `Immutable` · `Attestation` · `Release assets`
- **[同步分支存储库并向上游提议更改](./fork-sync/SKILL.md)**
  - 区分从上游接收提交与向上游发起拉取请求。
  - `存储库` · `Sync fork` · `Update branch` · `Upstream` · `Allow edits`
- **[模板存储库与独立历史](./template-repos/SKILL.md)**
  - 从文件结构生成独立存储库，并决定复制哪些分支。
  - `存储库` · `Template repository` · `Use this template` · `Include all branches`
- **[转让所有权或存档存储库](./transfer-archive/SKILL.md)**
  - 判断转让后的网址重定向范围，以及存档后哪些操作被冻结。
  - `存储库` · `Danger Zone` · `Transfer` · `Archive` · `Unarchive`

## 规则安全

- **[分支与标记规则集的目标和绕过列表](./ruleset-targets/SKILL.md)**
  - 按模式匹配引用，选择强制实施状态，限定可例外处理的主体。
  - `规则安全` · `Rulesets` · `Branch` · `Tag` · `Bypass list`
- **[必需检查、签名与线性历史](./branch-requirements/SKILL.md)**
  - 组合审查与状态检查要求，判断仍可用的合并方式。
  - `规则安全` · `Status checks` · `Require signed commits` · `Linear history` · `Force pushes`
- **[规则见解与单次规则运行](./rule-insights/SKILL.md)**
  - 追踪某次操作中失败或被绕过的具体规则。
  - `规则安全` · `Rules` · `Insights` · `View rule runs`
- **[Dependabot 警报与安全更新拉取请求](./dependabot/SKILL.md)**
  - 查找有漏洞的依赖项，核对修补版本并跟踪更新合并。
  - `规则安全` · `Dependabot alerts` · `Security updates` · `Vulnerabilities`
- **[机密扫描警报与凭据吊销](./secret-alerts/SKILL.md)**
  - 定位泄露凭据，区分吊销凭据与关闭警报。
  - `规则安全` · `Secret scanning` · `Report leak` · `Revoke` · `Close as`
- **[网页提交时的推送保护](./push-protection/SKILL.md)**
  - 移除被阻止的值，或按存储库规则为确认的误报申请例外。
  - `规则安全` · `Push protection` · `Allow secret` · `Start request`
- **[代码扫描路径与警报解决方式](./code-scanning/SKILL.md)**
  - 按分支解读扫描结果，区分修复验证与忽略警报。
  - `规则安全` · `Code scanning` · `CodeQL` · `Show paths` · `Dismiss alert`
- **[私人漏洞报告与分类处理](./private-reports/SKILL.md)**
  - 私下提交漏洞报告，并转入尚未公开的安全公告草稿。
  - `规则安全` · `Private vulnerability reporting` · `Report a vulnerability` · `Advisories`
- **[起草并发布安全公告](./security-advisories/SKILL.md)**
  - 记录受影响版本，协调署名，并在发布前申请 CVE。
  - `规则安全` · `Advisories` · `CVE` · `Publish advisory`

## 帐户权限

- **[收件箱筛选、完成与保存](./inbox-filters/SKILL.md)**
  - 区分未读状态与后续订阅，保存自定义通知查询。
  - `帐户权限` · `Notifications` · `Inbox` · `Done` · `Save` · `reason:`
- **[关注事件与对话订阅](./watch-events/SKILL.md)**
  - 单独关注发行版，按需调整具体对话的订阅。
  - `帐户权限` · `Watch` · `Custom` · `Releases` · `Unsubscribe`
- **[协作者、团队与存储库角色](./repository-roles/SKILL.md)**
  - 分配适当的存储库角色并追踪团队继承的权限。
  - `帐户权限` · `Collaborators & teams` · `Read` · `Triage` · `Write` · `Maintain`
- **[细粒度个人访问令牌与经典范围](./fine-grained-tokens/SKILL.md)**
  - 将令牌限定到一个资源所有者、指定存储库和具体权限。
  - `帐户权限` · `Fine-grained tokens` · `Tokens (classic)` · `Expiration` · `Repository access`
- **[存储库部署密钥与写入权限](./deploy-keys/SKILL.md)**
  - 独立于个人帐户管理单个存储库的 SSH 部署凭据。
  - `帐户权限` · `Deploy keys` · `Allow write access` · `SSH`
- **[帐户 SSH 与 GPG 公钥](./account-keys/SKILL.md)**
  - 区分身份验证与签名密钥，核对帐户登记的公钥。
  - `帐户权限` · `SSH and GPG keys` · `Authentication key` · `Signing key`
- **[警戒模式与签名验证徽章](./vigilant-mode/SKILL.md)**
  - 作者与提交者不同时，判断签名验证状态的含义。
  - `帐户权限` · `Vigilant mode` · `Verified` · `Partially verified` · `Unverified`
- **[Webhook 有效负载与重新传递](./webhook-deliveries/SKILL.md)**
  - 核对一次传递的请求和响应，判断是否适合重新传递事件。
  - `帐户权限` · `Webhooks` · `Recent deliveries` · `Payload` · `Redeliver`
