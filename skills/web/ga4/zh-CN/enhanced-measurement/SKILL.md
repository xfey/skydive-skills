---
name: ga4-enhanced-measurement
title: "增强型衡量的开关与自动事件"
description: "核对网站互动对应的事件，排查网页浏览量重复问题。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据收集", "增强型衡量功能", "设置"]
sources:
  - title: "增强型衡量事件"
    url: "https://support.google.com/analytics/answer/9216061?hl=zh-Hans"
---

# 增强型衡量的开关与自动事件

**管理 → 数据收集和修改 → 数据流 → 网站 → 选择数据流 → 增强型衡量功能 → 设置 ⚙**

1. 编辑者可开启总开关，点齿轮逐项调整并**保存**。开关无效时检查 Google 代码里的自动事件检测设置。

2. **网页浏览量**记录网页加载。单页网站若自行发送 `page_view`，先查看高级设置中是否也在监听浏览器历史记录变化。

3. **滚动次数**在每页首次达到 90% 垂直深度时触发。**出站点击**发送含 `link_domain` 和 `link_url` 的 `click`，配置跨网域衡量的目标除外。

![滚动次数 → 可见深度 90% → scroll · 出站点击 → 外部网域 → click · 文件下载 → PDF 链接 → file_download](./assets/enhanced-measurement.svg)

4. **视频互动度**要求嵌入的 YouTube 视频支持 JS API。查找 `video_start`、进度达到 10%、25%、50%、75% 时的 `video_progress` 和 `video_complete`。

5. **文件下载**衡量对 PDF 等受支持扩展名链接的点击。在**管理 → 数据显示 → DebugView**（调试视图）中打开 `file_download` 查看 `file_name`。该事件无法确认文件是否下载完成。

6. **网站搜索**识别搜索结果网址。**表单互动**捕捉开始填写和提交动作。汇总前检查并停用跟这些功能重复的跟踪代码管理器触发器。
