---
name: illustrator-mask-fade
title: "用剪贴蒙版裁圆，再用不透明度蒙版淡出"
description: "把矢量硬边裁切嵌入灰度渐隐蒙版，分别移动照片、圆框与渐变。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [剪贴蒙版, 不透明度蒙版, 透明度, 渐隐]
sources:
  - title: "使用剪贴蒙版隐藏对象的某些部分"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/edit-objects/hide-parts-of-objects-with-clipping-masks.html"
  - title: "使用不透明度蒙版调整透明度"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/create-transparency-using-opacity-masks.html"
  - title: "剪贴和反转不透明度蒙版"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/invert-or-clip-opacity-masks.html"
---

# 用剪贴蒙版裁圆，再用不透明度蒙版淡出

圆形限定可见边界。第二层蒙版里白色显示、黑色隐藏，灰色产生半透明效果。

1. 在 `窗口 > 图层` 中把矢量圆放到照片上方。选两者，按 **Cmd+7**（Windows **Ctrl+7**）执行 `对象 > 剪贴蒙版 > 建立`。
2. 在**图层**中展开剪切组，单选照片移动主体，圆框留在原位。完成后重新选中整个组。

![矢量路径确定裁切范围，圆形位于图像上方，剪切后边缘清晰](./assets/setup.svg)

3. 在组上方放一个覆盖全组的白到黑渐变矩形。用**渐变工具（G）**从左向右拖。选矩形和组，点 `窗口 > 透明度` 的**创建蒙版**。
4. 点右侧缩略图，按 **G** 把黑色色标向内移，让画面提前消失。**反转蒙版**可调换两端，**剪贴**会隐藏矩形以外的部分。
5. 点左侧缩略图回到图稿编辑。若要单独移动蒙版，先点两个缩略图间的链条取消链接。

![亮度决定可见程度，白到黑的不透明度蒙版，右边缘逐渐透明](./assets/result.svg)
