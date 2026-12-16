---
name: macos-finder-stationery-pad
title: "Locked documents and Stationery Pad templates"
description: "Protect a master from casual edits or make Finder create a working copy on each open."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Locked", "Stationery Pad", "General"]
sources:
  - title: "Lock a document · Apple Support"
    url: "https://support.apple.com/guide/mac-help/lock-a-document-on-mac-mchlp1342/mac"
  - title: "Get file, folder, and disk information · Apple Support"
    url: "https://support.apple.com/guide/mac-help/get-file-folder-and-disk-information-on-mac-mchlp1774/mac"
---

# Locked documents and Stationery Pad templates

Protect a master from casual edits or make Finder create a working copy on each open.

1. Select a closed document in Finder and open `File > Get Info > General` (`⌘I`). Look for the document checkboxes below the dates.

2. **Locked** guards against accidental changes. An app may offer to unlock or duplicate the document when you edit it. Clear Locked in Get Info to work on the original.

3. Moving a locked document to Trash produces a warning. Emptying Trash still deletes it. For access restrictions use **Sharing & Permissions**.

![Normal → Open original · Locked → Editing requires a decision · Stationery Pad → Open a new copy](./assets/diagram.svg)

4. For automatic copies, enable **Stationery Pad** on a supported document. Close Get Info and double-click the original in Finder. A new copy opens for editing.

5. The copy normally appears beside its source, so the folder needs to be writable. Rename the copy before editing. Reopening the master through Finder creates another copy.

6. An app’s **Open Recent** can bypass Finder’s copy behavior. To revise the master, clear Stationery Pad, edit and close it, then re-enable the checkbox.
