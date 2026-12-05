# Project examples and source turns

Use these cases to recognize when a pattern fits. The source commands open user turns or linked plans in Sulion Retrieve.

## Sulion, PDFree, and Tastebase — three density choices

- **Sulion Overview.** The user wanted to scan ten repositories with three terminals each on one screen. Keep status visible in compact rows and show the latest assistant output on hover. Common repo and terminal actions work from both the sidebar and Overview. **Go to terminal** closes the Overview and focuses the target pane. The palette had become harder to use than the rail when low-value commands crowded out live sessions.
- **PDFree.** Common PDF tools in expected places, a clean document view, and legible icons with custom tooltips. Borrow Sulion's semantic cues and disclosure without adopting its palette or maximum-density layout. Preserve a toolbar's size when Comments opens. Opening a comment composer stays inside Comments. A permanent browser-only editing model needs no **Editing locally** dropdown implying a second mode.
- **Tastebase.** Borrow the use of symbols, semantic colors and hover detail while keeping web reading sizes. Use domain tags and filters to help users find books. Keep filter and sort controls recognizable across browse surfaces and make active constraints easy to see and clear.

```sh
sulion-retrieve turn b65c0716-9a73-4760-a146-57361444d369 434
sulion-retrieve turn b65c0716-9a73-4760-a146-57361444d369 9236788
sulion-retrieve turn b65c0716-9a73-4760-a146-57361444d369 8658610
sulion-retrieve turn 01a119ff-42ff-7540-a89f-bd3bdc4316fe 1292809
sulion-retrieve turn 01a119ff-42ff-7540-a89f-bd3bdc4316fe 34336099
sulion-retrieve turn 01a119ff-42ff-7540-a89f-bd3bdc4316fe 35492998
sulion-retrieve turn 080b99d8-1558-410f-8d00-7e7429913055 784
```

## PDFree — one job for each region

The information architecture review asked whether buttons are in expected places, each region answers a distinct question, and related features are together. In the resulting plan, the header owns opening and exporting files, the toolbar owns on-page tools, the navigator owns view and location, Pages owns the page set, Properties owns the selection, and the footer carries status. Use one All / Current / Selected / Range control for page-scoped operations. Choose the export format before its settings. Dragging a file into the workspace opens it. Inserting into the current document has an explicit target. OCR and scan tools need a visible entry point and a result that shows what changed.

```sh
sulion-retrieve turn d3551950-60f5-4ffb-90fa-fee82c5effa9 517
sulion-retrieve plan 5bfb0637-9ea7-4dd5-a1a4-9239738b47a9
sulion-retrieve turn 8a745a08-bd4d-4c95-93c0-07648b1d8bb0 517
```

## Arconis — dock responsibilities and compact controls

The creation palette belongs on the left. Layers, Slides and document navigation can live with Properties on the right. Temporary Markup serves the diagrammer, so it has a compact canvas bar that leaves the stencils visible. Draw serves the person who works with brushes and layers, so it has its own panel. Keep meaningful tabs for Layers, Slides and Navigate. For the selection inspector, combine sparse groups, hide unrelated controls, avoid repeating canvas text, and keep long text from displacing geometry controls. Provide visible steppers and typed entry. The compact desktop inspector used 26 px control rows as a local design choice. The follow-up sweep checked other dialogs and panels for centered full-width checkboxes and icon buttons.

```sh
sulion-retrieve plan 84f641ad-ca76-414a-9cc1-679dff581bf6
sulion-retrieve turn 01a1d8b4-26e7-7832-9f76-40c6a322e40f 96613
sulion-retrieve turn ffd777b3-203c-4ac5-aa93-1cd0315133b2 17253302
sulion-retrieve turn ffd777b3-203c-4ac5-aa93-1cd0315133b2 1736401
```

## Arconis — menu, gesture, and help decisions

A long right-click menu earned shallow submenus for related groups. The top bar needed one account entry and explicit canvas lifecycle labels. The inspector's More button opening the canvas context menu was an ownership error. The radial menu needed Mode reachable even on an object, stable compass positions for Mode and More, and a mode change without a second ring. A quick click, radial gesture, and browser menu cannot all fire for one interaction. Arconis later chose right-drag to pan by default with an optional wheel. Its Ableton-style help zone owns explanatory copy. Floating tooltips can still carry brief labels and metadata. The basic tour works with or without room content and allows the interaction it presents.

