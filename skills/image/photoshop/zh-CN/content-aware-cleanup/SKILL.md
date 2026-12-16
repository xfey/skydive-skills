---
name: photoshop-content-aware-cleanup
title: "内容识别填充、仿制图章与修复画笔的取样控制"
description: "限定填充取样区，控制仿制源对齐方式，按纹理细度调整修复扩散。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [内容识别填充, 仿制图章, 修复画笔, 去杂物]
sources:
  - title: "在 Photoshop 中调整“内容识别填充”设置 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/remove-objects-fill-space/adjust-content-aware-fill-settings.html"
  - title: "在 Photoshop 中使用仿制图章工具修饰图像 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/heal-clone/retouch-images-with-the-clone-stamp-tool.html"
  - title: "在 Photoshop 中使用修复画笔工具修饰大面积区域 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/clean-restore-images/healing-brush-tool.html"
  - title: "内容识别，利用内容识别清除多余的杂物和路人教程 - 杂质曝光 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2015/140503.html"
---

# 内容识别填充、仿制图章与修复画笔的取样控制

**内容识别填充** 用指定区域合成补片。**仿制图章** 直接复制像素。**修复画笔** 把取样纹理融入目标区域的明暗与颜色。

1. 用 **套索工具（L）** 选中待替换区域，留少量余边。选 `编辑 > 内容识别填充`，或按 **Cmd+F**（Windows **Ctrl+F**）搜索 `内容识别填充`。
2. 用 **取样画笔工具** 增减叠加显示的取样区，排除不同材质。明暗渐变时提高 **颜色适应**，弯曲图案可提高 **旋转适应**。
3. 设 **输出到 > 新建图层**，按 **Cmd+D**（Windows **Ctrl+D**）取消选择。在结果上方建空白层做手动修补，工具选 **样本 > 当前和下方图层**。

![取样区域，目标，限制取样区，修复边缘](./assets/diagram.svg)

4. 用 **仿制图章工具（S）**，按住 **Option**（Windows **Alt**）单击取样。勾选 **对齐** 会在各笔之间保持源与目标的偏移量，关闭则每笔都从原取样点开始。
5. **修复画笔工具（J）** 的取样方式相同。细纹理试 **扩散 1–3**，平滑渐变试 **5–7**。先用仿制图章接好硬边，避免串色。

![修补工具，填充，仿制图章，修复画笔](./assets/settings.svg)
