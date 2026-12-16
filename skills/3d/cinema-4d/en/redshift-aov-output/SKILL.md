---
name: cinema-4d-redshift-aov-output
title: "AOV Manager, Multi-Pass EXR and Direct Output"
description: "Choose Cinema 4D’s layered image pipeline or Redshift’s native per-AOV output and file options."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Redshift", "AOV Manager", "Multi-Pass", "Direct Output"]
sources:
  - title: "Redshift · Intro to AOVs"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Intro+to+AOVs.html"
  - title: "Redshift · AOV - Advanced"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/AOV+-+Advanced.html"
  - title: "Cinema 4D 2026 · Render Setting · Save"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DRENDERSETTINGS-RDATA_GROUP_SAVE.html"
  - title: "Redshift · EXR Topics"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/EXR+Topics.html"
---

# AOV Manager, Multi-Pass EXR and Direct Output

Choose Cinema 4D’s layered image pipeline or Redshift’s native per-AOV output and file options.

- Open **⌘B** (Windows **Ctrl+B**) and select **Redshift → AOV → Show AOV Manager**. Set Mode to Enabled. Add only the lighting and utility AOVs needed. Batch Only omits interactive output.

- For **Multi-Pass**, enable the global Cinema 4D Multi-Pass switch and the AOV’s Multi-Pass checkbox. In **Save → Multi-Pass Image** set the path, OpenEXR and Multi-Layer File for Picture Viewer and compositing.

![AOV Manager (Beauty + passes) · Multi-Pass (Picture Viewer) · Direct Output (Multi-Part EXR)](./assets/controls.svg)

- For native files enable **Direct Output** per AOV. Set the filename prefix, format, depth and compression. **Multi-Part EXR** combines compatible passes while retaining independent EXR parts.

- Both switches together write both sets of files. Choose a pass in **Redshift Render View** to inspect it. Use Direct Output for metadata-dependent Cryptomatte even when other passes use Multi-Pass.
