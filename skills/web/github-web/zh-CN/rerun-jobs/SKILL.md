---
name: github-web-rerun-jobs
title: "重新运行失败作业与启用调试日志"
description: "选择重试范围，沿用原提交并对比多次尝试。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动化", "Re-run jobs", "Debug logging", "Latest"]
sources:
  - title: "GitHub Docs · 重新运行工作流程和作业"
    url: "https://docs.github.com/zh/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs"
  - title: "GitHub Docs · 启用调试日志记录"
    url: "https://docs.github.com/zh/actions/how-tos/monitor-workflows/enable-debug-logging"
---

# 重新运行失败作业与启用调试日志

1. 有写入权限时打开 **Actions → 工作流 → 运行记录**。可在首次运行后的 30 天内重试。

2. 选 **Re-run jobs → Re-run all jobs** 重跑所有作业，包括已成功且可能产生外部影响的作业。

3. **Re-run failed jobs** 重跑失败项及依赖它们的作业。只选一个起点时点 **Jobs** 中对应名称旁的重跑图标。

![Re-run all jobs → 整个工作流 · Re-run failed jobs → 失败项及依赖它们的作业 · 单作业重试 → 该项及依赖它的作业](./assets/rerun-jobs.svg)

4. 勾选 **Enable debug logging** 为本次尝试添加运行器诊断和详细步骤日志。点 **Re-run jobs** 确认。

5. 重试沿用原 SHA、引用和最初触发者的权限，无法带入之后提交的修复。

6. 展开运行名称旁的 **Latest**，选择较早的尝试，对照重试前后同一步骤的输出。
