---
name: story-threads
description: Plan, write and connect story threads and beats, including subplots, character arcs, mysteries and running questions, so they cause each other and meet at the right moments. Use when writing beats, adding or weaving a subplot, spacing out a thread, or fixing threads that vanish, repeat or feel like separate stories. For planning a whole story from an idea use story-development. Works with the Yarnomancy studio or with plain files.
---

# Story threads

A thread is one question or change followed through the story. A beat is one moment in which it moves.
Threads make a single story when what happens in one causes something in another. The author's writing
guides and decisions take priority over this method.

## 1. Lay out what exists

In Yarnomancy, use `read_guides`, `read_plans` for every thread together, and `read_storyboard` for the
order of the scenes. With plain files, make a table with a row for each scene and a column for each
thread.

For each thread, write:

- **The question it asks**, in words the audience might use: "Will Ona tell her brother?"
- **Who drives it**, and what they want.
- **Where it opens and closes.**
- **What the main story would lose without it.** If the answer is nothing, connect it, fold it into
  another thread or cut it.

Three or four threads that affect each other hold more than ten that run side by side.

## 2. Write each beat

Write a beat as something a person does and what is different because of it:

| Too vague to write from | A beat |
| --- | --- |
| Tension grows between Ona and Pell | Ona finds Pell has already sold the boat, and lets him go on lying about it |
| We learn about the flood | Pell shows the child the line on the wall, and stops at the names |

Check each one:

- **It moves the thread.** The question becomes more urgent, changes shape, gets a partial answer, or
  gets a wrong one. A beat that only reminds us of the thread can be a line inside another scene.
- **It differs from the last one.** If two beats leave the thread in the same place, keep the stronger.
- **Someone acts.** Prefer a choice to a discovery, and a discovery to being told.
- **It can be seen or heard.** Realising, feeling and deciding need something the audience can observe.

## 3. Shape the thread

A full thread usually needs these. A small one may need only the first, third and last.

1. **Opening**: something happens that raises the question while attention is on something else.
2. **Commitment**: someone does something that makes the matter hard to leave alone.
3. **Turn**: what everyone assumed about it proves wrong or incomplete.
4. **Pressure**: it collides with what somebody wants in another thread.
5. **Closing**: the question is answered through an action, and someone lives differently afterwards.

Give the thread its own kind of movement. If the main story keeps getting worse, a subplot can go well
until it matters.

## 4. Connect the threads

For each beat, ask what made it happen. Look first in the other threads. There are four useful ways for
one to act on another:

- **Cause.** What happens in one makes something happen in the other. This is the strongest.
- **Conflict.** A person can serve one only by failing the other.
- **Means.** Something learned, gained or lost in one is what the other turns on.
- **Contrast.** Two people face the same problem and choose differently. This adds meaning, and still
  needs one of the other three to hold the threads together.

Find the moments that belong to several threads at once, and build the largest scenes there. When a
scene does a job in three threads, make it one event with three results instead of three conversations
in a row.

Test the weave by removing one thread completely. If every other thread still works, it is not yet
connected. Find where its people would really interfere, and let them.

## 5. Space the beats

Read down the scenes in order and look at each thread alone:

- **Long absences.** After a gap, the audience needs a reminder made of action before anything new
  depends on what they remember. Shorten the gap when it is hiding an important thread.
- **Crowding.** Several beats of one thread in a row use it up. Move one, or combine two.
- **Handover.** Leave a thread when its question has just become more interesting, and pick up another
  that the audience has been waiting for.
- **Endings.** Close the smaller threads before the central one or through it. Several closing in
  separate scenes after the climax makes a story feel as though it will not end.
- **Rest.** After a heavy beat, a thread with a different feeling gives relief and keeps the story moving.

In a branching story, check this on each route. A beat found on only one route cannot be the sole cause
of something on all of them.

## 6. Save

In Yarnomancy, save with `arrange_storyboard`, using `preview` when existing work moves:

- `Arc` for how a person changes, `Thread` for a question, secret or subplot, `Event` for what happened in
  the world.
- One beat for each moment, in the plan it matters to most, with the others listed in `threads`. Merge
  copies of the same moment.
- `because` naming the beats that caused it. Something that only came earlier is not a cause.
- `role` and `question` where the beat raises, hints at, answers or needs something, with the same wording
  each time.
- `destination` for the scene that shows it. Leave it out until that scene exists.

Run `check_story`. It lists threads that never affect another, beats that lead nowhere and questions left
open. Treat these as places to look. Add a cause only when it is true in the story: a link recorded to
clear the list hides the problem.

When a connection needs new writing, change the scenes as well as the plan, using `scene-writing`.

## Finished when

- Each thread can be told on its own as a short story joined by "so" and "but".
- Removing any one of them would break something in another.
- At every point the audience is waiting for something in at least one thread other than the one on the
  page.
- The largest scenes are where threads meet.
