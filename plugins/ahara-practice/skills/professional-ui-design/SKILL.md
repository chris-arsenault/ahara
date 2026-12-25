---
name: professional-ui-design
description: Design or review the structure and behavior of application interfaces that people work in, such as editors, dashboards, admin consoles, map and canvas tools, and catalogs. Use when deciding where commands, navigation, and information belong; arranging rails, toolbars, inspectors, and footers; designing menus, context menus, selection, and controls; choosing between icons and words; fixing layout shift, wasted vertical space, or repeated labels; or walking a workflow end to end. Not for brand, palette, or visual style direction.
---

# Professional UI design

A professional tool is judged by whether someone doing real work can predict where things are, keep their place, and see the work. The principles below are defaults for that. Each one gives the rule, the checks that apply it, and the failure it prevents. Apply them through the product's design system and the conventions of its category: users of a PDF editor, a map editor, or an IDE arrive expecting that category's layout.

## Method

1. **Start from the task.** Name who is working, what they came to do, what they have open or selected, what changes, how they know it worked, and how they return to it later.
2. **Use realistic content.** Judge layouts with a populated document, long names, many rows, and the shortest viewport people really work at. Empty demo states hide most of the failures below.
3. **Fix the problem at its layer.** A wayfinding or ownership problem survives a restyle. A workflow redesign has to change how the task is done; reordering the same fields across more pages changes nothing. A request for visual polish does not license a workflow redesign.
4. **Treat a complaint as a symptom.** When one control is misplaced or one panel jumps, find the shared cause and check every other surface that uses it.

## 1. Give every thing one home

Each region has a responsibility, and every operation lives in the region a user would look in first.

| Region | Owns |
| --- | --- |
| Header | Identity of the current workspace or document, switching between them, document lifecycle (new, open, export), and one account entry. |
| Left rail | Where to go and what to work on: destinations, collections, hierarchy. |
| Main area | The work itself, with state and direct manipulation on the content they describe. |
| Toolbar | Frequent tools and modes for the area it sits on. Related view controls stay together, such as page number, zoom, and fit. |
| Right rail or inspector | Properties, relationships, and actions of the current selection. |
| Footer or status bar | Persistent, compact feedback: save state, progress, warnings, cursor or view position. |

- Group by what the user is doing, not by which module implements it. Controls that serve one task sit together even when their handlers live in different code.
- Give each operation one primary home. A context menu, row action, or shortcut can be a second route when it saves a trip; it keeps the same label, target, and effect.
- Put an action's options beside the action: export settings after choosing the format, a feature's parameters with its enable switch. A setting in a root or global menu implies global scope, so do not put a per-export option there.
- A panel's own actions stay in the panel. A panel's overflow menu acts on that panel, not on the canvas behind it.
- Use tabs for substantial peer tasks that someone switches between on purpose. Fold a tab holding one or two controls into the section it serves.

**Failure:** the same operation appears in a toolbar, a footer, and a generic Tools menu, and none of them is where the user looked first.

## 2. Match navigation to the current scope

- Outside a work item, the left rail shows the directory and the ways in. Inside one, the same rail position shows that item's sections, objects, or local navigation, with an explicit way back out. Showing both inventories at once spends the rail on the wrong scope.
- Use both rails when navigation and inspection are needed together. Use the right rail for persistent selection context; for occasional inspection in a reading surface, an anchored popover or inline detail keeps the work wider.
- A command palette supplements visible navigation. Rank live and relevant targets above rarely used commands so noise cannot bury the thing the user came for.
- On narrow screens, decide which jobs people actually do there and lead with those. Keep occasional essential actions reachable through a drawer, sheet, or page.

**Failure:** inside a document, the rail still lists every other document while the document's own outline is two clicks away.

## 3. Keep things from jumping around

- Opening an inspector, dialog, menu, toast, or composer leaves unrelated toolbars, rails, footers, and gutters where they were. Give the surface a reserved slot or overlay it within the region it affects. Find the container that actually owns sizing before fixing it with margins.
- Controls keep their position and anchor as their contents change with selection, mode, loading, or error. A contextual toolbar swaps its contents in place rather than moving.
- Preserve the user's place. Selecting, editing, filtering, and data refresh keep scroll position, focus, and expansion state. Selecting something changes the target of the next command, not the viewport. Only an explicit jump or navigation moves the view to its destination.
- Apply changes where the user is working. Changing a filter or a control does not reload unrelated content. During loading, keep the existing content and mark what is pending instead of blanking the area.
- Badges, counts, and indicators sit in the item's chrome so they never reflow the content they describe.
- Anchor popups to their invoking control or target, keep them inside the viewport and above adjacent panels, and return focus to the invoker when they close.

