---
name: github-web-workflow-runs
title: "筛选运行记录与手动触发工作流"
description: "按事件、分支和状态定位运行记录，或填写输入参数发起新运行。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动化", "Actions", "Run workflow", "workflow_dispatch", "Branch"]
sources:
  - title: "GitHub Docs · 查看工作流程运行历史记录"
    url: "https://docs.github.com/zh/actions/how-tos/monitor-workflows/view-workflow-run-history"
  - title: "GitHub Docs · 手动运行工作流"
    url: "https://docs.github.com/zh/actions/how-tos/manage-workflow-runs/manually-run-a-workflow"
---

# 筛选运行记录与手动触发工作流

1. 按 `g a` 或打开 **Actions**。从左侧选一个工作流，将 **All workflows** 缩小到单个定义。

2. 用列表上方的 **Branch**、**Event**、**Status** 筛选，也可在运行筛选框组合 `branch:main event:push status:failure`。

3. 点运行标题查看触发提交、作业图与结论。要手动触发新运行，回到具体工作流页面。

![Branch · main → 选择分支 · Event · workflow_dispatch → 手动触发 · Status · Failure → 失败记录](./assets/workflow-runs.svg)

4. 显示 **Run workflow** 需要写入权限，且默认分支上的工作流须包含 `workflow_dispatch` 触发器。

5. 点 **Run workflow → Branch**，选择要执行的工作流版本所在的分支，按输入定义填写文本、选项和复选框。

6. 点表单内的 **Run workflow**，按 `workflow_dispatch` 事件查找新记录。重新运行旧记录会沿用原版本。
