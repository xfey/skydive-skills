---
name: libreoffice-versions-recovery
title: "版本、备份与自动恢复"
description: "区分文件内历史版本、上次保存的副本与崩溃恢复数据。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice", "版本", "备份", "自动恢复"]
sources:
  - title: "版本"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/01190000.html"
  - title: "自动保存文档"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/guide/doc_autosave.html"
---

# 版本、备份与自动恢复

在 OpenDocument 文件中选择`文件 > 版本`，管理文档内部保存的快照。

1. 保存新版本时可填写说明。打开旧条目查看，支持时还可与当前文档比较。

2. **另存为**生成的副本不含原有版本历史。需要这些快照时应保留原件。

![版本 · 备份 · 自动恢复](./assets/versions-recovery.svg)

3. 打开`LibreOffice > 偏好设置`（`工具 > 选项`），进入`加载/保存 > 常规`。**始终创建备份副本**会把上次保存的内容保留为 `.bak`，后续保存可能覆盖它。

4. 自动恢复间隔控制异常中断时可用的恢复数据保存频率，不会生成可浏览的历史版本列表。
