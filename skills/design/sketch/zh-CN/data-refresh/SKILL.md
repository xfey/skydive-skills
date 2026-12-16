---
name: sketch-data-refresh
title: "数据源、随机顺序与刷新"
description: "用内置或本地数据填充文字和图片，单独刷新实例覆盖项。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["数据", "刷新数据", "随机", "图片", "文本文件"]
sources:
  - title: "Data"
    url: "https://www.sketch.com/docs/designing/data/"
  - title: "Adding and removing Sketch Data sources"
    url: "https://www.sketch.com/docs/interface-and-settings/mac-app-settings/data/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 数据源、随机顺序与刷新

用 **Insert → Data** 新建图层，或用 **Layer → Data** 填充已有图层。内置来源包括姓名、城市、头像及关联资料。

- 文本层选文字源，形状或图片层选图片源。组件实例可点具体覆盖项旁的 **Data** 按钮。

- 在 **Sketch → Settings → Data → Add Data** 加入每行一条的 .txt 文件或 JPG、PNG、TIFF、GIF、WebP 图片文件夹。移动来源后需重新添加。

![按序插入沿用文件顺序，随机插入从列表抽取](./assets/data-refresh.svg)

- 默认随机填充。取消 Data 菜单中的 **Insert Data at Random** 可按源顺序插入。设置页复选框控制来源是否显示。

- 选绑定图层用 **Layer → Data → Refresh Data**（⌃⇧D）。v87 及以前的 ⇧⌘D 现在是向后复制。在 **Images** 可刷新单行或整栏。

- **Layer → Data → Disconnect from Data Source** 保留最后一次填入的内容，不会恢复绑定前的图文。
