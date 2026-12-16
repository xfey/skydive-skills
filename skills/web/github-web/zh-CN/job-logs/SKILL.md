---
name: github-web-job-logs
title: "作业日志搜索、时间戳与行链接"
description: "搜索展开的步骤，分享准确日志行并获取原始输出。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动化", "Actions", "Search logs", "Timestamps", "Raw logs"]
sources:
  - title: "GitHub Docs · 使用工作流运行日志"
    url: "https://docs.github.com/zh/actions/how-tos/monitor-workflows/use-workflow-run-logs"
  - title: "GitHub Docs · 重新运行工作流程和作业"
    url: "https://docs.github.com/zh/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs"
---

# 作业日志搜索、时间戳与行链接

1. 打开 **Actions → 工作流 → 运行记录 → Jobs**，选作业或矩阵变体。必要时先用 **Latest** 切换尝试。

2. 点箭头展开步骤，失败步骤通常自动展开。可对比相邻步骤旁的用时。

3. **Search logs** 仅检索已展开的步骤。回溯首次出现的位置时也要展开准备和清理步骤。

![Latest → 选定运行尝试 · Search logs → 已展开的步骤 · 行号 → 可分享的网址](./assets/job-logs.svg)

4. 在日志齿轮菜单勾选 **Show timestamps** 显示逐行时间，在日志选项中选 **View raw logs** 查看原始输出。

5. 点行号后复制地址栏网址。接收者须有存储库访问权限，且日志仍在保留期内。

6. 用 **… → Download log archive** 下载日志归档。只重跑部分作业时，较早成功的作业可能要到上次归档中查看。
