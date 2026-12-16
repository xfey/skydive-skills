---
name: github-web-repository-roles
title: "协作者、团队与存储库角色"
description: "分配适当的存储库角色并追踪团队继承的权限。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["帐户权限", "Collaborators & teams", "Read", "Triage", "Write", "Maintain", "Admin"]
sources:
  - title: "GitHub Docs · 邀请协作者参加个人仓库"
    url: "https://docs.github.com/zh/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository"
  - title: "GitHub Docs · 管理有权访问存储库的团队和人员"
    url: "https://docs.github.com/zh/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-teams-and-people-with-access-to-your-repository"
  - title: "GitHub Docs · 组织的存储库角色"
    url: "https://docs.github.com/zh/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization"
---

# 协作者、团队与存储库角色

1. 个人库打开 **Settings → Collaborators → Add people**，选择用户并发出邀请。接受后协作者获得写入权限。

2. 组织库打开 **Settings → Collaborators & teams → Manage access**，用 **Add people** 或 **Add teams** 并选择角色。

3. **Read** 可查看和讨论。**Triage** 还可分类、标记和关闭议题及拉取请求，无代码推送权限。

![Read / Triage → 浏览 / 管理议题 · Write / Maintain → 推送 / 管理存储库 · Admin → 敏感设置与访问权限](./assets/repository-roles.svg)

4. **Write** 可按规则推送、合并代码。**Maintain** 还可管理存储库，但不包含部分敏感或破坏性操作。

5. **Admin** 可管理访问、规则及破坏性设置。直接授权可用 **Role** 下拉菜单修改，或点 **Remove**。

6. 降权前查看 **Mixed roles**。团队成员身份或组织基本权限可能保留更高权限。团队继承的授权需在父团队修改。
