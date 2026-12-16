---
name: unreal-engine-outliner-groups
title: "Outliner folders, attachment and locked groups"
description: "Separate organizational folders from parenting and shared editing pivots."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Outliner", "Group", "Allow Group Selection"]
sources:
  - title: "Epic Games · Outliner in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/outliner-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Grouping Actors in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/grouping-actors-in-unreal-engine?application_version=5.6"
---

# Outliner folders, attachment and locked groups

**Window → Outliner → select actors → right-click → Move To**

Separate organizational folders from parenting and shared editing pivots.

- Choose an existing folder or create one with the folder button. Moving rows into a folder leaves transforms independent.

- Drop an actor onto another actor's row to attach it. Moving the parent now moves the child. Use **Detach** to remove that relationship.

- Select actors in the same level and press **⌘G (Ctrl+G)** to group. A locked group transforms around one pivot. Regroup can replace existing groups.

![Folder / Organize · Group / Shared pivot · Attach / Inherit motion](./assets/controls.svg)

- Right-click → **Groups → Unlock** to adjust individual members, then Lock. **Ungroup**, ⇧G (Shift+G), dissolves the selected locked group.

- **Settings → Allow Group Selection**, ⇧⌘G (Ctrl+Shift+G), temporarily bypasses group selection without deleting group membership.
