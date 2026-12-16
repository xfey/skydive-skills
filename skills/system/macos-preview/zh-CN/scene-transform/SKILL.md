---
name: macos-preview-scene-transform
title: "3D 操纵器、吸附与舞台大小"
description: "在 macOS 27 中沿轴变换、复制图元或调整场景方向。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS 27"
category: system
lang: zh-CN
os: [macos]
tags: ["3D 操纵器", "调整轴心", "显示对象属性"]
sources:
  - title: "编辑 3D 文件 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw9zyuz8m/mac"
  - title: "键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/cpprvw0003/mac"
---

# 3D 操纵器、吸附与舞台大小

在 macOS 27 中沿轴变换、复制图元或调整场景方向。

1. 选择图元后选取`工具 > 3D 操纵器`。按 `⌥W` **移动**，按 `⌥E` **旋转**，按 `⌥R` **缩放**。

2. 拖移红色控制柄控制 X 轴，绿色控制 Y 轴，蓝色控制 Z 轴。用同一菜单下的**调整轴心**更改旋转中心。

3. 按住 `⌥` 拖移变换控制柄可复制图元。在移动模式中按住 `⇧` 拖移灰色屏幕空间控制柄可吸附到其他表面。

![移动 · ⌥W  /  旋转 · ⌥E  /  缩放 · ⌥R](./assets/diagram.svg)

4. 在`工具 > 显示对象属性`中输入 XYZ 数值。旋转以度数输入。**强制按比例**可保留各轴间的比例。

5. 要调整整个舞台，选取`工具 > 调整大小`。将**方向**设为 **Y 轴向上**或 **Z 轴向上**，选取**单位**并编辑**内容大小**。

6. “预览”可直接编辑单层 USD、USDA、USDC 和 USDZ。首次修改多层 USD 时会创建副本。
