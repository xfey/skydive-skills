---
name: github-web-deployment-review
title: "审查等待中的环境部署"
description: "按环境批准运行中的部署，或拒绝等待中的作业。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动化", "Review deployments", "Approve and deploy", "Reject"]
sources:
  - title: "GitHub Docs · 审查部署"
    url: "https://docs.github.com/zh/actions/how-tos/deploy/configure-and-manage-deployments/review-deployments"
  - title: "GitHub Docs · 管理部署环境"
    url: "https://docs.github.com/zh/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments"
---

# 审查等待中的环境部署

1. 打开 **Actions → 工作流 → 运行记录**，找到等待中的作业。点审查请求横幅的 **Review deployments**。

2. 核对摘要中的提交与分支，勾选本次处理的环境，可附加评论。

3. **Approve and deploy** 满足审查要求。包括等待计时器在内的其余保护条件也必须通过。

![Waiting → 选择环境 · Approve and deploy → 等待其他规则通过 · Running → 获得环境访问权](./assets/deployment-review.svg)

4. 作业通过环境保护规则后才能获得环境机密。选 **Reject** 会使工作流失败。

5. 启用 **Prevent self-review** 时，触发者即使在审查者名单中也不能自行批准。

6. **Start all waiting jobs** 是管理员绕过待部署作业保护规则的单独入口。环境禁止绕过时不可用。
