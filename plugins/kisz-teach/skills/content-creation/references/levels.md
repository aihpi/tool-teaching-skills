# Plan levels in detail

Read this file when `Level` is `workshop` or `component`, and when a role run fails or returns anything other than `complete`. The `workshop-creation` skill holds the definitions; this file holds the procedures. In lite mode the review pair, the light integration check and the full integration review are skipped; everything else applies.

## Workshop level

1. Write the meta `plan.md` (`Level: workshop`): sections 1 to 4, the confirmed overview, one interface block per component, cross-component bridges, sections 7 and 8, and an empty change log. Create `components/<ID>-<slug>/` for every component and `shared/` if any asset is used by more than one.
2. Run the **review pair** on the meta plan. Fold the findings in and record them in the status log.
3. Loop with the user until they confirm the meta plan, and record the confirmation.
4. Work through the components in overview order at **Component level**, one at a time.
5. **Full integration review** after the last component: run the review pair on the whole workshop in order, with `Check: integration` for presenter. Findings that touch an interface go to the change log as change requests; findings inside a component go to that component's plan. Report to the user.

When the conversation has grown long (as a guide, after the third component), suggest continuing the next component in a new session in the same folder. The interface check makes the new session safe.

## Component level

1. **Interface check.** Compare the interface block in the component plan with the one in the meta plan. If the versions differ, show the difference, update the copy, and only then continue. If the component plan does not exist yet, create it from [references/plan-component-template.md](references/plan-component-template.md) with a copy of the current interface block.
2. Read only the meta plan's sections 1 to 4, this component's interface block and the cross-component bridges into and out of it. Do not read other component plans.
3. Interview only on what the interface block leaves open for this component, one question at a time.
4. Write the component plan. Run the **review pair** on it, fold the findings in, loop with the user until they confirm, and record the confirmation in the component plan's status log.
5. Spawn **creator** with the component plan.
6. Run the **review pair** on the result. Fix their findings (see Fixing findings); if a fix changes an interface field, raise a change request instead.
7. **Light integration check.** Spawn presenter with `Check: light`: does the drafted material reach its exit state, and does that exit state match the entry state of the next component? A mismatch is a change request.
8. Report to the user and move to the next component only when they agree.

## Exceptions

- **Failed run** (error, timeout, empty or unparseable digest): retry once with the same task block. If the retry fails too, play the role inline, and mark the status log line `inline after failed run`.
- Budget reached: the role returns `incomplete` with a list of what it did not check. Report the gap to the user; do not start another run to fill it without asking.
- Escalation: a role that returns `escalation` has stopped on purpose. Stop, show its reason to the user and wait for a decision.
- **Contradictions** between plan and interface, between two plans, or between the findings of two roles (other than numbers, which are reconciled as above): stop and ask the user. Do not choose a side.
- Duplicate runs: before spawning creator, check the status log for a creator run on the same component without a result line. If one exists, ask the user before starting another. A repeated creator run overwrites only that component's files or slide range, so a confirmed repeat is safe. Repeated audience or presenter runs are harmless but cost a full run; do not repeat them without a reason.

