---
name: photoshop-generative-expand-fill
title: "生成式扩展与生成式填充的范围控制"
description: "用裁剪手柄或选区指定生成范围，比较变体并修整生成图层蒙版。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [生成式扩展, 生成式填充, 扩图, Firefly]
sources:
  - title: "Generative Expand in Photoshop on desktop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-open-import-images/create-images/explore-beyond-the-canvas-with-generative-expand.html"
  - title: "Use Generative Fill in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-open-import-images/create-images/edit-images-with-generative-fill.html"
  - title: "How to Resize a photo to any size and fill the overcrop with Generative Expand in Photoshop - PhotoshopCAFE"
    url: "https://photoshopcafe.com/how-to-resize-a-photo-to-any-size-and-fill-the-overcrop-with-generative-expand-in-photoshop/"
---

# 生成式扩展与生成式填充的范围控制

**生成式扩展** 填充画布新增区域，**生成式填充** 处理当前选区。两者都需要联网并登录有生成式功能权限的账户。

1. 选 **裁剪工具（C）**，设 **比例** 或清除比例限制。把一个或多个手柄拉出画布，在上下文任务栏选 **生成式扩展**。
2. 局部修改时用 **套索工具（L）** 圈住目标并带少量周围像素，选 **生成式填充**。可通过 `窗口 > 上下文任务栏` 显示控件。
3. 续接周围画面或移除选区内的内容时将提示词留空。要添加或替换元素时描述所需内容，点 **生成**。

![生成范围，原图边界，扩展画布，局部选区](./assets/diagram.svg)

4. 选中生成图层，在 **属性** 切换变体，比较边缘与透视。再次点 **生成** 可为同一区域增加一组变体。
5. 在生成图层蒙版上刷黑可恢复原像素。局部接缝不自然时，只选过渡区域，另用一层 **生成式填充** 修补。

![生成式控件，选区，新增画布，图层蒙版](./assets/settings.svg)
