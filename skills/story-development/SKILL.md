---
name: story-development
description: Turn an idea, premise or loose outline into a planned story with causes, consequences, open questions and scene cards. Use when starting a story, game narrative or comic, restructuring an outline, or planning an act before drafting. Works with the Yarnomancy studio or with plain files.
---

# Story development

Plan enough that every scene has a reason to exist and the main question stays open until the climax.
The author's writing guides and decisions take priority over this method.

## 1. Find the story

In Yarnomancy, start with `studio`, `read_guides`, `read_world` and any existing `read_plans`. Collect
what is already decided and keep it.

Write in plain sentences:

- **The central question** the audience will want answered.
- **Who has to answer it**, what they want, and what they believe at the start.
- **What makes it hard**: a person with their own good reasons, a place, a limit of time or means.
- **What each possible answer costs**, and who pays.

When both answers cost something the audience cares about, the question can carry a whole story.

## 2. Try several directions

Sketch at least four versions in a short paragraph each. Vary who drives events, where the story
begins, what is hidden and how it ends. Include one that ends badly for someone the audience likes, and
one in which the central person turns out to be mistaken.

Give the author the versions with the main trade-off of each and a recommendation. When you are working
alone, choose the one that depends most on these particular people and this place.

## 3. Build the chain

List the major events in order and join each pair with "therefore" or "but". Where the only honest link
is "and then", give the later event a cause in the earlier one, or cut it.

Mark five turning points:

1. **Opportunity**: something makes the old situation impossible to keep.
2. **Change of plan**: the goal becomes specific.
3. **Point of no return**: going back costs more than going on.
4. **Major setback**: the approach that was working fails.
5. **Climax**: the central question is answered by something the main person does.

Each turning point changes what the people do next. Let the danger rise by touching something closer to
them each time as well as by growing larger.

## 4. Plan the beats

For every beat, write:

- **What happens**, as an action someone takes.
- **What is different afterwards.**
- **What it reveals, and what it holds back.**
- **Where the tension comes from**: a question the audience cannot answer, a danger they can see and the
  character cannot, or two things the character wants and can only have one of.
- **What it sets up or pays off.**
- **What made it happen**: an earlier beat, often in another thread. "And then" between two beats means one
  of them may not belong.

After a tense beat, let some of the tension carry into the next one. Resolve one question and leave
another open.

## 5. Track the questions

List every question and promise with where it opens and where it closes. Then check:

- The audience always holds at least one question they care about.
- Each answer arrives after the audience has had time to wonder.
- Nested questions close from the inside out, with the central one last.
- An answer the audience must reach by themselves has three separate clues.
- Anything decisive at the climax has appeared earlier in ordinary use.

## 6. Save the plan

In Yarnomancy, use one `arrange_storyboard` call. Preview it when it rearranges existing cards:

- Arcs for how people change, Threads for questions and secrets, Events for what happened in the world.
- One beat for each moment. When it matters to several threads, list the others in `threads` so that they
  meet there. Copies of the same moment hide the connection.
- `because` on each beat, naming the earlier beats that led to it. Look first for causes in another
  thread, since threads that never affect each other read as separate stories.
- Beats with `role` and `question` where they raise, hint at, answer or need something, and `learner`
  when a character is the one finding out.
- Scene cards in story order with a title, a one-sentence `synopsis` and a `purpose`.
- Each beat linked to its scene with `destination`.

Record what helps someone write the scenes. Transitions and small scenes can go without a purpose, a
beat or a question.

Then run `check_story` and read it as places to look. Unwritten cards will be listed as empty. When a
question is never answered, or a scene needs an answer too early, decide what the reader would
experience there. Change the story when that is a problem, and leave it when it is intended.

## Finished when

- Each scene follows from an earlier one and causes a later one.
- Someone could say what each scene changes from its card alone.
- The outcome of the central question is uncertain until the climax, and follows from who these people
  are once it arrives.
