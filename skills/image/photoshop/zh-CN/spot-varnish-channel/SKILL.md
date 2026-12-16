---
name: photoshop-spot-varnish-channel
title: "专色通道、油墨覆盖率与预览密度"
description: "建立独立印版，区分控制实际印量的通道灰度与预览密度。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [专色通道, 光油, 分色, 印前]
sources:
  - title: "在桌面版 Photoshop 中使用专色通道 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-effects-techniques/work-with-spot-color-channels.html"
  - title: "在 Photoshop 中嵌入颜色配置文件 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-profiles/embed-color-profiles.html"
---

# 专色通道、油墨覆盖率与预览密度

每个专色通道对应一块独立的油墨或光油印版，叠印在原有图像上。通道名称与印厂指定的油墨名保持一致。

1. 要沿用已有图层的覆盖范围，按住 **Cmd**（Windows **Ctrl**）单击图层或蒙版缩略图，把不透明度载入为选区。
2. 打开 `窗口 > 通道`，从面板菜单选 **新建专色通道**。输入约定名称，如 `Varnish`，选反差明显的预览色。
3. 按 **Cmd+D**（Windows **Ctrl+D**）取消选区，单独查看专色通道。**黑色** 满版着墨，**白色** 不着墨，灰色表示不同网点百分比。直接在通道内绘画可改实际覆盖率。

![光油印版，原图，单独专色版，套准叠加](./assets/diagram.svg)

4. 双击缩略图。**密度 0–100%** 模拟合成预览中油墨的不透明程度。透明光油取低值，不透明油墨取高值。印版数值保持不变。
5. 存为 PSD 或 TIFF 并勾选 **专色**，重开副本，在 **通道** 中查看独立的光油版。

![专色通道数值，黑色，白色，密度](./assets/settings.svg)
