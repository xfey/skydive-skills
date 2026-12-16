---
name: figma-library-handoff
title: "发布文字样式更新并用开发模式交付"
description: "在团队库发布排版调整，在业务文件中单独接受该样式更新，再标记页面可供开发。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [团队库, 文字样式, 发布更新, 开发模式, 设计交付, Dev Mode]
sources:
  - title: "Create and apply text styles"
    url: "https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles"
  - title: "Publish a library"
    url: "https://help.figma.com/hc/en-us/articles/360025508373-Publish-a-library"
  - title: "Add or remove a library from a design file"
    url: "https://help.figma.com/hc/en-us/articles/1500008731201-Add-or-remove-a-library-from-a-design-file"
  - title: "Review and accept library updates"
    url: "https://help.figma.com/hc/en-us/articles/360039234193-Review-and-accept-library-updates"
  - title: "Dev Mode statuses and notifications"
    url: "https://help.figma.com/hc/en-us/articles/26781702258583-Dev-Mode-statuses-and-notifications"
  - title: "Guide to Dev Mode in Figma"
    url: "https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode-in-Figma"
  - title: "产品设计提效，10 分钟学会 Figma 组件库的搭建和使用 | 人人都是产品经理"
    url: "https://www.woshipm.com/ucd/5564773.html"
---

# 发布文字样式更新并用开发模式交付

在支持发布团队库的方案下，分别使用组件库文件和业务文件。用 Dev Mode 检查属性需要 Full 或 Dev 席位。

1. 在库文件中选中字号 **16 px**、行高 **24 px** 的正文。打开 `Typography` 里的样式选择器，点 **+**，命名为 `Body/Regular`，点 `Create style`。
2. 打开 `Assets > Libraries > This file > Publish`，选中文字样式，填写发布说明并点 `Publish`。在业务文件中打开 `Assets > Libraries`，选中该库，点 `Add to file`。在 Typography 的样式选择器中应用 `Body/Regular`。
3. 回到库文件，在样式选择器中悬停于该样式，点编辑图标，把行高改为 **26 px**。再次发布，说明填 `Body/Regular 16/24 → 16/26`。

![库文件发布与业务文件接受更新分两步进行](./assets/release.svg)

4. 在业务文件点 `Review library updates > Updates`，只点 **Body/Regular** 旁的 `Update`。该样式会跨页面更新，三行自动高度的正文会增高 **6 px**。
5. 选中更新后的页面画框。按 **Cmd+K**（Windows **Ctrl+K**）在快捷操作里选 `Mark as ready for dev` 标记可开发。按 **Shift+D**（Windows **Shift+D**）进入开发模式。选中正文，在 `Inspect` 面板从 `Code` 切换至 `List` 查看字号和行高。

![正文增高六像素，开发模式的属性列表显示更新后的字号与行高](./assets/inspect.svg)
