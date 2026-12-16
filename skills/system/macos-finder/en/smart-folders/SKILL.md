---
name: macos-finder-smart-folders
title: "Save and revise a live Smart Folder"
description: "Keep a reusable search in the sidebar and distinguish its live results from stored originals."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["New Smart Folder", "Add To Sidebar", "Show Search Criteria"]
sources:
  - title: "Create or change a Smart Folder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/create-or-change-a-smart-folder-on-mac-mchlp2804/mac"
  - title: "Narrow your search results in Finder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/narrow-search-results-in-finder-mh15155/mac"
---

# Save and revise a live Smart Folder

Keep a reusable search in the sidebar and distinguish its live results from stored originals.

1. `File > New Smart Folder` (`⌥⌘N`) starts a saved search. For a folder-specific scope you can also open that folder, press `⌘F` and click its name under **Search**.

2. Enter a phrase or choose a search suggestion. Click **+** to add attributes such as Kind and Last opened date. Choose **Other** for the full list.

3. Use a relative time rule such as within the last seven days for a moving window. New matches appear and older ones fall out as time passes.

![Rules → Kind + Date · Save → .savedSearch · Add To Sidebar → Live results on demand](./assets/diagram.svg)

4. Click **Save**, enter a name and location, then select **Add To Sidebar** and save. The `.savedSearch` file holds the query, so storing it elsewhere leaves the search scope intact.

5. Open the Smart Folder and choose `Action (…) > Show Search Criteria` to revise the rules. Widen the window if the Action button is hidden, then save the changes.

6. Removing the sidebar shortcut or deleting the saved query leaves matched files in place. Trashing a result acts on the original. Use `⌥⌘P` to see its location.