**Failure:** opening the comments panel shrinks the toolbar; clicking a paragraph to comment on it scrolls the document.

## 4. Spend vertical space on the work

- Count how many useful rows, lines, or fields are visible on a populated screen at a normal window height. If a layer list shows five rows on a large display, the chrome is too heavy.
- Remove repeated headers, nested card wrappers, stacked toolbars, and decorative padding before shrinking readable text or hit targets.
- Put a checkbox beside its label and an action at the end of the row it acts on. Put short related fields on one row when they fit. A lone checkbox, radio, or icon button never gets a full-width centered row.
- Use a spacing scale: an outer inset, a small gap within a group, a larger gap between groups. Space siblings with layout gaps so nested margins do not compound. Align edges, baselines, and dividers, including beside scrollbars. Derive a fixed-size surface from its content, control heights, gaps, insets, and scroll gutter.
- The region that overflows owns its scroll. Long content gets a bounded, scrolling or wrapping area; it never widens or pushes the shell. Headers and controls stay reachable while the content scrolls.
- Set density by the task. Scanning many items calls for compact rows with detail on hover or selection. Sustained reading keeps comfortable type and spacing and loses redundant chrome instead. Secondary features such as quick capture or configuration stay small next to the primary surface.

**Failure:** a page of generous cards where a table would show three times as many items, or an occasional browser panel that takes most of the work area.

## 5. Say each thing once, at the right level of detail

- Use a familiar icon alone in a compact toolbar when its meaning is clear, with an accessible name and a tooltip. Use visible words for ambiguous, unfamiliar, consequential, or primary actions. Pair icon and text when the icon adds information, such as severity or category. Keep a glyph's meaning, size, and stroke consistent everywhere.
- Remove duplication: a heading that repeats the tab name, a caption that restates a status glyph, an inspector field that copies text already editable on the canvas, a message that repeats what the control already shows.
- Layer information by how often it is needed:
  - **On the item:** state a user scans for or acts on, using position, glyph, and semantic color, with a text equivalent.
  - **Tooltip:** brief detail such as an exact value, timestamp, path, or shortcut. Use the product's shared tooltip component, not native `title` text.
  - **Popover:** a small choice, such as changing a status by clicking its glyph.
  - **Panel or dialog:** content that needs reading, editing, or related records.
  Essential information never depends on hover alone; keep it reachable by focus and touch.
- Show state where it occurs. Put map or canvas conditions on the map or canvas, use consistent units and scales for values people compare, and keep diagnostic panels from covering the primary surface.
- Remove controls and messages that imply a choice the product does not offer, such as a mode selector with one mode.
- If the product has a dedicated help area, teaching copy goes there and tooltips stay brief.

**Failure:** a status shown as a glyph, a label beside it, and a heading above it, while the exact timestamp is nowhere.

## 6. Select, then act, on the work surface

- Spatial work follows **choose a selection tool, select, then inspect or act**. Click, lasso, and polygon are tool choices in a toolbar, not separate workflows.
- A selection is temporary. Replacing or clearing it is one action. Saving it as a named object is a separate, explicit action.
- Actions on the selection appear near it: an anchored contextual toolbar, the inspector, and the context menu. A central action, such as refining a selection, also gets a visible entry point.
- A command that needs a second target continues on the surface. Start it from the selected object, take the next click as the target, show that a picking mode is active, cancel with Escape, and offer search as an alternate route to off-screen targets.
- Operations on a subset use one consistent scope control everywhere, such as All, Current, Selected, Range, and show the scope at the point of use.

**Failure:** refining a selection requires saving it as a named region in another panel first.

## 7. Build menus around the target

**Contents**

- A context menu is about what is under the pointer: blank area, object, connector, or selected set. Each target kind has its own inventory.
- Right-clicking an unselected object selects and targets it. Right-clicking a member of a multi-selection targets the whole set. Right-clicking blank space opens the area menu even while something is selected.
- Frequent actions sit at the first level. Occasional variants go in a short, named submenu such as Align or Distribute. One level of submenus is usually enough.
- Within one target kind, keep the same entries in the same order. Disable a command that is temporarily unavailable instead of hiding it, so muscle memory holds. An inspector is different: it omits fields that do not apply.
- The same command keeps its label, effect, and availability across a row menu, a card menu, and an explicit menu button.
- Main menus group lifecycle commands, and commands that need more input before acting say so with an ellipsis.

