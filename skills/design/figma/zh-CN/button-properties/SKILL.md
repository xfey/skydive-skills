---
name: figma-button-properties
title: "按钮变体与文本、布尔、实例交换属性"
description: "用四个变体管理按钮尺寸和状态，在实例上直接改文案、显隐图标和切换首选图标。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [组件属性, 变体, 布尔属性, 实例交换, 文本属性, 设计系统]
sources:
  - title: "Explore component properties"
    url: "https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties"
  - title: "Create and use variants"
    url: "https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants"
  - title: "Edit objects on the canvas in bulk"
    url: "https://help.figma.com/hc/en-us/articles/21635177948567-Edit-objects-on-the-canvas-in-bulk"
  - title: "Figma高阶技能卡①丨90%设计师都忽略的组件四大属性！ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6158720.html"
---

# 按钮变体与文本、布尔、实例交换属性

尺寸和状态用变体管理。图标的显隐和替换都绑定在同一个嵌套实例上，四个变体就够用。

1. 将 **Add** 图标实例和 **Label** 文字层放入横向自动布局按钮，间距 **8**，宽度适应内容 **Hug contents**。用 **Cmd+D**（Windows **Ctrl+D**）复制到共四个画框。
2. S 和 M 两种尺寸分别高 **32** 和 **40**，每种各做常规、置灰两种填充。依次命名为 `Button/S/Default`、`Button/S/Disabled`、`Button/M/Default`、`Button/M/Disabled`。
3. 分别选中每个画框按 **Option+Cmd+K**（Windows **Ctrl+Alt+K**）创建主组件。也可按 **Cmd+K**（Windows **Ctrl+K**）在快捷操作搜 `Create component`。全选四个主组件，点 `Combine as variants` 合并为变体。在 `Properties` 中把斜杠拆出的两个属性改名为 **Size** 和 **State**。

![尺寸和状态组成四个唯一组合，左上角为默认变体](./assets/matrix.svg)

4. 选组件集，点 `Properties > +`。依次创建文本 **Text** 属性 **Label**（Add）、布尔 **Boolean** 属性 **Show icon**（true）和实例交换 **Instance swap** 属性 **Icon**（Add）。在 `Preferred instances` 中加入 Add 和 Check，每次点 `Create property` 确认。
5. 选中一个变体的文字层，按 **Q** 联动编辑匹配层。悬停在 `Text` 文本框上，选 `Apply variable/property > Label`，再按 **Q** 退出。
6. 选中嵌套图标，按 **Q**。用 `Appearance > Apply variable/property > Show icon` 绑定显隐，再用右栏顶部的 `Apply instance swap property > Icon` 绑定替换。按 **Q** 退出。从 `Assets` 拖出实例，关掉 **Show icon**，图标间距随之收起。

![三个实例属性分别控制文字、图标显隐和图标替换](./assets/bindings.svg)
