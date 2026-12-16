---
name: photoshop-puppet-warp-pins
title: "操控变形的网格密度、图钉旋转与深度"
description: "设置网格弹性，用图钉固定局部区域，控制旋转角度与交叠顺序。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [操控变形, 图钉, 网格, 姿态]
sources:
  - title: "在 Photoshop 中使用木偶变形扭曲图像区域 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/artistic-stylize-filters/distort-specific-image-areas-with-puppet-warp.html"
  - title: "Bend anything in Photoshop with Puppet Warp. Free tutorial - PhotoshopCAFE"
    url: "https://photoshopcafe.com/bend-anything-photoshop-puppet-warp-free-tutorial/"
---

# 操控变形的网格密度、图钉旋转与深度

图钉约束所在位置的网格。先固定不动的区域，再在需要弯折或移动的位置布钉。

1. 带蒙版的图层可先用 `图层 > 智能对象 > 转换为智能对象` 把蒙版包进源对象。选 `编辑 > 操控变形`，或按 **Cmd+F**（Windows **Ctrl+F**）搜索 `操控变形`。
2. **模式** 控制弹性。**刚性** 限制弯曲，**正常** 允许适度弯曲，**扭曲** 允许更强的拉伸。提高 **密度** 可增加网格点，便于精细调整。
3. **扩展** 按像素改变网格边界。相邻边缘粘连时降低该值。单击添加图钉，拖动变形。按住 **Shift** 单击可多选图钉。

![布钉位置，固定图钉，旋转支点，移动图钉](./assets/diagram.svg)

4. **旋转 > 自动** 随变形调整。按住 **Option**（Windows **Alt**）靠近图钉，拖动旋转环可固定角度。用 **图钉深度** 按钮让重叠区域前移或后移。
5. 切换 **显示网格** 检查轮廓。选中图钉按 **Delete** 删除，按 **Return**（Windows **Enter**）提交。

![图钉控制，静止图钉，旋转环，图钉深度](./assets/settings.svg)
