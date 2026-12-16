---
name: github-web-branch-requirements
title: "必需检查、签名与线性历史"
description: "组合审查与状态检查要求，判断仍可用的合并方式。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["规则安全", "Status checks", "Require signed commits", "Linear history", "Force pushes"]
sources:
  - title: "GitHub Docs · 规则集的可用规则"
    url: "https://docs.github.com/zh/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets"
  - title: "GitHub Docs · 创建存储库的规则集"
    url: "https://docs.github.com/zh/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository"
  - title: "GitHub Docs · 关于GitHub上的合并方法"
    url: "https://docs.github.com/zh/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github"
---

# 必需检查、签名与线性历史

1. 在 **Settings → Rules → Rulesets** 打开分支规则集。在 **Require a pull request before merging** 下设置批准数与审查选项。

2. 勾选 **Require status checks to pass before merging**。按名称搜索并选择检查，点 **Add selected status checks**，可指定预期来源应用。

3. **Require branches to be up to date before merging** 还要求分支跟上最新基础分支。取消此项仍须满足指定检查。

![状态检查 → 要求指定检查结果 · 签名提交 → 验证提交签名 · 线性历史 → 压缩或变基](./assets/branch-requirements.svg)

4. **Require signed commits** 要求相关提交的签名通过验证。点 **Commits** 中提交旁的徽章可查看签名。

5. **Require linear history** 排除合并提交。需在 **Settings → General → Pull Requests** 启用压缩或变基，保留兼容的合并方式。

6. **Block force pushes** 阻止强制推送改写历史。防止删除引用还需 **Restrict deletions**。点 **Save changes**。
