---
name: github-web-ruleset-targets
title: "分支与标记规则集的目标和绕过列表"
description: "按模式匹配引用，选择强制实施状态，限定可例外处理的主体。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["规则安全", "Rulesets", "Branch", "Tag", "Bypass list"]
sources:
  - title: "GitHub Docs · 关于规则集"
    url: "https://docs.github.com/zh/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets"
  - title: "GitHub Docs · 创建存储库的规则集"
    url: "https://docs.github.com/zh/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository"
  - title: "GitHub Docs · 管理存储库的规则集"
    url: "https://docs.github.com/zh/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/managing-rulesets-for-a-repository"
---

# 分支与标记规则集的目标和绕过列表

1. 在存储库 **Settings → Rules → Rulesets → New ruleset** 选 **New branch ruleset** 或 **New tag ruleset** 并命名。

2. 在 **Target branches** 或 **Target tags** 用 **Add a target** 包含引用，再添加排除条件。默认分支目标会跟随默认分支设置。

3. 模式使用 fnmatch。`release/*` 匹配一层，`release/**/*` 可覆盖更深路径。发行标记可用 `v*`。

![release/* → 包含模式 · release/test → 排除指定名称 · release/v1 → 应用规则](./assets/ruleset-targets.svg)

4. 用 **Bypass list → Add bypass** 选择符合条件的角色、团队或应用。绕过只适用于当前规则集，其他匹配规则仍生效。

5. 对分支使用 **For pull requests only** 会保留拉取请求记录，例外不适用于直接推送。**Always allow** 也允许直接绕过。

6. 选好规则后，**Disabled** 仅保存，**Active** 在点 **Create** 时实施。若有 **Evaluate**，可只记录效果而不阻止操作。
