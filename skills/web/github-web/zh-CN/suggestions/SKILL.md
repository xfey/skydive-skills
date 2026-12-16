---
name: github-web-suggestions
title: "多行修改建议与批量提交"
description: "精确替换选定行，把兼容的修改建议合成一次提交。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["拉取请求", "Suggestion", "Add suggestion to batch", "Commit suggestions"]
sources:
  - title: "GitHub Docs · 评论拉取请求"
    url: "https://docs.github.com/zh/pull-requests/how-tos/review-pull-requests/commenting-on-a-pull-request"
  - title: "GitHub Docs · 在拉取请求中加入反馈"
    url: "https://docs.github.com/zh/pull-requests/how-tos/review-pull-requests/incorporating-feedback-in-your-pull-request"
---

# 多行修改建议与批量提交

1. 在 **Files changed** 从起始行号拖到末行，或点首行后按住 Shift 点末行，再点末行的蓝色评论图标。

2. 点 **Suggestion**。在 `suggestion` 围栏代码块中写入完整替换内容，保留缩进和选区中要留下的行。

3. 解释写在围栏外。**Comment** 立即发布，**Start a review** 暂存到 **Submit review** 时一起发布。

![第 8–10 行将被 suggestion 代码块的内容替换](./assets/suggestions.svg)

4. 有权更新头部分支时，单条选 **Commit suggestion**，多条则逐一选 **Add suggestion to batch**。

5. 点 **Commit suggestions**，修改消息并选 **Commit changes**。这一批会在来源分支上生成一次提交。

6. 建议范围重叠或原有行已修改时可能无法应用。重新打开当前差异，按新行号选取范围。
