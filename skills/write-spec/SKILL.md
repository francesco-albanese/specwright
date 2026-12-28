---
name: write-spec
description: Turns the current conversation context, such as requirements.md files, adrs, and other relevant documentation into a comprehensive software requirement specification. Use when the user wants to create a spec for a task or project, or asks to cristallise requirements into a spec.
disable-model-invocation: true
context: fork
allowed-tools: Agent(Explore), Bash, Read, Grep, Write, Edit, Glob, TodoWrite
argument-hint: "[beads-id]"
---

# Write spec

## Hard stop

When the user asks to write a spec, check first if the required information is contained in your context
window. Check the previous conversation history, `/docs/specs/{spec-name}/requirements.md`, and relevant
ADRs in `/docs/adr/`. If the spec name is not known, ask the user for it.
If the context is not sufficient, ask the user to provide more information and suggest
`/specwright:gather-requirements` in Claude Code or `$specwright:gather-requirements` in Codex to refine
the requirements first.

## Issue tracker

The issue tracker is beads. Create a beads epic and record its ID in `spec.md`. The epic ID is a link,
not the spec identifier. Spec IDs must work before an epic exists.

## How to write the spec

The spec should explicitly define the external behaviour of the target software, things like input/output
mappings, preconditions/postconditions, invariants, constraints, interface types, integration contracts
and sequential logic/state machines.

The spec should be written using domain-oriented ubiquitous language to describe business intent rather
than specific tech-bound implementations. It should also have a clear structure, include scenarios and
user stories using Given/When/Then with acceptance criteria, system behaviour, functional/non functional
requirements, edge cases and error handling and testing strategy.

The spec should aim to be **extremely** readable, a good spec is a spec that humans find easy to read,
split in sections, information is clearly organised and well presented, with a clear narrative and flow, following ASD-STE100 Simplified Technical English.

Use the project's domain glossary vocabulary and ubiquitous language contained in `CONTEXT.md` throughout
the spec, and respect any ADRs in the area you are touching.

## Organization of spec files

Spec files live in `/docs/specs/{spec-name}`. Prefix each acceptance criterion ID with the exact
`{spec-name}`, for example `reporecall-v1-AC-01`. Use a unique lowercase kebab-case spec name.
Keep the spec name and assigned IDs stable, and do not reuse IDs.

Each spec should have the following file structure:

- **contracts.md** (optional) - [contract.md format](./CONTRACTS_FORMAT.md)
- **data-model.md** (optional) - [data-model.md format](./DATA_MODEL_FORMAT.md)
- **user-stories.md** - [user-stories.md format](./USER_STORIES_FORMAT.md)
- **acceptance-criteria.md** - [acceptance-criteria.md format](./ACCEPTANCE_CRITERIA_FORMAT.md)
- **spec.md** - [spec.md format](./SPEC_FORMAT.md)

The files should be maximum 100 lines long, After writing the spec, run `<skill-directory>/scripts/validate_line_limit.py` that enforces it and `python3 <skill-directory>/scripts/scope_acceptance_ids.py /docs/specs/{spec-name}`
to validate acceptance IDs. These scripts only check files. If either fails, fix the reported files
and rerun it before proceeding.

## Next steps

Suggest to the user to move to the next phase of reviewing the spec using a new agent with a fresh
context window, with `/specwright:review-spec` in Claude Code or `$specwright:review-spec` in Codex,
populating the `beads-id` as argument hint.
