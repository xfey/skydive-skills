---
name: github-web-project-workflows
title: "自动添加、状态更新与自动存档"
description: "配置事件筛选条件，判断既有条目是否会受影响。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["项目管理", "Projects v2", "Auto-add", "Auto-archive", "Workflows"]
sources:
  - title: "GitHub Docs · 自动添加项"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/automating-your-project/adding-items-automatically"
  - title: "GitHub Docs · 自动存档项目"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/automating-your-project/archiving-items-automatically"
  - title: "GitHub Docs · 使用内置的自动化功能"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations"
---

# 自动添加、状态更新与自动存档

1. 打开项目 **… → Workflows → Auto-add to project → Edit**，在 **Filters** 选择来源存储库。

2. 输入 `is:issue is:open label:bug` 后点 **Save and turn on workflow**。计划额度允许时可复制工作流来处理其他库。

3. 自动添加只检查新建或更新的条目。需立即补齐已有匹配项时用 **+ → Add item from repository**。

![Auto-add → 新建或更新时 · Status → 关闭或合并时 · Auto-archive → 包括已有匹配项](./assets/project-workflows.svg)

4. 查看内置关闭与合并工作流。条目关闭或拉取请求合并时，默认会将项目 **Status** 改为 **Done**。

5. 打开 **Auto-archive items → Edit**。用 `is:closed updated:<@today-14d` 选择超过两周未更新的已关闭项。项目字段改动也算更新。

6. 点 **Save and turn on workflow** 后已有匹配项也会存档。存档保留字段值并移出活动视图，不删除库内议题。
