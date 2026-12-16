---
name: sketch-library-scope
title: "本地库、工作区库与文档库"
description: "全局或按文档启用共享资源，区分修改库源与解除关联。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["组件库", "工作区", "文档库", "解除关联"]
sources:
  - title: "Creating and Adding Libraries"
    url: "https://www.sketch.com/docs/libraries/creating-and-adding-libraries/"
  - title: "Document Libraries"
    url: "https://www.sketch.com/docs/interface-and-settings/document-settings/document-libraries/"
  - title: "Library components"
    url: "https://www.sketch.com/docs/libraries/library-components/"
---

# 本地库、工作区库与文档库

打开本地或工作区文档并选 **File → Add as Library**。已有库用 **File → Enable Library**。

- 按 **⌘,** 打开 **Sketch → Settings → Libraries**，勾选工作区的库，让各文档都能使用。

- 本地 .sketch 文件用 **Add Local Library** 或直接拖入此面板。后续更新来自该源文件。

![应用级库可供两个文件使用，文档库仅供一个文件使用](./assets/library-scope.svg)

- 限定在单个文档时，打开 **Document Settings → Libraries**（⇧⌘,），勾选工作区库，再从该文件的 **Insert → Document Libraries** 浏览。

- 选实例后用 **Layer → Edit in Library**（⌘Return）打开源。库缺失、来自第三方或无编辑权限时，该操作可能不可用。

- **Unlink from Library** 将源复制到本地，并把本文档内该组件的所有实例重新关联到副本。之后不再接收库更新。
