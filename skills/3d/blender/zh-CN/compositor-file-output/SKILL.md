---
name: blender-compositor-file-output
title: "文件输出插口、多层 EXR 与合成结果"
description: "将中间通道与主渲染分开写入，对照 4.5 的输出槽与 5.0 的图像输入。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["文件输出", "OpenEXR 多层", "合成", "组输出"]
sources:
  - title: "Blender 4.5 · 文件输出节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/compositing/types/output/file_output.html"
  - title: "Blender 5.0 · 文件输出节点"
    url: "https://docs.blender.org/manual/zh-hans/5.0/compositing/types/output/file_output.html"
  - title: "Blender 5.0 · 组输出"
    url: "https://docs.blender.org/manual/zh-hans/5.0/compositing/types/output/group_output.html"
  - title: "Blender 4.5 · 支持的图像格式"
    url: "https://docs.blender.org/manual/zh-hans/4.5/files/media/image_formats.html"
---

# 文件输出插口、多层 EXR 与合成结果

文件输出在渲染时写盘，预览器显示节点结果，合成主输出决定渲染结果。

- 合成器按 **Shift+A** 添加 **文件输出**，从 **渲染层** 或处理后的图像分支。最终图像还要接入合成主输出。

- **4.5** 开启 **使用节点**，设 **基本路径**，在 **N → 节点** 编辑文件槽。`//passes/` 相对已保存工程所在目录解析。各槽使用不同子路径。

- **5.0** 点 **新建**，设置 **目录** 与 **文件名**，再将输出拖至空插口。图像名区分文件，帧号区分序列各帧。

![两组独立输出](./assets/controls.svg)

- 选 **OpenEXR 多层** 可让每帧文件包含多个命名层。Z 与矢量通道保持线性，半精度范围不足时选 32 位浮点。

- 主图在 4.5 接 **合成**，5.0 接活动 **组输出** 的首个图像输入。按 **F12** 渲染当前帧并写入已连接的文件输出。
