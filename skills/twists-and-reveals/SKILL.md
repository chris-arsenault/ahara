---
name: twists-and-reveals
description: Design, plant, time and write twists, reveals, secrets, clues and misdirection for stories, games and comics. Use when planning a twist or mystery, deciding when the audience should learn something, writing the scene where a truth comes out, or fixing a reveal that is predictable, confusing, unearned or flat. Works with the Yarnomancy studio or with plain files.
---

# Twists and reveals

A reveal gives the audience something they were missing. A twist shows that something they believed was
wrong. Both work when the new truth explains more than the old one did, and changes what people do next.
The author's writing guides and decisions take priority over this method.

## 1. State the truth

In Yarnomancy, use `read_guides`, `read_plans` for what is hidden and where it comes out, and
`read_experience` for what the audience has actually been shown. With plain files, read the story up to
the reveal as the audience would.

Write in plain sentences:

- **What is really true**, as a sequence of events with causes, including what each person involved did
  and why.
- **What the audience believes instead**, and what makes that a reasonable thing to believe.
- **Who knows the truth**, who suspects, and who is lying. Give each a reason to keep quiet that would
  still hold if there were no audience.
- **What changes when it comes out**: a decision, a relationship, what an earlier scene meant.

If the last answer is only "the audience is surprised", find what it costs someone or choose a different
truth. The value of a twist is in the scenes after it.

## 2. Choose who knows, and when

| The audience | They feel | Suits |
| --- | --- | --- |
| Knows before the character | Dread, or impatience for them to find out | Betrayal, danger, a painful truth |
| Knows there is a secret | Curiosity | Mystery, a guarded past |
| Learns with the character | Shock, shared discovery | A truth that changes who the character is |
| Knows less than the character | Suspicion, then reassessment | An unreliable teller, a hidden plan |

Consider telling them early. A surprise lasts for a moment, while knowing what a character does not can
hold a whole act. Choose surprise when the change in meaning is worth more than the suspense given up.

When the audience follows someone's thoughts closely and that person knows the secret, hiding it can feel
like cheating. Show them avoiding the subject, change whose view we follow, or let the audience know.

## 3. Build the false belief

The audience should form the wrong belief themselves, from true things:

- Show a real event that has two explanations, and let the ordinary one come first.
- Let a character believe the wrong thing sincerely, and act on it.
- Answer the question the audience is asking with something true and incomplete.
- Make the false version matter, with its own scenes and consequences.

A character may lie when they have a reason to. The narration and the pictures may leave things out, and
should not state what is false.

## 4. Plant the clues

List what the audience would need in order to work it out. For anything they must reach or accept, plant
at least three clues of different kinds: something seen, something said, and something a person does that
does not quite fit.

Hide each clue in plain view:

- Give it another job in its scene, as a joke, a piece of character, or an obstacle.
- Put it before or beside something that takes more attention.
- Give it an explanation that satisfies for now.
- Separate two halves that mean something only together.

A clue nobody could notice does not count. The audience should remember it at the reveal without needing
to be shown it again. If someone in the story ought to have noticed, decide why they did not, or let them
notice and be wrong about it.

Check the hidden people in every earlier scene. Knowing what they know, would they have said and done
exactly this? Their behaviour must make sense both ways.

## 5. Time it

Place the reveal:

- after the audience has begun to want it, or has settled into the false belief
- when it makes the current situation harder, at the worst moment for someone
- before a decision it affects, with room for that decision to follow
- soon after an attentive audience would work it out, since waiting much longer makes the characters look
  slow

Separate large reveals so that each can have its effect. If several depend on each other, let each answer
open the next question.

## 6. Write the reveal

1. **Have it cost someone something.** The truth comes out because a person acts: they choose to tell,
   are caught, find it by trying, or give it away through a mistake. Prefer this to a villain explaining,
   or a letter found by luck.
2. **Let the audience arrive a moment early.** Give the last piece, then a beat in which it can be put
   together, before anyone says it.
3. **Then say it plainly.** Use one clear sentence with ordinary words. A reveal that is only hinted at
   leaves people unsure whether it happened.
4. **Stay with the reaction.** The person most affected may deny it, ask something small and practical, or
   understand something else first. Give this more room than the information.
5. **Follow with an action** that would have made no sense before.

Leave the full explanation until someone needs it, and then give only the parts still missing. Avoid a
tour of the clues.

In a comic, put it straight after a page turn. In a game, let the player do the thing that uncovers it,
and make sure every route provides what is needed to understand it.

## 7. Check it both ways

1. **First time.** Read only up to the reveal. In Yarnomancy, set up a `blind-reading` with a stop before
   the reveal and one after it. You know the answer, so your own reading cannot test this. Look for
   confident correct guesses long before it, and for confusion after it.
2. **Second time.** Read from the start knowing the truth. Every earlier scene should still make sense,
   and some should mean more.
3. **Without the surprise.** Suppose the audience guessed. The scene should still be worth reading for
   what it does to the people in it.

| What happened | Look at |
| --- | --- |
| Guessed too early | A clue with no other job, a missing alternative, or too long a wait |
| "That came from nowhere" | Clues that were too faint, or all in one place |
| "So what?" | What changes afterwards, and who pays |
| Confusion | The truth itself, which may need simplifying, or the plain sentence, which may be missing |
| "That was a cheat" | Narration that lied, or a person whose earlier behaviour no longer fits |

A few people guessing correctly means the clues are fair. Keep the twist, and avoid making it senseless
in order to surprise them.

## 8. Save

In Yarnomancy, record it so that others can write around it:

- An `Event` for what really happened, in the order it happened.
- A `Thread` for how it comes out. Use beats with `role` set to `raises`, `hints`, `answers` or `needs`, and
  the same `question` wording throughout.
- `learner` on a beat where a character finds out. Leave it out for the audience.
- `destination` for the scene, and `passages` for the exact lines that carry the clue.

`prepare_scene` then shows who knows what on arriving at each scene, and `check_story` finds a scene that
needs the answer too early on some route. Tell the author where the truth is recorded, and keep it out of
anything the audience can read before the reveal.

## Finished when

- The truth explains earlier moments better than the false belief did.
- Someone acts differently because of it in the very next scenes.
- A first-time reader is surprised or dreading it, and can say afterwards what they missed.
