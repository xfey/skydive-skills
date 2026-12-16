---
name: github-web-environment-rules
title: "部署审查者、等待计时器与分支规则"
description: "限制可部署的分支与标记，设置审批和延迟条件。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动化", "Environments", "Wait timer", "Deployment branches", "Required reviewers"]
sources:
  - title: "GitHub Docs · 管理部署环境"
    url: "https://docs.github.com/zh/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments"
  - title: "GitHub Docs · 部署和环境"
    url: "https://docs.github.com/zh/actions/reference/workflows-and-actions/deployments-and-environments"
---

# 部署审查者、等待计时器与分支规则

1. 打开存储库 **Settings → Environments → New environment**，输入唯一名称后点 **Configure environment**。修改时直接点已有名称。

2. 勾选 **Required reviewers**，最多选六个有读取权限的用户或团队，一人批准即可。**Prevent self-review** 排除触发者自审。

3. **Wait timer** 从作业触发算起，可设 1–43,200 分钟。点 **Save protection rules**。Free、Pro 和 Team 计划仅公共库支持上述两项。

![分支或标记 → 部署资格 · 审查与计时 → 保护规则 · 作业启动 → 可访问机密](./assets/environment-rules.svg)

4. 在 **Deployment branches and tags** 选择 **No restriction**、**Protected branches only** 或 **Selected branches and tags**。

5. 若没有分支保护规则，仅限受保护分支模式会允许所有分支。要指定模式，点 **Add deployment branch or tag rule**。

6. 选 **Branch** 或 **Tag**，输入模式后点 **Add rule**。`release/*` 匹配 `release/v1`，单个星号不能跨越另一层斜杠。
