---
name: pixelmator-pro-repair-layer
title: "在独立图层修复斑点与移除对象"
description: "采样可见细节，在单独图层保存修复补丁，保留原图。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["修复", "采样所有图层", "移除对象"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中修复和克隆图像区域"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixc5f9d789e/5.0/mac/27"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
---

# 在独立图层修复斑点与移除对象

1. 选中源图层，按 `⇧⌘N` 在上方新建空层，再选“工具”中的“修复”（`R`）。

2. 在“修复”中勾选“采样所有图层”。可见层提供颜色、光照与纹理，当前空层接收补丁。

3. 采样前隐藏无关叠层。靠近瑕疵的可见文字或边框可能被带入补丁。

![标出瑕疵 / 参考周围 / 独立补丁](./assets/diagram.svg)

4. 将“画笔大小”设为略大于斑点并点按一次。对较长对象拖过其完整宽度，覆盖细小色边。

5. 强边界两侧分开处理。若“修复”总让接缝弯曲，用“克隆”（`O`，按住 ⌥ 点按取样）沿直线接续。

6. 切换补丁层可见性进行对比。在该层擦除失败的补丁，或加蒙版让原图局部重新显示。
