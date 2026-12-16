---
name: blender-rigify-weight-cleanup
title: "Rigify 角色绑定与肘部权重修整"
description: "对齐元骨骼，绑定生成的控制骨架，在屈肘姿势下修整并规格化形变组权重。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["Rigify", "骨架", "自动权重", "权重绘制", "蒙皮"]
sources:
  - title: "Blender 4.5 · 基础用法"
    url: "https://docs.blender.org/manual/zh-hans/4.5/addons/rigging/rigify/basics.html"
  - title: "Blender 4.5 · 骨架形变父级"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/armatures/skinning/parenting.html"
  - title: "Blender 4.5 · 编辑权重绘制"
    url: "https://docs.blender.org/manual/zh-hans/4.5/sculpt_paint/weight_paint/editing.html"
  - title: "Blender 4.5 · 选项"
    url: "https://docs.blender.org/manual/zh-hans/4.5/sculpt_paint/weight_paint/tool_settings/options.html"
  - title: "Grant Abbitt · Blender Character Creator for Video Games"
    url: "https://www.gamedev.tv/courses/blender4-character-creator"
---

# Rigify 角色绑定与肘部权重修整

角色用自然展开姿势，肘部略弯，给 IK 链明确的弯曲方向。

1. 在`编辑 → 偏好设置 → 插件`启用 **Rigify**。物体模式按 **F3** 搜索 **人类**，添加人类元骨骼。绑定前应用网格与骨架的缩放。
2. 在 **编辑模式** 对齐元骨骼，从正视和侧视检查肘关节中心。回物体模式，在骨架数据点 **生成绑定**，隐藏元骨骼。
3. 先选身体，按住 Shift 最后选生成的 **rig**，按 **Ctrl+P → 附带自动权重**。网格的骨架修改器应指向 **rig**。

![绑定顺序 · 编辑模式 / 调整元骨骼 · 物体模式 / 生成绑定 · 身体 → rig / Ctrl+P](./assets/setup-stack.svg)

4. 在姿态模式用手臂控制器把肘弯到约 **90°**。回物体模式选身体网格，在顶点组找对应侧的 **DEF-forearm** 形变组。
5. 进入 **权重绘制 → 选项 → 自动规格化**。权重设 **0** 清除躯干误受的前臂影响，再低强度平滑关节附近两三排环线。
6. 执行`权重 → 全部规格化`，子集选 **形变姿态骨骼**，关闭 **锁定活动项**。再屈伸一次，内肘塌陷时给折线附近补回部分上臂权重。

![肘部权重过渡 · 突变 · 多圈渐变](./assets/result-weights.svg)
