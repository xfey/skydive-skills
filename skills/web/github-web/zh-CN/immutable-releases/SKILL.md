---
name: github-web-immutable-releases
title: "不可变发行版与证明"
description: "区分锁定资产、可编辑元数据与发行版证明的覆盖范围。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["存储库", "Immutable", "Attestation", "Release assets"]
sources:
  - title: "GitHub Docs · 阻止对版本进行更改"
    url: "https://docs.github.com/zh/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/prevent-release-changes"
  - title: "GitHub Docs · 不可变版本"
    url: "https://docs.github.com/zh/code-security/concepts/supply-chain-security/immutable-releases"
  - title: "GitHub Docs · 管理存储库中的发行版"
    url: "https://docs.github.com/zh/repositories/releasing-projects-on-github/managing-releases-in-a-repository"
---

# 不可变发行版与证明

1. 在存储库 **Settings → General → Releases** 勾选 **Enable release immutability**。仅影响今后发布的发行版，已有版本保持原样。

2. 用 **Releases → Draft a new release → Save draft** 保存草稿。在草稿阶段核对标记目标并上传全部资产。

3. 点 **Publish release** 后标记锁定到对应提交。不可变发行版存在期间，不能移动或删除此标记。

![标记 → SHA → 已锁定 · 二进制资产 → 已锁定 · 标题与说明 → 仍可编辑](./assets/immutable-releases.svg)

4. 在发行版标题下查找锁形图标和 **Immutable**。发布后不能增添、替换或移除附件。

5. GitHub 自动生成关联标记、提交 SHA 和发行资产的发行版证明。该证明记录发布内容，不评估代码质量。

6. 用铅笔与 **Update release** 修改标题、说明、预发行或最新版状态。修正后的二进制文件需另发新版。
