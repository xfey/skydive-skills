---
name: photoshop-conditional-batch-actions
title: "Conditional Actions and Batch output overrides"
description: "Branch on a document property, skip one outcome if needed and redirect recorded Save As commands with Batch."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Conditional Actions, Batch, Save As, naming]
sources:
  - title: "Add conditional actions in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/automate-tasks/automation-settings-and-presets/add-conditional-actions.html"
  - title: "Batch-process files in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/automate-tasks/process-a-batch-of-files/batch-process-files.html"
  - title: "Batch and droplet processing options in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/automate-tasks/process-a-batch-of-files/batch-and-droplet-processing-options.html"
---

# Conditional Actions and Batch output overrides

A conditional step tests the current document or layer during playback. Keep branch actions in the same set as the action that calls them.

1. In `Window > Actions` record the branch actions separately. For size-dependent output, record different `File > Automate > Fit Image` limits. Leave shared steps outside both branches.
2. Record the main action. Choose **Insert Conditional** from the panel menu. Under **If Current**, pick a test such as **Document Is Square**. Assign **Then Play Action** and **Else Play Action**. Only one can be **None**.
3. After the condition, record `File > Save As` with the desired format and compression. Stop recording. Both paths return to this common step.

![Document Is Square · Test shape, Square branch, Other branch](./assets/diagram.svg)

4. In `File > Automate > Batch` select the main action and source folder. Point **Destination > Folder** to a separate directory. Enable **Override Action “Save As” Commands**.
5. Under **File Naming** combine **Document Name**, a serial number and **extension**. Override replaces the recorded path and name, retains format settings and requires an actual **Save As** step.

![Batch route · Square, Other, Both](./assets/settings.svg)
