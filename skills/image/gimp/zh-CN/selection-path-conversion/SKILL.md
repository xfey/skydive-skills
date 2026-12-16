---
name: gimp-selection-path-conversion
title: "选区描摹与路径回转选区"
description: "描摹像素边界，简化节点并转回选区。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["到路径", "从路径创建选区", "描摹", "节点", "选区路径"]
sources:
  - title: "GIMP 3.0 — To Path"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-selection-to-path.html"
  - title: "GIMP 3.0 — Paths Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-path-dialog.html"
  - title: "GIMP 3.0 — Selection From Paths"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-path-selection-replace.html"
---

# 选区描摹与路径回转选区

路径记录轮廓。渐变选区还含部分选中的像素权重，描摹无法精确保留这些值。

`选择 > 到路径`

1. 柔边原稿先用`选择 > 保存到通道`保存。描摹活动选区，打开`窗口 > 可停靠对话框 > 路径`。
2. 在路径中按 **Shift** 点选区到路径按钮，打开高级拟合设置。比较平滑段的节点密度。
3. 按 **B** 在可见路径上移动节点并调整切线。检查需要保留为孔洞的内部轮廓。

![像素轮廓 · 拟合节点 · 编辑曲线](./assets/diagram.svg)

4. 用`选择 > 从路径创建选区`（**Shift+V**）生成新选区。转换后路径仍保留。
5. 与已有选区组合时，按 **Shift** 点路径到选区按钮可添加，按 **Cmd**（Windows/Linux 为 **Ctrl**）可减去。按需重新羽化。
