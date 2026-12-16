---
name: sketch-component-variants
title: "变体属性与冲突处理"
description: "合并现有源组件并保留实例关联，定位重复的属性组合。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["变体", "属性", "冲突", "匹配图层"]
sources:
  - title: "Variants"
    url: "https://www.sketch.com/docs/components-and-styles/variants/"
  - title: "Components"
    url: "https://www.sketch.com/docs/components-and-styles/components/"
  - title: "Ghent (2026.4)"
    url: "https://www.sketch.com/changelog/ghent/"
---

# 变体属性与冲突处理

在 **Sketch 2026.4+** 选一个源组件并用 **Add Variant**（⌘Y）。同一快捷键对普通图层会创建组件。

- 多选源组件执行 **Combine as Variants**（⌘Y）。原实例保留关联。用斜杠分隔的名称有助于推断属性。

- 在 **Inspector → Properties** 命名各维度并赋值。编辑值时按 **⌘Return** 在下方新增一项。

![状态和尺寸组成三种唯一组合，第四项与已有组合重复](./assets/component-variants.svg)

- 属性只有 **On** 和 **Off** 两个值时会显示开关。改画布上的标签值只影响当前变体，重命名该值则影响所有引用。

- 点检查器的问题数。补齐 **Incomplete** 缺值，确保各组合唯一以解决 **Conflicts**。未用值可以单独删除。

- 插入组件后，通过实例属性切换变体。若需跨变体编辑共同子层，在一个变体里选中它再按 **⇧⌘M**。匹配依据是名称与层级，自动命名的文字则按文本样式匹配。
