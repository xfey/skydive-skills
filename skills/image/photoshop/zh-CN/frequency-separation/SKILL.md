---
name: photoshop-frequency-separation
title: "高低频磨皮的 8 位与 16 位算法"
description: "用应用图像与线性光重建人像，分开处理肤色斑块和毛孔纹理。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [高低频磨皮, 应用图像, 线性光, 人像精修, 频率分离]
sources:
  - title: "Photoshop 中的通道计算"
    url: "https://helpx.adobe.com/cn/photoshop/using/channel-calculations.html"
  - title: "Photoshop 中的混合模式说明"
    url: "https://helpx.adobe.com/cn/photoshop/using/blending-modes.html"
  - title: "The Ultimate Guide To The Frequency Separation Technique | Fstoppers"
    url: "https://fstoppers.com/post-production/ultimate-guide-frequency-separation-technique-8699"
  - title: "人物磨皮，用高低频给人物进行磨皮 - 磨皮教程 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2023/150420.html"
---

# 高低频磨皮的 8 位与 16 位算法

在 `图像 > 模式` 查看 RGB 文档位深。“应用图像”的源是模糊后的低频层，目标是仍保留原图细节的高频层。

1. 选中人像像素图层，按两次 **Cmd+J**（Windows **Ctrl+J**）。中间层命名 **低频**，顶层命名 **高频**。隐藏高频。
2. 选中低频，用 `滤镜 > 模糊 > 高斯模糊`。在 100% 视图下增大 **半径**，到毛孔刚好消失、鼻翼和唇线仍分明为止。长边 4000 像素可从 **4–10 像素** 试起。
3. 显示高频，选中其像素缩略图，打开 `图像 > 应用图像`。**源** 选当前文档，**图层** 选 **低频**，**通道** 选 **RGB**，**不透明度 100%**，不勾选 **蒙版**。按位深选用一行。

| 位/通道 | 反相 | 混合 | 缩放 | 位移 |
| --- | --- | --- | --- | --- |
| 8 | 不勾选 | 减去 | 2 | 128 |
| 16 | 勾选 | 相加 | 2 | 0 |

![应用图像的两套算法，目标为原始副本，源为模糊层](./assets/formulas.svg)

4. 高频设为 **线性光**，**不透明度** 和 **填充** 均为 100%。选中高频和低频，按 **Cmd+G**（Windows **Ctrl+G**）编组。开关组的可见性，画面应基本一致。
5. 修色块时，在两层之间新建 **正常** 模式的空白层，吸取邻近肤色，以 **2–5% 流量** 轻刷。修纹理时，在高频层用 **仿制图章工具（S）**，**样本** 选 **当前图层**，按住 **Option**（Windows **Alt**）单击附近大小相近的毛孔取样。

![从上到下依次为高频、修色、低频和原图](./assets/stack.svg)
