---
name: premiere-pro-pancake-timelines
title: "堆叠时间轴：双序列停靠与剪辑转移"
description: "上下停靠两条时间轴，选择传递独立剪辑或嵌套序列。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["堆叠时间轴", "停靠", "序列", "嵌套"]
sources:
  - title: "在 Premiere 中停靠、分组和取消停靠面板"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/tour-the-workspace/dock-group-undock-panels.html"
  - title: "在 Premiere 中复制并粘贴片段"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-sequence/copy-and-paste-clips.html"
  - title: "在 Premiere 中嵌套序列"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/edit-nested-sequences/nest-a-sequence-in-another-sequence.html"
---

# 堆叠时间轴：双序列停靠与剪辑转移

上下两组时间轴可分别保存播放头位置、缩放比例与轨道设置。

1. 按 **Shift+1** 在**项目**打开两条序列。将一个序列标签拖到时间轴面板上边缘，在水平停靠区松手。

2. 拖到中央会重新合并标签。拖分隔条调整高度。设置目标播放头或定位轨道前，先点入目标时间轴。

3. 在上方序列按住 **Shift** 多选剪辑，按 **Cmd+C**（Windows **Ctrl+C**）复制，点下方序列，按 **Cmd+V**（Windows **Ctrl+V**）粘贴。

![转移序列的两种方式](./assets/controls.svg)

4. 用**编辑 > 粘贴插入**顺延后续素材。也可直接跨面板拖动所选剪辑，按 **S** 切换吸附。

5. 要转移序列本身，开启时间轴的**将序列作为嵌套或个别剪辑插入和覆盖**，拖入序列项目项。关闭此开关则展开为内部剪辑。
