---
name: interactive-story
description: Design and write choices, branches, consequences and endings for interactive fiction and games. Use when planning a branching structure, writing player choices or responses, or fixing choices that feel empty or a branch that has grown too large. Works with the Yarnomancy studio or with plain files.
---

# Interactive story

Give the player choices they can think about, answer each one quickly, and let it matter later, at a
cost in writing the project can afford.

## 1. Choose the shape

| Shape | Suits | Cost |
| --- | --- | --- |
| Branches that rejoin | A strong central plot with personal variation | Moderate; grows with what is remembered |
| Main path with side branches | Exploration, short detours, early endings | Low |
| Hub that opens in stages | Investigation, conversation, a place to return to | Moderate |
| Separate branches | Short works meant to be replayed | Doubles at each split |
| Independent pieces chosen by situation | Long games and changing relationships | High at the start, low per piece |

Decide what stays the same on every route: the events the plot needs. Let the choices decide how the
player meets those events, who is with them, what it costs, and what it means.

Count the scenes each route needs before writing. Plan where branches rejoin.

## 2. Design each choice

Write down, before the text:

- **What the player knows** at that moment, and what they want.
- **What they expect** from each answer.
- **What happens**, soon and later.
- **What the choice is for**: a gain against a cost, a risk, a way of treating someone, or a statement of
  who this person is.

Mix these purposes across the story. A choice about character can leave events unchanged when the story
clearly notices it.

Check each set of answers:

- A player can tell them apart, and can guess what kind of result each one leads to.
- Each is something this person might really do.
- Each would tempt some player. When one is plainly best, give it a cost or give another a benefit.
- The result may surprise, and makes sense when the player looks back.

## 3. Write the answers

Write each answer as an action or as words the character would say, and let the result keep that
meaning and tone. In conversation, offer different moves: accept, refuse, deflect, ask, admit. Keep the
answers in one set similar in length and form.

Place a choice where the pressure is highest, straight after the player has what they need to decide.

## 4. Follow through

1. **Straight away.** The next lines respond to that particular answer.
2. **Soon.** Something in the same act looks or sounds different.
3. **Later.** The choice affects an event, a relationship or an ending, and the player can see the link.

Add up several choices for large outcomes, so that an ending reflects how the player played. Let small
acknowledgements carry most of the weight: a changed line is cheap, and shows the story remembers.

After branches rejoin, read the shared scene as a player from each route. Guard the lines that assume
too much, and write replacements for the other routes.

## 5. Build it in Yarnomancy

- `option` passages with one shared key in `cue` make a choice. Name the key for the question and the
  values for the answers.
- `guard` shows a passage or card on some routes. Prefer guarded lines to copies of a whole scene.
- `outcome` passages add up earlier choices. End each set with one that has no guard.
- `follow_choice` lists everything each answer changes and how far away it is. Use it on every choice.
- `check_story` lists choices nothing depends on, writing no route reaches, and the shortest and longest
  routes. Use its example routes for problems that appear on only some of them.
- `read_experience` with a `route` shows what one player sees. Read at least the two most different
  routes from start to finish, and every rejoining scene from each side.

## Finished when

- Every answer is acknowledged soon, and important ones again later.
- Every route reads as a complete story with a beginning, a setback and an ending of its own.
- A player who knows only what the screen has shown can explain why they chose what they did.
