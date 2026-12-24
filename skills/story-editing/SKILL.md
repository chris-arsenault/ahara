---
name: story-editing
description: Diagnose and revise a whole draft, act or chapter, and work through review comments. Use when asked to review, edit, tighten or fix a story, game script or comic, or to address comments on one. For writing a single scene use scene-writing. Works with the Yarnomancy studio or with plain files.
---

# Story editing

Find the few causes behind many symptoms, and fix the largest first. Structure comes before scenes,
scenes before lines, and lines before punctuation.

## 1. Read

Read the whole draft once as the audience sees it, with `read_experience` in Yarnomancy, before reading
any plan. Note where you were confused, ahead of the story, moved, or skimming.

Then gather the facts and the intentions:

- `check_story` for the structure, questions, and each character's share of the story. It lists places to
  look, and an empty report says nothing about the writing
- `read_readings` for what blind readers understood and expected
- `read_review_findings` with status `open` for comments
- `read_guides` and `read_plans` for what the author intends

Comments from the author or their editor come first. Your own diagnosis follows them.

## 2. Diagnose

Read down one column at a time, across the whole story:

1. **Change.** For each scene, name what is different at the end. Two neighbouring scenes with the same
   change can often become one.
2. **Cause.** Join the scenes with "therefore" or "but" and mark each place that needs "and then".
3. **Questions.** At each scene, list what the audience is wondering. Mark stretches with nothing open
   and answers that come before anyone wondered.
4. **Each main character.** Follow only their scenes. What do they want, what do they decide, and where
   do they drop out?
5. **Each voice.** Read one person's lines alone, then the next person's.
6. **Pace.** Compare the length of each scene with how much it matters.

Then compare the plan with the page. For each scene that has a saved `purpose` or a linked beat:

1. From the text alone, write one sentence saying what is different at the end. Do this before opening
   the plan for that scene.
2. Compare it with the purpose and the beats. A beat that answers a question should leave a reader able
   to say the answer.
3. Where they differ, decide which is better. When the page is better, update the plan. When the plan is
   better, revise the scene, or comment at the passage in a review without edits.

A scene with no plan needs one only when you cannot say what it changes.

For each problem, write the passage, what a reader experiences there, and the likely cause. An item
in a report becomes a problem once you can say what the reader experiences. Group
problems that share a cause. A dull late scene often comes from an earlier one that settled too much.

## 3. Decide the order

Rank the causes by how much of the story each one affects. Take the top three to five. State the
smallest change that would fix each one, and what else it touches.

Ask the author before changing an event, an ending, or who a person is. Make smaller changes directly.

## 4. Revise

- Work on a branch from `branch_edition` when the change is large, so the versions can be compared.
- Fix one cause everywhere it appears, then reread the scenes on both sides.
- Fix problems in the writing. Update a plan when the story has changed.
- Prefer cutting, moving and sharpening existing writing to adding explanation.
- Protect the passages that work. Note them before starting.
- When the fix needs a new scene, plan and draft it with `scene-writing`.
- Keep facts, names and conditions consistent. For a branching story, check every route the edit touches.

## 5. Work through comments

Read all the open comments before editing. For each group with the same cause:

1. Look for the problem behind the comment. A suggested fix shows where it hurts.
2. Find the other places it occurs, and fix them together.
3. Reply with `reply_to_finding`, saying what you did. Resolve it, or explain why it should stay as it is.

When the same correction comes up twice, offer to record it as a Writing guide.

For a review without edits, use `comment_on_story` at the narrowest passage that covers the problem. Say
what a reader experiences there and why it matters, and name the guide it relies on if there is one.

## 6. Check and report

Read the changed parts again as the audience, on each affected route. Run `check_story` and compare it
with the first run. For a large change, set up a new blind reading.

Report the causes you fixed, the effect on the story, what you left alone and why, and any decision the
author still has to make.

## Finished when

- Every comment has an edit or an answer.
- Each scene changes something that a later scene uses.
- The reread raises no confusion at the places you marked first.
