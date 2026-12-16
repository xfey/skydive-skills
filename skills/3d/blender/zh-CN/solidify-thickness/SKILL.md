---
name: blender-solidify-thickness
title: "实体化的偏移、边缘填充与厚度限制"
description: "按原始表面定位厚度，处理转角、开口边界与非流形交汇处。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["实体化", "厚度", "偏移", "法向"]
sources:
  - title: "Blender 4.5 · 实体化修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/generate/solidify.html"
  - title: "Blender 4.5 · 编辑法向"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/meshes/editing/mesh/normals.html"
---

# 实体化的偏移、边缘填充与厚度限制

厚度沿局部法向生成，物体的非均匀缩放会造成方向间厚度差异。

- 物体模式按 **Ctrl+A → 缩放**。编辑模式选面按 **Shift+N** 重算法向朝外。开放表面可用 **Option+N**（Windows **Alt+N**）翻转方向错误的法向。

- 在 **修改器 → 添加修改器 → 实体化** 中，**厚度** 为正时 **偏移 −1** 向内，**0** 向两侧均分，**+1** 向外。

- 打开 **边缘 → 填充** 可连接两层的开口边界，**仅边缘** 保留连接壁，省去平行表面。

![正厚度相对原面的分布](./assets/controls.svg)

- 用 **简单型 → 均匀厚度** 补偿转角处的厚度。复杂交汇处可选 **复杂**，计算量更高。

- 钳制可在短边处减薄，窄缝仍可能相交。**表面细分** 放在实体化前先平滑原面，放在后面则连新边缘一起圆滑。
