---
name: illustrator-mask-fade
title: "剪贴蒙版与不透明度蒙版：边界、明度与链接"
description: "剪贴蒙版限定可见轮廓，不透明度蒙版用灰度值控制轮廓内的透明程度。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [剪贴蒙版, 不透明度蒙版, 透明度, 渐变]
sources:
  - title: "使用剪贴蒙版隐藏对象的某些部分"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/edit-objects/hide-parts-of-objects-with-clipping-masks.html"
  - title: "使用不透明度蒙版调整透明度"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/create-transparency-using-opacity-masks.html"
  - title: "剪贴和反转不透明度蒙版"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/invert-or-clip-opacity-masks.html"
---

# 剪贴蒙版与不透明度蒙版：边界、明度与链接

两种蒙版都保留底层图稿。给剪切组添加不透明度蒙版，可同时控制硬边与渐隐。

1. **剪贴**　将矢量路径放在图稿上方，选中两者后执行 `对象 > 剪贴蒙版 > 建立`（**Cmd+7**，Windows **Ctrl+7**）。顶层路径定义边界，原填充和描边被移除。
2. **重新定位**　在 `窗口 > 图层` 展开剪切组条目。单选内容或剪贴路径可独立移动。`对象 > 剪贴蒙版 > 释放` 可分离两者。

![矢量路径确定裁切范围 · 圆形位于图像上方 · 剪切后边缘清晰](./assets/setup.svg)

3. **按明度控制透明度**　将灰度图稿放在组上方，选中两者，在 `窗口 > 透明度` 点**创建蒙版**。白色显示，黑色隐藏，中间灰呈半透明。
4. **编辑蒙版**　点右侧缩略图，用**渐变工具**（**G**）设置过渡长度。**剪贴**隐藏蒙版图稿以外的区域，**反转蒙版**调换明暗作用。
5. **切换链接**　点缩略图之间的链条可单独移动蒙版。点左侧缩略图返回图稿编辑。按住 **Shift** 单击蒙版缩略图可停用或恢复蒙版。

![亮度决定可见程度 · 白到黑的不透明度蒙版 · 右边缘逐渐透明](./assets/result.svg)
