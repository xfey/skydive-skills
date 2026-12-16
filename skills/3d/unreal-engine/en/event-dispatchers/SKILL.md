---
name: unreal-engine-event-dispatchers
title: "Event Dispatcher binding and listener lifetime"
description: "Broadcast state changes from one object to its currently subscribed listeners."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Event Dispatcher", "Bind Event", "Unbind Event"]
sources:
  - title: "Epic Games · Event Dispatchers in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/event-dispatchers-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Blueprint Interface in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprint-interface-in-unreal-engine?application_version=5.6"
---

# Event Dispatcher binding and listener lifetime

**My Blueprint → Event Dispatchers → +**

Broadcast state changes from one object to its currently subscribed listeners.

- Name the dispatcher. In Details add typed Inputs or use **Copy Signature From** to reuse a compatible signature. Compile the owner.

- In a listener drag from a reference to the publishing instance → **Bind Event to** the dispatcher. Target identifies the specific publisher.

- Drag from the red Event pin → **Add Custom Event** to match parameters. **Assign** creates the binding and event together.

![Publisher / One call · Bindings / Many events · Unbind / End listener](./assets/controls.svg)

- In the publisher use **Call** with payload pins connected. Bound handlers run when called. Listeners bound later do not receive previous calls.

- Use **Unbind Event** with the same handler before switching publishers. **Unbind All Events** can disconnect unrelated listeners on that target.
