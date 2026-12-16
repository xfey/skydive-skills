---
name: unity-search-providers
title: "Search providers, filters and saved queries"
description: "Scope a query to loaded scenes, project assets or Editor menu commands and reuse the expression."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Search All", "Hierarchy", "Project", "Queries"]
sources:
  - title: "Unity 6 · Launch and use the Search window"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/search-window-reference.html"
  - title: "Unity 6 · Search GameObjects with the Hierarchy search provider"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/search-scene.html"
---

# Search providers, filters and saved queries

**Edit → Search → Search All** · **⌘K** (Ctrl+K)

Scope a query to loaded scenes, project assets or Editor menu commands and reuse the expression.

- Open Search from any dock. Type a provider token first to restrict the result set.

- Use `h: t:Camera` for GameObjects with a Camera in open scenes. Add `path:Rig` to match part of their hierarchy path.

- Use `p: t:Material` for project materials. Append a name fragment to narrow the set before opening a result.

![h: t:Camera Scene objects · p: t:Material Project assets · m: Profiler Menu commands](./assets/controls.svg)

- Use `m: Profiler` to find menu commands. Read the full path before pressing **Return** (Enter), which runs the default action.

- Right-click a result for alternate actions. Scene **Select** updates the Hierarchy, then **F** over Scene frames the object.

- Use the save icon in the query field and reopen through **Saved Searches**. The query runs again as assets change.
