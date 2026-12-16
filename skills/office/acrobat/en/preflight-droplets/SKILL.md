---
name: acrobat-preflight-droplets
title: "Preflight droplets and success or error folders"
description: "Bind a profile to a droplet and route files and reports according to inspection results."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Preflight", "Create Droplet", "Reports"]
sources:
  - title: "Automating document analysis with droplets or preflight actions (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/automating-document-analysis-droplets-or.html"
  - title: "Preflight profiles (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/preflight-profiles-acrobat-pro.html"
---

# Preflight droplets and success or error folders

Bind a profile to a droplet and route files and reports according to inspection results.

1. Choose `All tools > Use print production > Preflight` and **Options > Create Droplet**. Choose the profile in **Droplet Setup**. A droplet processes the PDFs dragged onto its icon.

2. Enable **Run Preflight Profile Without Applying Fixups** for inspection only. Otherwise corrections in the selected profile may change matching objects. Select copy, move or alias behavior for the resulting files.

![Drop PDFs → One profile · Pass → Success folder · Fail → Error folder + report](./assets/preflight-droplets.svg)

3. Assign separate success and error folders and enable report creation where needed. Copy keeps originals in place. Move changes their location. Save the droplet and drop a group of PDFs onto it.

4. Use **Options > Edit Droplet** to change routing or replace the profile. A success means the selected rules passed. Omitting an image-resolution check leaves resolution outside that decision.
