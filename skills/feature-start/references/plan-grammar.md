# Durable plan contract

Use the authored Sulion plan as the detailed handoff when `sulion plan help` exposes
`entry`. Its synopsis is the compact user-facing read. Use a working plan document
on older installations. Keep one durable record for the next author.

## Feature-level record

Include what the work needs; omit empty sections.

- **Outcome and scope:** intended user or system result, non-goals, required durability,
  safety, ownership boundaries, and what execution or publication the user has authorized.
- **Context / reuse map:** source-of-truth paths, relevant producers and consumers, reuse
  choices, and evidence supporting material assumptions. Retrieved history records intent;
  current sources establish implementation facts.
- **Decisions:** user requirements with source references; explicitly agreed choices;
  agent-derived implementation choices with their rationale; provisional assumptions with
  how they will be checked; deferred choices with an owner, evidence trigger, and affected
  milestone.
  Include the rationale and alternatives needed to review a proposal. Link durable ADRs
  when they exist; do not create one for every routine choice.
- **Milestones:** numbered M0…Mn, each with scope, dependencies, required observable behavior,
  and evidence that will establish it. Identify checks derived from an implementation choice
  separately from user-required acceptance. Conditional milestones name the condition.
- **Hypotheses and examples:** link a testable idea to its goal and record test and
  result independently of outcome acceptance. Preserve the concrete example and its
  source. Identify the role of the named thing, which details vary, and the behavior
  that should hold when they vary. Link the generalized behavior to the applicable
  commitment once agreed.
- **Technical details:** name existing owners and callers, the actual design problem,
  and the chosen pattern or existing idiom with its participants and trade-offs.
- **Sulion mapping:** plan title and the named, numbered phases shown by `plan current`.
- **Current state:** completed work, remaining work, blockers, and the next action.

Use `[depends on M#]` between milestones and `[depends on #N]` between expansion steps when
a dependency matters. Use `[DECISION]` for unresolved user-owned choices. Record when each
choice becomes blocking; its presence in a later milestone does not halt independent work.
Technical unknowns that can be resolved by authorized investigation are investigation work,
not automatically questions for the user.

## Phase expansion

Plan-phase attaches an expansion under the selected milestone. Put the detailed steps
in the branch phases. For a document-backed plan use the equivalent outline:

```text
### M<n> — <outcome>
Scope: <what this milestone establishes>
Depends on: <milestones and required results, if any>
Acceptance: <observable result and constraints>
Evidence: <checks or review establishing acceptance>
Sulion: <milestone number and title>, expansion <plan title>

#### Execution steps
1. <coherent outcome> [depends on #N] [DECISION, only if applicable]
   - File(s): <primary files and required supporting edits>
   - Reference / outcome: <contract, invariant, or claim and its source>
   - Change: <smallest complete implementation>
   - Verify: <evidence, pass condition, and useful baseline or shared-check timing>
   - State / evidence: <step number, progress, actual result or unverified remainder>

#### Changes and resume
<material plan changes and their evidence; unresolved decisions; next action>
```

Fields guide judgment; they are not a quota of artifacts or tests. Related steps may share a
check. Acceptance can be established by source review, behavior tests, measurements, or other
appropriate evidence; an artificial failing baseline is not required.

## Adaptation and provenance

The user request and explicitly agreed constraints govern scope. Plans and ADRs record design
choices; their existence does not establish that every choice is a user requirement. Authorization
to execute a plan authorizes work toward the requested outcome, with implementation choices
remaining revisable within that scope.

Current evidence may invalidate a mechanism or show that its guarantees exceed the requirement.
The executor may simplify or remove agent-derived mechanisms and revise their acceptance checks
without reapproval when required user behavior, data guarantees and agreed boundaries remain
intact. This includes generality, persistence and recovery precision. Record the reason and
evidence, update dependencies and Sulion mappings, and retain prior decisions as history rather
than active instructions. Preserve useful completed work and report what still needs adaptation.

Changes to user-required behavior, explicitly agreed architectural boundaries or execution
authority need a decision. Preserve pending user decisions through resume; assumptions, status
labels and elapsed time do not establish approval.

Evidence records identify the check or reviewed source, its actual result, and relevant limits.
For runtime checks, include the target or revision when it matters. Before a handoff, record
enough state for a new executor to resume without guessing from the latest chat message.
Use the guided review before handoff when the CLI supports it. Check existing system paths,
delivery scope and the current synopsis against the complete authored revision.