```sh
sulion-retrieve turn 01a1d0c0-ed0c-7f92-acd7-52498240ff71 10351234
sulion-retrieve plan c5afb65f-7188-443b-9227-d75392c2390f
sulion-retrieve turn 3d9f5f39-be94-47d3-9944-4e8f515d483c 3290925
sulion-retrieve turn 01a1d0c0-ed0c-7f92-acd7-52498240ff71 557827
sulion-retrieve plan d3d34956-edbb-4b38-ae2e-86f77dd2bc50
sulion-retrieve turn 9f6e8e91-1b19-4b7b-a28d-0247a134dc2b 13061132
```

## Vellum & Vector — a cartographer's workspace

Keep feature click, lasso and polygon tools in a toolbar. A temporary selection exposes its properties and **Refine selection**. Keep the parent-map link and complete region list discoverable, and open regeneration in the intended dialog. In the generation wizard, ask for geographic intent, such as coastline character and sea level, in the vocabulary of cartography. Curate the choices and compose the existing settings behind them. A different sequence through thousands of parameters still misses the requested product. Put parameters beside their corresponding feature decision. Large margins that allow only a handful of layer rows on a large display make a professional map editor harder to use.

```sh
sulion-retrieve turn 01a1e7fe-9d16-7c01-9049-ebbdaf6b12da 225992
sulion-retrieve turn 01a1e7fe-9d16-7c01-9049-ebbdaf6b12da 1119826
sulion-retrieve turn 01a15819-9140-7953-9209-7c5f676097dc 28989401
sulion-retrieve turn 01a15819-9140-7953-9209-7c5f676097dc 6968888
sulion-retrieve turn 01a15519-a820-7443-aca0-630813a176d4 15425189
```

## The Glass Frontier and Bidcraft — navigation by scope and intent

The Glass Frontier uses the left rail for directories outside a chronicle and for that chronicle's beats and nearby entities inside it. Showing both inventories would spend the work surface on the wrong scope. Bidcraft groups objects by editorial meaning, such as **Solution → Realization → Mechanisms**, and keeps review filters in review. It lets a reviewer inspect sources and add comments with the relevant passage in view. Clicking to select keeps the scroll position. Highlighting text updates the review target. An explicit navigation jump moves to the start of the target section.

```sh
sulion-retrieve turn 01a02d82-ec70-7fb3-af79-00241ea7e801 22046247
sulion-retrieve turn 399e52df-0f60-48c3-b98f-b83d3e629993 517
sulion-retrieve turn 019fede7-a714-74f0-a412-9fed8e1e28f5 82304
sulion-retrieve turn 019fede7-a714-74f0-a412-9fed8e1e28f5 23913341
sulion-retrieve turn 019fede7-a714-74f0-a412-9fed8e1e28f5 24544168
```

## Lindelion, Bookmarker, and Catalyst Castellum — design for the main surface

- **Lindelion.** An audio host follows the signal path from input through the plug-in chain to output. An occasional plug-in browser and folder configuration should not occupy most of the work area. Group plug-ins by vendor and place folder configuration in settings. Choose controls that match the parameter, such as a knob with a meaningful range and center, appropriate response curve, double-click reset and Shift for fine adjustment. Derive fixed window dimensions and alignment from the control and gutter geometry.
- **Bookmarker.** Make the saved-items table the main surface. Offer direct row Copy and open details for editing. Use compact, interactive status glyphs, tag chips, and a custom popover instead of full-width status forms. Keep quick capture small and secondary to the saved-items list.
- **Catalyst Castellum.** Put gas, liquid and damage cues on the map where they affect play. Use hover and dialogs for secondary information. A dense debug panel full of repeated telemetry obscures the primary game surface.

```sh
sulion-retrieve turn 019e5bb7-5847-7ea2-9302-fd6d193cde79 17467676
sulion-retrieve turn a2f43804-c71e-4566-9272-592cdde73560 1408031
sulion-retrieve turn 019e877d-c5e1-7793-8945-aaccfd5e6b8f 1944094
sulion-retrieve turn 019e877d-c5e1-7793-8945-aaccfd5e6b8f 2333412
sulion-retrieve turn 019ec8b3-a9c5-7563-9045-5e7c7c2bad06 29919626
sulion-retrieve turn 019ec8b3-a9c5-7563-9045-5e7c7c2bad06 19738321
sulion-retrieve turn 019f5a5f-2595-7390-b0e2-ddff8f08c8aa 943082
```
