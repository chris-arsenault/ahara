---
name: feature-start
description: Plan substantial features, subsystems, migrations, ports, or complex refactors requiring architectural decisions in Sulion. Skip ordinary investigations, bug fixes, small additions, and documentation updates; needing progress tracking alone is insufficient.
---

# Feature Start

Produce the feature contract and milestone plan. **plan-phase** expands one milestone just
before execution; its **EXECUTE-PHASE.md** prompt carries out that expansion. Keep these two
skills separate.

## When to use

Use when a wrong architectural shape would be expensive: a substantial feature, subsystem,
port, migration, or complex refactor with decisions about interfaces, ownership, or durable
data. Ordinary investigation, debugging, small additions, and documentation updates proceed
directly. Duration, uncertainty, file count, and the word "plan" alone do not qualify work.

Use `sulion plan` directly when progress tracking is required by the task or repository rules.
Starting a plan, separating a repair from completed work, or branching for a blocker does not
require either planning skill or a feature-plan document. An investigation may uncover a need
for architectural work; use this workflow once evidence establishes that need, within the
user's authorized scope. If this skill was selected for ordinary work, return to direct work.

This workflow uses Sulion plans and retrieval. The maintained source is
`~/repos/ahara/skills/`; synchronize both complete skill directories to `~/.claude/skills/`,
`~/.codex/skills/`, and repository-vendored copies when updating them.

## Establish the plan

Read [sequence.md](references/sequence.md) for the shared Sulion lifecycle and recovery rules,
and [plan-grammar.md](references/plan-grammar.md) for the durable plan format.

Use the displayed phase or entry number for a single edit. When edits must land together,
pass the same commands to `sulion plan patch`, or put one per line on stdin with
`sulion plan patch -`. In MCP, give `patch_plan` the plan title and an `edits` list
of those command strings.

1. Recover relevant prior decisions and existing plan state before starting another plan.
   Read applicable repository instructions, then the sources needed for the requested work.
   Identify affected producers, consumers, reusable components, and material gaps.
2. Recommend the simplest complete design for the requested user and domain behavior,
   durability, safety, and ownership boundaries. Use the existing platform and named reference
   design as the starting structure. For an added abstraction, persistence layer or stronger
   execution guarantee, identify the current requirement the simpler approach cannot satisfy
   and explain its cost. Product completeness is measured by behavior; implementation
   generality and recovery precision are separate choices.
3. Record user requirements with their source, explicitly agreed decisions, agent-derived
   implementation choices, provisional assumptions, and deferred decisions separately.
   Ask only about user-owned choices that block the work being planned. A later choice can
   remain open when its owner, evidence trigger, and affected milestone are explicit. Use
   prior answers; do not require a ceremonial confirmation of a clear request.
4. Write coherent milestones with behavior-based acceptance conditions and proportionate
   evidence. Distinguish required behavior from checks of the selected implementation, so
   replacing a mechanism can revise its checks while preserving the user's outcome. Let real
   domain operations establish shared interfaces before generalizing supporting machinery.
   Include enough scope and interface detail to assess the design, but defer step-level
   expansion.
   When the CLI exposes `plan entry`, put the durable contract in the authored plan.
   Retain any existing working document that governs the feature as a cited source. On
   older installations, use one working document for the plan and its expansions.
5. Publish or reconcile the matching Sulion plan with future implementation phases pending.
   Before handoff, run `sulion plan review` where available and apply authorized
   findings to the current plan. Hand the plan title and numbered milestone to plan-phase.
   For a document-backed plan, include its path in the Sulion summary.

Document durable architectural decisions in existing records or ADRs when warranted by their
consequences and repository conventions. Alternatives can remain in the working proposal
before a decision is settled. A planning request authorizes the requested plan artifact, not
unrelated documentation edits or implementation.

## Completion

The plan is ready when the outcome, constraints, source evidence, milestone acceptance
conditions, and decision ownership are clear enough for the next phase. Unresolved future
decisions need not block independent work. Report the plan title, next numbered phase,
and any question that actually blocks it.

Stop after planning unless the user has already authorized execution. With that authorization,
continue through plan-phase rather than asking the user to invoke the next skill manually.
