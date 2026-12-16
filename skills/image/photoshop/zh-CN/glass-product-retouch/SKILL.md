---
name: photoshop-glass-product-retouch
title: "玻璃抠图的正片叠底、滤色与不透明细节蒙版"
description: "将吸光暗部、镜面反射与不透明细节分层，保留换底后的透光关系。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [玻璃, 电商精修, 正片叠底, 滤色, 透明物体]
sources:
  - title: "Photoshop 中的混合模式说明 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/adjust-light-tone/blending-mode-descriptions.html"
  - title: "在桌面版 Adobe Photoshop 中使用矢量蒙版为图层添加遮罩 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/layer-masks/mask-layers-with-vector-masks.html"
  - title: "产品修图，给白葡萄酒进行精修 - 淘宝美工 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2021/149622.html"
  - title: "产品修图，通过PS给透明手机壳精修 - 淘宝美工 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2021/149618.html"
---

# 玻璃抠图的正片叠底、滤色与不透明细节蒙版

白底拍摄的透明物体可用外轮廓限定范围，内部明暗用不同混合模式分层还原。

1. 用 **钢笔工具（P）** 的 **路径** 模式勾出外轮廓，选 `图层 > 矢量蒙版 > 当前路径`，下方放新背景。
2. 按 **Cmd+J**（Windows **Ctrl+J**）复制两次，隐藏上面两层。底部抠图层设 **正片叠底**，加 **色阶** 并按 **Option+Cmd+G**（Windows **Alt+Ctrl+G**）剪贴。白场输入设为背景取样值，让原底色变成纯白。
3. 显示中层，设 **滤色**。按住 **Option**（Windows **Alt**）单击 **添加图层蒙版** 建黑蒙版。只在镜面反射处刷白。

![透光分层，吸光暗部，反射，不透明细节](./assets/diagram.svg)

4. 显示顶层，保留 **正常** 模式。选中不透明细节后加像素蒙版，让这些区域完全遮住新背景。
5. 亮边发白时降低滤色层不透明度。明显折射可用新背景的变形副本配合蒙版，放在玻璃各层下方。

![图层顺序，不透明细节，反射，透光层](./assets/settings.svg)
