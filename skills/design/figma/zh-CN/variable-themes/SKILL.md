---
name: figma-variable-themes
title: "用变量别名切换浅色与深色主题"
description: "把语义化设计令牌映射到基础色板，让卡片内的文字和链接继承画框的明暗模式。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [变量, 设计令牌, 变量别名, 深色模式, 主题切换, Design Tokens]
sources:
  - title: "Create and manage variables and collections"
    url: "https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections"
  - title: "Modes for variables"
    url: "https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables"
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
---

# 用变量别名切换浅色与深色主题

基础色值和主题用途分到两个变量集合中。多模式需要支持该功能的方案，例如 Professional 或 Education。

1. 在左侧导航打开 `Variables`，选 `+ Create variable > Color`。用 `More options > Rename collection` 把首个集合命名为 **Palette**，录入 **paper #FFFFFF**、**ink #101828**、**blue #175CD3**、**sky #84CAFF** 四个颜色变量。
2. 用 `More options > Create collection` 新建 **Theme** 集合。添加 **surface、text、link** 三个颜色变量。把第一列值的表头改成 **Light**，点表头旁的 `New variable mode` 新增 **Dark**。
3. 逐个右击 Theme 的值，选 `Create alias`，在 `Libraries` 中选对应的 Palette 变量。按 **surface、text、link** 的顺序，Light 依次选 **paper、ink、blue**，Dark 依次选 **ink、paper、sky**。改动 **ink** 就能同时更新浅色模式的正文和深色模式的背景。

![背景、正文和链接在两种模式下引用的色板变量](./assets/aliases.svg)

4. 选中卡片，通过 `Fill > Apply styles and variables` 绑定 **Theme** 集合的 **surface**。标题和链接的填充分别绑定 **text** 和 **link**。变量的色块是方形。多张同结构卡片可按 **Cmd+K**（Windows **Ctrl+K**）在快捷操作中搜 `Select matching layers`，选中匹配的标题后统一绑定。
5. 按 **Cmd+D**（Windows **Ctrl+D**）复制卡片。选中副本，用 `Appearance > Apply variable mode > Theme > Dark` 指定深色模式，原卡片设为 **Light**。
6. 若副本中的标题仍为深色，选中标题，将 `Apply variable mode > Theme` 改回 **Auto**，让它继承画框模式。直接填了色值的图层还需绑定变量。

![同一组变量绑定在浅色和深色画框中的继承效果](./assets/inheritance.svg)
