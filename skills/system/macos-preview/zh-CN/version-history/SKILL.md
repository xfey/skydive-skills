---
name: macos-preview-version-history
title: "自动保存、文件锁定与恢复副本"
description: "提取较早版本的内容，同时保留当前修订。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["复制", "已锁定", "浏览所有版本", "恢复副本"]
sources:
  - title: "复原 PDF 和图像的更改 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvwf4697c5a/mac"
  - title: "保存文件 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw0b1e8d9e/mac"
  - title: "锁定 PDF 和图像 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw35875/mac"
---

# 自动保存、文件锁定与恢复副本

提取较早版本的内容，同时保留当前修订。

1. “预览”会自动保存更改。若需原件保持不变，编辑前用`文件 > 复制`。在“文件”菜单中按住 `⌥` 可显示**保存为**。

2. 点按标题旁的箭头并勾选**已锁定**，防止误改。锁定仍允许复制文件，也不会设置打开密码。

3. `文件 > 复原到`可能提供上次保存或上次打开的版本，具体取决于文件历史。选取后会替换当前状态。

![当前 · v3  /  历史 · v1 至 v3  /  ⌥ 恢复 · v1 副本](./assets/diagram.svg)

4. 用`文件 > 复原到 > 浏览所有版本`精确选择。点按箭头或屏幕右侧时间线上的刻度，查找所需快照。

5. 点按**恢复**可将当前文件回退。按住 `⌥` 点按**恢复副本**可将旧内容放入独立文稿。

6. 点按**完成**可退出并保持当前版本。时间线只显示可用快照，部分中间编辑可能未被记录。
