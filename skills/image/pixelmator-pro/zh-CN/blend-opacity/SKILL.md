---
name: pixelmator-pro-blend-opacity
title: "混合模式、图层与填充不透明度"
description: "控制两层的叠色方式，单独淡化填充并保留轮廓。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["混合模式", "不透明度", "填充"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中更改图层的混合模式"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix4a1f5998b/mac"
  - title: "在 Mac 版 Pixelmator Pro 中用颜色或渐变填充图层"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix38ba7f0c9/mac"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
---

# 混合模式、图层与填充不透明度

1. 选中上层，打开“图层”顶部“不透明度”旁的“混合模式”。“正常”按上层透明度覆盖下层像素。

2. 启用“样式”（`S`），按 ⇧ 并按加号键或减号键切换模式。按 `5` 设为 50%，按 `0` 设为 100%，按 `00` 设为 0%。

3. “正片叠底”压暗，白色无影响。“滤色”提亮，黑色无影响。通道值归一化为 a、b 时，结果分别为 ab 和 1 − (1 − a)(1 − b)。

![正片叠底 / 滤色 / 差值](./assets/diagram.svg)

4. “叠层”围绕中灰增强对比，“柔光”染色较轻。交换上下层会改变决定对比的底色。

5. 不透明度为 100% 时，“差值”将相同的不透明像素显示为黑色。亮色双边可能表示图层未对齐。

6. 只淡化一项填充时，调节“样式 > 填充 > 不透明度”。其弹出式菜单可更改该填充的混合模式。“图层”的滑块会连描边一起淡化。
