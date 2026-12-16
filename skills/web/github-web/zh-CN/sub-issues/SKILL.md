---
name: github-web-sub-issues
title: "子议题与 Markdown 任务列表"
description: "选择简单复选框或拥有独立状态的多层子议题。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["议题讨论", "Sub-issues", "Tasklist", "Parent issue"]
sources:
  - title: "GitHub Docs · 添加子问题"
    url: "https://docs.github.com/zh/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues"
  - title: "GitHub Docs · 浏览子问题"
    url: "https://docs.github.com/zh/issues/tracking-your-work-with-issues/using-issues/browsing-sub-issues"
  - title: "GitHub Docs · 关于任务列表"
    url: "https://docs.github.com/zh/get-started/writing-on-github/working-with-advanced-formatting/about-tasklists"
---

# 子议题与 Markdown 任务列表

1. 在议题说明下点 **Create sub-issue**，选存储库，输入标题和详情后点 **Create**。

2. 已有议题用旁边的箭头 → **Add existing issue**。按编号或标题搜索，也可返回选择其他存储库。

3. 点三角形展开嵌套项。每个父议题最多有 100 个直接子议题，层次最深可达八级。

![- ☐ 任务 → 行内复选框 · Create sub-issue → 新建子议题 · Add existing issue → 关联已有议题](./assets/sub-issues.svg)

4. 在父议题查看完成进度。子议题各有独立的被分配者、讨论和开闭状态。

5. 简单清单可在 Markdown 中逐行写 `- [ ] 任务` 或 `- [x] 完成`。支持排序的列表可拖动六点手柄。

6. 悬停任务，选 **Convert to issue** 即可单独跟踪。专用任务列表块已停用，普通 Markdown 复选框仍可使用。
