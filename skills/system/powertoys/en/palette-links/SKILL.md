---
name: powertoys-palette-links
title: "Parameterize bookmarks and copy Command Palette links"
description: "Name a destination, supply values inline and manage recurring link permissions."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Command Palette", "Bookmarks", "Command links"]
sources:
  - title: "Command Palette · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/command-palette/overview"
  - title: "Command Palette settings · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/command-palette/settings"
---

# Parameterize bookmarks and copy Command Palette links

Name a destination, supply values inline and manage recurring link permissions.

1. Open Command Palette with **Win+Alt+Space** and select **Bookmarks**. Create a named entry for a file, folder, URL or shell command.

2. Put a placeholder such as `{query}` in a URL’s search parameter. Run the bookmark by name and fill the inline prompt.

3. To invoke an existing top-level command elsewhere, right-click it and choose **Copy command link**. The link uses the `x-cmdpal` scheme.

![Bookmark — {query} → Command link — x-cmdpal → Permission — Run once](./assets/diagram.svg)

4. Choose **Run once** for a single request. **Always allow** persists for that command link regardless of which app opens it.

5. In **Settings > General > Always allowed command links**, use **Revoke** for one entry. Turning off **Enable external command links** blocks external commands.
