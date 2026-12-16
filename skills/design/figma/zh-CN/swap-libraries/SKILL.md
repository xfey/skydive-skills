---
name: figma-swap-libraries
title: "组件库替换、同名匹配与样式覆盖"
description: "按名称匹配已发布库的资源，处理失效引用与实例样式覆盖。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [切换组件库, 样式覆盖, 资源匹配, 团队库]
sources:
  - title: "Swap libraries"
    url: "https://help.figma.com/hc/en-us/articles/4404856784663-Swap-libraries"
  - title: "什么？！你还不会搭建Figma设计组件库？ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6044611.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 组件库替换、同名匹配与样式覆盖

**Swap library** 作用于当前文件。需支持组件库，并有文件编辑权限和两个库的查看权限。

- Figma 按名称匹配资源。替换前对照两个已发布库中的完整名称。用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Assets** 检查当前文件能否找到替换组件。

- 打开 **Assets → Libraries → This file**，选旧库，点 **Swap library → Choose library**，指定新库。

- 若原库已失效，从 **This file → View missing libraries** 查找。查看勾选的配对。标为 **None found** 的资源可不勾选以保留原关联，也可回库统一命名并重新发布后再匹配。

![两个同名资源完成映射，一个未匹配资源仍指向原库](./assets/swap-libraries.svg)

- 勾选 **Swap default styles in instances** 将替换样式保存为覆盖。希望实例跟随新组件默认值时取消勾选。

- 点 **Swap library** 应用所选配对。在同一会话中可按 **Cmd+Z**（Windows **Ctrl+Z**）撤销。
