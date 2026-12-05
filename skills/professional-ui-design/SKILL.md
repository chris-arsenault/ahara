---
name: professional-ui-design
description: Design or review application interfaces for clear workflows, stable layout, and useful information density. Use when deciding where actions and information belong, arranging navigation rails and work areas, designing menus and contextual controls, or resolving jumps, wasted space, and repeated labels.
---

# Professional UI design

Start with what people come to do. Walk the real task from entry through completion and note where they look, what they have selected, what changes, and how they know it worked. Use the product's vocabulary and established controls. Resolve the workflow and the homes for its actions before adjusting the visual treatment.

## Give each thing a clear home

Assign each region a responsibility. Place related information, actions, and options together even when they are implemented by different systems. Ask where a person would look for a command before seeing the interface. If their likeliest answers span a toolbar, a footer, and a generic menu, choose one primary home.

| Surface | What belongs there |
| --- | --- |
| Header | Current workspace or document identity, top-level switching, and application-wide or document-wide actions. Give account controls one recognizable entry. |
| Navigation rail | Where to go and what to work on. Use the left rail for destinations, collections, and hierarchy when users need them in view. Within a narrower scope, use the same rail position for the relevant local navigation and keep the way back clear. |
| Main work area | The content people read, edit, compare, or monitor. Put useful state and direct interactions on the content they describe. |
| Toolbar | Frequent commands and modes for its work area. Keep related view controls together. Tie the toolbar's actions to the area it serves. |
| Inspector or right rail | Properties, relationships, and actions of the current selection when they benefit from persistent access. Use an anchored popover or inline detail for brief, occasional inspection. Give long-form content enough room to read or edit. |
| Footer or status bar | Compact, persistent feedback about work in progress, saves, warnings, or the current view. Keep task commands with the work they control. |

Use the regions the product needs. A tool can have both rails when navigation and inspection are used together. At narrower widths, preserve their purpose through a drawer, a sheet, or a single active panel while protecting the main task.

Give a command one primary home. A row action, context menu, or shortcut can offer a second route when it saves a trip. Keep the label, target, and effect consistent across routes. Put an action's options beside that action. Put the options for a feature with its enable control. Use tabs for substantial peer tasks that someone would intentionally switch between. Keep parts of a single task together in one panel.

## Keep things from jumping around the screen

- Opening an inspector, dialog, menu, or notification should leave unrelated toolbars, footers, rails, and gutters in place. Give the surface a defined dock slot, place it above or below existing chrome, or overlay it within the affected region. Check which container actually owns sizing and scrolling.
- Keep related controls in the same region and at the same anchor as their contents change. Selection, mode, loading, and error states should keep the action people are using in reach. Put transient badges and messages in an existing status slot or overlay so they do not reflow the content.
- Preserve the user's place when they select, edit, filter, or switch between related views. Keep the shell mounted through data updates. Preserve focus, expansion, and scroll where the same content remains. If selection changes the target of a command, update the target without moving the viewport. An explicit navigation or jump command may move to its named destination.
- Keep popups anchored to the invoking control or target. Fit them within the usable viewport and above adjacent panels. With too little room for a side-opening submenu, show its contents in the same footprint with a Back affordance. On dismissal, return the user to the invoking control or work area.

## Make good use of vertical space

- Judge a populated screen at the shortest supported viewport used for real work. Check how many useful rows, fields, or lines of content are visible before scrolling. Keep the primary controls and enough of the work visible together.
- Reduce repeated headers, card wrappers, stacked toolbars, and decorative padding before reducing readable type or usable targets. Put a checkbox beside its label and a compact action alongside its row or field. Combine short related fields when they fit. Avoid a full centered line for a lone icon, checkbox, or radio.
- Set outer insets, control padding, and between-group gaps deliberately. Use smaller gaps within a group and larger gaps between groups. Align control edges, baselines, and dividers to consistent insets, including beside scrollbars. Use layout gaps for siblings so nested margins do not accumulate. In a fixed-size surface, derive its footprint from text and control heights, gaps, insets, and the scroll gutter.
- Give long content a bounded region that scrolls or wraps without resizing the surrounding shell. Keep important controls available while the content scrolls. Favor compact rows for scanning many items and comfortable typography for sustained reading. Check touch targets and realistic long labels at the actual width.

## Preserve the user's workflow

- Organize choices by the decisions users make. Present coupled settings as one meaningful choice when they serve the same intent. Keep related parameters together and reveal advanced options at the decision they affect. Group by the work even if data comes from several record types or backend services.
- Guide the user through dependent decisions. Keep exploratory work and review in place so the user can inspect, revise, and compare without switching screens. When a person selects a visible object as the first step, let them complete the action on the work surface where possible. Search can be an alternate way to find a target.
- Keep a temporary selection easy to replace or clear. Turn it into a named or saved object only through a distinct action. Make the scope of operations visible at the point of use and give similar operations the same way to choose scope.
- Label commands for the effect, destination, or output that users will get. After an action, report what changed, what failed, or what remains to do. When an operation can be repeated, distinguish the result and its next action from the initial submission state.

## Design menus for the target and the task

- Keep primary tasks visible. Use named menus for related commands and overflow for secondary commands that belong to the surface it opens from. A panel's overflow stays about that panel. A menu for an item acts on that item or its selected set. An empty work area offers actions on the area itself.
- Put common actions on the first level and group occasional variants by purpose. Within a familiar menu, keep the ordering stable as state changes. Keep a familiar command visible and disabled when it is temporarily unavailable for an otherwise relevant target. Commands unique to another kind of target belong in that target's menu. Properties and settings can omit fields that have no meaning in the current context.
- Preserve a multi-selection when the menu is invoked on one of its members. Resolve actions on a different target explicitly so users can tell what will change. Where a contextual action starts a second step, show the active mode and offer a clear way to cancel it.
- Give an open menu keyboard ownership. Closing it should leave the work and selection intact. Match hit regions to visible controls. Where a pointer gesture can invoke a menu, drag, or pan, make those outcomes exclusive. A completed or cancelled drag should not open a click menu on release. Keep important actions reachable by keyboard and through a visible control on touch.
- For a gesture menu, put shared commands in consistent positions and let target-specific items vary. Keep common sequences shallow. End the gesture when the chosen command is complete.

## Use icons, labels, and detail at the right level

- Use a familiar icon alone when its meaning and target are clear. Give it an accessible name and a discoverable tooltip. Use visible words when people need to learn the action, distinguish similar commands, or understand a consequential result. Pair an icon with text when the icon adds information, such as state or severity. Remove redundant captions and repeated status labels in the same view.
- Put information people must scan or act on where it is visible. Use position, recognizable glyphs, and semantic color for compact state, with a text equivalent. Use a shared tooltip for brief supporting detail such as a precise value, shortcut, or action explanation. Use a popover for a choice and a panel or dialog for detail that needs sustained reading or interaction. Keep essential information available without hover.
- Put a badge or marker in the item's own chrome. Keep it from changing the layout of the content it describes. Give editable state an identifiable control near the current value. Remove decorative controls and status messages that imply a choice or action the product does not offer.

## Review the result in use

Check placement, movement, and density with real content and the relevant panels open. Select different items, run a command, open and dismiss a menu, and trigger feedback while scrolled into the work. Verify the actual target, action result, layout stability, focus, and scroll position. At a narrow width, exercise the submenu or panel with pointer or touch input as well as checking its bounds. Ask whether someone who knows where one operation lives can predict where its neighboring operations will be.
