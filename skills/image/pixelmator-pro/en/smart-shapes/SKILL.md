---
name: pixelmator-pro-smart-shapes
title: "Smart shape handles and Make Editable"
description: "Change parametric geometry before switching to anchor-level editing and path division."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Smart shapes", "Make Editable", "Divide Path"]
sources:
  - title: "Draw vector shapes and graphics in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixe136a0db0/mac"
  - title: "Edit vector paths in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix96f612bcc/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Smart shape handles and Make Editable

1. Choose `Insert > Shape` or use `U` and cycle tools with `⇧U`. ⌘-click the shape in the canvas to expose its smart handles.

2. Drag a rounded rectangle’s white corner inward for a larger radius. ⌘-drag one corner to change only that radius.

3. On a polygon drag the white handle along its guide to change the side count. On a star the outer green handle controls point count and the inner one controls point width.

![Corner radius / Star points / Editable anchors](./assets/diagram.svg)

4. Keep a duplicate for further parameter changes. Press Return or Control-click the shape and choose **Make Editable** for path editing.

5. Double-click a segment to add an anchor. ⇧-click points to extend the selection, drag to reshape or press Delete to remove them.

6. Control-click a selected anchor and choose **Divide Path** to open it. Select several anchors to split into pieces. **Close** connects endpoints with a straight line. Esc exits editing.
