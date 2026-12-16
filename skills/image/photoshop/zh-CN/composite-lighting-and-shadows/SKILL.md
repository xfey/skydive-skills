---
name: photoshop-composite-lighting-and-shadows
title: "合成光色匹配与三层接触阴影"
description: "用剪贴曲线统一主体和环境的明暗与色温，再分层绘制接触阴影、环境暗部和投影。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [合成, 光影匹配, 接触阴影, 投影, 剪贴蒙版]
sources:
  - title: "在桌面版 Photoshop 中创建和管理剪贴蒙版"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/layer-masks/create-and-manage-clipping-masks.html"
  - title: "在 Photoshop 中使用“曲线调整”"
    url: "https://helpx.adobe.com/cn/photoshop/using/curves-adjustment.html"
  - title: "Color Match Images in Photoshop: 4 Easy Steps"
    url: "https://phlearn.com/tutorial/how-to-color-match-images-in-photoshop/"
  - title: "Create Shadows in Photoshop from Scratch: 6 Epic Techniques"
    url: "https://phlearn.com/tutorial/create-shadows-photoshop/"
---

# 合成光色匹配与三层接触阴影

找同一光源下的邻近物体，参考它的投影方向、边缘软硬和颜色。以下以左上方来光、长边 3000 像素为例。

1. 在顶部选 `图层 > 新建调整图层 > 黑白` 作临时观察层。紧贴主体上方选 `图层 > 新建调整图层 > 曲线`。按 **Option+Cmd+G**（Windows **Alt+Ctrl+G**）执行 `图层 > 创建剪贴蒙版`，曲线混合模式选 **明度**。
2. 在 `窗口 > 信息` 比较相似材质。若主体暗部和亮部分别为 18 和 230，环境参考值为 32 和 212，RGB 曲线按 **输入 → 输出** 设 **18→32、230→212**。隐藏观察层。
3. 在第一条曲线上方再加一条剪贴曲线，模式选 **颜色**。若暖光下的主体偏冷，试设 **红 128→136、蓝 128→120**，让中性色块与环境相符。

![两条曲线剪贴到主体，三层阴影放在主体下方](./assets/stack.svg)

4. 在主体下方按 **Shift+Cmd+N**（Windows **Shift+Ctrl+N**）分别新建三个透明图层，均设 **正片叠底**。用 **吸管工具（I）** 吸取现场阴影色，前两层用柔边 **画笔（B）**。
   - **接触阴影，60–80%**。只沿实际接地点画宽 2–5 像素的深色细缝。
   - **环境暗部，20–35%**。在底部周围铺开宽 20–50 像素的柔和暗部。
   - **投影，30–50%**。按住 **Cmd**（Windows **Ctrl**）单击主体蒙版载入轮廓。在投影层按 **Option+Delete**（Windows **Alt+Backspace**）填充前景色，按 **Cmd+D**（Windows **Ctrl+D**）取消选择。
5. 按 **Cmd+T**（Windows **Ctrl+T**），右键选 **扭曲**，保持接地边不动，把投影向右下方拉伸。用 `滤镜 > 模糊 > 高斯模糊`，半径 **6–15 像素**。添加白色图层蒙版，用黑色轻刷投影远端使其淡出。

![俯视示意图显示接触线、环境暗部和投影的位置](./assets/shadows.svg)

![偏冷悬浮的物体经光色匹配和三层阴影处理后融入暖色台面](./assets/before-after.png)
