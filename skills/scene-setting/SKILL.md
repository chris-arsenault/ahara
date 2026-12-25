---
name: scene-setting
description: Establish and describe where a scene happens, including place, time, atmosphere, sensory detail and where everyone stands. Use when opening a scene, describing a location, designing a place, or fixing scenes that feel as if they happen nowhere, confuse the reader about where people are, or stop for description. For what happens and what is said use scene-writing. Works with the Yarnomancy studio or with plain files.
---

# Scene setting

Let the audience know where they are, then let the place take part in what happens. The author's writing
guides and established facts about the world take priority over this method.

## 1. Gather

In Yarnomancy, `prepare_scene` gives the card, the scenes around it and the guides, and
`read_world_entry` gives the place and what is linked to it. Use `read_art` for its pictures. With plain
files, read the scene before and every earlier scene in the same place.

Write down:

- what the audience already knows about this place, and what they last saw there
- where the previous scene ended, and how much time has passed
- fixed facts: layout, light, weather, damage, who works or lives there
- what the coming scene will need: the door, the ladder, the thing someone picks up

## 2. Decide what the place does

A setting earns its space by doing something to the people in it. Choose at least one:

- **It gets in the way.** Noise makes a confession have to be shouted.
- **It offers something.** There is a way out, a weapon, somewhere to hide, a reason to stay.
- **It brings company.** Someone could walk in, or is already listening.
- **It remembers.** Something happened here to one of them.
- **It is changing.** The tide is coming in, the lamp is running out, the shop is being packed up.

If the scene would be the same anywhere, try moving it. Consider three places these people might really
be, including one where this conversation would be difficult to have.

## 3. Choose the details

Know the place well before choosing: what it is for, who looks after it, what is worn, what has been
repaired and with what, how it sounds and smells at this hour. Then use only a few.

A good detail does more than one job. Prefer details that:

- could belong only to this place: "the third stair, which everyone stepped over"
- show how people live here, through use, wear, repair and improvisation
- matter later, noticed now in ordinary use
- reach a sense other than sight, such as the heat of a wall or a change in the echo

Two or three chosen well will make the audience supply the rest. A complete inventory makes them do the
sorting.

Set aside the first details that come to mind for this kind of place, since they are everyone's first
details: dust in a shaft of light, the smell of old books, neon on wet streets. Ask what someone who
works there would mention.

## 4. See it through someone

People notice what concerns them. A thief sees the window catch, the owner sees the crack that was not
there yesterday, and a frightened child sees the dog. Choose whose attention the scene follows, and let
what they notice, get wrong and overlook show their state of mind.

Describe a place through that attention, and the mood follows from the facts. Naming the mood ("an eerie
silence") asks the audience to take it on trust. Say what has stopped making a noise.

## 5. Orient, then continue

Within the first few lines, or the first image, make plain:

1. where this is, in ordinary words
2. when, compared with the last scene
3. who is present, and roughly where they are
4. what is already going on

Say these directly. Holding back where we are rarely creates mystery, and usually makes the audience
reread. Explain an invented name the first time by what it is for: "the Sill, where the boats unload".

Then spread the rest through the scene:

- Attach details to action. Someone moves the crates to sit down, and now we know about the crates.
- Place anything important before it is needed. A knife first mentioned as it is grabbed looks like luck.
- Keep track of positions. When someone crosses the room, let the audience know.
- Return to one detail later, changed by what has happened.
- Slow down for a place the first time, or when it has changed. A familiar place needs a few words.

**Example.** *Before:* "The workshop was cluttered and dimly lit. Tools lay everywhere. There was a tense
atmosphere." *After:* "Dov had cleared one end of the workbench for supper and pushed the clock parts down
to the other. There were two plates. When Isa came in he looked at the door behind her, and then went to
find a third." The second gives the place, the work, who lives there, and an awkwardness to play the
scene on.

## 6. Fit the form

- **Prose.** Spread description through action, and vary how long the sentences run.
- **Script or dialogue scene.** Put the place and positions in the direction. Let people refer to their
  surroundings as those who are used to them would, without describing them to each other.
- **Comic.** Give the whole place and everyone's position in an early panel, then repeat a landmark in
  the backgrounds. Use `comic-storyboarding` for shots.
- **Game.** The player can look around. Put into words only what the screen cannot show, such as smell,
  history and names, and let objects tell the rest. Use `game-writing` for discoveries.

## 7. Save

In Yarnomancy, write the setting in the scene with `write_card` or `revise_passage`. Save lasting facts
about a place with `write_reference` as a `Place`: what it is for, its layout and neighbours, its light and
sounds, who is usually there, and what must stay the same. Link it with `located in`. Leave details that
belong to one moment in the scene.

Report any facts you invented about the place, so that the author can keep or change them.

## Finished when

- Someone reading only this scene can say where it is and sketch where everyone stands.
- Moving the scene somewhere else would change what happens in it.
- No passage of description could be lifted out without losing something about a person or an event.
- Everything used at the turning point was already in the room.
