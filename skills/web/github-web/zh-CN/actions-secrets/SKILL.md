---
name: github-web-actions-secrets
title: "存储库与环境的机密和变量"
description: "按敏感程度选择存储方式，将访问范围限定到使用特定环境的作业。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动化", "Actions", "Secrets", "Variables", "Environments"]
sources:
  - title: "GitHub Docs · 在 GitHub Actions 中使用机密"
    url: "https://docs.github.com/zh/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets"
  - title: "GitHub Docs · 在变量中存储信息"
    url: "https://docs.github.com/zh/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables"
  - title: "GitHub Docs · 管理部署环境"
    url: "https://docs.github.com/zh/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments"
---

# 存储库与环境的机密和变量

1. 打开存储库 **Settings → Secrets and variables → Actions**。敏感值选 **Secrets → New repository secret**。

2. 填写 **Name** 和 **Secret** 后点 **Add secret**。设置中无法回读原值，更新时需写入新值。

3. 可公开给相关人员的配置用 **Variables → New repository variable**，填入名称和值，再点 **Add variable**。

![存储库机密 → 库内工作流 · 环境机密 → 通过保护规则的环境作业 · 变量 → 可见的配置值](./assets/actions-secrets.svg)

4. 部署专用配置从 **Settings → Environments → 环境名** 进入，选 **Add environment secret** 或 **Add environment variable**。

5. 只有引用该环境且通过保护规则的作业可用环境机密。环境机密优先于同名存储库机密。

6. 工作流分别通过 `secrets` 和 `vars` 读取机密与变量。普通分支存储库拉取请求运行不会收到上游存储库机密。
