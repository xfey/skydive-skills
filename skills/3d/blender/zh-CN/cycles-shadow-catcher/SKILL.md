---
name: blender-cycles-shadow-catcher
title: "Cycles 阴影捕捉通道与 Alpha 合成"
description: "让接收面只保留接触阴影，将独立阴影通道与背景图合成。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["Cycles", "阴影捕捉", "Alpha上叠", "相乘"]
sources:
  - title: "Blender 4.5 · 物体"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/cycles/object_settings/object_data.html"
  - title: "Blender 4.5 · 通道"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/layers/passes.html"
  - title: "Blender 4.5 · Alpha 上叠节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/compositing/types/color/mix/alpha_over.html"
---

# Cycles 阴影捕捉通道与 Alpha 合成

阴影捕捉让接收面本身不可见，保留光照交互。单独启用通道还可记录间接贡献。

- 选 **Cycles**，开启 **渲染属性 → 胶片 → 透明**。对齐接触平面，让接收面的法向朝向受光侧。

- 接收面开启 **物体属性 → 可见性 → 遮罩 → 阴影捕捉**。投影物体需对阴影光线可见。

- 需单独控制时打开 **视图层属性 → 通道 → 灯光 → 其他 → 阴影捕捉**，按 **F12**。关闭通道时使用与视图预览相同的简化近似。

![场景线性合成顺序](./assets/controls.svg)

- 合成器按 **Shift+A** 添加 **混合颜色**，选 **相乘**，系数 1。线性背景乘 **渲染层 → 阴影捕捉**。白色保持原值，较暗部分减光。

- 乘积接 **Alpha上叠** 的背景，渲染图像接前景。降低相乘系数可减淡阴影。阴影通道在相乘前保持线性。
