---
name: unity-ui-builder-styles
title: "UI Builder hierarchy, UXML and reusable USS classes"
description: "Separate document structure from shared styling and diagnose why a selector loses to inline values."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["UI Toolkit", "UI Builder", "UXML", "USS"]
sources:
  - title: "Unity 6 · Get started with UI Builder"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/UIB-getting-started.html"
  - title: "Unity 6 · Style UI with UI Builder"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/UIB-styling-ui-using-uss-selectors.html"
---

# UI Builder hierarchy, UXML and reusable USS classes

**Window → UI Toolkit → UI Builder**

Separate document structure from shared styling and diagnose why a selector loses to inline values.

- Create a new document and save it as **UXML**. Drag a VisualElement from Library into Hierarchy, then nest controls below it.

- Choose an element name in Inspector for a unique **#name** selector. A **.class** selector can match many elements.

- In **StyleSheets → +** create or attach a USS file. Add a selector such as **.toolbar** and drag it onto matching elements.

![UXML Element tree · USS Class rules · UI Document Panel binding](./assets/controls.svg)

- Select the selector itself before changing background, spacing or typography to share the edit. Editing an element directly creates inline styles.

- If one element ignores the class, right-click its inline property and choose **Unset**. Check more specific selectors before changing stylesheet order.

- Save the document. For runtime display assign it to **UI Document → Source Asset** with a **Panel Settings** asset. Preview mode tests control states in Builder.
