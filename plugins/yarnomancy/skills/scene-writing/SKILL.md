---
name: scene-writing
description: Plan, draft or revise one scene or conversation for a story, game or comic. Use when writing dialogue, drafting a scene card, or reworking a scene after comments. Works with the Yarnomancy studio or with plain files.
---

# Scene writing

Understand the scene, make definite choices, then write it and revise it in passes. The author's
writing guides and comments take priority over this method wherever they differ.

## 1. Gather

In Yarnomancy, one `prepare_scene` call returns the card, the scenes on either side, the writing guides,
the plans that use the scene, comments, and `knowledge`: what the audience and each character know or are
still wondering on arrival. For later scenes, pass `guides` as false. Add `read_character` the first time you write for a speaker. Use
`read_experience` when you have not yet read the story up to this point. With plain files, read the
equivalents.

Write down:

- **Known to the audience** at this point on each route that reaches the scene.
- **Known to each character**, which may be more or less than the audience knows.
- **Fixed facts**: events that must happen here, conditions already in place, and what the next scene
  relies on.
- **Open questions** the audience is carrying in.

Ask the author when a fixed fact is missing and the scene turns on it. Otherwise choose, and record
the choice for the report.

## 2. Plan

Answer these in a sentence or two each. In Yarnomancy, the first three can go in the page's `purpose`
when the scene is a turning point or someone else will work on it:

1. What does each person want from another person in this scene?
2. What makes that hard to get or hard to ask for?
3. What is different at the end: a decision, a relationship, a piece of knowledge, a danger?
4. What causes the change? Find the line or action where it happens.
5. Which question does the scene leave the audience with?
6. What is each person occupied with physically while they talk?

Then sketch three different ways the scene could go. Vary who drives it, where it starts and what
stays unsaid. Choose the one that comes most from these particular people, and keep a line about the
others for the report.

Decide what the scene holds back. Information the audience can work out from behaviour can stay
unspoken. Information they need in order to follow the next scene is stated plainly by someone with a
reason to say it.

## 3. Draft

- Enter as late as the audience can follow, with the place, the people and the activity clear.
- Give each line a job: asking, offering, refusing, deflecting, testing, teasing, conceding. Let the
  next speaker respond to what that line was doing as well as to what it said.
- Write in the full, natural sentences of someone talking to a person they know. Let length follow
  feeling and habit: one person explains, another answers briefly, and both vary.
- Draw images, jokes and comparisons from the speaker's own work and history.
- Let people be partly wrong, change the subject, or answer a different question when that is what
  they would do.
- Use action where it changes the situation or shows something the speaker would keep to themselves.
- Give the turning point room: a reaction, then the decision that follows from it.
- End on an action, an answer or a question that leads into the next scene.

For branching scenes, write each route as a complete conversation first. Then share the passages that
read naturally on every route and guard the rest.

## 4. Revise

Read in separate passes and change the draft after each one:

1. **As the audience.** Read only what the audience sees, from the scene before into this one, on every
   route. Confirm that the situation, the names and the references can be followed.
2. **One speaker at a time.** Read all of one person's lines together against their voice notes. Each
   person's concerns, sentence shapes and vocabulary should identify them.
3. **Cause and effect.** For each line, name what in the previous one prompted it. Rework or remove
   lines without an answer.
4. **Aloud.** Listen for rhythm, breath and emphasis. Replace a line that sounds written with what the
   person would say.
5. **Last lines.** Read the closing line of each speech and of the scene. Keep it when it does
   something to the other person. End earlier when the exchange was already complete.

## 5. Save and report

Save to a working edition and act on any warnings. Run `check_story` and look
at anything new it lists for this scene. Change the scene only for a problem you can describe from the
reader's side.

When the scene shows something the plans track, link it in the same save: `beats` in `write_card` takes the
beat and words quoted from the line that shows it, so a person can judge the claim. Update a beat because the story changed, never to empty a list.

Report in under 150 words: what changes and the line where it changes, any facts you invented, and the
choice you are least sure of with the alternative.

When comments come back, find the problem behind each one and check the rest of the scene for it. Make
the edit and reply with what you did.