**Interaction**

- One gesture produces one outcome. Where a quick right-click opens a menu and a right-drag pans or opens a radial menu, decide on release: a quick click opens the menu, a completed or cancelled drag opens nothing.
- Suppress the native browser menu only inside the custom surface.
- An open menu owns the keyboard: arrows and Tab never reach the canvas, Escape closes the top layer and keeps the selection, and focus returns to where it was.
- Hit regions match what is drawn.
- When a side-opening submenu has no room, replace the parent's contents with the submenu and a Back item.
- Important actions have a keyboard path and a visible control for touch.

**Radial menus** suit frequent directional commands learned by feel. Keep cross-context entries, such as mode switching and More, in fixed positions on every target; let the other slots vary by target. A disabled slot keeps its position. Limit depth to two rings, make sure opening a submenu cannot immediately trigger Back, and complete the command when the gesture ends.

**Failure:** the menu reorders when one more object is selected, or a right-drag pans and then opens a menu on release.

## 8. Fit the control to the value

- Show a few important mutually exclusive choices directly. Use a picker for longer sets and add search for large ones.
- Use a slider or knob for continuous adjustment and typed entry or visible steppers when the exact value matters. Give numeric controls units, limits, and sensible increments. Choose a response curve that fits the parameter, and offer a fine-adjust modifier and a reset gesture where users make repeated adjustments.
- Editing works the way people type. A field can be cleared, its first character replaced, a minus sign or decimal point typed first, and text pasted, without the control rejecting the intermediate state. Validate at commit, keep rejected input for correction, and state the allowed range beside the field.
- One deliberate edit is one undo step, even when the value previews continuously.
- Show where a value comes from. Distinguish inherited defaults from overrides and offer a way back to the inherited value. Show mixed values in a multi-selection as mixed.
- In shared editing, refresh untouched fields when others change them and never overwrite an active draft. Leaving an untouched field never saves its stale value.

**Failure:** a numeric field that snaps back when the user deletes its contents to type a new number.

## 9. Present decisions in the user's terms

- Organize settings by the decisions users make, in their vocabulary, not by schema, record type, or backend service. Ask for the intent, such as "jagged coast, high sea level", and compose the underlying parameters behind it. Put advanced parameters beside the decision they refine.
- Present coupled settings as one choice when they serve one intent. Keep them separate when tasks, effects, or audiences differ.
- Sequence dependent decisions in the order they are made, and let users revisit earlier steps without losing later work. Keep exploratory work, such as review and comparison, in place rather than in a wizard.
- Derive starting values from the work when there is evidence to do so, and show the effective value. Preview when judging a choice needs it. Apply reversible in-place edits directly; keep an explicit Apply where review has real value.
- Organize collections by meaning. Show relationships that matter: what a reply answers, which way a relation points. Show which filters are active, what they apply to, and how to clear them. Offer grouping or search for large catalogs and keep active items close at hand.
- Give public, operator, and administrative audiences separate entry points and scopes when they do different jobs.

**Failure:** a generation wizard that walks the user through hundreds of raw parameters on more pages.

## 10. Name outcomes and show results

- Label a command by its effect, destination, or output: "Export page images", "Back to library", "New document". Avoid generic Tools, More, or New when the effect is ambiguous. When options change the output, the primary button names the new output.
- Before an operation, show its target and scope. After it, say what changed or failed and offer the likely next step.
- Show existing results on return: a document already processed says so, and rerunning is a deliberate choice. Distinguish running, completed, partial, and failed when they change what the user can do. Keep brief events visible long enough to read, or record them where they can be inspected.
- Distinguish an empty collection from no matches under the current filters, and offer the matching action for each.
- Give a way back from gates, errors, and interrupted tasks, with the user's input preserved.
- Onboarding works with the user's current content, including an empty workspace, and lets the user perform the action it describes.

**Failure:** a process button that looks the same before and after running, with no indication of what it found.

## Review in use

Exercise the interface with real content and real pointer, keyboard, and touch input, not screenshots alone. Screenshots show placement and density; interaction shows whether the task can be finished.

- Reproduce the reported friction through the normal entry point, then check the outcome after the change.
- With the relevant panels open, select different items, run commands, open and dismiss menus near viewport edges, and trigger feedback while scrolled into the work. Confirm the target, the effect, and that nothing else moved.
- Type, clear, replace, and paste into edited fields. Undo once.
- Leave and return. Check that place, selection, and results persist.
- Repeat at a narrow width and while resizing.
- Ask whether someone who knows where one operation lives could predict where its neighbors are.
