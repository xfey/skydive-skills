---
name: after-effects-precomp-null-rig
title: "用预合成和空对象搭建可复用的人名条"
description: "用预合成保留错开的入场动画，围绕空对象整体变换，再复制出能单独改字的版本。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [预合成, 空对象, 父级和链接, 人名条, 嵌套, 锚点]
sources:
  - title: "After Effects 合成的预合成、嵌套和预渲染"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-compositions/precomposing-and-nesting/precomposing-nesting-pre-rendering.html"
  - title: "在 After Effects 中调整图层属性"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-layers/layer-properties/layer-properties.html"
  - title: "School of Motion • A Guide to Precomposing in After Effects"
    url: "https://schoolofmotion.com/blog/precomposing-in-after-effects"
---

# 用预合成和空对象搭建可复用的人名条

底条滑入、姓名和职务依次出现。把这些时间差留在内层，在外层用独立支点摆放整组图形。

1. 选中底条、姓名和职务层，按 **Shift+Cmd+C**（Windows **Shift+Ctrl+C**）执行 `图层 > 预合成`。选 **将所有属性移动到新合成**，命名为 **人名条 A**。
2. 在外层合成按 **Shift+Option+Cmd+Y**（Windows **Shift+Alt+Ctrl+Y**）执行 `图层 > 新建 > 空对象`，命名为 **支点**。定位到入场结束帧，调空对象的 **位置（P）**，使锚点十字对准底条左端。
3. 从人名条 A 的 **父级和链接** 列拖动关联器到支点，不按修饰键，保留原位置。用支点的 **缩放（S）** 或 **旋转（R）** 做整体动画。子层不继承父级不透明度，淡出要调人名条 A 的 **不透明度（T）**。

![支点控制外层预合成，内部三层保留错开的入场时间](./assets/hierarchy.svg)

4. 要换第二个人名，在 **项目面板** 选中 **人名条 A**，按 **Cmd+D**（Windows **Ctrl+D**）复制合成，改名为 **人名条 B**，进入副本修改文字。
5. 在第二个镜头中选中原预合成层。按住 **Option**（Windows **Alt**）从项目面板拖入人名条 B 覆盖该层，替换源并保留父级和关键帧。若只在时间轴复制图层，两层仍引用同一份文字。

![时间轴副本共用源，项目面板复制的合成可以独立改名](./assets/sources.svg)
