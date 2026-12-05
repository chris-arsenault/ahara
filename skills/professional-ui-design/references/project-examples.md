# Worked examples

## Density in a monitoring dashboard and a reading interface

- **Session monitor.** To scan ten repositories with three terminals each on one screen, put live, idle, and attention states in compact rows. Show the latest output in a short hover preview and make the full output available in the terminal. Use consistent action labels in the overview and sidebar. **Go to terminal** closes the overview and focuses the target pane. Rank live sessions above rarely used commands in the palette.
- **Book catalog.** Keep body text comfortable for reading. Use symbols, color, and hover detail for compact metadata. Expose recognizable filter and sort controls across browse views and make active filters easy to see and clear.

## PDF editor with a job for each region

Use the header for opening and exporting files, the toolbar for on-page tools, the navigator for view and location, Pages for page operations, Properties for the selection, and the footer for status. Use the same All / Current / Selected / Range control wherever an operation applies to a subset of pages. Choose the export format before showing its settings. Dropping a file on the workspace opens it. Dropping on a clearly marked page target can insert it. Give OCR and scan tools a visible entry point and show what the operation found or changed. Open the comment composer inside Comments and keep the toolbar geometry stable when the panel opens. Omit a mode selector when the editor always runs locally.

## Diagram editor with drawing, markup, and properties

Use the left palette for creation tools and the right dock for Properties, Layers, Slides, and document navigation. Temporary markup can use a compact canvas bar that keeps stencils visible. Permanent drawing can have a dedicated brush and layer workflow. Put short geometry fields on one row where they fit and support both typed values and visible steppers. Keep the object's long text from displacing these controls. Use a row that fits compact desktop controls and recheck touch targets at narrow widths. Check other panels and dialogs when a shared style causes checkboxes or icon buttons to occupy full centered rows.

## Canvas context menus and pointer gestures

### Which commands belong together

| Surface | Concrete choices |
| --- | --- |
| File | **New canvas** opens a separate document and keeps the current one. **Join room…** takes a link or code. **Back to my canvases** returns to the library. **Include canvas annotations** appears in the document and PNG export options that honor it. |
| Blank canvas | Paste or create at the invocation point, select all, or fit the canvas. Retain these commands in empty documents and disable the ones that cannot run. Blank-space right-click opens this menu even when an object was selected. |
| Object or selected set | Put common edit, duplicate, and comment actions within immediate reach. Group secondary alignment, distribution, and marker variants. Keep **Group** and **Connect** in place but disabled for a single selected object. Use set-specific labels such as **Relate these two** when both targets are already selected. |
| Connector or special object | A connector menu can offer **Reverse direction** and **Route around items**. A clock gets **Start** and **Reset**. Each is a different target, so its menu can have a different inventory. |
| Inspector and selection toolbar | Keep **Object type**, arrangement controls, and applicable property edits directly usable. Put dimensions and alignment within reach of the same task. Open a roomy editor for long text and retain quick on-canvas typing. Keep the toolbar near the object when it swaps between Markdown formatting and general controls like fill and text size. |

Right-click an unselected object to target and select it. Right-click a member of a multi-selection to keep the whole set as the target. Verify the same action on both the row and its overview card where both entry points exist. A disabled subtree can keep its **Align** or **Distribute** entry visible. A command that needs options should name the next step. A command with a known target and enough information can act immediately. For example, use the selected terminal's menu to enable a credential with a chosen duration or see active grants with time remaining and revoke one. Use the settings surface to configure the credential itself.

### Linear menu and optional wheel

| Input in a canvas with both gestures | Outcome |
| --- | --- |
| Right press before any hold or movement | Start tracking the gesture. No menu opens at pointer-down. |
| Quick right release | Open the linear menu at the pointer for the invoked target. |
| Right-drag with panning selected | Pan while preserving the active tool and selection. Release ends the pan without opening a menu. |
| Hold or drag with the wheel enabled | Open the wheel about the press point. Release over an enabled, visibly hit wedge to run its command. The dead zone, gaps, outside the wheel, and disabled wedges are non-committing. Cancel or release outside to dismiss without a second menu. |

An eight-slot wheel can reserve **Mode** at west and **More** at southwest over the canvas, objects, connectors, and slides. In one object wheel, the other slots were north **Add branch**, northeast **Colour**, east **Relate to**, southeast **Comment**, south **Delete**, and northwest **Tag**. In drawing mode, the six context slots can instead hold drawing tools. A disabled wedge retains its name and position. Start focus on the wheel itself so the first wedge does not look selected on open. Show actual swatches in the colour wheel, with accessible names.

For this layout, a held stroke or click on a wedge with a submenu opens the second ring in the same place. Put Back at the entry wedge and require the pointer to leave that wedge before it can take Back, so opening the submenu cannot immediately undo itself. Keep radial depth to two levels and use the full linear menu or tool panel for additional variants. Pick a mode with a single held stroke and release. Draw resumes its previous tool and Add arms its previous shape. Explicitly choosing **More** replaces the wheel with the full menu.

### Fitting and completing the interaction

- On a desktop, Right opens a submenu and Left returns to its parent. On a phone or when neither side fits, replace the parent with the submenu and provide Back. Check the parent and submenu for pointer interception even when both bounding boxes fit the screen.
- While the menu has focus, Tab and arrows must never type into or move the canvas. Escape closes the active layer and keeps the selection. Suppress the native browser menu within the custom canvas surface. Check quick clicks and cancelled strokes inside an overlay and at a viewport edge.
- **Relate to…** arms a target-picking mode. The next left-click makes the relation, and Escape or right-click cancels it. Search by name is an alternate path for off-screen objects. Show the reference count, comment indicator, and tag affordance outside the content label. A help area can explain the interaction in one sentence while a tooltip supplies a tag name, shortcut, or live value. Any tutorial step about right-click must accept right-click while it is showing.

## Map selection and generation

Keep feature selection, lasso, and polygon tools in a toolbar. Once a selection exists, make **Refine selection** available for that temporary target. Users can clear it or draw a new one immediately. Keep the parent map and region list discoverable, and open regeneration in the appropriate dialog. A generation wizard can ask for a jagged coast at high sea level or a low sandy coast, then compose the underlying parameters. Put advanced adjustments near the feature decision. Size the layer browser against a realistic layer count so padding leaves room for both the list and the map.

## Navigation by scope in a story or editorial workspace

In a story app, show a directory of stories and characters outside a story. Inside one, use the same rail for its scenes and nearby entities, with a clear way back. In a proposal editor, group sections by purpose, such as **Solution → Realization → Mechanisms**, and place review filters inside review. Keep the passage in view when inspecting a source or adding a comment. Selecting text updates the comment target. An explicit section jump moves to its start.

## Use the primary surface to show meaningful state

- **Audio host.** Lay out the signal path in order from input through the plug-in chain to output. Group available plug-ins by vendor in the picker and keep scan folders in settings. Use a meaningful range and response curve for each knob, double-click to reset, and Shift for fine adjustment. Derive fixed window dimensions from the controls, spacing, and scroll gutter.
- **Bookmark manager.** Make the saved-items table the main surface. Offer a row Copy action and open details for editing. In details, display Watch and Inbox as compact status glyphs. Clicking the glyph opens a small, anchored status picker. Choose a value to save it, update the glyph, and close the picker. Keep the payload visible and use a chip field for tags. Give quick capture a small text field and save action.
- **Game map.** Put gas, liquid level, and damage indicators where they affect play. Use hover and dialogs for secondary information the player needs to inspect occasionally.
