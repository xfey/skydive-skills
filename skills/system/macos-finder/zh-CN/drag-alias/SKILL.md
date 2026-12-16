---
name: macos-finder-drag-alias
title: "复制、强制移动与制作替身"
description: "改变跨宗卷拖移的默认行为，或建立指向原件的替身。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["复制", "制作替身", "显示原身"]
sources:
  - title: "以文件夹形式整理文件 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh26885/26/mac/26"
  - title: "创建和移除替身 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp1046/mac"
  - title: "Mac 键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/102650"
---

# 复制、强制移动与制作替身

改变跨宗卷拖移的默认行为，或建立指向原件的替身。

1. `文件 > 复制`（`⌘D`）在原处创建可单独编辑的副本。要在拷贝时选择位置，按住 `⌥` 拖移。

2. 在普通可写文件夹中，同宗卷拖移默认移动，跨宗卷默认拷贝。同一物理磁盘上的两个宗卷也算跨宗卷。

3. 按住 `⌥` 直到放下以强制拷贝，指针旁会出现绿色加号。跨宗卷移动则按住 `⌘` 直到放下，来源需允许移除。

![⌥ + 拖移 → 独立副本 · ⌘ + 拖移 → 跨磁盘移动 · ⌥⌘ + 拖移 → 指向原件的替身](./assets/diagram.svg)

4. 按住 `⌥⌘` 拖移可在目标处创建替身。也可用`文件 > 制作替身` 在原处创建。若菜单显示 `⌃⌘A`，可直接按此组合键。

5. 选中替身按 `⌘R` 可显示原身。通过替身打开后编辑的是原件，因此断开源磁盘后替身可能无法使用。

6. 删除替身会保留原件。要在另一台 Mac 上独立使用，请拷贝原文件本身。
