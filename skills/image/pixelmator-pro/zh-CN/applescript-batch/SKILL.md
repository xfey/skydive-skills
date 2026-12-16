---
name: pixelmator-pro-applescript-batch
title: "在脚本编辑器中批量调整图层"
description: "查阅应用词典，通过文稿循环对多个已打开文稿应用同一项样式修改。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["AppleScript", "脚本编辑器", "样式"]
sources:
  - title: "Automate tasks in Pixelmator Pro"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/pixelmator-pro-basics/automate-tasks-in-pixelmator-pro"
  - title: "Advanced automation and scripting with AppleScript"
    url: "https://support.pixelmator.com/faq-pixelmator-pro/advanced-workflows/advanced-automation-and-scripting-with-applescript"
---

# 在脚本编辑器中批量调整图层

1. 在“脚本编辑器”选“文件 > 打开词典”（⇧⌘O），选择 Pixelmator Pro。查看文稿、图层与样式。效果是图层的元素，样式与颜色调整是属性。

2. 只打开本批要处理的工作副本。脚本遍历所有已打开的文稿，更改各文稿首层的描边宽度。首层应已开启描边。

3. 选“文件 > 新建”（⌘N），输入以下 AppleScript。

```applescript
tell application "Pixelmator Pro"
    repeat with docRef in documents
        tell the styles of the first layer of docRef to set the stroke width to 5.0
    end repeat
end tell
```

4. 按 `⌘K` 编译，按 `⌘R` 运行。循环内引用具体文稿，即使窗口焦点变化也能定位到对应文稿。

5. 循环直接修改已打开的文稿，不执行导出和关闭命令。检查“样式 > 描边”后保存工作副本。脚本另存为 `.scpt` 即可复用。

![已打开文稿 / 各文稿首层 / 描边宽度 5](./assets/diagram.svg)
