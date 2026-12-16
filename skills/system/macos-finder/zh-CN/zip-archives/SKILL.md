---
name: macos-finder-zip-archives
title: "ZIP 归档命名与目录层级"
description: "控制压缩包的顶层结构，并定位解压后的内容。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["压缩", "归档.zip", "解压缩"]
sources:
  - title: "压缩和解压缩文件和文件夹 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp2528/15/mac/15"
  - title: "如果不能压缩文件或文件夹 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp2617/mac"
---

# ZIP 归档命名与目录层级

控制压缩包的顶层结构，并定位解压后的内容。

1. 按住 Control 键点按访达中的所选项目，选取“压缩”。访达会在旁边生成 ZIP 文件，并保留原件。

2. 压缩单个文件会在完整名称后追加 `.zip`。若希望压缩包顶层包含指定文件夹，请在上层目录选中整个文件夹再压缩。

3. 若希望内容直接位于压缩包根目录，进入文件夹后一并选择各项。多项同时压缩时，默认名称为“归档.zip”。

![图像.png → 图像.png.zip · 照片/ → 照片.zip · A.pdf + B.pdf → 归档.zip](./assets/diagram.svg)

4. 选中 ZIP 按 Return 可修改名称。保留 `.zip` 扩展名。访达的“压缩”命令没有设置密码的输入栏。

5. 连按 ZIP 解压。默认情况下内容出现在压缩包旁边，多项目归档可能会解压到一个外层文件夹中。

6. 压缩失败时，在`⌘I > 共享与权限` 中检查能否读取来源及写入目标文件夹。解压还需容纳展开后数据的空间。
