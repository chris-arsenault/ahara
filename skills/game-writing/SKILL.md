---
name: game-writing
description: Write the text a player meets around and during play, including mission briefings, objectives, tutorials, radio and incidental lines, item text, notes and environmental storytelling. Use when writing or reviewing game text other than full story scenes. Works with the Yarnomancy studio or with plain files.
---

# Game writing

The player is busy, may miss things, and cannot ask questions. Give each piece of text one job, and put
it where the player needs it.

## 1. Learn the play

Find out what the player sees, what they can do, and what they are doing at the moment the text appears.
Check how long it stays on screen, whether it can be missed or repeated, and the space it has. Ask when
the answer changes the writing.

In Yarnomancy, use `read_guides`, `prepare_scene` for the card, and `read_experience` up to it.

## 2. Give each kind of writing its job

| Writing | Job |
| --- | --- |
| Scene | Shows an event that changes the situation |
| Briefing | Gives the situation, the goal and the reason, in the voice of whoever is speaking |
| Objective | Names one action the player can take now |
| Tutorial and instruction | Teaches one control or rule as the player first needs it |
| Interface label | Names a thing the same way everywhere |
| Line during play | Reacts to what just happened, or warns of what is about to |
| Discovery | Lets the player work something out |
| Success and failure | Says what changed because of the player, and what follows |

When one text is doing two jobs, split it.

## 3. Orient, then instruct

Before the first instruction, make clear in ordinary words where the player is, who they are, who is
with them and what is wrong. Introduce a new name together with what it is. Give one new idea at a time
and let the player use it before the next.

## 4. Write each kind

**Objectives.** Start with a physical verb and a visible thing. Give the story reason nearby. Use the
same words as the label on the thing itself.

**Tutorials.** Name the control, then the result. Leave the teaching to the interface and let the
characters talk as people who live there.

**Lines during play.** Put the important word first. Make each one understandable alone and short enough
to finish before the next event. Write several versions of any line that repeats, and make the
information in all of them the same. Let the speaker's own concerns show in how they say it.

**Success and failure.** Refer to what the player did. After failure, point to what they could try next.

**Item and interface text.** State what it does first. Add character in the space that remains.

## 5. Build discoveries

1. Write the event that happened here as a short chain of causes.
2. For each step, choose a trace it left: an object, damage, an arrangement, a note.
3. Remove the step the player should work out, and keep the traces on both sides of it.
4. Write notes for their original reader, with that person's purpose and habits.
5. Let each discovery make sense alone, and mean more beside the others.

Put anything the player must know on the ordered path. Give a conclusion they must reach three separate
clues in different places and forms.

## 6. Build it in Yarnomancy

- Use the Mission briefing, Mission, Tutorial, Interface and Dossier or Lore layouts, and the passage
  kind that matches the job.
- Place discoveries as `unordered` pages inside the level where they can be found.
- Write an Experience plan with a `screen` for each moment, so that a line and the labels around it can
  be read together.
- Mark clues with beats that hint at the same question, and the conclusion with one that answers it.
  `check_story` then finds a mission that needs something the player may not know yet.

## 7. Check

Read each screen whole, including labels and prompts, in the order the player sees them. Then read the
objectives alone, the instructions alone, and each speaker's lines alone. Confirm that one thing has one
name throughout.

## Finished when

- At every screen, someone who has seen only the screens so far can say where they are, what to do and
  why.
- A player who misses every optional piece can still follow the story.
- Each line can be tied to something the player did, saw or is about to face.
