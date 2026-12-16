---
name: macos-preview-scene-hierarchy
title: "对象层级、成组与可见性"
description: "在 macOS 27 的 USD 场景中管理父子关系、引用和注解位置。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS 27"
category: system
lang: zh-CN
os: [macos]
tags: ["对象层级", "取消激活", "文件引用根目录"]
sources:
  - title: "编辑 3D 文件 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw9zyuz8m/mac"
  - title: "查看 3D 文件 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw11474/mac"
---

# 对象层级、成组与可见性

在 macOS 27 的 USD 场景中管理父子关系、引用和注解位置。

1. `显示 > 对象层级`列出称为图元的场景元素。按住 `⌘` 点按可多选，按住 `⇧` 点按可连续选择，在视口中按住 `⌥` 点按可选中群组的一部分。

2. 按住 `⌃` 点按所选内容，选取**基于所选内容新建群组**。将图元拖到变换或作用域上可更改父级，拖到同级之间可重排。

3. `工具 > 添加到场景`会在选中的变换或作用域下添加子级。选中几何体时添加同级。**文件引用根目录**以星形标出默认引用目标。

![层级 · 父级  /  隐藏 · 保留加载  /  取消激活 · 整个分支](./assets/diagram.svg)

4. 在`工具 > 显示对象属性`中取消勾选**可见**，可停止绘制图元并保留其加载状态。

5. 按住 `⌃` 点按并选取**取消激活**可卸载整个分支，文件中仍保留数据。材质绑定等引用可能失去目标。

6. 要添加表面备注，点按`标记 > 注解`，输入文本，再将图标拖到对象上。`显示 > 备注`列出所有注解，可让相机对准相应位置。
