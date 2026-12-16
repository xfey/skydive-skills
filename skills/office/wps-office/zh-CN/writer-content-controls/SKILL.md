---
name: wps-office-writer-content-controls
title: "内容控件属性与窗体保护"
description: "配置列表的显示名称和值，限制文档只允许填写窗体。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 文字", "显示名称", "值", "填写窗体"]
sources:
  - title: "WPS文字下拉列表内容控件功能使用指南"
    url: "https://help.wps.cn/c/docs-bjyxz/2104741995829907458"
  - title: "WPS文字控件属性功能使用指南"
    url: "https://help.wps.cn/c/docs-bjyxz/2104742023596199937"
  - title: "WPS文字限制编辑功能使用指南"
    url: "https://help.wps.cn/c/docs-syypz/2104741985713246209"
---

# 内容控件属性与窗体保护

Windows 文字用 `工具 > 开发工具` 调出同名选项卡，点 **下拉列表内容控件**。Mac 版若无开发工具选项卡，需在 Windows 端配置。

1. 选中控件，打开 **控件属性**，点 **添加**，逐个设置显示名称与值，按需要的显示顺序录入。

2. 下拉列表只能选预设项，组合框还可输入文字。退出设计模式后再展开列表试选。

![显示名称 · 值 · 填写窗体](./assets/writer-content-controls.svg)

3. 区分禁止删除控件与禁止编辑内容。后者可能让填写人无法改选。

4. 在 `审阅 > 限制编辑` 中选 **填写窗体 > 启动保护**。不同窗体域对保护模式的支持有差异，按实际控件试填。
