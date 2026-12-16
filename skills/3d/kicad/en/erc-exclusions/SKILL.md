---
name: kicad-erc-exclusions
title: "ERC markers, pin conflicts and exclusions"
description: "Trace violations to connection points and choose between a local exception and a project rule change."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Electrical Rules Checker", "ERC", "Pin Conflicts Map", "Exclusions"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Electrical rules checking"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#erc"
  - title: "KiCad 9.0 · Schematic Editor · ERC Configuration"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#erc-configuration"
  - title: "KiCad 9.0 · Schematic Editor · ERC violation severity and pin conflicts map"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#erc_violation_severity_and_pin_conflicts_map"
---

# ERC markers, pin conflicts and exclusions

In the Schematic Editor choose **Inspect → Electrical Rules Checker → Run ERC**. Expand a result to see the conflicting objects.

- **Select a marker** to locate the pin, wire or label. For apparent connections inspect the endpoints on the connection grid and highlight the net.

- **Pin Conflicts Map** in **Schematic Setup** controls pairs of electrical types. Correct an incorrectly typed pin at its source before changing an entire row of checks.

![Conflict · Pin type pair · One exclusion](./assets/controls.svg)

- **Exclude this violation** on the result’s context menu records one exception. Show exclusions to inspect or remove it. Deleting a marker alone lets it return on rerun.

- **Violation Severity** changes a check across the project. After rerunning, save an ERC report to preserve the current findings.
