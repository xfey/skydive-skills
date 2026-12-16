---
name: unity-package-sources
title: "包管理器注册表、Git 与本地来源"
description: "按命名空间解析包、固定 Git 修订版本或引用本地包清单。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资源管理", "Package Manager", "Unity Registry", "Git", "Scoped Registries"]
sources:
  - title: "Unity 6 · 从注册表安装 UPM 包"
    url: "https://docs.unity3d.com/cn/current/Manual/upm-ui-install.html"
  - title: "Unity 6 · 从 Git URL 安装 UPM 包"
    url: "https://docs.unity3d.com/cn/current/Manual/upm-ui-giturl.html"
  - title: "Unity 6 · Use a scoped registry in your project"
    url: "https://docs.unity3d.com/cn/current/Manual/upm-scoped-use.html"
---

# 包管理器注册表、Git 与本地来源

**Window → Package Manager**

按命名空间解析包、固定 Git 修订版本或引用本地包清单。

- 选 **Unity Registry**，按包名搜索并点 **Install**。在 **In Project** 查看解析出的版本。

- 已知 ID 时选 **+ → Install package by name**，按需指定版本。切换版本前查看依赖项。

- 本机有 Git 时选 **+ → Install package from git URL**。在地址末尾加 `#标签` 或在 # 后填提交哈希以固定版本。

![Registry 范围匹配包名 · Git 路径与版本 · Disk 本地清单](./assets/controls.svg)

- 包在子目录时，在版本前加 `?path=/Packages/com.team.tool`。**Install package from disk** 选择本地 **package.json**。

- 进入 **Edit → Project Settings → Package Manager → Scoped Registries**，添加名称、网址与范围（如 `com.team`）并保存。

- 范围匹配最具体的注册表优先。用 **My Registries** 浏览包。本地磁盘引用要求各机器都能访问该目录。
