---
name: minecraft-resource-packs
title: "资源包优先级"
description: "加载本地资源、处理同名文件冲突并重新加载客户端资源。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["资源包", "选项", "世界", "F3+T"]
sources:
  - title: "Minecraft Wiki · 资源包"
    url: "https://zh.minecraft.wiki/w/%E8%B5%84%E6%BA%90%E5%8C%85"
  - title: "Minecraft Wiki · 选项"
    url: "https://zh.minecraft.wiki/w/%E9%80%89%E9%A1%B9"
---

# 资源包优先级

打开**选项 → 资源包 → 打开包文件夹**。使用文件夹或 ZIP，根目录放 `pack.mcmeta`，资源放在 `assets` 下。

- 把包拖入选择界面即可复制。多套一层外部文件夹会遮住元数据，导致资源包无法列出。

- 悬停在**可用**列表的图标上，点击右箭头。在**已选**列表用上下箭头调整优先级。

![上层资源包 · 覆盖同路径纹理 · 下层资源包 · 补充上层缺少的纹理 · 默认 · 内置资源](./assets/resource-packs.svg)

- 两个纹理的命名空间和路径相同时，排在上面的优先。上层缺失的纹理可由下层包或内置资源补足。

- 点**完成**应用排序。修改本地文件后，在世界中按 `F3+T` 重新加载客户端资源。Mac 功能键控制媒体时加按 `Fn`。

- 不兼容提示与包格式有关。模型或字体失效时核对目标版本。服务端配方由世界数据包提供。
