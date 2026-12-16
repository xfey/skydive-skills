---
name: miro-jira-cards
title: "Jira 卡片、JQL 搜索与批量转换"
description: "导入已有事项，将便签批量转成新事项，在浏览器中更新 Jira 工作流。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["JQL", "搜索事项", "转换便签", "双向同步"]
sources:
  - title: "Jira Cards"
    url: "https://help.miro.com/hc/en-us/articles/360017572434-Jira-Cards"
  - title: "Toolbars"
    url: "https://help.miro.com/hc/en-us/articles/360017730553-Toolbars"
---

# Jira 卡片、JQL 搜索与批量转换

导入已有事项，将便签批量转成新事项，在浏览器中更新 Jira 工作流。

1. 打开 `Tools, Media and Integrations → Jira Cards → Authorize` 连接账号。单张可粘贴事项网址，多张可在选择器勾选有权限的事项 → `Add`。

2. 在搜索栏开启 `Advanced search` 输入 JQL。例如 `assignee = currentUser() AND resolution = Unresolved` 仅列出分配给自己的未解决事项。

3. 创建新事项时最多选 50 张便签或卡片 → `Convert to → Jira`。设置默认值后点 `Convert`。原卡片标签和开始日期不会保留，负责人要重新指定。

![搜索事项 · 转换便签 · 双向同步](./assets/diagram.svg)

4. 编辑 Jira 卡片请用浏览器。点 `Open in side panel` 或 `Open in center panel`，修改字段后点 `Update`。状态流转用 `Workflow` 选状态、填评论，再点 `Update`。

5. 桌面客户端不支持直接编辑 Jira 卡片。点 `Source` 在浏览器打开 Jira，保存后变更会同步回 Miro。`Configure cards` 控制卡面显示的字段。
