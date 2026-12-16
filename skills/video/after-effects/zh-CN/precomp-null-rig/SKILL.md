---
name: after-effects-precomp-null-rig
title: "预合成与空对象：父级联动与可复用模板结构"
description: "分开控制内层动画与父级变换，选择共用或独立的预合成来源。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [预合成, 空对象, 父级和链接, 替换源, 嵌套, 锚点]
sources:
  - title: "After Effects 合成的预合成、嵌套和预渲染"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-compositions/precomposing-and-nesting/precomposing-nesting-pre-rendering.html"
  - title: "在 After Effects 中调整图层属性"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-layers/layer-properties/layer-properties.html"
  - title: "School of Motion • A Guide to Precomposing in After Effects"
    url: "https://schoolofmotion.com/blog/precomposing-in-after-effects"
---

# 预合成与空对象：父级联动与可复用模板结构

预合成把多个图层和时序封装为可复用的源，空对象在外层合成提供独立的变换中心。

1. 选中图层，按 **Shift+Cmd+C**（Windows **Shift+Ctrl+C**）执行 `图层 > 预合成`，选 **将所有属性移动到新合成**。单个符合条件的图层可选 **保留其中的所有属性**，将效果和变换留在当前合成。

2. 在外层按 **Shift+Option+Cmd+Y**（Windows **Shift+Alt+Ctrl+Y**）执行 `图层 > 新建 > 空对象`。建立父子关系前，用 **位置（P）** 把空对象锚点放在预期支点上。

3. 从预合成的 **父级和链接** 列拖动关联器到空对象可保留原位置，按住 **Shift** 拖动则吸附到父级。父级 **缩放（S）** 和 **旋转（R）** 影响子层，**不透明度（T）** 需在预合成层上调节。

![外层空对象控制预合成，内层图层保留各自时序](./assets/hierarchy.svg)

4. 在 **时间轴** 按 **Cmd+D**（Windows **Ctrl+D**）复制实例，两层共用源。在 **项目** 面板复制合成可独立编辑。更深层的嵌套源仍然共用，需要时也要复制并替换。

5. 选中要改用新源的实例。按住 **Option**（Windows **Alt**），从 **项目** 面板把副本拖到该层上，替换源并保留父级、效果和关键帧。

![时间轴副本共用源，项目面板副本可独立修改](./assets/sources.svg)
