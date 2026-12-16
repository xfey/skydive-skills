---
name: blender-shrinkwrap-retopology
title: "面投射吸附与缩裹修改器的投射限制"
description: "筛选吸附目标，按表面间距选择最近点或单向投影，限制跨层吸附。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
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

# 面投射吸附与缩裹修改器的投射限制

挤出时靠吸附定位，调整布线后用修改器把顶点持续贴回高模。

- 在编辑用网格的 **物体属性 → 视图显示** 开启 **在前面**。需要对称时先加 **镜像**，原点放在对称面上。

- 打开视图磁铁下拉框，选 **独立元素吸附目标 → 面投射**，在 **目标选中项** 关闭 **包括活动项**，保留 **包括未编辑**。用 **Shift+Tab** 开关吸附。

- 编辑模式正对目标按 **E** 挤出，各新顶点沿视图方向独立投射。

![边界布线 · 同心环线 · 向外延伸](./assets/setup-rings.svg)

- 在镜像下方添加 **缩裹** 并指定目标。**最近的表面点 → 表面上方** 沿目标法向计算偏移。

- 将窄缝处的顶点分配到一个组。第一层缩裹反转该组以排除这些点，第二层缩裹只处理原组。

- 第二层用 **投影**，选指向高模内部的局部轴，只开对应的正向或负向。把投射距离限制在远侧表面之前。

![薄层投射 · 最近点可能跳面 · 单向投影并限距](./assets/result-project.svg)
