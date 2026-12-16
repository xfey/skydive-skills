---
name: cinema-4d-redshift-masks
title: "曲率、环境光遮蔽与程序蒙版重映射"
description: "生成边缘或凹槽蒙版，先整形取值范围，再用于混合两种表面响应。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Redshift", "曲率", "Maxon 噪波", "渐变"]
sources:
  - title: "Redshift · Curvature"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Curvature.html"
  - title: "Redshift · Ambient Occlusion"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Ambient+Occlusion.html"
  - title: "Redshift · Maxon Noise"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Maxon+Noise.html"
  - title: "Redshift · Ramp"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Ramp.html"
  - title: "Redshift · Color Correct"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Color+Correct.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 曲率、环境光遮蔽与程序蒙版重映射

生成边缘或凹槽蒙版，先整形取值范围，再用于混合两种表面响应。

- 在 Redshift **节点编辑器**按 **C** 添加 Curvature。凸边选 Convex，凹槽选 Concave。按特征宽度设场景单位半径，边缘噪点多时提高采样。

- 要感知周围几何遮挡，选 **Ambient Occlusion**。最大距离限制搜索范围，仅考虑同一对象可排除邻近网格。反相得到白色凹槽蒙版。

![曲率 (凸面与凹面) → Maxon 噪波 (缩放与倍频) → 渐变 (黑 → 白)](./assets/controls.svg)

- 用 **Maxon Noise** 打破蒙版均匀度。缩放控制特征大小，倍频增加高频细节，种子改变分布。将小范围噪波与边缘蒙版相乘。

- 将标量结果接到 **Ramp → Alt Input** 并切换到该来源。拉近黑白色标可收紧过渡。彩色分支用 Color Correct 独立调饱和度。
