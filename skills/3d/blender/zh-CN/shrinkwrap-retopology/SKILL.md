---
name: blender-shrinkwrap-retopology
title: "面吸附配合缩裹重拓扑"
description: "在雕刻模型表面铺四边面环线，限制嘴唇、眼睑等薄层区域的投射范围。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["重拓扑", "缩裹", "面投射", "镜像"]
sources:
  - title: "Blender 4.5 · 缩裹修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/deform/shrinkwrap.html"
  - title: "Blender 4.5 · 吸附"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/3dview/controls/snapping.html"
  - title: "Grant Abbitt · Blender Character Creator for Video Games"
    url: "https://www.gamedev.tv/courses/blender4-character-creator"
---

# 面吸附配合缩裹重拓扑

挤出时靠吸附定位，调整布线后用修改器把顶点持续贴回高模。

1. 在脸颊附近放一块四边面，在`物体属性 → 视图显示`打开 **在前面**。对称头像先加 **镜像**，原点放在中线。
2. 打开视图磁铁下拉框，选 **独立元素吸附目标 → 面投射**，在 **目标选中项** 关闭 **包括活动项**，保留 **包括未编辑**。用 **Shift+Tab** 开关吸附。
3. 正对表面按 **E** 挤出边界。沿眼睑先走完一圈，再向脸颊接面，极点避开褶皱。

![眼睑布线 · 同心环线 · 向面颊延伸](./assets/setup-rings.svg)

4. 镜像下方添加 **缩裹**，目标选高模。用 **最近的表面点**，吸附模式选 **表面上方**。真人大小的头像可试 **偏移 0.001 m**。
5. 若顶点跳到另一片嘴唇，把问题区域分配到顶点组。第一个缩裹用反转的顶点组排除它，第二个缩裹只作用于原组。
6. 第二层用 **投影**，选指向高模内部的局部轴，只开对应的正向或负向。把投射距离限制在远侧表面之前。

![薄层投射 · 最近点可能跳面 · 单向投影并限距](./assets/result-project.svg)
