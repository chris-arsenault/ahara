---
name: blind-reading
description: Read a story, game script or comic as a first-time reader, one stopping point at a time, and record what is understood, wondered and expected. Use to check whether an opening, reveal or branch can be followed. Works with the Yarnomancy studio or with plain files.
---

# Blind reading

Record truthfully what a first-time reader takes from the page. Anyone who has seen the plans can no
longer supply this view, so protect it.

## Setting up

The person or agent setting up the reading knows the story. The reader starts in a fresh session or
subagent and receives only the text the audience sees.

**In Yarnomancy**, call `start_reading` with the edition, and with `route` and `stops` when particular
choices or pauses matter. Give the reader this skill, the reading ID and the `connect` address. That
address offers only the reading tools. When the reader has to share your connection, tell it to use
`continue_reading` and `read_art` alone, and say so in the report.

**With plain files**, split the text at the stopping points and supply one section at a time.

If you have already seen the plans, the notes, a review or a later part, pass the reading to a fresh
reader.

## At each stop

Read up to the stop. Write the full entry before opening the next section, and keep earlier entries as
they were written. In Yarnomancy, `continue_reading` records the entry and returns the next part. The
name in brackets is the field each answer goes in.

1. **What is happening** (`happening`). Where are we, who is present, and what just changed? Say it as you would to
   a friend.
2. **What each person wants** (`happening`). Mark each answer as shown, guessed or unknown.
3. **What you are wondering** (`wondering`). List the questions you are holding, strongest first.
4. **What you expect** (`expecting`). Say what happens next and how the story ends, with how sure you are: low,
   medium or high.
5. **Where you stumbled** (`stumbled`). Quote the words you read twice, a name you could not place, or a reference
   you could not follow.
6. **Where you leaned in** (`held`). Quote what held your attention.

Quote the words behind each answer. "I don't know" is a useful answer. When you recognise a story
pattern, say so.

For a game, add what you think you are being asked to do, and why.

## After the last stop

1. Retell the story from memory in a few sentences, joining events with "so" or "but". Mark each place
   where you had to use "and then".
2. List questions still open, and those that were answered with the stop where that happened.
3. List expectations that came true, with the stop where you first held them.

## Report

Open with the three observations that matter most. Each one names the stop, quotes the words, and says
what you understood or felt there. Report your experience as a reader.

State the limits: the route read, the parts skipped, any pictures not viewed, and that this is one
reading by an AI reader.

## Using the readings

`read_readings` puts each stop's notes beside the questions the plans leave open there. Look for:

- a question the plans never meant to raise, which usually marks confusion
- a planned question no reader is holding, which means the setup went unnoticed
- a confident and correct guess at the ending well before it arrives
- reactions that repeat across several independent readings of the same route
