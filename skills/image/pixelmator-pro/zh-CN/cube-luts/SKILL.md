---
name: pixelmator-pro-cube-luts
title: "导入 CUBE 并将调整导出为 LUT"
description: "应用一维或三维查找表，转成可编辑调整，跨应用传递调色。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["LUT", "CUBE", "颜色调整"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中应用 LUT"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixb0deeff19/mac"
  - title: "在 Mac 版 Pixelmator Pro 中应用颜色调整预置"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix20726fa4e/mac"
---

# 导入 CUBE 并将调整导出为 LUT

1. 在目标层按 `A` 并启用“LUT”。用集合菜单选择内置查找表，或点按“更多 > 选取 LUT”载入本地文件。

2. 选取一维或三维 `.cube` 文件并点按“选取”。自定查找表会加入资源库。三维表的每个输出通道均可受三个输入通道共同影响。

3. 拖移“强度”混合映射后的颜色与原色。输入描述文件和色调编码应符合查找表的设计条件。

![原图 / 强度 50% / 完整 LUT](./assets/diagram.svg)

4. 选“选项 > 将 LUT 转换为调整”，用可编辑参数近似原效果。移除原版本前对比高饱和色与明暗两端。

5. 选择已调色的图层，开启 LUT，选“选项 > 将调整导出为 LUT”。命名后点按“导出”，共享色彩映射。

6. 同一输入色在任何位置都映射成相同结果。蒙版、颗粒和晕影应单独保留。要保留可编辑参数，可另存颜色调整预置。
