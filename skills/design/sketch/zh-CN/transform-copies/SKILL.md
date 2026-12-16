---
name: sketch-transform-copies
title: "变形手柄与旋转复制"
description: "联动变形或单独移动角点，围绕可移动的中心旋转复制图层。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["变形", "斜切", "旋转复制", "旋转中心"]
sources:
  - title: "Editing shapes"
    url: "https://www.sketch.com/docs/designing/shapes/editing-shapes/"
  - title: "Rotating Copies"
    url: "https://www.sketch.com/docs/designing/layer-basics/rotating-copies/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
  - title: "Athens (2025.1)"
    url: "https://www.sketch.com/changelog/athens/"
---

# 变形手柄与旋转复制

选形状后用 **Layer → Transform → Transform**（⌃⌘T）。Athens（2025.1）更改了这一快捷键。若资料写作 ⇧⌘T，以 Transform 菜单旁的标注为准。

- 拖边中点，两端角点一起移动。拖角点时，配对角点会沿拖动轴向相反方向移动。

- 按住 **⌘** 拖角点只移动该角，其余三个角保持原位。

![整边联动、单角变形与绕中心旋转复制](./assets/transform-copies.svg)

- 只需整体旋转时按 **⌃⌘R** 并在选区外拖动。按 **⇧** 以 15° 递增。**Layer → Combine → Flatten** 可固化形状并将旋转读数归零。

- 围绕中心重复排列时，选图层并用 **Layer → Path → Rotate Copies**。输入副本数后点 **Rotate**，文字仍可编辑。

- 拖中心手柄改变旋转中心。中心离原层越远，排列半径越大。按 **Return** 或 **Esc** 结束。
