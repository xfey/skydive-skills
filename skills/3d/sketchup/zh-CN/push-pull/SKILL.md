---
name: sketchup-push-pull
title: "推/拉深度、起始面与贯通开孔"
description: "重复推拉距离，保留分界面，或准确推至平行背面形成通孔。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["推/拉", "创建新的起始面", "开孔"]
sources:
  - title: "SketchUp · 将形状推拉成 3D"
    url: "https://help.sketchup.com/zh-cn/sketchup/pushing-and-pulling-shapes-3d"
  - title: "SketchUp · 绘图基础和概念简介"
    url: "https://help.sketchup.com/zh-cn/sketchup/introducing-drawing-basics-and-concepts"
  - title: "SketchUp · 默认键盘快捷键"
    url: "https://help.sketchup.com/zh-cn/default-keyboard-shortcuts"
---

# 推/拉深度、起始面与贯通开孔

**工具 → 推/拉**（`P`）沿平面法线运动。在面内单击，移向目标方向，输入 `120mm` 或捕捉参考点。

- 普通模式会尽量延长相邻面。点按 **⌥**（Windows **Ctrl**）切换**创建新的起始面**。光标带加号时保留起始面，并从该处另起一段拉伸。

- 保持工具激活，双击第二个面可重复上次距离。方向受面朝向影响。在起始面模式下重复可叠加等高分段。

![创建新的起始面 · 推至平行背面](./assets/controls.svg)

- 开通孔时，在同一编辑环境的正面画闭合内轮廓。推入内面，推到平行背面出现**在面上**推导或偏移受限提示时单击。

- 背面须完整覆盖出口轮廓。出口处的分割线、中间面或独立群组都可能留下封面。清除多余分割线后再推。

- 柔化曲面包含多个小平面。打开**视图 → 隐藏的几何图形**可选单个面片，也可改用**路径跟随**沿路径拉伸平面截面。
