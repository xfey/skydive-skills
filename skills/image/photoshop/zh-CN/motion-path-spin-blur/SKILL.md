---
name: photoshop-motion-path-spin-blur
title: "模糊画廊的路径模糊与旋转模糊"
description: "编辑运动路径、端点速度、旋转中心、椭圆羽化范围与频闪参数。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [模糊画廊, 路径模糊, 旋转模糊, 追拍]
sources:
  - title: "在 Photoshop 中应用路径模糊效果 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/blur-sharpen-filters/apply-path-blur-effects-in-blur-gallery.html"
  - title: "在桌面版 Photoshop 中应用旋转模糊效果 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/blur-sharpen-filters/apply-spin-blur-effects-in-blur-gallery.html"
---

# 模糊画廊的路径模糊与旋转模糊

**路径模糊** 沿一条或多条曲线产生运动模糊。**旋转模糊** 在椭圆内围绕中心旋转像素。先把图层转为智能对象，提交后可双击智能滤镜重调。

1. 选 `滤镜 > 模糊画廊 > 路径模糊`，或按 **Cmd+F**（Windows **Ctrl+F**）搜索 `路径模糊`。拖端点控制方向，拖中间节点调整弯曲度。按住 **Cmd**（Windows **Ctrl**）拖动可移动整条路径。
2. **速度** 影响全部路径。端点转盘控制局部模糊量，**锥度** 控制末端衰减。取消 **居中模糊** 可产生单向拖尾。双击端点编辑红色模糊形状参考线。
3. 选 `滤镜 > 模糊画廊 > 旋转模糊`。拖边界手柄改变椭圆，拖内侧手柄调羽化。按住 **Option**（Windows **Alt**）拖圆心可单独偏移旋转中心。

![运动控制，路径方向，旋转区域，组合效果](./assets/diagram.svg)

4. **模糊角度** 设旋转量，范围 **0–360°**。按住 **Option+Cmd**（Windows **Alt+Ctrl**）拖图钉可复制。按住 **H** 暂时隐藏控件。
5. 在 **模糊效果 > 运动模糊效果** 中用 **频闪闪光次数** 设曝光次数。**频闪强度** 从 **0%** 的连续模糊过渡到 **100%** 的分离曝光。

![模糊画廊，路径模糊，旋转模糊，运动模糊效果](./assets/settings.svg)
