---
name: gws-linked-charts
title: "链接 Google 表格中的图表与数据表"
description: "嵌入关联源表的对象，手动更新数据或保留静态快照。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 文档", "链接对象", "全部更新"]
sources:
  - title: "将图表、表格或演示文稿链接到 Google 文档或 Google 幻灯片"
    url: "https://support.google.com/docs/answer/7009814?hl=zh-Hans"
---

# 链接 Google 表格中的图表与数据表

**Google 文档 → 插入 → 图表 → 来自表格**

- 选择电子表格和图表。保持勾选“链接到电子表格”并点“导入”。取消勾选可插入独立图形。

- 插入数据表时，在 Google 表格按 `⌘C`（`Ctrl+C`）复制单元格，在文档按 `⌘V`（`Ctrl+V`），选“链接到电子表格 → 粘贴”。

- 超过 400 个单元格会以无链接方式粘贴。20 × 20 正好达到上限。计算时包含标题行，超出时拆分范围或不建立链接。

![Google 表格 → 编辑源数据 · 更新 → 拉取更改 · Google 文档 → 新快照](./assets/diagram.svg)

- 在源表修改数据。回到文档选中对象，点“更新”。批量处理用“工具 → 已链接的对象 → 全部更新”。

- 没有“更新”按钮可能表示已是最新，也可能未建立链接。仅在文档内的调整不会回写源表，并可能被刷新覆盖。

- 即使没有源表权限，文档读者仍能看到嵌入内容。要固定当前快照，可从对象链接选项中取消链接。
