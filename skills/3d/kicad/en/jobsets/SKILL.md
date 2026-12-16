---
name: kicad-jobsets
title: "Jobsets, destinations and repeatable output"
description: "Save manufacturing jobs once and select different subsets for folders or archives."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Project Manager", "Jobsets", ".kicad_jobset", "Destinations", "Generate All"]
sources:
  - title: "KiCad 9.0 · Project Manager · Jobsets"
    url: "https://docs.kicad.org/9.0/en/kicad/kicad.html#jobsets"
  - title: "KiCad 9.0 · Project Manager · Defining jobs"
    url: "https://docs.kicad.org/9.0/en/kicad/kicad.html#defining_jobs"
  - title: "KiCad 9.0 · Project Manager · Defining jobset destinations"
    url: "https://docs.kicad.org/9.0/en/kicad/kicad.html#jobset-destinations"
---

# Jobsets, destinations and repeatable output

In the KiCad 9 Project Manager choose **File → New Jobset File**. Save the `.kicad_jobset` beside the project to show it in the project tree.

- **Jobs** use the plus button to add each export or check. Configure layers, formats and filenames per job. Paths are relative to the destination root.

- **Destinations** select jobs independently. A folder keeps loose files. An archive packages a ZIP. New destinations initially include all jobs.

![Output jobs · Job subset · Destination](./assets/controls.svg)

- **Generate** runs one destination. **Generate All Destinations** runs the set. Open the run log on a failed destination to identify which job failed.

- **Save Jobset** retains these definitions. KiCad 8 requires individual output dialogs. A Gerber `.gbrjob` describes plotted layers and cannot run jobs.
