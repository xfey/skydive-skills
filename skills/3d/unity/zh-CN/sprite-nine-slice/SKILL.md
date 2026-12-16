---
name: unity-sprite-nine-slice
title: "精灵编辑器边框与九宫格缩放"
description: "固定四角，分别拉伸或平铺边缘与中心区域。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资源管理", "Sprite Editor", "9-slice", "Sprite Renderer", "Sliced"]
sources:
  - title: "Unity 6 · 设置精灵以执行 9 切片操作"
    url: "https://docs.unity3d.com/cn/current/Manual/sprite/9-slice/set-sprite-9slicing.html"
  - title: "Unity 6 · 9 切片"
    url: "https://docs.unity3d.com/cn/current/Manual/sprite/9-slice/9-slicing.html"
---

# 精灵编辑器边框与九宫格缩放

**Project → Texture → Sprite (2D and UI) → Sprite Editor**

固定四角，分别拉伸或平铺边缘与中心区域。

- 先选 **Mesh Type → Full Rect** 并应用。紧密网格可能裁掉边框区域。

- 选择精灵矩形。向内拖绿色控制柄或按源像素填写 **Border** 的左、右、上、下值。

- 相对边框总宽或总高应小于源尺寸。在精灵编辑器按 **Apply** 保存四条参考线。

![Border 四条边框线 · Sliced 拉伸中心 · Tiled 平铺中心](./assets/controls.svg)

- 在 **Sprite Renderer** 选 **Draw Mode → Sliced**。四角尺寸固定，边缘单轴拉伸，中心双轴拉伸。

- 重复纹理用 **Tiled**。用 **Size** 改尺寸，Transform Scale 也会缩放角块厚度。

- uGUI 中指定 **Image → Source Image**，选 **Image Type → Sliced**。关闭 **Fill Center** 留空中心。
