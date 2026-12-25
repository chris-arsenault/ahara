---
name: character-writing
description: Create or deepen a character for a story, game or comic, covering what they want, how they behave, how they speak, who they are to each other and how they change. Use when inventing a character, writing a character profile or voice notes, planning a character arc, or fixing characters who feel flat, sound alike or act only for the plot. Works with the Yarnomancy studio or with plain files.
---

# Character writing

Build a person whose choices could not be handed to anyone else in the cast. The author's writing guides
and decisions take priority over this method.

## 1. Gather

In Yarnomancy, use `read_guides`, `read_world` for the place they come from, and `read_character` for
anyone who already exists. It returns their profile, relationships and every line they have spoken. With
plain files, collect the same things.

Separate what the story has already shown from what is only in notes. What the audience has seen is
fixed. Notes can change.

Find the job the story needs done, such as someone to oppose the plan. Then set it aside: the job says why
the character is in the story, and the person still has to be invented.

## 2. Find the person

Answer in full sentences, with particulars from this world:

1. **What do they want now?** Something they could get or lose within the story.
2. **What are they afraid would happen without it?**
3. **What do they believe about people or themselves that is partly wrong?** Name the event that taught
   it to them, and why it was a reasonable lesson at the time.
4. **What do they do when they are under pressure?** One habit that has worked before and will now cause
   trouble.
5. **What are they good at**, and what does being good at it make them notice first in a room?
6. **What do they enjoy?** People who only suffer or only serve the plot are hard to love.
7. **What would they refuse to do**, and what might make them do it?

The first answers that arrive are usually the ones that belong to the type: the gruff mechanic, the wise
grandmother. Write three answers to the questions that matter most and choose the one that fits this
person and would surprise someone who knew only their role.

Look for two true things that pull against each other, such as a careful engineer who is reckless about
her own health. Give both the same cause where you can, so that they read as one person.

A wound explains a person only in part. Give them opinions, tastes and plans that have nothing to do
with it.

## 3. Turn traits into behaviour

An adjective in a profile gives a writer nothing to put on the page. For each important trait, write
something the audience could see or hear:

| Profile says | The audience sees |
| --- | --- |
| Generous | Gives away the good gloves, then complains all day about cold hands |
| Proud | Corrects the map before thanking the person who brought it |
| Grieving | Still cooks for four, and has a story ready about why |

Then put them in three situations: they get what they want, someone they love is wrong in public, and
they are caught out. Write what they do in each. If another member of the cast would do the same, the
character needs more work.

## 4. Place them among the others

A person is different with each person they know. For each important relationship write:

- what each wants from the other, and whether the other knows
- what they disagree about, with a good case on both sides
- how they behave together that they do not behave with anyone else
- something that happened between them before the story

Compare the whole cast. Two characters who want the same thing in the same way can be combined or set
against each other. Give an opponent the same care as the lead: they are acting well by their own account.

## 5. Find the voice

Voice comes from what a person pays attention to and what they are trying to do to the listener. Accent
and catchphrases are the smallest part. Decide:

- **What they talk about** when free to choose, and what they steer away from.
- **How they build a sentence**: whether they circle, explain, qualify, tell a story, or go straight in.
- **How they ask for something**, refuse, apologise, and show affection.
- **Where their comparisons come from**: their work, home, faith, childhood.
- **What makes them funny**, on purpose or by accident.
- **What changes** when they are frightened, lying, or with someone they trust.

Write each of them answering the same awkward question in four or five sentences. Remove the names and
see whether the speakers can be told apart. Where they cannot, change what each one is concerned with
before changing their vocabulary.

Keep every voice capable of ordinary connected speech. A character built from fragments, or from one
verbal tic, wears out within a few scenes.

## 6. Plan the change

Write one sentence each for what they believe at the start, what tests it, what it costs them to keep
believing it, and what they do at the end that they could not have done at the beginning.

Then plan the steps between. Each comes from something that happened and shows in a choice:

1. The old habit works.
2. It works, at a cost someone else notices.
3. It fails, and they do it harder.
4. They see what it has been costing, usually through another person.
5. They act differently when acting the old way would be easier.

Let them slip back at least once. Someone may also refuse to change, or hold steady while others change
around them. Then plan what their steadiness costs and whom it affects.

## 7. Save

In Yarnomancy, save the person with `write_reference` as a `Character`:

- `profile.role` in a few words, and `profile.voice` as directions a writer can follow, with two or three
  sample lines.
- The body for the wants, beliefs, habits and history that affect the story.
- `links` for relationships, using `detail` to say what is particular about each one.

Save the change as an `Arc` with `write_card`, one beat for each step. Use the `story-threads` skill to
join it to the rest of the story. Use `scene-writing` for their scenes.

Record what a writer will use. Eye colour, birthdays and favourite foods can wait until a scene needs
them.

## To fix a character who is not working

Read all of their scenes and lines in order, then look for the cause:

- **Flat.** They want nothing of their own in most scenes. Give them something they are trying to get.
- **Acts for the plot.** Find the decision that nobody would make. Change the pressure on them until they
  would make it, or let them make the other choice and follow it.
- **Sounds like everyone.** Return to step 5 and rework what they notice and avoid.
- **Unlikeable without meaning to be.** Show what they love, what they are good at, or what it costs them.
- **Explains their own feelings.** Let them do something about the feeling, or talk about it wrongly.

## Finished when

- You can predict what they would do in a new situation, and it is not what the others would do.
- Someone could write a line for them from the voice notes alone.
- Their largest decision in the story follows from who they are and costs them something.
