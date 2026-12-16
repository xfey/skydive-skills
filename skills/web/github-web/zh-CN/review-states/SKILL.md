---
name: github-web-review-states
title: "提交审查与忽略过时审查"
description: "区分待发布评论、批准要求和审查撤销记录。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["拉取请求", "Approve", "Request changes", "Dismiss review"]
sources:
  - title: "GitHub Docs · 审查拉取请求中的建议更改"
    url: "https://docs.github.com/zh/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request"
  - title: "GitHub Docs · 拉取请求审查"
    url: "https://docs.github.com/zh/pull-requests/reference/pull-request-reviews"
  - title: "GitHub Docs · 忽略拉取请求审查"
    url: "https://docs.github.com/zh/pull-requests/how-tos/review-pull-requests/dismissing-a-pull-request-review"
---

# 提交审查与忽略过时审查

1. 在 **Files changed** 点 **Start a review**，再用 **Add review comment** 添加评论。待提交内容仅自己可见。

2. 点 **Review changes** 并填写摘要。**Comment** 只发表反馈，不批准也不要求更改。

3. 选 **Approve** 表示批准。作者不能批准自己的拉取请求。哪些批准有效取决于目标分支规则。

![Comment → 仅反馈，不表态 · Approve → 批准更改 · Request changes → 可能阻止合并](./assets/review-states.svg)

4. **Request changes** 要求修改，在强制审查规则下可阻止合并。点 **Submit review** 同时发布结论和评论。

5. 启用 **Dismiss stale pull request approvals when new commits are pushed** 后，差异变化可使原批准失效，需重新请求审查。

6. 有权限时在 **Conversation** 展开审查摘要，点对应审查的 **… → Dismiss review**，填写理由并确认。该审查保留为评论。
