---
name: unreal-engine-blueprint-debug
title: "Blueprint breakpoints, watches and execution traces"
description: "Pause on an executable node and inspect values for the correct live instance."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Breakpoint", "Blueprint Debugger", "Watch Values"]
sources:
  - title: "Epic Games · Blueprint Debugger in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprint-debugger-in-unreal-engine?application_version=5.6"
---

# Blueprint breakpoints, watches and execution traces

**Tools → Blueprint Debugger → Play In Editor**

Pause on an executable node and inspect values for the correct live instance.

- Open the Blueprint and choose the running instance in the toolbar's **Debug Object** picker. Copies of one class have separate state.

- Select an executable node and press **F9** or right-click → **Add Breakpoint**. A solid red marker pauses before the node executes.

- Right-click a data pin → **Watch this value**. Hover pins while paused. A pin whose node has yet to run may have no current value.

![Break / Before node · Watch / Pin value · Stack / Callers](./assets/controls.svg)

- Use **Step Into** to enter a function, **Step Over** to run its call and **Step Out** to return. Resume continues until another break.

- **Call Stack** shows nested callers. **Execution Trace** lists recently executed nodes, newest first. Disable a breakpoint to preserve its location across tests.
