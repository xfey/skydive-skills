---
name: sketch-shared-styles
title: "文本与图层样式同步"
description: "将本地修改同步到样式、还原覆盖，或保留外观并解除样式关联。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["文本样式", "图层样式", "同步更新", "重置覆盖", "分离"]
sources:
  - title: "Text Styles"
    url: "https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/text-styles/"
  - title: "Layer Styles"
    url: "https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/layer-styles/"
---

# 文本与图层样式同步

选已排版的文字或设好外观的形状，点 **Inspector → Appearance → Create**，命名 Text Style 或 Layer Style 后按 **Return**。

- 决定文本样式是否包含颜色和对齐。新样式默认排除这两项，可在 **Sketch → Settings → General** 改默认值。

- 从 **Appearance** 的样式选择器应用样式。修改关联属性后，样式名旁出现星号。

![更新写回共享样式，重置恢复原样，分离停止同步](./assets/shared-styles.svg)

- **Update** 将修改写回本地共享样式，同步到引用它的其他层。同步前要看清样式包含哪些属性。

- **More → Reset Overrides** 将当前层恢复为样式原值。**Detach from Style** 保留当前外观并断开关联。两项也在 **Layer → Shared Style**。

- 对库样式用 **Unlink from Library** 可生成本地样式。**Unlink and Update Style** 还会把当前层改动写入本地定义。
