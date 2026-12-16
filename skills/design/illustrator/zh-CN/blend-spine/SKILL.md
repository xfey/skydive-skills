---
name: illustrator-blend-spine
title: "混合工具：步数、间距与混合轴方向"
description: "混合选项控制插值密度和方向，替换混合轴可让过渡沿另一条路径排列。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [混合工具, 替换混合轴, 指定步数, 对齐路径]
sources:
  - title: "创建混合"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/create-object-blends.html"
  - title: "混合选项概述"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/blend-options-overview.html"
  - title: "修改混合对象的混合轴"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/modify-spine-of-blended-objects.html"
  - title: "反转混合对象的堆叠顺序"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/reverse-stacking-order-in-blended-objects.html"
  - title: "释放或展开混合对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/release-or-expand-blended-objects.html"
---

# 混合工具：步数、间距与混合轴方向

实时混合会在端点对象或连接它们的混合轴变化时重新计算中间形状。

1. **配对锚点**　用**混合工具**（**W**）依次点两个对象的对应锚点，指定边缘如何过渡。自动配对可选中两者执行 `对象 > 混合 > 制作`（**Option+Cmd+B**，Windows **Alt+Ctrl+B**）。
2. **设置间距**　双击**混合工具**。**指定步数**只计算中间对象，两端之间插入 N 步，连同原稿共 **N + 2** 个对象。**指定距离**固定对应位置的间距，**平滑颜色**自动计算步数。

![数清中间对象 · 两端的原始色条 · 8 步加 2 个端点，共 10 根](./assets/setup.svg)

3. **替换混合轴**　同时选中混合对象与另一条路径，执行 `对象 > 混合 > 替换混合轴`。用**直接选择工具**（**A**）拖动轴上的锚点或手柄调整走向。
4. **调整朝向**　在**混合选项**中，**对齐页面**以页面坐标轴为准。**对齐路径**让各步随切线旋转，纵轴与混合轴在该处的切线垂直。
5. **反转与拆分**　`对象 > 混合` 中的**反转混合轴**互换两端，**反向堆叠**改变前后顺序。**释放**取回原稿，**展开**把中间步骤也保留为对象。

![同一条混合轴上的方向 · 对齐页面 · 对齐路径](./assets/result.svg)
