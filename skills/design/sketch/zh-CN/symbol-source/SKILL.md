---
name: sketch-symbol-source
title: "源组件、实例与分离范围"
description: "编辑源组件、嵌套实例，并决定分离后保留哪些关联。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["组件", "主组件", "源组件", "实例", "分离"]
sources:
  - title: "Components"
    url: "https://www.sketch.com/docs/components-and-styles/components/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 源组件、实例与分离范围

用 **Layer → Component → Create Component…**（⌘Y）转换所选图层。Ghent 2026.4 起 Symbol 改称 Component，早期的 Master 即源组件（source）。

- 命名并选择分组，用 **Page** 指定源所在页面。顶层框架不显示此选项。按 **C** 或 **Y** 插入另一个实例。

- 选实例按 **⌘Return** 执行 **Layer → Edit**。源的修改会同步给关联实例。点 **Return to Instance** 跳回。

![两个实例共用一个源，分离后只有一个继续同步](./assets/symbol-source.svg)

- 把实例放入另一个源组件即可嵌套。源不能包含自身实例。按住 **⌘** 点选内层，按 **⇧Esc** 回到所属组件。

- 选实例用 **Layer → Component → Detach**（⇧⌘Y，旧称 Detach from Symbol）只解除外层关联。**Detach All Contents**（⌥⇧⌘Y）连同内层一起分离。

- 对源执行 **Detach** 会让源和实例全部还原为普通容器。只想单独改一处时要选实例。
