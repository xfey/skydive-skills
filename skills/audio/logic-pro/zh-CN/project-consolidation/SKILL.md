---
name: logic-pro-project-consolidation
title: "项目资源整合与清理"
description: "将引用的资源拷入便携项目，区分未使用音频、未引用文件和已存备份。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["整合", "整理项目", "资源", "备份"]
sources:
  - title: "Apple · Logic Pro · 管理项目资源"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpce0d70e7/mac"
  - title: "Apple · Logic Pro · 整合项目中的资源"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpce09b9d8/mac"
  - title: "Apple · Logic Pro · 整理项目"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpce0efc05/mac"
---

# 项目资源整合与清理

整合收集项目依赖的资源。整理则从磁盘移除整个项目及各备选中符合条件的文件。

1. 在 `文件 > 项目设置 > 资源` 选择存储时要拷贝的类型，包括外部音频、采样器数据和脉冲响应。

2. 对已有引用，选 `文件 > 项目管理 > 整合`。勾选资源类别并确认。已在项目中的文件无需再次拷贝。

3. `文件 > 项目管理 > 整理` 列出不同清理类别。未使用的音频文件在项目音频浏览器中有记录，但所有备选都未使用。

![项目资源管理操作](./assets/diagram.svg)

4. 未引用的音频文件在任何备选中都没有引用。“删除备份”移除所有备选的备份历史，保留备选本身。

5. 在最后的文件列表中，取消勾选需保留文件旁的“删除”。确认后勾选文件会从磁盘删除。单独移除片段仍会保留源音频。
