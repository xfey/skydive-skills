---
name: macos-preview-scene-views
title: "3D 相机、渲染器与播放"
description: "在 macOS 27 中为 USD 场景取景、对比光照并定位单帧。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS 27"
category: system
lang: zh-CN
os: [macos]
tags: ["相机", "3D 渲染", "光线追踪器"]
sources:
  - title: "查看 3D 文件 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw11474/mac"
  - title: "键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/cpprvw0003/mac"
---

# 3D 相机、渲染器与播放

在 macOS 27 中为 USD 场景取景、对比光照并定位单帧。

1. `显示 > 相机`列出实时缩略图。选取相机可从该机位查看，选取**透视**可自由导览。锁定相机会阻止视角变化。

2. 拖移可旋转视角，双指拖移可平移，双指捏合可缩放。`显示 > 缩放到所选`（`⇧⌘8`）可让所选对象适合视口，未选择时适配整个场景。

3. 选取`显示 > 3D 渲染`。RealityKit 预览 Apple 平台上的外观，OpenUSD Storm 广泛兼容 USD 内容，**光线追踪器**提供基于物理的渲染。

![旋转 · 拖移  /  取景 · ⇧⌘8  /  播放一次 · ⌥ 点按](./assets/diagram.svg)

4. 选取**环境**对比光照。**写实渲染**依赖场景灯光，开启后无法使用环境和渲染器控制。

5. 按空格键播放或暂停。按住 `⌥` 点按播放按钮可只播放一次。点按时间显示可切换帧数和时间，再拖移播放头定位到单帧。

6. 选择或移动对象以及编辑注解前先暂停。若要永久更改模型大小或方向，请用`工具 > 调整大小`。
