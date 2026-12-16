---
name: raycast-store-extensions
title: "安装扩展与精简子命令"
description: "配置服务访问方式，主搜索中只保留需要的扩展命令。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Store", "Configure Extension", "Disable Command", "API Key", "系统与扩展"]
sources:
  - title: "Extensions · Raycast Manual"
    url: "https://manual.raycast.com/extensions"
  - title: "Settings · Raycast Manual"
    url: "https://manual.raycast.com/settings"
---

# 安装扩展与精简子命令

配置服务访问方式，主搜索中只保留需要的扩展命令。

1. 打开 **Store**，按扩展名、命令名或关键词搜索。进入详情页，核对作者和所含命令。

2. 在详情页按 `↩` 安装。从主搜索运行一条命令，按该服务的提示完成登录或授权。

3. 在 **Settings** 选中扩展，或在结果上用 `⌘K → Configure Extension`。若服务需要 API 密钥，填入该扩展指定的设置字段。

![↩ → 从详情页安装 · Configure Extension → 服务与扩展设置 · Disable Command → 只隐藏一条命令](./assets/diagram.svg)

4. 通过 **Configure Command** 查看单条命令的设置。若扩展提供账户、工作区或仓库等默认选项，可在此核对。

5. 关掉不常用子命令的开关即可精简搜索结果。右键扩展选 **Disable Extension**，可以停用整组命令并保留安装。

6. 到 **Store → Categories → Installed** 查看已安装项。运行 **Check for Extension Updates** 或按 **Outdated** 筛选后手动更新。
