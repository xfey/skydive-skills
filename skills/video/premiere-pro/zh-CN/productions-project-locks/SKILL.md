---
name: premiere-pro-productions-project-locks
title: "制作项目：项目锁定、刷新与源引用"
description: "控制多个项目文件的读写权限，定位跨项目引用的源剪辑。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["制作项目", "项目锁定", "共享存储", "源剪辑"]
sources:
  - title: "在 Premiere 中创建制作项目"
    url: "https://helpx.adobe.com/cn/premiere/desktop/collaborate-with-others/collaborate-using-productions/create-a-production.html"
  - title: "在 Production 中更改项目锁定状态"
    url: "https://helpx.adobe.com/cn/premiere/desktop/collaborate-with-others/collaborate-using-productions/change-project-lock-status-in-production.html"
  - title: "在 Premiere 中查找和编辑源片段"
    url: "https://helpx.adobe.com/cn/premiere/desktop/collaborate-with-others/collaborate-using-productions/find-and-edit-source-clips-in-a-production.html"
---

# 制作项目：项目锁定、刷新与源引用

制作项目包含多个独立项目文件。写锁以项目为单位，不同项目可同时编辑。

1. 在共享存储上执行**文件 > 新建 > 制作项目**，已有文件夹用**文件 > 打开制作项目**。制作项目面板中绿色铅笔表示可写。

2. 按住 **Cmd**（Windows **Ctrl**）双击项目以只读方式打开。红锁表示其他用户正在编辑。只读项目仍可提供源剪辑。

3. 按 **Cmd+S**（Windows **Ctrl+S**）保存。右键项目选**只读**释放写权限。项目可用时选**读/写**。

![项目状态与编辑权限](./assets/controls.svg)

4. 右键只读项目选**刷新**查看已保存的更改。**文件 > 刷新所有项目**更新整个制作项目视图。

5. 右键时间轴剪辑选**在项目中显示**定位源项目。以读写方式打开源项目，按 **Shift+5** 在**效果控件**修改源效果。
